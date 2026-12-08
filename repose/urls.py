from django.contrib.auth import views as auth_views
from django.urls import path

from bookings import views as booking_views
from memberships import views as membership_views
from services import views as service_views

from . import views, webhooks


urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("treatments/", service_views.treatments, name="treatments"),
    path("packages/", service_views.packages, name="packages"),
    path("membership/", membership_views.membership, name="membership"),
    path("register/", views.register, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="repose/login.html",
            redirect_authenticated_user=True,
        ),
        name="login",
    ),
    path("account/", views.account, name="account"),
    path("book/", booking_views.booking, name="booking"),
    path(
        "book/details/",
        booking_views.booking_details,
        name="booking_details"
    ),
    path("book/guest/", booking_views.booking_guest, name="booking_guest"),
    path(
        "book/review/",
        booking_views.booking_review,
        name="booking_review"
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path(
         "book/success/",
         booking_views.booking_success,
         name="booking_success",
    ),
    path(
        "book/cancelled/",
        booking_views.booking_cancelled,
        name="booking_cancelled",
    ),
    path("stripe/webhook/", webhooks.stripe_webhook, name="stripe_webhook",),
    path(
        "membership/join/",
        membership_views.become_member,
        name="become_member",
    ),
    path(
        "booking/<int:booking_id>/reschedule/",
        booking_views.reschedule_booking,
        name="reschedule_booking",
    ),
    path(
        "booking/<int:booking_id>/cancel/",
        booking_views.cancel_booking,
        name="cancel_booking",
    ),

    path(
        "booking/cancellation/success/",
        booking_views.cancellation_success,
        name="cancellation_success",
    ),
]
