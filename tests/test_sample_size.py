"""Regression checks for planning inputs, not validation of an experiment outcome."""

import importlib.util
import math
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/experiment-receipts/scripts/sample_size.py"
spec = importlib.util.spec_from_file_location("sample_size", SCRIPT)
calculator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calculator)


class SampleSizeTests(unittest.TestCase):
    def test_documented_planning_example(self):
        self.assertEqual(calculator.per_arm(0.40, 0.15), 173)

    def test_more_power_or_smaller_effect_requires_more_participants(self):
        baseline = calculator.per_arm(0.40, 0.15)
        self.assertGreater(calculator.per_arm(0.40, 0.15, power=0.90), baseline)
        self.assertGreater(calculator.per_arm(0.40, 0.05), baseline)

    def test_negative_difference_is_supported(self):
        self.assertEqual(calculator.per_arm(0.55, -0.15), calculator.per_arm(0.40, 0.15))

    def test_zero_effect_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "nonzero"):
            calculator.per_arm(0.40, 0)

    def test_invalid_probabilities_are_rejected(self):
        for baseline, effect in [(0, 0.15), (1, -0.1), (0.9, 0.2), (0.1, -0.2)]:
            with self.subTest(baseline=baseline, effect=effect), self.assertRaises(ValueError):
                calculator.per_arm(baseline, effect)

    def test_invalid_alpha_and_power_are_rejected(self):
        for parameter, values in [("alpha", [0, 1, -0.05]), ("power", [0, 0.5, 1, 1.1])]:
            for value in values:
                with self.subTest(parameter=parameter, value=value), self.assertRaises(ValueError):
                    calculator.per_arm(0.4, 0.15, **{parameter: value})

    def test_nonfinite_inputs_are_rejected(self):
        for position in range(4):
            for value in [math.nan, math.inf, -math.inf]:
                args = [0.4, 0.15, 0.05, 0.8]
                args[position] = value
                with self.subTest(position=position, value=value), self.assertRaises(ValueError):
                    calculator.per_arm(*args)

    def test_cli_explains_invalid_input_without_traceback(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--baseline", "0.4", "--mde", "0"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("mde must be nonzero", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
