from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient

class RegistrationTests(TestCase):
    def test_registration_creates_user(self):
        response = APIClient().post("/api/auth/register/", {
            "username": "sampleuser", "email": "sample@example.com",
            "password": "StrongPass!234"
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(username="sampleuser").exists())
