import unittest

from waypoint_core.distance import Distance


class DistanceTests(unittest.TestCase):

    def test_negative_distance(self):
        with self.assertRaises(ValueError):
            Distance(-5, "km")

    def test_addition(self):
        d1 = Distance(3, "km")
        d2 = Distance(2, "km")

        self.assertEqual(
            d1 + d2,
            Distance(5, "km")
        )