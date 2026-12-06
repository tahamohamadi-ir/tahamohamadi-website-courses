"""Regression test for curriculum registry."""
import unittest
from check_curriculum import validate

class CurriculumTests(unittest.TestCase):
    def test_repository_registry(self):
        self.assertEqual(validate(), [])
