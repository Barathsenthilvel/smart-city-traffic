from django.test import TestCase


class EmergencyAppTests(TestCase):
    def test_app_registered(self):
        from django.apps import apps

        self.assertTrue(apps.is_installed("apps.emergency"))
