import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import n8n_ai_workflows as m
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(m.check(["webhook", "summarize", "sheet"])[1], "summarize")
    def test_order(self):
        with self.assertRaises(ValueError):
            m.check(["summarize", "webhook", "sheet"])
    def test_short(self):
        with self.assertRaises(ValueError):
            m.check(["webhook", "summarize"])
