import stripe

from django.db import transaction
from django.utils import timezone

from .models import Booking, BookingCheckoutSession


def session_value(session, key):
    if isinstance(session, dict):
        return session.get(key)
    return getattr(session, key, None)


@transaction.atomic
def confirm_booking_payment(checkout_session):
    session_id = session_value(checkout_session, "id")
    payment_status = session_value(checkout_session, "payment_status")
    payment_intent = session_value(checkout_session, "payment_intent")

    if (
        not session_id
        or payment_status != "paid"
        or not isinstance(payment_intent, str)
        or not payment_intent
    ):
        return False

    checkout_record = (
        BookingCheckoutSession.objects.select_for_update()
        .filter(stripe_session_id=session_id)
        .first()
    )

    if not checkout_record:
        return False

    if (
        str(session_value(checkout_session, "client_reference_id"))
        != str(checkout_record.original_booking_id)
        or session_value(checkout_session, "amount_total")
        != checkout_record.expected_amount
        or session_value(checkout_session, "currency")
        != checkout_record.currency
    ):
        return False

    booking = (
        Booking.objects.select_for_update()
        .filter(id=checkout_record.original_booking_id)
        .first()
    )

    if not booking or checkout_record.booking_id != booking.id:
        return False

    if checkout_record.processed_at is not None:
        return (
            booking.payment_status == "paid"
            and booking.stripe_payment_intent_id == payment_intent
        )

    if booking.payment_status != "pending":
        return False

    if (
        Booking.objects.filter(
            stripe_payment_intent_id=payment_intent
        )
        .exclude(id=booking.id)
        .exists()
    ):
        return False

    booking.payment_status = "paid"
    booking.stripe_payment_intent_id = payment_intent
    booking.save(
        update_fields=[
            "payment_status",
            "stripe_payment_intent_id",
        ]
    )

    checkout_record.processed_at = timezone.now()
    checkout_record.save(update_fields=["processed_at"])

    return True


def expire_open_booking_checkouts(booking):
    checkout_records = booking.checkout_sessions.filter(
        processed_at__isnull=True,
    )

    for record in checkout_records:
        try:
            checkout_session = stripe.checkout.Session.retrieve(
                record.stripe_session_id
            )

            if checkout_session.status == "open":
                stripe.checkout.Session.expire(
                    record.stripe_session_id
                )

            elif checkout_session.status != "expired":
                return False

        except stripe.StripeError:
            return False

    return True
