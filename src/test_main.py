import unittest
from main import *

class TestMainFunctions(unittest.TestCase):
    maxDiff = None
    def test_extract_title(self):
        md = """
this is a test string with a heading:

# heading1

text to fill space

## heading 2

some text with a # in it.
"""

        expected = "heading1"
        actual = extract_title(md)
        self.assertEqual(expected, actual)

    def test_extract_title_empty(self):
        md = ""
        with self.assertRaises(ValueError):
            extract_title(md)