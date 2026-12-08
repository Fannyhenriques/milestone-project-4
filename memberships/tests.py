import stripe

from datetime import timedelta
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from django.urls import reverse

from bookings.forms import BookingForm, BookingDetailsForm
from .models import Membership, MembershipCheckoutSession
from services.models import Treatment


class MembershipSecurityTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="memberuser",
            password="testpassword123",
        )

        self.membership = Membership.objects.create(
            user=self.user,
            start_date=timezone.localdate() - timedelta(days=1),
            end_date=timezone.localdate() + timedelta(days=365),
            is_active=True,
        )

    def test_active_member_cannot_book_spa(self):
        form = BookingForm(
            data={
                "booking_type": "spa",
                "treatment": "",
                "package": "",
            },
            user=self.user,
        )

        self.assertFalse(form.is_valid())
        self.assertIn("booking_type", form.errors)

    def test_expired_member_can_book_spa(self):
        self.membership.end_date = (
            timezone.localdate() - timedelta(days=1)
        )
        self.membership.save()

        form = BookingForm(
            data={
                "booking_type": "spa",
                "treatment": "",
                "package": "",
            },
            user=self.user,
        )

        self.assertTrue(form.is_valid(), form.errors)

    def test_member_cannot_book_treatment_for_multiple_guests(self):
        form = BookingDetailsForm(
            data={
                "number_of_guests": "2",
                "booking_date": (
                    timezone.localdate() + timedelta(days=7)
                ).isoformat(),
                "booking_time": "13:00",
            },
            booking_data={"booking_type": "treatment"},
            user=self.user,
        )

        self.assertFalse(form.is_valid())
        self.assertIn("number_of_guests", form.errors)


class MembershipDiscountTests(TestCase):

    def setUp(self):
        self.member = get_user_model().objects.create_user(
            username="member",
            password="testpassword123",
        )

        self.non_member = get_user_model().objects.create_user(
            username="nonmember",
            password="testpassword123",
        )

        self.membership = Membership.objects.create(
            user=self.member,
            start_date=timezone.localdate() - timedelta(days=1),
            end_date=timezone.localdate() + timedelta(days=365),
            is_active=True,
        )

        self.treatment = Treatment.objects.create(
            name="Classic Massage",
            description="Relaxing massage",
            category="massage",
            duration=60,
            price=Decimal("100.00"),
            is_active=True,
        )

    def prepare_booking(self, user):
        self.client.force_login(user)

        session = self.client.session

        session["booking_step_one"] = {
            "booking_type": "treatment",
            "treatment_id": self.treatment.id,
            "package_id": None,
        }

        session["booking_step_two"] = {
            "number_of_guests": 1,
            "booking_date": (
                timezone.localdate() + timedelta(days=7)
            ).isoformat(),
            "booking_time": "13:00:00",
        }

        session["booking_step_three"] = {
            "guest_first_name": "Test",
            "guest_last_name": "User",
            "guest_email": "test@example.com",
        }

        session.save()

    @patch("bookings.views.stripe.checkout.Session.create")
    def test_active_member_receives_discount(self, mock_checkout):
        self.prepare_booking(self.member)

        response = self.client.get(reverse("booking_review"))

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["member_discount"])
        self.assertEqual(
            response.context["unit_price"],
            Decimal("85.00"),
        )

        mock_checkout.return_value = SimpleNamespace(
            id="cs_test_booking",
            url="https://checkout.stripe.com/test-session",
        )

        self.client.post(reverse("booking_review"))

        mock_checkout.assert_called_once()

        checkout_data = mock_checkout.call_args.kwargs

        self.assertEqual(
            checkout_data["line_items"][0]["price_data"]["unit_amount"],
            8500,
        )

    @patch("bookings.views.stripe.checkout.Session.create")
    def test_cannot_use_another_users_membership(self, mock_checkout):
        self.prepare_booking(self.non_member)

        url = (
            reverse("booking_review")
            + f"?membership_id={self.membership.id}"
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["member_discount"])
        self.assertEqual(
            response.context["unit_price"],
            Decimal("100.00"),
        )

        mock_checkout.return_value = SimpleNamespace(
            id="cs_test_booking",
            url="https://checkout.stripe.com/test-session",
        )

        self.client.post(
            url,
            {
                "membership_id": str(self.membership.id),
                "user_id": str(self.member.id),
            },
        )

        mock_checkout.assert_called_once()

        checkout_data = mock_checkout.call_args.kwargs

        self.assertEqual(
            checkout_data["line_items"][0]["price_data"]["unit_amount"],
            10000,
        )


class MembershipCheckoutTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="checkoutmember",
            email="member@example.com",
            password="testpassword123",
        )

        self.checkout_url = reverse("become_member")

    @patch("memberships.views.stripe.checkout.Session.create")
    def test_membership_checkout_session_is_saved(
        self, mock_checkout
    ):
        self.client.force_login(self.user)

        mock_checkout.return_value = SimpleNamespace(
            id="cs_test_membership",
            url="https://checkout.stripe.com/test-membership",
        )

        response = self.client.post(self.checkout_url)

        self.assertIn(response.status_code, (302, 303))

        mock_checkout.assert_called_once()

        checkout_data = mock_checkout.call_args.kwargs

        self.assertEqual(
            checkout_data["line_items"][0]["price_data"]["unit_amount"],
            99900,
        )

        self.assertEqual(
            checkout_data["metadata"]["user_id"],
            str(self.user.id),
        )

        checkout_record = MembershipCheckoutSession.objects.get(
            stripe_session_id="cs_test_membership"
        )

        self.assertEqual(checkout_record.user, self.user)
        self.assertEqual(checkout_record.expected_amount, 99900)
        self.assertEqual(checkout_record.currency, "gbp")
        self.assertIsNone(checkout_record.processed_at)

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_paid_membership_checkout_activates_membership(
        self, mock_retrieve
    ):
        checkout_record = MembershipCheckoutSession.objects.create(
            user=self.user,
            stripe_session_id="cs_test_membership_paid",
            expected_amount=99900,
            currency="gbp",
        )

        metadata = {
            "payment_type": "membership",
            "user_id": str(self.user.id),
        }

        mock_retrieve.return_value = SimpleNamespace(
            id="cs_test_membership_paid",
            payment_status="paid",
            amount_total=99900,
            currency="gbp",
            metadata=SimpleNamespace(
                payment_type="membership",
                user_id=str(self.user.id),
                to_dict=lambda: metadata,
            ),
        )

        response = self.client.get(
            reverse("booking_success")
            + "?session_id=cs_test_membership_paid"
        )

        self.assertEqual(response.status_code, 200)

        membership = Membership.objects.get(user=self.user)

        self.assertTrue(membership.is_active)
        self.assertEqual(
            membership.start_date,
            timezone.localdate(),
        )
        self.assertEqual(
            membership.end_date,
            timezone.localdate() + timedelta(days=365),
        )

        checkout_record.refresh_from_db()
        self.assertIsNotNone(checkout_record.processed_at)

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_membership_payment_is_processed_only_once(
        self, mock_retrieve
    ):
        checkout_record = MembershipCheckoutSession.objects.create(
            user=self.user,
            stripe_session_id="cs_test_membership_repeat",
            expected_amount=99900,
            currency="gbp",
        )

        metadata = {
            "payment_type": "membership",
            "user_id": str(self.user.id),
        }

        mock_retrieve.return_value = SimpleNamespace(
            id="cs_test_membership_repeat",
            payment_status="paid",
            amount_total=99900,
            currency="gbp",
            metadata=SimpleNamespace(
                payment_type="membership",
                user_id=str(self.user.id),
                to_dict=lambda: metadata,
            ),
        )

        success_url = (
            reverse("booking_success")
            + "?session_id=cs_test_membership_repeat"
        )

        first_response = self.client.get(success_url)
        self.assertEqual(first_response.status_code, 200)

        checkout_record.refresh_from_db()
        first_processed_at = checkout_record.processed_at

        self.assertIsNotNone(first_processed_at)
        self.assertTrue(
            Membership.objects.filter(
                user=self.user,
                is_active=True,
            ).exists()
        )

        with patch(
            "memberships.payments.Membership.objects.update_or_create"
        ) as mock_update:
            second_response = self.client.get(success_url)

        self.assertEqual(second_response.status_code, 200)
        mock_update.assert_not_called()

        checkout_record.refresh_from_db()
        self.assertEqual(
            checkout_record.processed_at,
            first_processed_at,
        )

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_membership_checkout_with_wrong_amount_is_rejected(
        self, mock_retrieve
    ):
        checkout_record = MembershipCheckoutSession.objects.create(
            user=self.user,
            stripe_session_id="cs_test_membership_wrong_amount",
            expected_amount=99900,
            currency="gbp",
        )

        metadata = {
            "payment_type": "membership",
            "user_id": str(self.user.id),
        }

        mock_retrieve.return_value = SimpleNamespace(
            id="cs_test_membership_wrong_amount",
            payment_status="paid",
            amount_total=99800,
            currency="gbp",
            metadata=SimpleNamespace(
                payment_type="membership",
                user_id=str(self.user.id),
                to_dict=lambda: metadata,
            ),
        )

        response = self.client.get(
            reverse("booking_success")
            + "?session_id=cs_test_membership_wrong_amount"
        )

        self.assertRedirects(response, reverse("home"))

        self.assertFalse(
            Membership.objects.filter(user=self.user).exists()
        )

        checkout_record.refresh_from_db()
        self.assertIsNone(checkout_record.processed_at)

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_membership_checkout_with_wrong_currency_is_rejected(
        self, mock_retrieve
    ):
        checkout_record = MembershipCheckoutSession.objects.create(
            user=self.user,
            stripe_session_id="cs_test_membership_wrong_currency",
            expected_amount=99900,
            currency="gbp",
        )

        metadata = {
            "payment_type": "membership",
            "user_id": str(self.user.id),
        }

        mock_retrieve.return_value = SimpleNamespace(
            id="cs_test_membership_wrong_currency",
            payment_status="paid",
            amount_total=99900,
            currency="usd",
            metadata=SimpleNamespace(
                payment_type="membership",
                user_id=str(self.user.id),
                to_dict=lambda: metadata,
            ),
        )

        response = self.client.get(
            reverse("booking_success")
            + "?session_id=cs_test_membership_wrong_currency"
        )

        self.assertRedirects(response, reverse("home"))

        self.assertFalse(
            Membership.objects.filter(user=self.user).exists()
        )

        checkout_record.refresh_from_db()
        self.assertIsNone(checkout_record.processed_at)

    @patch("bookings.views.stripe.checkout.Session.retrieve")
    def test_membership_checkout_with_wrong_user_is_rejected(
        self, mock_retrieve
    ):
        other_user = get_user_model().objects.create_user(
            username="othercheckoutuser",
            password="testpassword123",
        )

        checkout_record = MembershipCheckoutSession.objects.create(
            user=self.user,
            stripe_session_id="cs_test_membership_wrong_user",
            expected_amount=99900,
            currency="gbp",
        )

        metadata = {
            "payment_type": "membership",
            "user_id": str(other_user.id),
        }

        mock_retrieve.return_value = SimpleNamespace(
            id="cs_test_membership_wrong_user",
            payment_status="paid",
            amount_total=99900,
            currency="gbp",
            metadata=SimpleNamespace(
                payment_type="membership",
                user_id=str(other_user.id),
                to_dict=lambda: metadata,
            ),
        )

        response = self.client.get(
            reverse("booking_success")
            + "?session_id=cs_test_membership_wrong_user"
        )

        self.assertRedirects(response, reverse("home"))

        self.assertFalse(Membership.objects.filter(
            user=self.user
        ).exists())

        self.assertFalse(Membership.objects.filter(
            user=other_user
        ).exists())

        checkout_record.refresh_from_db()
        self.assertIsNone(checkout_record.processed_at)

    @patch("memberships.views.stripe.checkout.Session.create")
    def test_stripe_error_does_not_create_membership_checkout(
        self, mock_checkout
    ):
        self.client.force_login(self.user)

        mock_checkout.side_effect = stripe.StripeError(
            "Simulated Stripe connection failure"
        )

        response = self.client.post(self.checkout_url)

        self.assertRedirects(response, reverse("membership"))

        self.assertFalse(
            MembershipCheckoutSession.objects.filter(
                user=self.user
            ).exists()
        )

        self.assertFalse(
            Membership.objects.filter(
                user=self.user
            ).exists()
        )

        mock_checkout.assert_called_once()
