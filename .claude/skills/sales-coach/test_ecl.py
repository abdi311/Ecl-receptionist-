"""ECL configuration: objections heard on French and German calls."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coach  # noqa: E402


class LocalObjections(unittest.TestCase):
    def test_french(self):
        lib = coach.load_objections("fr")
        self.assertEqual(set(lib), set(coach.load_objections("en")))
        for text, key in (("Honnêtement, c'est trop cher pour nous.", "price"),
                          ("Ce n'est pas le bon moment, on est débordés.", "timing"),
                          ("Je vais y réfléchir.", "think"),
                          ("On travaille déjà avec un partenaire.", "incumbent"),
                          ("Envoyez-moi de la documentation.", "send_info")):
            self.assertEqual(coach.detect(text, lib), key, text)

    def test_german(self):
        lib = coach.load_objections("de")
        for text, key in (("Das ist zu teuer.", "price"), ("Ich muss es mir noch überlegen.", "think"),
                          ("Wir haben schon einen Partner.", "incumbent")):
            self.assertEqual(coach.detect(text, lib), key, text)

    def test_french_card_uses_offer(self):
        card = coach.coach_line("Garage", "C'est trop cher.", "Hadi", coach.load_objections("fr"),
                                {"value_line": "VALEUR.", "plan_b": "PLAN B"})
        self.assertIn("VALEUR.", card["say"])
        self.assertIn("PLAN B", card["say"])

    def test_french_buying_signal(self):
        card = coach.coach_line("Garage", "On commence quand ?", "Hadi", coach.load_objections("fr"), {})
        self.assertEqual(card["kind"], "buying")


if __name__ == "__main__":
    unittest.main()
