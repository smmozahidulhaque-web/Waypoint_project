import unittest

from waypoint_core.distance import Distance


class TestDistance(unittest.TestCase):

    def test_negative_distance(self):

        with self.assertRaises(ValueError):
            Distance(-5, "km")

    def test_conversion(self):

        km = Distance(10, "km")
        mi = km.convert()

        self.assertAlmostEqual(mi.magnitude, 6.21371, places=3)


if __name__ == "__main__":
    unittest.main()