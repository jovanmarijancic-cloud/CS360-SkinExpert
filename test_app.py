import unittest
from app import analiziraj_kozu, napravi_test, BAZA_PRAVILA, testiraj_sistem

class SkinExpertTests(unittest.TestCase):
    def run_case(self, **kwargs):
        p = napravi_test("test", **kwargs)
        p.pop("ime")
        return analiziraj_kozu(p)

    def test_at_least_25_rules(self):
        self.assertGreaterEqual(len(BAZA_PRAVILA), 25)

    def test_spf_rule_always_active(self):
        for tip in ["Masna", "Suva", "Mešovita", "Normalna", "Nisam siguran"]:
            r = self.run_case(tip=tip)
            self.assertTrue(any(x.startswith("R10") for x in r["aktivirana_pravila"]))

    def test_allergy_fragrance(self):
        r = self.run_case(alergije=["Mirisi/parfemi"])
        self.assertTrue(any(x.startswith("R18") for x in r["aktivirana_pravila"]))

    def test_allergy_lanolin(self):
        r = self.run_case(alergije=["Lanolin"])
        self.assertTrue(any(x.startswith("R19") for x in r["aktivirana_pravila"]))

    def test_unknown_type_and_unknown_allergy(self):
        r = self.run_case(tip="Nisam siguran", nepoznate=True)
        self.assertTrue(any("Nema specifične preporuke" in x for x in r["preporuke"]))

    def test_sensitive_and_peeling_conflict(self):
        r = self.run_case(o=True, proizvodi=["Piling"])
        self.assertTrue(any(x.startswith("R23") for x in r["aktivirana_pravila"]))

    def test_redness_and_peeling_conflict(self):
        r = self.run_case(c=True, proizvodi=["Piling"])
        self.assertTrue(any(x.startswith("R24") for x in r["aktivirana_pravila"]))

    def test_high_sun_exposure(self):
        r = self.run_case(sunce="Visoko")
        self.assertTrue(any(x.startswith("R11") for x in r["aktivirana_pravila"]))

    def test_existing_spf(self):
        r = self.run_case(proizvodi=["SPF"])
        self.assertTrue(any(x.startswith("R16") for x in r["aktivirana_pravila"]))

    def test_invalid_skin_type(self):
        p = napravi_test("bad", tip="Nepoznat")
        p.pop("ime")
        with self.assertRaises(ValueError):
            analiziraj_kozu(p)

    def test_missing_field(self):
        p = napravi_test("missing")
        p.pop("ime")
        p.pop("alergije")
        with self.assertRaises(ValueError):
            analiziraj_kozu(p)

    def test_invalid_sun_exposure(self):
        p = napravi_test("bad", sunce="Ekstremno")
        p.pop("ime")
        with self.assertRaises(ValueError):
            analiziraj_kozu(p)

    def test_invalid_allergy(self):
        p = napravi_test("bad", alergije=["Nepoznat alergen"])
        p.pop("ime")
        with self.assertRaises(ValueError):
            analiziraj_kozu(p)

    def test_invalid_boolean(self):
        p = napravi_test("bad")
        p.pop("ime")
        p["osetljiva"] = "da"
        with self.assertRaises(ValueError):
            analiziraj_kozu(p)

    def test_all_25_scenarios_return_results(self):
        df = testiraj_sistem()
        self.assertEqual(len(df), 25)
        self.assertTrue((df["Provera"] == "Prošao").all())

if __name__ == "__main__":
    unittest.main()
