from django.test import TestCase
from django.urls import reverse

from .models import VoleyPlayerLlist


class VoleyPlayerViewsTest(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Voley Player List")

    def test_add_player_creates_new_record(self):
        response = self.client.post(
            reverse("add_player"),
            {
                "name": "Mira Haddad",
                "dateJoined": "2026-03-18",
                "position": "Setter",
                "salaryPayment": "1200.00",
                "contactPerson": "Coach Sami",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(VoleyPlayerLlist.objects.count(), 1)

    def test_player_list_shows_created_player(self):
        VoleyPlayerLlist.objects.create(
            name="Lina Nader",
            dateJoined="2026-03-10",
            position="Libero",
            salaryPayment="950.00",
            contactPerson="Manager Rami",
        )

        response = self.client.get(reverse("player_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lina Nader")
