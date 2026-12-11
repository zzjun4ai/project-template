"""Smoke checks for the installed package and command-line interface."""

import subprocess
import sys
import unittest
from importlib.metadata import version

import projectai


class TemplateTests(unittest.TestCase):
    def test_installed_version(self):
        self.assertEqual(projectai.__version__, version("projectai"))

    def test_cli_help(self):
        result = subprocess.run(
            [sys.executable, "-m", "projectai.cli", "--help"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("--version", result.stdout)


if __name__ == "__main__":
    unittest.main()
