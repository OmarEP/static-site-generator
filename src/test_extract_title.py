import unittest
from gencontent import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_title1(self):
        md = """# Hello"""
        title = extract_title(md)
        self.assertEqual(
            title,
            "Hello"
        )