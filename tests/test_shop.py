import unittest

from shop import cart, dates, stats, text


class ShopTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(cart.total([{"name": "pen", "price": 100, "qty": 1}], 30), 70)

    def test_three_for_one_discount(self):
        # 3 items of price 100, 1 each. Total quantity = 3. Discount = 100. Expected total = 200.
        items = [{"name": "itemA", "price": 100, "qty": 1}, {"name": "itemB", "price": 100, "qty": 1}, {"name": "itemC", "price": 100, "qty": 1}]
        self.assertEqual(cart.get_final_price(items), 200)

    def test_slugify(self):
        self.assertEqual(text.slugify("Hello World"), "hello-world")

    def test_truncate(self):
        self.assertEqual(text.truncate("abcdef", 4), "abc…")

    def test_leap(self):
        self.assertTrue(dates.is_leap(2024))
        self.assertFalse(dates.is_leap(2023))

    def test_average(self):
        self.assertEqual(stats.average([2, 4]), 3)


if __name__ == "__main__":
    unittest.main()
