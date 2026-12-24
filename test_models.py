"""Regression tests for the published control calculations, without robot hardware."""
import cmath
import math
import unittest

from balance import check_design
from position import replay


class ControllerTests(unittest.TestCase):
    def test_gain_crossover(self):
        gain = replay.loop(1j * replay.WC)
        self.assertAlmostEqual(abs(gain), 1.0, delta=0.001)
        self.assertAlmostEqual(180 + math.degrees(cmath.phase(gain)), 75.02, delta=0.05)

    def test_wheel_and_tilt_settings(self):
        wheel, _ = check_design.time_constants(51.99, ni=2)
        tilt, lead = check_design.time_constants(96.98, ni=2, alpha=0.0085)
        self.assertAlmostEqual(wheel, 0.0385, delta=0.00005)
        self.assertAlmostEqual(tilt, 0.02062, delta=0.000005)
        self.assertAlmostEqual(lead, 0.1118, delta=0.00005)
        phase = check_design.feedback_phase(100, 0.0007071, 0.1414)
        self.assertAlmostEqual(phase, -81.91, delta=0.01)

    def test_position_model_and_step_size(self):
        for feedback, peak, when in [(False, 0.5463, 1.488), (True, 0.5285, 2.466)]:
            with self.subTest(feedback=feedback):
                a = list(replay.response(feedback, 0.001))
                b = list(replay.response(feedback, 0.0005))
                self.assertEqual(len(a), 6001)
                self.assertEqual(len(b), 12001)
                self.assertEqual(a[0], 0)
                self.assertAlmostEqual(max(a), peak, delta=0.00006)
                self.assertAlmostEqual(a.index(max(a)) * 0.001, when, delta=0.002)
                self.assertLess(max(abs(x - y) for x, y in zip(a, b[::2])), 1e-7)


if __name__ == "__main__":
    unittest.main()
