"""Smoke tests for the installed ExeScope package."""

import unittest

import exescope


class PackageTests(unittest.TestCase):
    def test_package_version_is_defined(self) -> None:
        self.assertEqual(exescope.__version__, "0.1.0")


if __name__ == "__main__":
    unittest.main()
