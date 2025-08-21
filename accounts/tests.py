from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status

class UserProfileTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="test", password="pass123")
        self.client.login(username="test", password="pass123")

    def test_unauthorized_access(self):
        self.client.logout()
        url = reverse("v1:profile-me")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_register_user(self):
        url = reverse("v1:profile-register")
        data = {"username": "newuser", "email": "new@x.com", "password": "pass123"}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_versioned_endpoints(self):
        url_v1 = reverse("v1:profile-me")
        url_v2 = reverse("v2:profile-me")
        resp1 = self.client.get(url_v1)
        resp2 = self.client.get(url_v2)
        self.assertEqual(resp1.status_code, 200)
        self.assertEqual(resp2.status_code, 200)

    def test_throttle_exceeded(self):
        url = reverse("v1:profile-me")
        for i in range(6):  # 1 more than limit
            response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
