import logging
from datetime import date, datetime, time, timedelta
from decimal import Decimal

import stripe

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from memberships.models import Membership
from memberships.payments import confirm_membership_payment
from services.models import Package, Treatment
from .payments import (
    confirm_booking_payment,
    expire_open_booking_checkouts,
    )

from .forms import (
    BookingDetailsForm,
    BookingForm,
    BookingGuestForm,
    BookingRescheduleForm
)
from .models import Booking, BookingCheckoutSession, CancellationRecord

logger = logging.getLogger(__name__)

stripe.api_key = settings.STRIPE_SECRET_KEY


def booking(request):
    if request.method == "POST":
        form = BookingForm(
            request.POST,
            user=request.user,
        )

        if form.is_valid():
            treatment = form.cleaned_data["treatment"]
            package = form.cleaned_data["package"]

            request.session["booking_step_one"] = {
                "booking_type": form.cleaned_data["booking_type"],
                "treatment_id": treatment.id if treatment else None,
                "package_id": package.id if package else None,
            }

            return redirect("booking_details")
    else:
        form = BookingForm(
            user=request.user,
        )

    return render(
        request,
        "repose/booking.html",
        {"form": form},
    )


def booking_details(request):
    if "booking_step_one" not in request.session:
        return redirect("booking")

    booking_data = request.session["booking_step_one"]

    if request.method == "POST":
        form = BookingDetailsForm(
            request.POST,
            booking_data=booking_data,
            user=request.user,
        )

        if form.is_valid():
            request.session["booking_step_two"] = {
                "number_of_guests": form.cleaned_data["number_of_guests"],
                "booking_date": form.cleaned_data["booking_date"].isoformat(),
                "booking_time": form.cleaned_data["booking_time"].isoformat(),
            }

            return redirect("booking_guest")

    else:
        form = BookingDetailsForm(
            booking_data=booking_data,
            user=request.user,
        )

    return render(
        request,
        "repose/booking_details.html",
        {"form": form},
    )


def booking_guest(request):
    if "booking_step_two" not in request.session:
        return redirect("booking_details")

    if request.method == "POST":
        form = BookingGuestForm(
            request.POST,
            user=request.user,
        )

        if form.is_valid():
            request.session["booking_step_three"] = {
                "guest_first_name": form.cleaned_data["guest_first_name"],
                "guest_last_name": form.cleaned_data["guest_last_name"],
                "guest_email": form.cleaned_data["guest_email"],
            }

            return redirect("booking_review")
    else:
        form = BookingGuestForm(
            user=request.user,
        )

    return render(
        request,
        "repose/booking_guest.html",
        {"form": form},
    )


