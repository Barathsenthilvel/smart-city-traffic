from django.test import TestCase

from .models import City


class CityModelTests(TestCase):
    def test_str(self):
        city = City.objects.create(name="Metro City", code="MC01")
        self.assertEqual(str(city), "Metro City")
