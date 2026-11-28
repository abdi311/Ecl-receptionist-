"""ECL configuration: French, German and Italian times, 24-hour clock."""
import datetime
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slots  # noqa: E402

TODAY = datetime.date(2026, 11, 30)  # a Monday
DT = datetime.datetime


class LocalTimes(unittest.TestCase):
    def test_local_replies(self):
        cases = {
            "Bonjour, jeudi à 14h me va.": DT(2026, 12, 3, 14, 0),
            "Mardi 9h30, c'est bon pour nous.": DT(2026, 12, 1, 9, 30),
            "Donnerstag um 14 Uhr passt.": DT(2026, 12, 3, 14, 0),
            "Freitag 16:45 geht gut.": DT(2026, 12, 4, 16, 45),
            "Giovedì alle 15:00 va bene.": DT(2026, 12, 3, 15, 0),
            "Demain à 10h.": DT(2026, 12, 1, 10, 0),
            "Morgen um 8 Uhr.": DT(2026, 12, 1, 8, 0),
            "Le 3 décembre à 11h.": DT(2026, 12, 3, 11, 0),
            "Am 4. Dezember um 13 Uhr.": DT(2026, 12, 4, 13, 0),
            "Jeudi à midi.": DT(2026, 12, 3, 12, 0),
        }
        for text, want in cases.items():
            self.assertEqual(slots.parse_when(text, TODAY), want, text)

    def test_no_clear_time_stays_none(self):
        for text in ("Jeudi, ça me va.", "Rappelez-moi la semaine prochaine.", "Am Morgen passt es."):
            self.assertIsNone(slots.parse_when(text, TODAY), text)

    def test_english_still_works(self):
        self.assertEqual(slots.parse_when("Thursday at 2:30 works", TODAY), DT(2026, 12, 3, 14, 30))


if __name__ == "__main__":
    unittest.main()
