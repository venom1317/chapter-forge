import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_end(self):
        self.assertIn("END=7", analyze("7\n00:00 Hi")["ffmetadata"])

    def test_bad(self):
        self.assertRaises(ValueError, analyze, "5\n00:01 Late")

    def test_order(self):
        self.assertRaises(ValueError, analyze, "5\n00:00 A\n00:00 B")
