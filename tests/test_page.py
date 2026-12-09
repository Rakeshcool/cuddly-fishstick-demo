import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DemoPageTest(unittest.TestCase):
    def test_heading(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("<h1>GitKeeper demo</h1>", page)

    def test_button_starts_at_zero(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("Count: 0", page)

    def test_script_counts_clicks(self):
        script = (ROOT / "app.js").read_text(encoding="utf-8")
        self.assertIn("addEventListener", script)
        self.assertIn("count += 1", script)


if __name__ == "__main__":
    unittest.main()
