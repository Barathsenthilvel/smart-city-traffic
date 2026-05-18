from django.test import TestCase


class DashboardAppTests(TestCase):
    def test_home_requires_login(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
