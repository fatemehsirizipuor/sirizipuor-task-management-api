from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken
from .models import Task

class TaskAccessTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="owner", password="StrongPass!234")
        self.other = User.objects.create_user(username="other", password="StrongPass!234")
        self.task = Task.objects.create(owner=self.owner, title="Private task")
        self.client = APIClient()

    def authenticate(self, user):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(user)}")

    def test_user_only_sees_own_tasks(self):
        self.authenticate(self.other)
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 0)

    def test_owner_can_retrieve_task(self):
        self.authenticate(self.owner)
        response = self.client.get(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, 200)
