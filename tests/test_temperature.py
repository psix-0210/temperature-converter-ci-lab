import subprocess
import sys
import unittest

from temperature import celsius_to_fahrenheit, fahrenheit_to_celsius


class ConversionTests(unittest.TestCase):
    def test_reference_temperatures(self):
        for celsius, fahrenheit in [(0, 32), (100, 212), (-40, -40)]:
            with self.subTest(celsius=celsius):
                self.assertAlmostEqual(celsius_to_fahrenheit(celsius), fahrenheit)


    def test_reverse_conversion(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(77), 25)


class CommandLineTests(unittest.TestCase):
    def test_cli(self):
        result = subprocess.run(
            [sys.executable, "-m", "temperature", "25"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.stdout.strip(), "77 °F")

    def test_reverse_cli(self):
        result = subprocess.run(
            [sys.executable, "-m", "temperature", "77", "--reverse"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.stdout.strip(), "25 °C")

    def test_cli_rejects_invalid_temperature(self):
        result = subprocess.run(
            [sys.executable, "-m", "temperature", "invalid"],
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid float value", result.stderr)
