import unittest

from shop import cart, dates, stats, text


class ShopTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(cart.total([{"name": "pen", "price": 100, "qty": 1}], 30), 70)

    def test_slugify(self):
        self.assertEqual(text.slugify("Hello World"), "hello-world")

    def test_truncate(self):
        self.assertEqual(text.truncate("abcdef", 4), "abc…")

    def test_leap(self):
        # Test cases based on Gregorian calendar rules
        self.assertFalse(dates.is_leap(1900), "1900 should not be a leap year")
        self.assertTrue(dates.is_leap(2000), "2000 should be a leap year")
        self.assertTrue(dates.is_leap(2024), "2024 should be a leap year")
        self.assertFalse(dates.is_leap(2023), "2023 should not be a leap year")

    def test_average(self):
        self.assertEqual(stats.average([2, 4]), 3)


if __name__ == "__main__":
    unittest.main()
