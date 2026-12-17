import subprocess
import sys
import unittest

from temperature import celsius_to_fahrenheit


class ConversionTests(unittest.TestCase):
    def test_reference_temperatures(self):
        for celsius, fahrenheit in [(0, 32), (100, 212), (-40, -40)]:
            with self.subTest(celsius=celsius):
                self.assertAlmostEqual(celsius_to_fahrenheit(celsius), fahrenheit)


class CommandLineTests(unittest.TestCase):
    def test_cli(self):
        result = subprocess.run(
            [sys.executable, "-m", "temperature", "25"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.stdout.strip(), "77 °F")
