import logging
import stripe

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from .models import MembershipCheckoutSession

MEMBERSHIP_PRICE_PENCE = 99900

logger = logging.getLogger(__name__)

stripe.api_key = settings.STRIPE_SECRET_KEY


def membership(request):
    membership = None

    if request.user.is_authenticated:
        membership = getattr(request.user, "membership", None)

    return render(
        request,
        "repose/membership.html",
        {"membership": membership},
    )


@login_required
def become_member(request):
    if request.method != "POST":
        return redirect("membership")

    current_membership = getattr(request.user, "membership", None)
    today = timezone.localdate()

    if (
        current_membership
        and current_membership.is_active
        and current_membership.start_date <= today
        and current_membership.end_date >= today
    ):
        return redirect("membership")

    try:
        checkout_session = stripe.checkout.Session.create(
            mode="payment",
            customer_email=request.user.email,
            metadata={
                "payment_type": "membership",
                "user_id": str(request.user.id),
            },
            line_items=[
                {
                    "price_data": {
                        "currency": "gbp",
                        "product_data": {
                            "name": "Repose Annual Membership",
                        },
                        "unit_amount": MEMBERSHIP_PRICE_PENCE,
                    },
                    "quantity": 1,
                }
            ],
            success_url=(
                request.build_absolute_uri("/book/success/")
                + "?session_id={CHECKOUT_SESSION_ID}"
            ),
            cancel_url=request.build_absolute_uri("/book/cancelled/"),
        )

    except stripe.StripeError:
        logger.exception(
            "Stripe Checkout creation failed for user %s",
            request.user.id,
        )
        messages.error(
            request,
            "We couldn't start your membership payment. "
            "Please try again.",
        )
        return redirect("membership")

    MembershipCheckoutSession.objects.create(
        user=request.user,
        stripe_session_id=checkout_session.id,
        expected_amount=MEMBERSHIP_PRICE_PENCE,
        currency="gbp",
    )

    return redirect(checkout_session.url, code=303)
