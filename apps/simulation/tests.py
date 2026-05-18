from django.test import TestCase


class SimulationAppTests(TestCase):
    def test_app_registered(self):
        from django.apps import apps

        self.assertTrue(apps.is_installed("apps.simulation"))
