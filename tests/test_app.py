import unittest

import main


class MatrixAndCashierTests(unittest.TestCase):
    def test_calculate_total_with_empty_cart(self):
        self.assertEqual(main.calculate_total([]), 0)

    def test_calculate_total_with_multiple_items(self):
        items = [
            {"name": "Buku", "price": 15000, "quantity": 2},
            {"name": "Pulpen", "price": 5000, "quantity": 3},
        ]
        self.assertEqual(main.calculate_total(items), 45000)

    def test_format_rupiah(self):
        self.assertEqual(main.format_rupiah(30000), "Rp30.000")


if __name__ == "__main__":
    unittest.main()
