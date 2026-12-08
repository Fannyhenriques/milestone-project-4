from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from .models import Membership, MembershipCheckoutSession


def session_value(session, key):
    if isinstance(session, dict):
        return session.get(key)
    return getattr(session, key, None)


@transaction.atomic
def confirm_membership_payment(checkout_session):
    session_id = session_value(checkout_session, "id")

    if (
        not session_id
        or session_value(checkout_session, "payment_status") != "paid"
    ):
        return False

    checkout_record = (
        MembershipCheckoutSession.objects.select_for_update()
        .filter(stripe_session_id=session_id)
        .first()
    )

    if not checkout_record:
        return False

    metadata = session_value(checkout_session, "metadata") or {}

    if (
        session_value(checkout_session, "amount_total")
        != checkout_record.expected_amount
        or session_value(checkout_session, "currency")
        != checkout_record.currency
        or session_value(metadata, "payment_type") != "membership"
        or str(session_value(metadata, "user_id"))
        != str(checkout_record.user_id)
    ):
        return False

    if checkout_record.processed_at is not None:
        return True

    start_date = timezone.localdate()
    end_date = start_date + timedelta(days=365)

    Membership.objects.update_or_create(
        user_id=checkout_record.user_id,
        defaults={
            "start_date": start_date,
            "end_date": end_date,
            "is_active": True,
        },
    )

    checkout_record.processed_at = timezone.now()
    checkout_record.save(update_fields=["processed_at"])

    return True
