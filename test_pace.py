import unittest
from pace import compare, read_laps, report


class PaceTests(unittest.TestCase):
    def setUp(self):
        self.laps = read_laps("demo.csv")

    def test_filters(self):
        pairs, counts = compare(self.laps, "AAA", "BBB")
        self.assertEqual(set(pairs), set(range(2, 18)) - {8, 10, 16})
        self.assertEqual(sum(counts.values()), 5)

    def test_sign(self):
        self.assertIn("+0.1600", report(*compare(self.laps, "BBB", "AAA"), "BBB", "AAA"))

    def test_threshold(self):
        for size in (11, 12):
            self.assertEqual("Median" in report(dict.fromkeys(range(size), .1), {}, "A", "B"), size == 12)

    def test_cutoff(self):
        self.assertIn(8, compare(self.laps, "AAA", "BBB", .9)[0])

    def test_unknown_driver(self):
        with self.assertRaises(ValueError):
            compare(self.laps, "AAA", "CCC")
