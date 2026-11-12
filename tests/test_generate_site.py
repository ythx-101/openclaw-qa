import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import generate_site as gs  # noqa: E402


class GenerateSiteTests(unittest.TestCase):
    def test_escape_html(self):
        out = gs.escape_html('<script>&"')
        self.assertEqual(out, "&lt;script&gt;&amp;&quot;")

    def test_sanitize_url_blocks_dangerous_schemes(self):
        self.assertEqual(gs.sanitize_url("javascript:alert(1)"), "#")
        self.assertEqual(gs.sanitize_url("  JavaScript:alert(1)"), "#")
        self.assertEqual(gs.sanitize_url("DATA:text/html,x"), "#")

    def test_sanitize_url_keeps_https(self):
        self.assertEqual(gs.sanitize_url("https://example.com"), "https://example.com")

    def test_format_answer(self):
        out = gs.format_answer("**bold** and `code` and <b>x</b>")
        self.assertIn("<strong>bold</strong>", out)
        self.assertIn("<code>code</code>", out)
        self.assertNotIn("<b>", out)
        self.assertIn("&lt;b&gt;", out)

    def test_generate_html_empty(self):
        self.assertIn("暂无问答内容", gs.generate_html({"tweets": []}))

    def test_generate_html_from_data(self):
        with open(ROOT / "data" / "qa_data.json", encoding="utf-8") as f:
            data = json.load(f)
        self.assertIn("qa-item", gs.generate_html(data))


if __name__ == "__main__":
    unittest.main()
