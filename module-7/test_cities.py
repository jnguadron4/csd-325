# Name: Jonathan Guadron
# Date: November 29, 2026
# Assignment: Module 7 - Test Cases
# Purpose: Test the formatted city and country string.

import unittest

from city_functions import city_country


class CityCountryTestCase(unittest.TestCase):
    """Tests for the city_country function."""

    def test_city_country(self):
        """Verify the city and country format."""
        result = city_country("santiago", "chile")
        self.assertEqual(result, "Santiago, Chile")


if __name__ == "__main__":
    unittest.main()