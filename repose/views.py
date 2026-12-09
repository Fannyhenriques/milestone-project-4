from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.db.models import Q

from bookings.models import Booking, CancellationRecord

from .forms import RegistrationForm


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
    current_time = timezone.localtime().time()

    bookings = Booking.objects.filter(
        user=request.user,
        payment_status="paid",
    )

    started_bookings = (
        Q(booking_date__lt=today)
        | Q(booking_date=today, booking_time__lte=current_time)
    )

    upcoming_bookings = bookings.exclude(
        started_bookings
    ).order_by("booking_date", "booking_time")

    previous_bookings = bookings.filter(
        started_bookings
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
