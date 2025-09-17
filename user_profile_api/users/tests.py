from django.test import TestCase

# Create your tests here.
# users/tests.py
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status
from django.urls import reverse

class UserProfileTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='pass')
        self.client.login(username='testuser', password='pass')

    def test_unauthorized_access(self):
        self.client.logout()
        response = self.client.get(reverse('profile_v1'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_rate_limit_exceed(self):
        url = reverse('profile_v1')
        for _ in range(5):
            response = self.client.get(url)
        # next request should be throttled
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
