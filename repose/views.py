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