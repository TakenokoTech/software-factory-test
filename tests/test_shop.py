import unittest

from shop import cart, dates, stats, text


class ShopTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(cart.total([{"name": "pen", "price": 100, "qty": 1}], 30), 70)

    def test_slugify_single_space(self):
        self.assertEqual(text.slugify("Hello World"), "hello-world")

    def test_slugify_multiple_spaces(self):
        self.assertEqual(text.slugify("Hello   World"), "hello-world")

    def test_slugify_leading_trailing(self):
        self.assertEqual(text.slugify("  Test Title  "), "test-title")

    def test_truncate(self):
        self.assertEqual(text.truncate("abcdef", 4), "abc…")

    def test_leap(self):
        self.assertTrue(dates.is_leap(2024))
        self.assertFalse(dates.is_leap(2023))

    def test_average(self):
        self.assertEqual(stats.average([2, 4]), 3)


if __name__ == "__main__":
    unittest.main()
