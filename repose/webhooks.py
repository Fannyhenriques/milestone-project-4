import stripe

from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

from bookings.models import CancellationRecord
from memberships.payments import confirm_membership_payment
from bookings.payments import confirm_booking_payment

stripe.api_key = settings.STRIPE_SECRET_KEY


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
                confirm_membership_payment(checkout_session)
            else:
                confirm_booking_payment(checkout_session)

    elif event["type"] == "checkout.session.expired":
        pass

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
