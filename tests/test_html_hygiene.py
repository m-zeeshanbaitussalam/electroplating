import unittest
from pathlib import Path

HTML = Path(__file__).resolve().parent.parent / "docs" / "index.html"


class TestElectroplatingStudio(unittest.TestCase):
    def setUp(self):
        self.src = HTML.read_text(encoding="utf-8")

    def test_sanitized(self):
        self.assertNotIn("pinimg.com", self.src.lower())
        self.assertNotIn("ignius", self.src.lower())
        self.assertNotIn("password", self.src.lower())

    def test_core_features_present(self):
        self.assertIn("calculateTrueSurfaceArea", self.src)
        self.assertIn("connectMQTT", self.src)
        self.assertIn("connectUSB", self.src)
        self.assertIn("connectWebSocket", self.src)
        self.assertIn("START_SEQUENCE", self.src)
        self.assertIn("EMERGENCY_STOP", self.src)


if __name__ == "__main__":
    unittest.main()
