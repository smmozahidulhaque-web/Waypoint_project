from django.test import TestCase
from django.urls import reverse

from .models import Park, Trail


class TrailTests(TestCase):

    def setUp(self):
        self.park = Park.objects.create(
            name="Algonquin",
            region="Ontario"
        )

        Trail.objects.create(
            name="Open Trail",
            distance_km=5.5,
            elevation_gain=100,
            difficulty="Easy",
            is_open=True,
            park=self.park
        )

        Trail.objects.create(
            name="Closed Trail",
            distance_km=12.0,
            elevation_gain=300,
            difficulty="Hard",
            is_open=False,
            park=self.park
        )

    def test_catalog_shows_only_open_trails(self):
        response = self.client.get(reverse("catalog"))

        self.assertContains(response, "Open Trail")
        self.assertNotContains(response, "Closed Trail")

    def test_detail_returns_404(self):
        response = self.client.get("/trails/9999/")
        self.assertEqual(response.status_code, 404)