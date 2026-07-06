from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

class RegistrationFlowTests(TestCase):
    def test_register_page_renders_confirm_password_field(self):
        response = self.client.get(reverse('register'))

        self.assertContains(response, 'name="confirm_password"')

    def test_successful_registration_redirects_to_login(self):
        response = self.client.post(
            reverse('register'),
            {'username': 'bob', 'password': 'secret123', 'confirm_password': 'secret123'},
            follow=True,
        )

        self.assertRedirects(response, reverse('login'))
        self.assertContains(response, 'Login')

    def test_registration_with_mismatched_passwords_shows_error(self):
        response = self.client.post(
            reverse('register'),
            {'username': 'bob', 'password': 'secret123', 'confirm_password': 'wrongpassword'},
        )

        self.assertContains(response, 'Passwords do not match.')

    def test_registration_with_existing_username_shows_error(self):
        get_user_model().objects.create_user(username='bob', password='secret123')

        response = self.client.post(
            reverse('register'),
            {'username': 'bob', 'password': 'newpassword', 'confirm_password': 'newpassword'},
        )

        self.assertContains(response, 'Username already exists.')
        
class LoginFlowTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='alice',
            password='secret123',
        )

    def test_successful_login_redirects_to_welcome_and_shows_username(self):
        response = self.client.post(
            reverse('login'),
            {'username': 'alice', 'password': 'secret123'},
            follow=True,
        )

        self.assertRedirects(response, reverse('welcome'))
        self.assertContains(response, 'Welcome, alice!')
