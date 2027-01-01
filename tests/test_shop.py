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
        self.assertFalse(dates.is_leap(1900)) # Divisible by 100, not 400
        self.assertTrue(dates.is_leap(2000)) # Divisible by 400
        self.assertTrue(dates.is_leap(2024)) # Divisible by 4, not 100
        self.assertFalse(dates.is_leap(2023)) # Not divisible by 4

    def test_average(self):
        self.assertEqual(stats.average([2, 4]), 3)


if __name__ == "__main__":
    unittest.main()
