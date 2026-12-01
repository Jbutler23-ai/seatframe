from fractions import Fraction
import unittest

from seatframe.geometry import SeatframeError
from seatframe.visibility import segment_triangle_hit


TRIANGLE = ((0, 0, 0), (2, 0, 0), (0, 2, 0))


class VisibilityTests(unittest.TestCase):
    def test_interior_hit_has_expected_fraction(self):
        self.assertEqual(segment_triangle_hit((0.5, 0.5, 1), (0.5, 0.5, -2), TRIANGLE),
                         Fraction(1, 3))

    def test_winding_and_segment_direction(self):
        reverse_winding = tuple(reversed(TRIANGLE))
        self.assertEqual(segment_triangle_hit((0.5, 0.5, 1), (0.5, 0.5, -2), reverse_winding),
                         Fraction(1, 3))
        self.assertEqual(segment_triangle_hit((0.5, 0.5, -2), (0.5, 0.5, 1), TRIANGLE),
                         Fraction(2, 3))

    def test_triangle_miss_and_parallel_offset(self):
        self.assertIsNone(segment_triangle_hit((2, 2, 1), (2, 2, -1), TRIANGLE))
        self.assertIsNone(segment_triangle_hit((0, 0, 1), (2, 2, 1), TRIANGLE))

    def test_closed_triangle_edges_and_vertices(self):
        for x, y in ((1, 1), (0, 0)):
            with self.subTest(point=(x, y)):
                self.assertEqual(segment_triangle_hit((x, y, 1), (x, y, -1), TRIANGLE),
                                 Fraction(1, 2))
        self.assertIsNone(segment_triangle_hit((1, 1 + 1 / 1024, 1),
                                              (1, 1 + 1 / 1024, -1), TRIANGLE))

    def test_segment_endpoints_and_hits_beyond_target_are_excluded(self):
        for start_z, end_z in ((1, 0), (0, -1), (1, 2)):
            with self.subTest(start_z=start_z, end_z=end_z):
                self.assertIsNone(segment_triangle_hit((0.5, 0.5, start_z),
                                                      (0.5, 0.5, end_z), TRIANGLE))

    def test_unsupported_and_invalid_inputs_raise(self):
        cases = (
            ((0.5, 0.5, 0), (0.75, 0.5, 0), TRIANGLE),
            ((0, 0, 1), (0, 0, 1), TRIANGLE),
            ((0, 0, 1), (0, 0, -1), ((0, 0, 0), (1, 0, 0), (2, 0, 0))),
            ((float("nan"), 0, 1), (0, 0, -1), TRIANGLE),
            ((True, 0, 1), (0, 0, -1), TRIANGLE),
            ((1_000_001, 0, 1), (0, 0, -1), TRIANGLE),
            ((0, 1), (0, 0, -1), TRIANGLE),
        )
        for start, end, triangle in cases:
            with self.subTest(start=start, triangle=triangle):
                with self.assertRaises(SeatframeError):
                    segment_triangle_hit(start, end, triangle)


if __name__ == "__main__":
    unittest.main()
