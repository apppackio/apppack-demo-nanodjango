from django.core.management import call_command
from django.test import TestCase

from app import Visit


def setUpModule():
    # Works against SQLite or a DATABASE_URL database; TestCase rolls back each test.
    call_command("migrate", verbosity=0)


class AppTestCase(TestCase):
    def test_index_counts_visits(self):
        before = Visit.objects.count()
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Visit.objects.count(), before + 1)
        self.assertContains(response, f"Visits: {before + 1}")

        response = self.client.get("/")
        self.assertContains(response, f"Visits: {before + 2}")

    def test_healthz_skips_database(self):
        with self.assertNumQueries(0):
            response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
