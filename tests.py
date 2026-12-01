from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Profile


class PortfolioPagesTest(TestCase):
    def test_all_pages_load(self):
        for name in ["home", "about", "education", "skills", "projects", "experience", "contact"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)

    def test_home_shows_profile(self):
        Profile.objects.create(
            fullname="Martinho Pereira", profession="Web Developer",
            tagline="Hau dezenvolve website.", email="martinho@example.com",
        )
        self.assertContains(self.client.get(reverse("home")), "Martinho Pereira")


class ContactFormTest(TestCase):
    def test_valid_message_is_saved(self):
        response = self.client.post(reverse("contact"), {
            "sender_name": "Joao", "sender_email": "joao@example.com",
            "subject": "Hello", "body": "Test message",
        })
        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_invalid_message_is_rejected(self):
        self.client.post(reverse("contact"), {"sender_name": "", "sender_email": "bad", "subject": "", "body": ""})
        self.assertEqual(ContactMessage.objects.count(), 0)
