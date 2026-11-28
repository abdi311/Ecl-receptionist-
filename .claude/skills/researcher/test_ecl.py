"""ECL configuration: Swiss phone numbers, French and German pages, diagnostics seen on site."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brief  # noqa: E402


class Swiss(unittest.TestCase):
    def test_facts_from_a_swiss_garage(self):
        page = ("<title>Garage Test SA</title><p>Depuis 1987 à votre service. Tél. 027 123 45 67 ou +41 21 765 43 21."
                "</p><p>Diagnostic électronique toutes marques</p><a href='/a-propos'>À propos</a>")
        f = brief.facts({"https://garage-test.example": page})
        self.assertIn("027 123 45 67", f["phones"])
        self.assertIn("+41 21 765 43 21", f["phones"])
        self.assertEqual(f["since"], 1987)
        self.assertIn("diagnostics / electronics", f["tools_seen"])

    def test_picks_french_and_german_pages(self):
        page = ("<a href='/a-propos'>À propos</a><a href='/prestations'>Nos prestations</a>"
                "<a href='/kontakt'>Kontakt</a><a href='/blog'>Blog</a>")
        picked = brief.pick_pages("https://garage-test.example/", page)
        self.assertEqual(len(picked), 3)
        self.assertNotIn("https://garage-test.example/blog", picked)


if __name__ == "__main__":
    unittest.main()
