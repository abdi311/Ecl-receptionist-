"""ECL configuration: garage gaps, Swiss footer, French and German openers."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leads  # noqa: E402

P = leads.P
VIEWPORT = '<meta name="viewport" content="width=device-width">'


def board(lang):
    data = P.empty({"name": "Hadi Test", "company": "ECL", "address": "Rue Exemple 1, 1950 Sion",
                    "offer": "le diagnostic et la programmation électronique", "lang": lang})
    P.upsert_contact(data, id="garage-test", name="Garage Test", company="Garage Test SA",
                     email="info@garage-test.example", website="https://garage-test.example")
    P.upsert_deal(data, P.today_arg("2026-11-28"), id="garage-test", contact_id="garage-test",
                  title="Collaboration", stage="lead", value=0, gaps=["no-diag"])
    return data


class GarageGaps(unittest.TestCase):
    def test_garage_without_diagnostics_is_flagged(self):
        gaps, _ = leads.analyze("<title>Garage Test</title>%s<p>Pneus, vidange, freins</p>" % VIEWPORT, 1.0, "Garage")
        self.assertIn("no-diag", [g["key"] for g in gaps])
        self.assertIn("no-booking", [g["key"] for g in gaps])

    def test_garage_with_diagnostics_and_french_booking_is_not(self):
        page = "%s<p>Diagnostic électronique toutes marques</p><a>Prendre rendez-vous</a>" % VIEWPORT
        keys = [g["key"] for g in leads.analyze(page, 1.0, "Garage automobile")[0]]
        self.assertNotIn("no-diag", keys)
        self.assertNotIn("no-booking", keys)

    def test_german_workshop(self):
        page = "%s<p>Fahrzeugelektronik und Steuergeräte</p><a>Termin online buchen</a>" % VIEWPORT
        keys = [g["key"] for g in leads.analyze(page, 1.0, "Autowerkstatt")[0]]
        self.assertNotIn("no-diag", keys)
        self.assertNotIn("no-booking", keys)


class Openers(unittest.TestCase):
    def test_french_opener_with_swiss_footer(self):
        d = leads.draft(board("fr"), leads.load_openers("fr"), "garage-test")
        self.assertEqual(d["gap"], "no-diag")
        self.assertIn("diagnostic électronique", d["body"])
        self.assertIn("non merci", d["body"])
        self.assertIn("Rue Exemple 1, 1950 Sion", d["body"])
        self.assertEqual(d["missing"], [])

    def test_german_opener(self):
        d = leads.draft(board("de"), leads.load_openers("de"), "garage-test", lang="de")
        self.assertIn("Freundliche Grüsse", d["body"])
        self.assertIn("nein danke", d["body"])

    def test_every_local_opener_formats(self):
        for lang in ("fr", "de"):
            for key, t in leads.load_openers(lang).items():
                t["body"].format(first="X", company="Y", short="Y", offer="Z", me="M")
                t["subject"].format(first="X", company="Y", short="Y", offer="Z", me="M")

    def test_short_name_drops_swiss_suffix(self):
        self.assertEqual(leads.short_name("Garage du Rhône SA"), "Garage du Rhône")


class Safety(unittest.TestCase):
    def test_blocked_network_is_not_no_site(self):
        def blocked(url, timeout=15):
            raise leads.urllib.error.URLError("Tunnel connection failed: 403 Forbidden (agent proxy)")
        real, leads.fetch = leads.fetch, blocked
        try:
            r = leads.audit("https://garage-test.example", "Garage")
        finally:
            leads.fetch = real
        self.assertEqual(r["gaps"], [])
        self.assertTrue(r["unchecked"])

    def test_lead_without_contact_name(self):
        data = P.empty({"name": "T", "company": "ECL", "address": "A"})
        ranked = [{"name": "Garage du Rhône SA", "who": "", "website": "https://g.example", "email": "info@g.example",
                   "score": 3, "why": "x", "gaps": ["no-diag"]}]
        added, skipped = leads.add_leads(data, ranked, 5, 0, P.today_arg("2026-11-30"))
        self.assertEqual(added, ["garage-du-rhone-sa-contact"])
        self.assertEqual(P.validate(data)[0], [])


if __name__ == "__main__":
    unittest.main()
