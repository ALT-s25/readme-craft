import unittest
from pathlib import Path
from main import generate

class Test(unittest.TestCase):
    def test_self(self):
        result = generate(Path(__file__).parent, "demo")
        self.assertIn("python main.py", result)
        self.assertIn("Python", result)
