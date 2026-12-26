from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework.test import APITestCase

from accounts.models import User
from shortener.models import ShortURL


class ShortURLAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='TestPassword123!'
        )

        self.client.force_authenticate(user=self.user)

        self.url = reverse('shorturl-list')

        self.short_url = ShortURL.objects.create(
            user=self.user,
            original_url='https://www.google.com',
            custom_alias='test-google'
        )
    def test_authenticated_user_can_list_short_urls(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertEqual(response.data['count'], 1)

        self.assertEqual(
            response.data['results'][0]['custom_alias'],
            'test-google'
        )
    def test_unauthenticated_user_cannot_list_short_urls(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(self.url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )
    def test_user_cannot_see_another_users_short_urls(self):
        another_user = User.objects.create_user(
            username='anotheruser',
            email='another@example.com',
            password='AnotherPassword123!'
        )

        another_url = ShortURL.objects.create(
            user=another_user,
            original_url='https://www.youtube.com',
            custom_alias='another-youtube'
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        returned_aliases = [
            item['custom_alias']
            for item in response.data['results']
        ]

        self.assertIn('test-google', returned_aliases)
        self.assertNotIn('another-youtube', returned_aliases)


    def test_user_can_access_api_with_valid_jwt(self):
        response = self.client.post(
            reverse('token_obtain_pair'),
            {
                'username': 'testuser',
                'password': 'TestPassword123!'
            }
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        access_token = response.data['access']

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {access_token}'
        )

        api_response = self.client.get(self.url)

        self.assertEqual(
            api_response.status_code,
            status.HTTP_200_OK
        )
    def test_user_cannot_access_api_with_invalid_jwt(self):
        self.client.force_authenticate(user=None)

        self.client.credentials(
            HTTP_AUTHORIZATION='Bearer invalid_token'
        )

        response = self.client.get(self.url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )