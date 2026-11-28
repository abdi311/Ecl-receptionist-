"""ECL configuration: French and German follow-ups, local replies with a time."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import followup  # noqa: E402


class Local(unittest.TestCase):
    def test_templates_have_every_key(self):
        en = set(followup.load_templates("en"))
        for lang in ("fr", "de"):
            self.assertEqual(set(followup.load_templates(lang)), en, lang)

    def test_unknown_language_falls_back_to_english(self):
        self.assertIn("bumping", followup.load_templates("xx")["followup-1"]["body"])

    def test_reply_with_a_local_time(self):
        for text in ("Jeudi à 14h me va.", "Donnerstag um 14 Uhr passt.", "Giovedì alle 15:00 va bene."):
            self.assertTrue(followup.TIME_RE.search(text), text)


if __name__ == "__main__":
    unittest.main()
