from django.conf import settings
from django.db import models


class Membership(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="membership",
    )
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} membership"


class MembershipCheckoutSession(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="membership_checkout_sessions",
    )

    stripe_session_id = models.CharField(
        max_length=255,
        unique=True,
    )

    expected_amount = models.PositiveIntegerField()

    currency = models.CharField(
        max_length=3,
        default="gbp",
    )

    processed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Membership checkout for {self.user.username}"
