import unittest
from app import analiziraj_kozu, testiraj_sistem, testiraj_neispravan_unos, napravi_test

class SkinExpertTests(unittest.TestCase):
    def test_masna_koza_aktivira_pravilo(self):
        p = napravi_test("Test", "Masna")
        r = analiziraj_kozu(p)
        self.assertIn("Pravilo 1 - Masna koza", r["aktivirana_pravila"])

    def test_spf_se_preporucuje_svakome(self):
        for tip in ("Masna", "Suva", "Mesovita", "Normalna"):
            p = napravi_test("Test", tip)
            r = analiziraj_kozu(p)
            self.assertIn("Pravilo 9 - Zastita od sunca", r["aktivirana_pravila"])

    def test_akne_dodaju_vecernji_korak(self):
        p = napravi_test("Test", "Masna", a=True)
        r = analiziraj_kozu(p)
        self.assertTrue(any("aknama" in x for x in r["vecernja_rutina"]))

    def test_neispravan_tip_koze(self):
        p = napravi_test("Test", "Nepoznat")
        with self.assertRaises(ValueError):
            analiziraj_kozu(p)

    def test_nedostaju_podaci(self):
        with self.assertRaises(ValueError):
            analiziraj_kozu({"tip_koze":"Masna"})

    def test_svi_scenariji_prolaze(self):
        rezultati = testiraj_sistem()
        self.assertEqual(len(rezultati), 15)
        self.assertTrue((rezultati["Provera pravila"] == "Prosao").all())

    def test_granicni_test(self):
        self.assertTrue(testiraj_neispravan_unos())

if __name__ == "__main__":
    unittest.main()
