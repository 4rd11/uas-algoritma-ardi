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

    def test_analyze_matrix_returns_statistics(self):
        result = main.analyze_matrix([[10, 20], [30, 40]])

        self.assertEqual(result, {
            "total": 100,
            "average": 25,
            "maximum": 40,
            "minimum": 10,
        })

    def test_analyze_matrix_rejects_ragged_rows(self):
        with self.assertRaises(ValueError):
            main.analyze_matrix([[1, 2], [3]])

    def test_analyze_matrix_rejects_empty_matrix(self):
        with self.assertRaises(ValueError):
            main.analyze_matrix([])

    def test_analyze_matrix_rejects_more_than_five_rows(self):
        with self.assertRaises(ValueError):
            main.analyze_matrix([[1] for _ in range(6)])


if __name__ == "__main__":
    unittest.main()
