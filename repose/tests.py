from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class RegistrationTests(TestCase):

    def test_successful_registration(self):
        response = self.client.post(
            reverse("register"),
            {
                "first_name": "Test",
                "last_name": "User",
                "username": "newuser",
                "email": "newuser@example.com",
                "password1": "StrongPassword123!",
                "password2": "StrongPassword123!",
            },
        )

        self.assertRedirects(response, reverse("account"))

        user = get_user_model().objects.get(
            username="newuser"
        )

        self.assertEqual(user.email, "newuser@example.com")
        self.assertEqual(
            self.client.session["_auth_user_id"],
            str(user.id),
        )

    def test_duplicate_email_is_rejected(self):
        get_user_model().objects.create_user(
            username="existinguser",
            email="test@example.com",
            password="StrongPassword123!",
        )

        response = self.client.post(
            reverse("register"),
            {
                "first_name": "Another",
                "last_name": "User",
                "username": "anotheruser",
                "email": "TEST@example.com",
                "password1": "StrongPassword123!",
                "password2": "StrongPassword123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "email",
            response.context["form"].errors,
        )

        self.assertFalse(
            get_user_model().objects.filter(
                username="anotheruser"
            ).exists()
        )


class LoginTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            password="StrongPassword123!",
        )

    def test_successful_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "StrongPassword123!",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            self.client.session["_auth_user_id"],
            str(self.user.id),
        )

    def test_invalid_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "WrongPassword123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )
