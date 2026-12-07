
from .forms import BookingDetailsForm

from datetime import time, timedelta
from types import SimpleNamespace
from unittest.mock import Mock, patch

import stripe

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Booking, BookingCheckoutSession, CancellationRecord


class BookingCancellationTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            password="testpassword123",
        )

        self.booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="paid",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=timezone.localdate() + timedelta(days=7),
            booking_time=time(14, 0),
        )

        self.cancel_url = reverse(
            "cancel_booking",
            args=[self.booking.id],
        )

    def test_user_can_cancel_without_stripe_id(self):
        self.client.force_login(self.user)

        response = self.client.post(self.cancel_url)

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Booking.objects.filter(id=self.booking.id).exists()
        )

        cancellation = CancellationRecord.objects.get(
            original_booking_id=self.booking.id
        )

        self.assertEqual(cancellation.service_name, "Spa Access")
        self.assertEqual(cancellation.refund_status, "needs_review")

    def test_other_user_cannot_cancel_booking(self):
        other_user = get_user_model().objects.create_user(
            username="otheruser",
            password="testpassword123",
        )

        self.client.force_login(other_user)

        response = self.client.post(self.cancel_url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Booking.objects.filter(id=self.booking.id).exists()
        )

    @patch("bookings.views.stripe.Refund.create")
    def test_stripe_failure_does_not_prevent_cancellation(
        self, mock_refund
    ):
        self.client.force_login(self.user)

        self.booking.stripe_payment_intent_id = "pi_test_failure"
        self.booking.save()

        mock_refund.side_effect = stripe.StripeError(
            "Simulated Stripe failure"
        )

        response = self.client.post(self.cancel_url)

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Booking.objects.filter(id=self.booking.id).exists()
        )

        cancellation = CancellationRecord.objects.get(
            original_booking_id=self.booking.id
        )

        self.assertEqual(
            cancellation.refund_status,
            "needs_review",
        )

        mock_refund.assert_called_once()


    @patch("bookings.views.stripe.Refund.create")
    def test_successful_refund(self, mock_refund):
        self.client.force_login(self.user)

        self.booking.stripe_payment_intent_id = "pi_test_success"
        self.booking.save()

        mock_refund.return_value = SimpleNamespace(
            id="re_test_success",
            status="succeeded",
            amount=4900,
            currency="gbp",
        )

        response = self.client.post(self.cancel_url)

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Booking.objects.filter(id=self.booking.id).exists()
        )

        cancellation = CancellationRecord.objects.get(
            original_booking_id=self.booking.id
        )

        self.assertEqual(cancellation.refund_status, "succeeded")
        self.assertEqual(
            cancellation.stripe_refund_id,
            "re_test_success",
        )

        mock_refund.assert_called_once()


    @patch("bookings.views.stripe.Refund.create")
    def test_pending_refund(self, mock_refund):
        self.client.force_login(self.user)

        self.booking.stripe_payment_intent_id = "pi_test_pending"
        self.booking.save()

        mock_refund.return_value = SimpleNamespace(
            id="re_test_pending",
            status="pending",
            amount=4900,
            currency="gbp",
        )

        response = self.client.post(self.cancel_url)

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Booking.objects.filter(id=self.booking.id).exists()
        )

        cancellation = CancellationRecord.objects.get(
            original_booking_id=self.booking.id
        )

        self.assertEqual(cancellation.refund_status, "pending")

        mock_refund.assert_called_once()

    @patch("repose.webhooks.stripe.Refund.retrieve")
    @patch("repose.webhooks.stripe.Webhook.construct_event")
    def test_webhook_updates_correct_cancellation(
        self, mock_event, mock_retrieve
    ):
        cancellation = CancellationRecord.objects.create(
            original_booking_id=self.booking.id,
            user=self.user,
            booking_date=self.booking.booking_date,
            booking_time=self.booking.booking_time,
            service_name="Spa Access",
            stripe_payment_intent_id="pi_test_pending",
            stripe_refund_id="re_test_pending",
            refund_status="pending",
        )

        other_cancellation = CancellationRecord.objects.create(
            original_booking_id=self.booking.id + 1000,
            user=self.user,
            booking_date=self.booking.booking_date,
            booking_time=self.booking.booking_time,
            service_name="Another Booking",
            stripe_payment_intent_id="pi_other",
            stripe_refund_id="re_other",
            refund_status="pending",
        )

        refund_object = Mock()
        refund_object.to_dict.return_value = {
            "id": "re_test_pending",
            "payment_intent": "pi_test_pending",
            "amount": 4900,
            "currency": "gbp",
            "metadata": {"booking_id": str(self.booking.id)},
        }

        mock_event.return_value = {
            "type": "refund.updated",
            "data": {"object": refund_object},
        }

        mock_retrieve.return_value = SimpleNamespace(
            status="succeeded",
        )

        response = self.client.post(
            reverse("stripe_webhook"),
            data="{}",
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        self.assertEqual(response.status_code, 200)

        cancellation.refresh_from_db()
        other_cancellation.refresh_from_db()

        self.assertEqual(cancellation.refund_status, "succeeded")
        self.assertEqual(other_cancellation.refund_status, "pending")

        mock_retrieve.assert_called_once_with("re_test_pending")

    @patch("bookings.views.stripe.Refund.create")
    def test_booking_cannot_be_refunded_twice(self, mock_refund):
        self.client.force_login(self.user)

        self.booking.stripe_payment_intent_id = "pi_test_double"
        self.booking.save()

        mock_refund.return_value = SimpleNamespace(
            id="re_test_double",
            status="pending",
            amount=4900,
            currency="gbp",
        )

        first_response = self.client.post(self.cancel_url)
        second_response = self.client.post(self.cancel_url)

        self.assertEqual(first_response.status_code, 302)
        self.assertEqual(second_response.status_code, 404)

        self.assertEqual(
            CancellationRecord.objects.filter(
                original_booking_id=self.booking.id
            ).count(),
            1,
        )

        mock_refund.assert_called_once()

    
    @patch("bookings.views.stripe.Refund.create")
    def test_refund_requires_action(self, mock_refund):
        self.client.force_login(self.user)

        self.booking.stripe_payment_intent_id = "pi_test_requires_action"
        self.booking.save()

        mock_refund.return_value = SimpleNamespace(
            id="re_test_requires_action",
            status="requires_action",
            amount=4900,
            currency="gbp",
        )

        response = self.client.post(self.cancel_url)

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Booking.objects.filter(id=self.booking.id).exists()
        )

        cancellation = CancellationRecord.objects.get(
            original_booking_id=self.booking.id
        )

        self.assertEqual(
            cancellation.refund_status,
            "requires_action",
        )
        self.assertEqual(
            cancellation.stripe_refund_id,
            "re_test_requires_action",
        )

        mock_refund.assert_called_once()


class BookingRescheduleTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            password="testpassword123",
        )

        self.booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="paid",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=timezone.localdate() + timedelta(days=7),
            booking_time=time(13, 0),
        )

        self.reschedule_url = reverse(
            "reschedule_booking",
            args=[self.booking.id],
        )

    def test_user_can_reschedule_own_booking(self):
        self.client.force_login(self.user)

        new_date = timezone.localdate() + timedelta(days=8)

        response = self.client.post(
            self.reschedule_url,
            {
                "booking_date": new_date.isoformat(),
                "booking_time": "17:00",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.booking.refresh_from_db()

        self.assertEqual(self.booking.booking_date, new_date)
        self.assertEqual(self.booking.booking_time, time(17, 0))

    def test_user_cannot_reschedule_another_users_booking(self):
        other_user = get_user_model().objects.create_user(
            username="otheruser",
            password="testpassword123",
        )

        self.client.force_login(other_user)

        response = self.client.post(
            self.reschedule_url,
            {
                "booking_date": (
                    timezone.localdate() + timedelta(days=8)
                ).isoformat(),
                "booking_time": "17:00",
            },
        )

        self.assertEqual(response.status_code, 404)

        self.booking.refresh_from_db()

        self.assertEqual(
            self.booking.booking_date,
            timezone.localdate() + timedelta(days=7),
        )
        self.assertEqual(self.booking.booking_time, time(13, 0))

    def test_cannot_reschedule_to_past_date(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.reschedule_url,
            {
                "booking_date": (
                    timezone.localdate() - timedelta(days=1)
                ).isoformat(),
                "booking_time": "17:00",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "booking_date",
            response.context["form"].errors,
        )

        self.booking.refresh_from_db()

        self.assertEqual(
            self.booking.booking_date,
            timezone.localdate() + timedelta(days=7),
        )

    def test_cannot_reschedule_to_invalid_time(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.reschedule_url,
            {
                "booking_date": (
                    timezone.localdate() + timedelta(days=8)
                ).isoformat(),
                "booking_time": "12:00",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "booking_time",
            response.context["form"].errors,
        )

        self.booking.refresh_from_db()

        self.assertEqual(self.booking.booking_time, time(13, 0))

    def test_cannot_reschedule_past_booking(self):
        self.client.force_login(self.user)

        past_date = timezone.localdate() - timedelta(days=1)
        self.booking.booking_date = past_date
        self.booking.save()

        response = self.client.post(
            self.reschedule_url,
            {
                "booking_date": (
                    timezone.localdate() + timedelta(days=8)
                ).isoformat(),
                "booking_time": "17:00",
            },
        )

        self.assertEqual(response.status_code, 404)

        self.booking.refresh_from_db()
        self.assertEqual(self.booking.booking_date, past_date)
        self.assertEqual(self.booking.booking_time, time(13, 0))

    def test_login_required_for_rescheduling(self):
        response = self.client.get(self.reschedule_url)

        self.assertEqual(response.status_code, 302)
        self.assertIn("next=", response.url)


class BookingCreationValidationTests(TestCase):

    def test_valid_spa_booking_details(self):
        form = BookingDetailsForm(
            data={
                "number_of_guests": "2",
                "booking_date": (
                    timezone.localdate() + timedelta(days=7)
                ).isoformat(),
                "booking_time": "13:00",
            },
            booking_data={"booking_type": "spa"},
        )

        self.assertTrue(form.is_valid(), form.errors)

    def test_invalid_spa_booking_time(self):
        form = BookingDetailsForm(
            data={
                "number_of_guests": "2",
                "booking_date": (
                    timezone.localdate() + timedelta(days=7)
                ).isoformat(),
                "booking_time": "12:00",
            },
            booking_data={"booking_type": "spa"},
        )

        self.assertFalse(form.is_valid())
        self.assertIn("booking_time", form.errors)


    def test_cannot_book_past_date(self):
        form = BookingDetailsForm(
            data={
                "number_of_guests": "2",
                "booking_date": (
                    timezone.localdate() - timedelta(days=1)
                ).isoformat(),
                "booking_time": "13:00",
            },
            booking_data={"booking_type": "spa"},
        )

        self.assertFalse(form.is_valid())
        self.assertIn("booking_date", form.errors)

    def test_cannot_book_too_many_guests(self):
        form = BookingDetailsForm(
            data={
                "number_of_guests": "7",
                "booking_date": (
                    timezone.localdate() + timedelta(days=7)
                ).isoformat(),
                "booking_time": "13:00",
            },
            booking_data={"booking_type": "spa"},
        )

        self.assertFalse(form.is_valid())
        self.assertIn("number_of_guests", form.errors)


class BookingPaymentTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="paymentuser",
            password="testpassword123",
        )

        self.booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=timezone.localdate() + timedelta(days=7),
            booking_time=time(13, 0),
        )

        self.success_url = (
            reverse("booking_success")
            + "?session_id=cs_test_payment"
        )

        self.checkout_record = BookingCheckoutSession.objects.create(
            booking=self.booking,
            original_booking_id=self.booking.id,
            stripe_session_id="cs_test_payment",
            expected_amount=4900,
            currency="gbp",
        )

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_unpaid_checkout_does_not_confirm_booking(
        self, mock_retrieve
    ):
        mock_retrieve.return_value = SimpleNamespace(
            payment_status="unpaid",
        )

        response = self.client.get(self.success_url)

        self.assertRedirects(response, reverse("home"))

        self.booking.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "pending")
        self.assertIsNone(self.booking.stripe_payment_intent_id)

        mock_retrieve.assert_called_once_with("cs_test_payment")

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_paid_checkout_confirms_booking(self, mock_retrieve):
        checkout_session = Mock()
        checkout_session.id = "cs_test_payment"
        checkout_session.amount_total = 4900
        checkout_session.currency = "gbp"
        checkout_session.payment_status = "paid"
        checkout_session.metadata.to_dict.return_value = {}
        checkout_session.client_reference_id = str(self.booking.id)
        checkout_session.payment_intent = "pi_test_payment"

        mock_retrieve.return_value = checkout_session

        response = self.client.get(self.success_url)

        self.assertEqual(response.status_code, 200)

        self.booking.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "paid")
        self.assertEqual(
            self.booking.stripe_payment_intent_id,
            "pi_test_payment",
        )

        mock_retrieve.assert_called_once_with("cs_test_payment")


    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_checkout_with_wrong_amount_is_rejected(
        self, mock_retrieve
    ):
        checkout_session = Mock()
        checkout_session.id = "cs_test_payment"
        checkout_session.payment_status = "paid"
        checkout_session.amount_total = 4800
        checkout_session.currency = "gbp"
        checkout_session.metadata.to_dict.return_value = {}
        checkout_session.client_reference_id = str(self.booking.id)
        checkout_session.payment_intent = "pi_wrong_amount"

        mock_retrieve.return_value = checkout_session

        response = self.client.get(self.success_url)

        self.assertRedirects(response, reverse("home"))

        self.booking.refresh_from_db()
        self.checkout_record.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "pending")
        self.assertIsNone(self.booking.stripe_payment_intent_id)
        self.assertIsNone(self.checkout_record.processed_at)


    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_checkout_with_wrong_currency_is_rejected(
        self, mock_retrieve
    ):
        checkout_session = Mock()
        checkout_session.id = "cs_test_payment"
        checkout_session.payment_status = "paid"
        checkout_session.amount_total = 4900
        checkout_session.currency = "usd"
        checkout_session.metadata.to_dict.return_value = {}
        checkout_session.client_reference_id = str(self.booking.id)
        checkout_session.payment_intent = "pi_wrong_currency"

        mock_retrieve.return_value = checkout_session

        response = self.client.get(self.success_url)

        self.assertRedirects(response, reverse("home"))

        self.booking.refresh_from_db()
        self.checkout_record.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "pending")
        self.assertIsNone(self.booking.stripe_payment_intent_id)
        self.assertIsNone(self.checkout_record.processed_at)


    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_checkout_with_unknown_session_is_rejected(
        self, mock_retrieve
    ):
        checkout_session = Mock()
        checkout_session.id = "cs_test_unknown"
        checkout_session.payment_status = "paid"
        checkout_session.amount_total = 4900
        checkout_session.currency = "gbp"
        checkout_session.metadata.to_dict.return_value = {}
        checkout_session.client_reference_id = str(self.booking.id)
        checkout_session.payment_intent = "pi_unknown_session"

        mock_retrieve.return_value = checkout_session

        response = self.client.get(
            reverse("booking_success")
            + "?session_id=cs_test_unknown"
        )

        self.assertRedirects(response, reverse("home"))

        self.booking.refresh_from_db()
        self.checkout_record.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "pending")
        self.assertIsNone(self.booking.stripe_payment_intent_id)
        self.assertIsNone(self.checkout_record.processed_at)


    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_paid_checkout_is_processed_only_once(
        self, mock_retrieve
    ):
        checkout_session = Mock()
        checkout_session.id = "cs_test_payment"
        checkout_session.payment_status = "paid"
        checkout_session.amount_total = 4900
        checkout_session.currency = "gbp"
        checkout_session.metadata.to_dict.return_value = {}
        checkout_session.client_reference_id = str(self.booking.id)
        checkout_session.payment_intent = "pi_test_payment"

        mock_retrieve.return_value = checkout_session

        # First payment confirmation
        first_response = self.client.get(self.success_url)

        self.assertEqual(first_response.status_code, 200)

        self.checkout_record.refresh_from_db()
        first_processed_at = self.checkout_record.processed_at

        self.assertIsNotNone(first_processed_at)

        # Repeat the same payment confirmation
        second_response = self.client.get(self.success_url)

        self.assertEqual(second_response.status_code, 200)

        self.booking.refresh_from_db()
        self.checkout_record.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "paid")
        self.assertEqual(
            self.booking.stripe_payment_intent_id,
            "pi_test_payment",
        )
        self.assertEqual(
            self.checkout_record.processed_at,
            first_processed_at,
        )

    def test_success_page_requires_session_id(self):
        response = self.client.get(
            reverse("booking_success")
        )

        self.assertRedirects(
            response,
            reverse("home"),
        )

        self.booking.refresh_from_db()

        self.assertEqual(
            self.booking.payment_status,
            "pending",
        )

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_invalid_checkout_session(self, mock_retrieve):
        mock_retrieve.side_effect = stripe.InvalidRequestError(
            "No such checkout session",
            "session_id",
        )

        response = self.client.get(
            reverse("booking_success")
            + "?session_id=cs_invalid"
        )

        self.assertRedirects(response, reverse("home"))

        self.booking.refresh_from_db()
        self.assertEqual(self.booking.payment_status, "pending")

    @patch("repose.webhooks.stripe.Webhook.construct_event")
    def test_webhook_confirms_paid_booking(self, mock_event):
        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "payment_status": "paid",
                    "metadata": SimpleNamespace(
                        to_dict=lambda: {}
                    ),
                    "client_reference_id": str(self.booking.id),
                    "payment_intent": "pi_test_webhook",
                    "id": "cs_test_payment",
                    "amount_total": 4900,
                    "currency": "gbp",
                },
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data="{}",
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        self.assertEqual(response.status_code, 200)

        self.booking.refresh_from_db()

        self.assertEqual(self.booking.payment_status, "paid")
        self.assertEqual(
            self.booking.stripe_payment_intent_id,
            "pi_test_webhook",
        )

        mock_event.assert_called_once()

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_paid_checkout_cannot_reactivate_cancelled_booking(
        self, mock_retrieve
    ):
        self.booking.payment_status = "cancelled"
        self.booking.save(update_fields=["payment_status"])

        checkout_session = Mock()
        checkout_session.id = "cs_test_payment"
        checkout_session.amount_total = 4900
        checkout_session.currency = "gbp"
        checkout_session.payment_status = "paid"
        checkout_session.metadata.to_dict.return_value = {}
        checkout_session.client_reference_id = str(self.booking.id)
        checkout_session.payment_intent = "pi_old_payment"

        mock_retrieve.return_value = checkout_session

        response = self.client.get(self.success_url)

        self.assertRedirects(response, reverse("home"))

        self.booking.refresh_from_db()

        self.assertEqual(
            self.booking.payment_status,
            "cancelled",
        )
        self.assertIsNone(
            self.booking.stripe_payment_intent_id
        )

    @patch("repose.webhooks.stripe.Webhook.construct_event")
    def test_webhook_cannot_reactivate_cancelled_booking(
        self, mock_event
    ):
        self.booking.payment_status = "cancelled"
        self.booking.save(update_fields=["payment_status"])

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "payment_status": "paid",
                    "metadata": SimpleNamespace(
                        to_dict=lambda: {}
                    ),
                    "client_reference_id": str(self.booking.id),
                    "payment_intent": "pi_old_payment",
                    "id": "cs_test_payment",
                    "amount_total": 4900,
                    "currency": "gbp",
                },
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data="{}",
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        self.assertEqual(response.status_code, 200)

        self.booking.refresh_from_db()

        self.assertEqual(
            self.booking.payment_status,
            "cancelled",
        )
        self.assertIsNone(
            self.booking.stripe_payment_intent_id
        )


class BookingCreationTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="bookinguser",
            password="testpassword123",
        )

        self.booking_date = (
            timezone.localdate() + timedelta(days=7)
        )

        self.review_url = reverse("booking_review")

    def prepare_booking(self):
        self.client.force_login(self.user)

        session = self.client.session

        session["booking_step_one"] = {
            "booking_type": "spa",
            "treatment_id": None,
            "package_id": None,
        }

        session["booking_step_two"] = {
            "number_of_guests": 1,
            "booking_date": self.booking_date.isoformat(),
            "booking_time": "13:00:00",
        }

        session["booking_step_three"] = {
            "guest_first_name": "Test",
            "guest_last_name": "User",
            "guest_email": "test@example.com",
        }

        session.save()

    @patch("bookings.views.stripe.checkout.Session.create")
    def test_booking_created_with_pending_status(
        self, mock_checkout
    ):
        self.prepare_booking()

        mock_checkout.return_value = SimpleNamespace(
            id="cs_test_booking",
            url="https://checkout.stripe.com/test-session",
        )

        response = self.client.post(self.review_url)

        self.assertEqual(response.status_code, 302)

        booking = Booking.objects.get(user=self.user)

        self.assertEqual(booking.payment_status, "pending")
        self.assertEqual(booking.booking_date, self.booking_date)
        self.assertEqual(booking.booking_time, time(13, 0))

        mock_checkout.assert_called_once()

        checkout_data = mock_checkout.call_args.kwargs

        self.assertEqual(
            checkout_data["client_reference_id"],
            str(booking.id),
        )

        checkout_record = BookingCheckoutSession.objects.get(
            stripe_session_id="cs_test_booking"
        )

        self.assertEqual(checkout_record.booking, booking)
        self.assertEqual(
            checkout_record.original_booking_id,
            booking.id,
        )
        self.assertEqual(checkout_record.expected_amount, 4900)
        self.assertEqual(checkout_record.currency, "gbp")
        self.assertIsNone(checkout_record.processed_at)

    @patch("bookings.views.stripe.checkout.Session.create")
    def test_changed_booking_creates_new_pending_booking(
        self, mock_checkout
    ):
        self.prepare_booking()

        old_booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=self.booking_date,
            booking_time=time(13, 0),
        )

        new_date = self.booking_date + timedelta(days=1)

        session = self.client.session
        session["pending_booking_id"] = old_booking.id
        session["booking_step_two"]["booking_date"] = (
            new_date.isoformat()
        )
        session.save()

        mock_checkout.return_value = SimpleNamespace(
            id="cs_test_changed_booking",
            url="https://checkout.stripe.com/test-session",
        )

        response = self.client.post(self.review_url)

        self.assertEqual(response.status_code, 302)

        new_booking = Booking.objects.get(
            user=self.user,
            booking_date=new_date,
        )

        self.assertNotEqual(new_booking.id, old_booking.id)
        self.assertEqual(new_booking.payment_status, "pending")

        old_booking.refresh_from_db()
        self.assertEqual(old_booking.booking_date, self.booking_date)

        mock_checkout.assert_called_once()

        checkout_data = mock_checkout.call_args.kwargs
        self.assertEqual(
            checkout_data["client_reference_id"],
            str(new_booking.id),
        )

        checkout_record = BookingCheckoutSession.objects.get(
            stripe_session_id="cs_test_changed_booking"
        )
        self.assertEqual(checkout_record.booking, new_booking)

    @patch("bookings.payments.stripe.checkout.Session.retrieve")
    @patch("bookings.payments.stripe.checkout.Session.expire")
    @patch("bookings.views.stripe.checkout.Session.create")
    def test_previous_open_checkout_is_expired(
        self, mock_create, mock_expire, mock_retrieve
    ):
        self.prepare_booking()

        booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=self.booking_date,
            booking_time=time(13, 0),
        )

        BookingCheckoutSession.objects.create(
            booking=booking,
            original_booking_id=booking.id,
            stripe_session_id="cs_test_previous",
            expected_amount=4900,
            currency="gbp",
        )

        session = self.client.session
        session["pending_booking_id"] = booking.id
        session.save()

        mock_retrieve.return_value = SimpleNamespace(
            status="open",
        )

        mock_create.return_value = SimpleNamespace(
            id="cs_test_new",
            url="https://checkout.stripe.com/test-session",
        )

        response = self.client.post(self.review_url)

        self.assertEqual(response.status_code, 302)

        mock_retrieve.assert_called_once_with(
            "cs_test_previous"
        )
        mock_expire.assert_called_once_with(
            "cs_test_previous"
        )
        mock_create.assert_called_once()

        self.assertTrue(
            BookingCheckoutSession.objects.filter(
                booking=booking,
                stripe_session_id="cs_test_new",
            ).exists()
        )

    @patch("bookings.payments.stripe.checkout.Session.retrieve")
    @patch("bookings.payments.stripe.checkout.Session.expire")
    @patch("bookings.views.stripe.checkout.Session.create")
    def test_completed_checkout_blocks_new_payment(
        self, mock_create, mock_expire, mock_retrieve
    ):
        self.prepare_booking()

        booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=self.booking_date,
            booking_time=time(13, 0),
        )

        checkout_record = BookingCheckoutSession.objects.create(
            booking=booking,
            original_booking_id=booking.id,
            stripe_session_id="cs_test_completed",
            expected_amount=4900,
            currency="gbp",
        )

        session = self.client.session
        session["pending_booking_id"] = booking.id
        session.save()

        mock_retrieve.return_value = SimpleNamespace(
            status="complete",
        )

        response = self.client.post(self.review_url)

        self.assertRedirects(response, self.review_url)

        mock_retrieve.assert_called_once_with(
            "cs_test_completed"
        )
        mock_expire.assert_not_called()
        mock_create.assert_not_called()

        booking.refresh_from_db()
        checkout_record.refresh_from_db()

        self.assertEqual(booking.payment_status, "pending")
        self.assertIsNone(checkout_record.processed_at)

        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(
            BookingCheckoutSession.objects.count(),
            1,
        )

    @patch("bookings.payments.stripe.checkout.Session.retrieve")
    @patch("bookings.views.stripe.checkout.Session.create")
    def test_stripe_error_blocks_new_checkout(
        self, mock_create, mock_retrieve
    ):
        self.prepare_booking()

        booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=self.booking_date,
            booking_time=time(13, 0),
        )

        BookingCheckoutSession.objects.create(
            booking=booking,
            original_booking_id=booking.id,
            stripe_session_id="cs_test_previous",
            expected_amount=4900,
            currency="gbp",
        )

        session = self.client.session
        session["pending_booking_id"] = booking.id
        session.save()

        mock_retrieve.side_effect = stripe.StripeError(
            "Simulated Stripe connection failure"
        )

        response = self.client.post(self.review_url)

        self.assertRedirects(response, self.review_url)

        mock_retrieve.assert_called_once_with(
            "cs_test_previous"
        )
        mock_create.assert_not_called()

        booking.refresh_from_db()
        self.assertEqual(booking.payment_status, "pending")

        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(
            BookingCheckoutSession.objects.count(),
            1,
        )

    @patch("bookings.payments.stripe.checkout.Session.retrieve")
    @patch("bookings.payments.stripe.checkout.Session.expire")
    def test_unknown_checkout_status_blocks_payment(
        self, mock_expire, mock_retrieve
    ):
        from .payments import expire_open_booking_checkouts

        booking = Booking.objects.create(
            user=self.user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Test",
            guest_last_name="User",
            guest_email="test@example.com",
            booking_date=self.booking_date,
            booking_time=time(13, 0),
        )

        BookingCheckoutSession.objects.create(
            booking=booking,
            original_booking_id=booking.id,
            stripe_session_id="cs_test_unknown_status",
            expected_amount=4900,
            currency="gbp",
        )

        mock_retrieve.return_value = SimpleNamespace(
            status="unexpected",
        )

        self.assertFalse(
            expire_open_booking_checkouts(booking)
        )

        mock_retrieve.assert_called_once_with(
            "cs_test_unknown_status"
        )
        mock_expire.assert_not_called()

    @patch("bookings.views.stripe.checkout.Session.create")
    def test_cannot_reuse_another_users_pending_booking(
        self, mock_checkout
    ):
        other_user = get_user_model().objects.create_user(
            username="otherbookinguser",
            password="testpassword123",
        )

        other_booking = Booking.objects.create(
            user=other_user,
            booking_type="spa",
            payment_status="pending",
            number_of_guests=1,
            guest_first_name="Other",
            guest_last_name="User",
            guest_email="other@example.com",
            booking_date=self.booking_date,
            booking_time=time(13, 0),
        )

        self.prepare_booking()

        session = self.client.session
        session["pending_booking_id"] = other_booking.id
        session.save()

        mock_checkout.return_value = SimpleNamespace(
            id="cs_test_booking",
            url="https://checkout.stripe.com/test-session",
        )

        response = self.client.post(self.review_url)

        self.assertEqual(response.status_code, 302)

        new_booking = Booking.objects.get(user=self.user)

        self.assertEqual(new_booking.payment_status, "pending")
        self.assertNotEqual(new_booking.id, other_booking.id)

        mock_checkout.assert_called_once()

        checkout_data = mock_checkout.call_args.kwargs

        self.assertEqual(
            checkout_data["client_reference_id"],
            str(new_booking.id),
        )

    @patch("bookings.views.stripe.checkout.Session.create")
    def test_stripe_error_keeps_booking_pending(
        self, mock_checkout
    ):
        import stripe

        self.prepare_booking()

        mock_checkout.side_effect = stripe.StripeError(
            "Simulated Stripe connection failure"
        )

        response = self.client.post(self.review_url)

        self.assertRedirects(response, self.review_url)

        booking = Booking.objects.get(user=self.user)

        self.assertEqual(booking.payment_status, "pending")

        self.assertFalse(
            BookingCheckoutSession.objects.filter(
                booking=booking
            ).exists()
        )

        mock_checkout.assert_called_once()