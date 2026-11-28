"""ECL configuration: refusals in French, German and Italian, Italian approvals, accented ids."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deals as P  # noqa: E402


class Refusals(unittest.TestCase):
    def test_no_in_every_local_language_stops(self):
        for text in ("Merci, mais nous ne sommes pas intéressés.", "Non merci.", "Ça ne nous intéresse pas.",
                     "Kein Interesse, danke.", "Nein danke", "Wir haben kein Bedarf.", "Non siamo interessati.",
                     "No grazie", "Pas besoin pour le moment."):
            self.assertTrue(P.NO_RE.search(text), text)

    def test_unsubscribe_in_every_local_language(self):
        for text in ("Merci de ne plus nous contacter.", "Désinscrivez-moi svp", "Retirez-moi de votre liste.",
                     "Bitte nicht mehr kontaktieren.", "Keine weiteren E-Mails bitte.", "Bitte abmelden.",
                     "Non ci scriva più.", "Cancellatemi dalla lista.", "STOP"):
            self.assertTrue(P.UNSUB_RE.search(text), text)

    def test_a_normal_reply_is_not_a_no(self):
        for text in ("Bonjour, jeudi à 14h me va.", "Donnerstag um 14 Uhr passt.", "Volentieri, chiamatemi domani."):
            self.assertFalse(P.NO_RE.search(text), text)


class Approvals(unittest.TestCase):
    def test_italian_yes(self):
        for yes in ("sì", "si", "Sì, invialo", "yes"):
            self.assertTrue(P.parse_yes(yes)[0], yes)

    def test_italian_conditions_and_batches_refused(self):
        for bad in ("sì a tutti", "sì, ma cambia l'oggetto", "si, domani", "ok", "va bene", "sì?", "invia tutte"):
            self.assertFalse(P.parse_yes(bad)[0], bad)


class Ids(unittest.TestCase):
    def test_accented_company_names_make_valid_ids(self):
        self.assertEqual(P.slug("Garage du Rhône SA"), "garage-du-rhone-sa")
        self.assertEqual(P.slug("Carrosserie Müller & Söhne"), "carrosserie-muller-sohne")
        self.assertRegex(P.slug("Garage de l'Avenir Sàrl"), P.ID_RE)


class Currency(unittest.TestCase):
    def test_swiss_francs(self):
        try:
            P.CURRENCY = "CHF"
            self.assertEqual(P.money(12500), "CHF 12'500")
        finally:
            P.CURRENCY = "$"
        self.assertEqual(P.money(2500), "$2,500")


if __name__ == "__main__":
    unittest.main()
