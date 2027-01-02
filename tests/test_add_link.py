from unittest import TestCase
from unittest.mock import patch

from add_link import insert, fetch_title


class LinkTests(TestCase):
    @patch("requests.get")
    def test_heading(self, get):
        get.return_value.text = "<title>Site</title><h1>A <i>book</i></h1>"
        self.assertEqual(fetch_title("https://example.org"), "A book")

    def test_section(self):
        original = "## A\n\n## B\n"
        output = insert(original, "## A\n", "https://x.org", "Title", True)
        self.assertEqual(output, "## A\n- [x] [Title](https://x.org)\n\n## B\n")
        with self.assertRaises(ValueError):
            insert(output, "## A\n", "https://x.org", "Title", False)
