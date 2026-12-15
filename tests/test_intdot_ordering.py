import unittest
from itertools import product

from univers.intdot import IntdotVersion


class TestIntdotOrdering(unittest.TestCase):
    def test_segment_boundaries(self):
        for smaller, larger in [
            ("2.0", "10.0"), ("1.2", "10.0"), ("1.9", "1.10"),
            ("1", "1.0.1"), ("1.09alpha", "1.10beta"),
            ("1.９", "1.10"), ("1.2", "1." + "9" * 5000),
        ]:
            with self.subTest(smaller=smaller, larger=larger):
                self.assertLess(IntdotVersion(smaller), IntdotVersion(larger))
                self.assertGreater(IntdotVersion(larger), IntdotVersion(smaller))

    def test_numeric_order(self):
        labels = ("0", "1", "2", "9", "10", "11", "001", "100")
        versions = list(labels) + [".".join(v) for v in product(labels, repeat=2)]
        for a, b in product(versions, repeat=2):
            left = tuple(map(int, a.split("."))) + (0,) * (2 - len(a.split(".")))
            right = tuple(map(int, b.split("."))) + (0,) * (2 - len(b.split(".")))
            x, y = IntdotVersion(a), IntdotVersion(b)
            self.assertEqual((x < y, x > y, x <= y, x >= y),
                             (left < right, left > right, left <= right, left >= right),
                             (a, b))
