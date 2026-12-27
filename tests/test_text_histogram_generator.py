import math
import unittest

from text_histogram_generator import histogram, parse_values


class HistogramTests(unittest.TestCase):
    def test_parse_comma_and_space_separators(self):
        self.assertEqual(parse_values("1, 2\n3"), [1.0, 2.0, 3.0])

    def test_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            parse_values(" , \n")

    def test_rejects_non_numeric(self):
        with self.assertRaises(ValueError):
            parse_values("1, two")

    def test_rejects_non_finite(self):
        with self.assertRaises(ValueError):
            parse_values("1,NaN")

    def test_bin_counts_and_total(self):
        rows = histogram([0, 1, 2, 3, 4], bins=2)
        self.assertEqual([row["count"] for row in rows], [2, 3])
        self.assertEqual(sum(row["count"] for row in rows), 5)

    def test_maximum_included_in_last_bin(self):
        rows = histogram([0, 10], bins=2)
        self.assertEqual(rows[-1]["count"], 1)

    def test_finite_extreme_values_do_not_overflow_range_calculation(self):
        rows = histogram([-1e308, 0.0, 1e308], bins=2)
        self.assertEqual([row["count"] for row in rows], [1, 2])
        self.assertEqual(rows[0]["low"], -1e308)
        self.assertEqual(rows[-1]["high"], 1e308)

    def test_constant_data(self):
        rows = histogram([4, 4, 4], bins=3)
        self.assertEqual([row["count"] for row in rows], [3, 0, 0])

    def test_negative_values(self):
        rows = histogram([-4, -2, 0], bins=2)
        self.assertEqual(sum(row["count"] for row in rows), 3)

    def test_bar_width_scaling(self):
        rows = histogram([0, 1, 2, 3], bins=2, width=8)
        self.assertEqual(max(len(row["bar"]) for row in rows), 8)

    def test_rejects_zero_bins(self):
        with self.assertRaises(ValueError):
            histogram([1], bins=0)

    def test_rejects_excessive_bins(self):
        with self.assertRaises(ValueError):
            histogram([1], bins=101)

    def test_rejects_invalid_width(self):
        with self.assertRaises(ValueError):
            histogram([1], width=0)

    def test_rejects_empty_values(self):
        with self.assertRaises(ValueError):
            histogram([])


if __name__ == "__main__":
    unittest.main()
