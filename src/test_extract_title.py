import unittest

from extract_title import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_eq_one(self):
        test_one = extract_title("# Hello")
        test_two = "Hello"
        self.assertEqual(test_one, test_two)