def booking_review(request):
    if "booking_step_three" not in request.session:
        return redirect("booking_guest")

    step_one = request.session["booking_step_one"]
    step_two = request.session["booking_step_two"]
    step_three = request.session["booking_step_three"]

    treatment = None
    package = None

    if step_one["treatment_id"]:
        treatment = Treatment.objects.get(id=step_one["treatment_id"])

    if step_one["package_id"]:
        package = Package.objects.get(id=step_one["package_id"])

    start_time = time.fromisoformat(step_two["booking_time"])

    if step_one["booking_type"] == "spa":
        duration = 180
    elif step_one["booking_type"] == "treatment" and treatment:
        duration = treatment.duration
    elif step_one["booking_type"] == "package" and package:
        duration = package.duration
    else:
        duration = 0

    start_datetime = datetime.combine(date.today(), start_time)
    end_datetime = start_datetime + timedelta(minutes=duration)

    booking_time_display = (
        f"{start_datetime.strftime('%H:%M')} - "
        f"{end_datetime.strftime('%H:%M')}"
    )

    booking_type = step_one["booking_type"]
    member_discount = False
    original_unit_price = None

    if booking_type == "treatment":
        unit_price = treatment.price
        quantity = step_two["number_of_guests"]
        item_name = treatment.name

        membership = None

        if request.user.is_authenticated:
            membership = getattr(request.user, "membership", None)

        if (
            membership
            and membership.is_active
            and membership.start_date <= timezone.localdate()
            and membership.end_date >= timezone.localdate()
        ):
            original_unit_price = unit_price
            unit_price = (
                unit_price * Decimal("0.85")
            ).quantize(Decimal("0.01"))
            member_discount = True

    elif booking_type == "package":
        unit_price = package.price
        quantity = (
            step_two["number_of_guests"]
            // package.guests_per_package
        )
        item_name = package.name

    else:
        unit_price = Decimal("49.00")
        quantity = step_two["number_of_guests"]
        item_name = "Spa Access"

    total_price = unit_price * quantity

    if request.method == "POST":
        booking = None
        pending_booking_id = request.session.get("pending_booking_id")

        if pending_booking_id:
            previous_booking = Booking.objects.filter(
                id=pending_booking_id,
                payment_status="pending",
                user=request.user if request.user.is_authenticated else None,
            ).first()

            if previous_booking and not expire_open_booking_checkouts(
                previous_booking
            ):
                messages.error(
                    request,
                    "Your previous payment could not be verified. "
                    "Please try again later.",
                )
                return redirect("booking_review")

            booking = Booking.objects.filter(
                id=pending_booking_id,
                payment_status="pending",
                user=request.user if request.user.is_authenticated else None,
                booking_type=step_one["booking_type"],
                treatment=treatment,
                package=package,
                number_of_guests=step_two["number_of_guests"],
                booking_date=date.fromisoformat(step_two["booking_date"]),
                booking_time=time.fromisoformat(step_two["booking_time"]),
                guest_first_name=step_three["guest_first_name"],
                guest_last_name=step_three["guest_last_name"],
                guest_email=step_three["guest_email"],
            ).first()

        if not booking:
            booking = Booking.objects.create(
                user=request.user if request.user.is_authenticated else None,
                booking_type=step_one["booking_type"],
                treatment=treatment,
                package=package,
                number_of_guests=step_two["number_of_guests"],
                booking_date=date.fromisoformat(step_two["booking_date"]),
                booking_time=time.fromisoformat(step_two["booking_time"]),
                guest_first_name=step_three["guest_first_name"],
                guest_last_name=step_three["guest_last_name"],
                guest_email=step_three["guest_email"],
                payment_status="pending",
            )

            request.session["pending_booking_id"] = booking.id

        try:
            checkout_session = stripe.checkout.Session.create(
                mode="payment",
                client_reference_id=str(booking.id),
                customer_email=booking.guest_email,
                line_items=[
                    {
                        "price_data": {
                            "currency": "gbp",
                            "product_data": {
                                "name": item_name,
                            },
                            "unit_amount": int(unit_price * 100),
                        },
                        "quantity": quantity,
                    }
                ],
                success_url=(
                    request.build_absolute_uri("/book/success/")
                    + "?session_id={CHECKOUT_SESSION_ID}"
                ),
                cancel_url=request.build_absolute_uri(
                    "/book/cancelled/"
                ),
            )

        except stripe.StripeError:
            logger.exception(
                "Stripe Checkout creation failed for booking %s",
                booking.id,
            )
            messages.error(
                request,
                "We couldn't start your payment. "
                "Please try again.",
            )
            return redirect("booking_review")

        BookingCheckoutSession.objects.create(
            booking=booking,
            original_booking_id=booking.id,
            stripe_session_id=checkout_session.id,
            expected_amount=int(unit_price * 100) * quantity,
            currency="gbp",
        )

        return redirect(checkout_session.url, code=303)

    context = {
        "booking_type": step_one["booking_type"],
        "treatment": treatment,
        "package": package,
        "number_of_guests": step_two["number_of_guests"],
        "booking_date": step_two["booking_date"],
        "booking_time": step_two["booking_time"],
        "guest_first_name": step_three["guest_first_name"],
        "guest_last_name": step_three["guest_last_name"],
        "guest_email": step_three["guest_email"],
        "booking_time_display": booking_time_display,
        "unit_price": unit_price,
        "original_unit_price": original_unit_price,
        "quantity": quantity,
        "total_price": total_price,
        "member_discount": member_discount,
    }

    return render(
        request,
        "repose/booking_review.html",
        context,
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
                if not confirm_membership_payment(checkout_session):
                    return redirect("home")

            else:
                if not confirm_booking_payment(checkout_session):
                    return redirect("home")

    return render(
        request,
        "repose/booking_success.html",
    )


def booking_cancelled(request):
    return render(
        request,
        "repose/booking_cancelled.html",
    )


@login_required
def reschedule_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user,
        payment_status="paid",
    )

    today = timezone.localdate()

    if (
        booking.booking_date < today
        or (
            booking.booking_date == today
            and booking.booking_time <= timezone.localtime().time()
        )
    ):
        raise Http404("This booking can no longer be rescheduled.")

    if request.method == "POST":
        form = BookingRescheduleForm(
            request.POST,
            instance=booking,
        )

        if form.is_valid():
            form.save()
            
            messages.success(
                request,
                "Your booking has been successfully rescheduled."
            )

            return redirect("account")

    else:
        form = BookingRescheduleForm(instance=booking)

    return render(
        request,
        "repose/booking_details.html",
        {
            "form": form,
            "booking": booking,
            "is_rescheduling": True,
        },
    )


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user,
        payment_status="paid",
    )

    today = timezone.localdate()

    if (
        booking.booking_date < today
        or (
            booking.booking_date == today
            and booking.booking_time <= timezone.localtime().time()
        )
    ):
        raise Http404("This booking can no longer be cancelled.")

    if request.method == "POST":
        with transaction.atomic():
            booking = get_object_or_404(
                Booking.objects.select_for_update(),
                id=booking_id,
                user=request.user,
                payment_status="paid",
            )

            today = timezone.localdate()

            if (
                booking.booking_date < today
                or (
                    booking.booking_date == today
                    and booking.booking_time <= timezone.localtime().time()
                )
            ):
                raise Http404("This booking can no longer be cancelled.")

            if booking.booking_type == "spa":
                service_name = "Spa Access"
            elif booking.treatment:
                service_name = booking.treatment.name
            elif booking.package:
                service_name = booking.package.name
            else:
                service_name = "Booking"

            cancellation, created = CancellationRecord.objects.get_or_create(
                original_booking_id=booking.id,
                defaults={
                    "user": request.user,
                    "booking_date": booking.booking_date,
                    "booking_time": booking.booking_time,
                    "service_name": service_name,
                    "stripe_payment_intent_id": (
                        booking.stripe_payment_intent_id
                    ),
                    "refund_status": "needs_review",
                },
            )

            booking.delete()

        if created and cancellation.stripe_payment_intent_id:
            try:
                refund = stripe.Refund.create(
                    payment_intent=cancellation.stripe_payment_intent_id,
                    reason="requested_by_customer",
                    metadata={
                        "booking_id": str(cancellation.original_booking_id)
                    },
                    idempotency_key=(
                        f"repose-booking-refund-"
                        f"{cancellation.original_booking_id}"
                    ),
                )

            except stripe.StripeError:
                logger.exception(
                    "Stripe refund could not be confirmed "
                    "for booking %s",
                    cancellation.original_booking_id,
                )

            else:
                refund_status = (
                    refund.status
                    if refund.status in (
                        "pending",
                        "requires_action",
                        "succeeded",
                        "failed",
                        "canceled",
                    )
                    else "needs_review"
                )

                CancellationRecord.objects.filter(
                    pk=cancellation.pk,
                    refund_status="needs_review",
                ).update(
                    stripe_refund_id=refund.id,
                    refund_amount=refund.amount,
                    currency=refund.currency,
                    refund_status=refund_status,
                    updated_at=timezone.now(),
                )

        cancellation.refresh_from_db()

        request.session["booking_cancellation_success"] = True
        request.session["cancellation_refund_status"] = (
            cancellation.refund_status
        )

        return redirect("cancellation_success")
    
    return render(
        request,
        "repose/booking_cancel_confirm.html",
        {"booking": booking},
    )


@login_required
def cancellation_success(request):
    if not request.session.pop(
        "booking_cancellation_success", False
    ):
        return redirect("account")

    refund_status = request.session.pop(
        "cancellation_refund_status",
        "needs_review",
    )

    return render(
        request,
        "repose/booking_success.html",
        {
            "is_cancellation": True,
            "refund_status": refund_status,
        },
    )