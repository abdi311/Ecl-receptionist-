"""ECL configuration: win-back check-ins in French and German, Italian lost reasons."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import winback  # noqa: E402


class Local(unittest.TestCase):
    def test_every_language_has_every_kind(self):
        for lang in ("fr", "de"):
            self.assertEqual(set(winback.TEMPLATES_BY_LANG[lang]), set(winback.TEMPLATES), lang)
            for subject, body in winback.TEMPLATES_BY_LANG[lang].values():
                body.format(first="X", topic="T", when="", plan_b="P", me="M")

    def test_italian_reasons(self):
        self.assertEqual(winback.reason_kind("periodo di stagione, richiamare in primavera"), "timing")
        self.assertEqual(winback.reason_kind("troppo caro"), "budget")
        self.assertEqual(winback.reason_kind("ha già un partner per la diagnosi"), "competitor")

    def test_italian_never(self):
        self.assertTrue(winback.NEVER.search("ha detto no, non interessato"))


if __name__ == "__main__":
    unittest.main()
