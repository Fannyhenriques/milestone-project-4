from decimal import Decimal
from datetime import date, time, datetime, timedelta

import stripe

from django.conf import settings
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from django.contrib.auth.models import User

from bookings.forms import BookingForm, BookingDetailsForm, BookingGuestForm
from bookings.models import Booking, CancellationRecord
from services.models import Package, Treatment
from memberships.models import Membership
from .forms import RegistrationForm


stripe.api_key = settings.STRIPE_SECRET_KEY


def home(request):
    return render(request, "repose/home.html")


def about(request):
    return render(request, "repose/about.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("account")

    next_page = request.GET.get("next")

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            auth_login(request, user)

            if request.POST.get("next") == "membership":
                return redirect("membership")

            return redirect("account")
    else:
        form = RegistrationForm()

    return render(
        request,
        "repose/register.html",
        {
            "form": form,
            "next": next_page,
        },
    )


@login_required
def account(request):
    membership = getattr(request.user, "membership", None)
    today = timezone.localdate()

    upcoming_bookings = Booking.objects.filter(
        user=request.user,
        payment_status="paid",
        booking_date__gte=today,
    ).order_by("booking_date", "booking_time")

    previous_bookings = Booking.objects.filter(
        user=request.user,
        payment_status="paid",
        booking_date__lt=today,
    ).order_by("-booking_date", "-booking_time")

    cancellations = CancellationRecord.objects.filter(
        user=request.user,
    ).order_by("-created_at")

    return render(
        request,
        "repose/account.html",
        {
            "membership": membership,
            "upcoming_bookings": upcoming_bookings,
            "previous_bookings": previous_bookings,
            "cancellations": cancellations,
        },
    )


def booking_success(request):
    session_id = request.GET.get("session_id")

    if not session_id:
        return redirect("home")

    if session_id:
        try:
            checkout_session = stripe.checkout.Session.retrieve(session_id)

        except stripe.InvalidRequestError:
            return redirect("home")

        if checkout_session.payment_status != "paid":
            return redirect("home")


        if checkout_session.payment_status == "paid":
            metadata = checkout_session.metadata.to_dict()
            payment_type = metadata.get("payment_type")

            if payment_type == "membership":
                user_id = metadata.get("user_id")

                if user_id:
                    user = User.objects.filter(id=user_id).first()

                    if user:
                        start_date = timezone.localdate()
                        end_date = start_date + timedelta(days=365)

                        Membership.objects.update_or_create(
                            user=user,
                            defaults={
                                "start_date": start_date,
                                "end_date": end_date,
                                "is_active": True,
                            },
                        )

            else:
                booking_id = checkout_session.client_reference_id

                booking = Booking.objects.filter(
                    id=booking_id
                ).first()

                if booking:
                    booking.payment_status = "paid"
                    booking.stripe_payment_intent_id = (
                        checkout_session.payment_intent
                    )
                    booking.save(
                        update_fields=[
                            "payment_status",
                            "stripe_payment_intent_id",
                        ]
                    )


    return render(
        request,
        "repose/booking_success.html",
    )


def booking_cancelled(request):
    booking_id = request.session.get("pending_booking_id")

    if booking_id:
        booking = Booking.objects.filter(
            id=booking_id,
            payment_status="pending",
        ).first()

        if booking:
            booking.payment_status = "cancelled"
            booking.save(update_fields=["payment_status"])
        request.session.pop("pending_booking_id", None)

    return render(
        request,
        "repose/booking_cancelled.html",
    )


@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    signature = request.META.get("HTTP_STRIPE_SIGNATURE")

    try:
        event = stripe.Webhook.construct_event(
            payload,
            signature,
            settings.STRIPE_WEBHOOK_SECRET,
        )
    except (ValueError, stripe.SignatureVerificationError):
        return HttpResponse(status=400)

    if event["type"] == "checkout.session.completed":
        checkout_session = event["data"]["object"]

        if checkout_session["payment_status"] == "paid":
            metadata = checkout_session["metadata"].to_dict()
            payment_type = metadata.get("payment_type")

            if payment_type == "membership":
                user_id = metadata.get("user_id")

                if user_id:
                    user = User.objects.filter(id=user_id).first()

                    if user:
                        start_date = timezone.localdate()
                        end_date = start_date + timedelta(days=365)

                        Membership.objects.update_or_create(
                            user=user,
                            defaults={
                                "start_date": start_date,
                                "end_date": end_date,
                                "is_active": True,
                            },
                        )
            else:
                booking_id = checkout_session["client_reference_id"]
                booking = Booking.objects.filter(id=booking_id).first()

                if booking:
                    booking.payment_status = "paid"
                    booking.stripe_payment_intent_id = (
                        checkout_session["payment_intent"]
                    )
                    booking.save(
                        update_fields=[
                            "payment_status",
                            "stripe_payment_intent_id",
                        ]
                    )

    elif event["type"] == "checkout.session.expired":
        checkout_session = event["data"]["object"]
        booking_id = checkout_session["client_reference_id"]

        booking = Booking.objects.filter(
            id=booking_id,
            payment_status="pending",
        ).first()

        if booking:
            booking.payment_status = "cancelled"
            booking.save(update_fields=["payment_status"])

    elif event["type"] in (
        "refund.created",
        "refund.updated",
        "refund.failed",
    ):
        refund = event["data"]["object"].to_dict()
        refund_id = refund["id"]

        cancellation = CancellationRecord.objects.filter(
            stripe_refund_id=refund_id,
        ).first()

        if not cancellation:
            booking_id = (refund.get("metadata") or {}).get("booking_id")

            if booking_id and str(booking_id).isdigit():
                cancellation = CancellationRecord.objects.filter(
                    original_booking_id=booking_id,
                    stripe_payment_intent_id=refund.get("payment_intent"),
                ).first()

        if cancellation and cancellation.stripe_refund_id in (
            None,
            refund_id,
        ):

            try:
                current_refund = stripe.Refund.retrieve(refund_id)
            except stripe.StripeError:
                return HttpResponse(status=500)

            status = current_refund.status

            if status in (
                "pending",
                "requires_action",
                "succeeded",
                "failed",
                "canceled",
            ):
                cancellation.refund_status = status
            else:
                cancellation.refund_status = "processing"

            cancellation.stripe_refund_id = refund_id
            cancellation.refund_amount = refund["amount"]
            cancellation.currency = refund["currency"]

            cancellation.save(
                update_fields=[
                    "stripe_refund_id",
                    "refund_status",
                    "refund_amount",
                    "currency",
                    "updated_at",
                ]
            )

    return HttpResponse(status=200)