import unittest
import coordinates as core


class CoordinateTests(unittest.TestCase):
    def test_roundtrip(self):
        for point in [(26.058842, 119.197682), (31.232161, 121.473064)]:
            with self.subTest(point=point):
                result = core.forward(*core.to_wgs84(*point, 'GCJ-02'))
                for observed, expected in zip(result, point):
                    self.assertAlmostEqual(observed, expected, places=6)

    def test_wgs84_passthrough(self):
        self.assertEqual(core.to_wgs84(31.23, 121.47, 'WGS84'), (31.23, 121.47))

    def test_swapped_coordinates(self):
        with self.assertRaises(ValueError):
            core.to_wgs84(121.47, 31.23, 'GCJ-02')


if __name__ == '__main__':
    unittest.main()
