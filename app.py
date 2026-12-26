import time
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="SkinExpert - Ekspertski sistem",
    page_icon="🧴",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background-color:#f7f4f1;color:#211816!important}
.stApp p,.stApp span,.stApp label,.stApp li,.stMarkdown,
[data-testid="stMarkdownContainer"],[data-testid="stWidgetLabel"] {color:#211816}
h1,h2,h3,h4 {color:#241513!important;font-weight:700!important}
.glavni-naslov {color:#492522!important;font-size:38px;font-weight:800;text-align:center}
.podnaslov {color:#382b29!important;text-align:center;font-size:17px;margin-bottom:25px}
div[data-testid="stMetric"],div[data-testid="stExpander"] {background:#fff;border:1px solid #ded4d0;border-radius:12px;padding:10px}
.stButton>button {background:#855b58;color:white!important;border-radius:9px;font-weight:700}
.stButton>button:hover {background:#68413f;color:white!important}
section[data-testid="stSidebar"] {background:#eee5e1}
section[data-testid="stSidebar"] * {color:#211816!important}
</style>
""", unsafe_allow_html=True)


# ============================================================
# BAZA ZNANJA: dokumentovana IF-THEN pravila ekspertskog sistema
# Prioritet 100 = bezbednosno pravilo; 10-60 = preporuke.
# ============================================================

BAZA_PRAVILA = [
    {
        "id": "R01",
        "naziv": "Nepoznat tip kože",
        "prioritet": 95,
        "kategorija": "oprez",
        "uslov": lambda p: p["tip_koze"] == "Nisam siguran",
        "preporuka": "Ne zaključuj o tipu kože; zadrži samo jednostavnu, neutralnu rutinu.",
        "razlog": "Nedostaje pouzdana informacija o tipu kože."
    },
    {
        "id": "R02",
        "naziv": "Masna koža",
        "prioritet": 40,
        "kategorija": "hidratacija",
        "uslov": lambda p: p["tip_koze"] == "Masna",
        "preporuka": "Prednost daj laganoj hidratantnoj kremi i nekomedogenim formulama.",
        "razlog": "Kod masne kože laganije teksture nekim osobama više odgovaraju."
    },
    {
        "id": "R03",
        "naziv": "Suva koža",
        "prioritet": 40,
        "kategorija": "hidratacija",
        "uslov": lambda p: p["tip_koze"] == "Suva",
        "preporuka": "Razmotri bogatiju hidratantnu kremu sa humektansima poput glicerina.",
        "razlog": "Suvoj koži može prijati dodatna hidratacija."
    },
    {
        "id": "R04",
        "naziv": "Mešovita koža",
        "prioritet": 40,
        "kategorija": "hidratacija",
        "uslov": lambda p: p["tip_koze"] == "Mešovita",
        "preporuka": "Koristi laganu hidrataciju, a količinu prilagodi različitim regijama lica.",
        "razlog": "Mešovita koža može imati masnije i suvlje delove."
    },
    {
        "id": "R05",
        "naziv": "Normalna koža",
        "prioritet": 35,
        "kategorija": "hidratacija",
        "uslov": lambda p: p["tip_koze"] == "Normalna",
        "preporuka": "Održavaj jednostavnu rutinu blagim čišćenjem i hidratacijom.",
        "razlog": "Osnovna rutina može pomoći u održavanju udobnosti kože."
    },
    {
        "id": "R06",
        "naziv": "Osetljiva koža",
        "prioritet": 70,
        "kategorija": "bezbednost",
        "uslov": lambda p: p["osetljiva"] is True,
        "preporuka": "Biraj blage proizvode bez dodatih mirisa i uvodi ih postepeno.",
        "razlog": "Kod osetljive kože mirisi i naglo uvođenje proizvoda mogu izazvati nelagodnost."
    },
    {
        "id": "R07",
        "naziv": "Koža sklona aknama",
        "prioritet": 45,
        "kategorija": "čišćenje",
        "uslov": lambda p: p["akne"] is True,
        "preporuka": "Biraj blago sredstvo za čišćenje i nekomedogene proizvode.",
        "razlog": "Nekomедogene formule su namenjene smanjenju rizika od zapušavanja pora."
    },
    {
        "id": "R08",
        "naziv": "Crvenilo",
        "prioritet": 75,
        "kategorija": "bezbednost",
        "uslov": lambda p: p["crvenilo"] is True,
        "preporuka": "Privremeno pojednostavi rutinu i izbegavaj grube pilinge i jake mirise.",
        "razlog": "Jednostavnija rutina može smanjiti dodatno iritiranje."
    },
    {
        "id": "R09",
        "naziv": "Osećaj zatezanja",
        "prioritet": 45,
        "kategorija": "hidratacija",
        "uslov": lambda p: p["zatezanje"] is True,
        "preporuka": "Razmotri hidratantnu kremu i izbegavaj prečesto pranje.",
        "razlog": "Zatezanje može biti povezano sa suvoćom ili narušenom udobnošću kože."
    },
    {
        "id": "R10",
        "naziv": "Svakodnevni SPF",
        "prioritet": 80,
        "kategorija": "zaštita",
        "uslov": lambda p: True,
        "preporuka": "U jutarnju rutinu uključi širokospektralnu zaštitu SPF 30 ili više.",
        "razlog": "Zaštita od UV zračenja je deo osnovne dnevne nege."
    },
    {
        "id": "R11",
        "naziv": "Visoko izlaganje suncu",
        "prioritet": 85,
        "kategorija": "zaštita",
        "uslov": lambda p: p["izlaganje_suncu"] == "Visoko",
        "preporuka": "Posebno obrati pažnju na redovno obnavljanje SPF zaštite prema uputstvu proizvoda.",
        "razlog": "Duže boravljenje napolju povećava značaj dosledne zaštite."
    },
    {
        "id": "R12",
        "naziv": "Umereno izlaganje suncu",
        "prioritet": 55,
        "kategorija": "zaštita",
        "uslov": lambda p: p["izlaganje_suncu"] == "Umereno",
        "preporuka": "Koristi SPF tokom dnevnih aktivnosti i prati uputstvo proizvoda.",
        "razlog": "I povremeno izlaganje suncu zahteva osnovnu zaštitu."
    },
    {
        "id": "R13",
        "naziv": "Nisko izlaganje suncu",
        "prioritet": 30,
        "kategorija": "zaštita",
        "uslov": lambda p: p["izlaganje_suncu"] == "Nisko",
        "preporuka": "Zadrži SPF kao deo jutarnje rutine kada je koža izložena dnevnom svetlu.",
        "razlog": "Niska izloženost ne znači da zaštitu treba potpuno izostaviti."
    },
    {
        "id": "R14",
        "naziv": "Već koristi sredstvo za čišćenje",
        "prioritet": 30,
        "kategorija": "proizvodi",
        "uslov": lambda p: "Sredstvo za čišćenje" in p["postojeci_proizvodi"],
        "preporuka": "Ne uvodi drugo sredstvo za čišćenje bez potrebe; proceni podnošljivost postojećeg.",
        "razlog": "Izbegava se nepotrebno dupliranje iste kategorije."
    },
    {
        "id": "R15",
        "naziv": "Već koristi hidratantnu kremu",
        "prioritet": 30,
        "kategorija": "proizvodi",
        "uslov": lambda p: "Hidratantna krema" in p["postojeci_proizvodi"],
        "preporuka": "Zadrži postojeću hidratantnu kremu ako ti odgovara i ne izaziva reakcije.",
        "razlog": "Nema potrebe menjati proizvod koji se dobro podnosi."
    },
    {
        "id": "R16",
        "naziv": "Već koristi SPF",
        "prioritet": 60,
        "kategorija": "proizvodi",
        "uslov": lambda p: "SPF" in p["postojeci_proizvodi"] or p["koristi_spf"],
        "preporuka": "Nastavi sa postojećim SPF proizvodom ako je odgovarajući i koristi ga prema deklaraciji.",
        "razlog": "Sistem uzima u obzir postojeću naviku i proizvode."
    },
    {
        "id": "R17",
        "naziv": "Već koristi piling",
        "prioritet": 65,
        "kategorija": "oprez",
        "uslov": lambda p: "Piling" in p["postojeci_proizvodi"],
        "preporuka": "Nemoj automatski dodavati još piling proizvoda; izbegavaj preterivanje.",
        "razlog": "Prečesto ili kombinovano eksfoliranje može doprineti iritaciji."
    },
    {
        "id": "R18",
        "naziv": "Poznata alergija na mirise",
        "prioritet": 100,
        "kategorija": "alergija",
        "uslov": lambda p: "Mirisi/parfemi" in p["alergije"],
        "preporuka": "Izbegavaj proizvode koji sadrže mirise/parfeme.",
        "razlog": "Poznata alergija ima prednost nad svim preporukama proizvoda."
    },
    {
        "id": "R19",
        "naziv": "Poznata alergija na lanolin",
        "prioritet": 100,
        "kategorija": "alergija",
        "uslov": lambda p: "Lanolin" in p["alergije"],
        "preporuka": "Izbegavaj proizvode sa lanolinom i proveravaj deklaraciju.",
        "razlog": "Poznata alergija ima prednost nad opštom preporukom hidratacije."
    },
    {
        "id": "R20",
        "naziv": "Poznata alergija na aloe veru",
        "prioritet": 100,
        "kategorija": "alergija",
        "uslov": lambda p: "Aloe vera" in p["alergije"],
        "preporuka": "Izbegavaj proizvode koji sadrže aloe veru.",
        "razlog": "Poznata alergija ima prednost nad opštom preporukom umirujuće nege."
    },
    {
        "id": "R21",
        "naziv": "Poznata alergija na salicilnu kiselinu",
        "prioritet": 100,
        "kategorija": "alergija",
        "uslov": lambda p: "Salicilna kiselina" in p["alergije"],
        "preporuka": "Izbegavaj proizvode sa salicilnom kiselinom.",
        "razlog": "Ne preporučuje se sastojak na koji je prijavljena alergija."
    },
    {
        "id": "R22",
        "naziv": "Poznata alergija na određene sastojke",
        "prioritet": 100,
        "kategorija": "alergija",
        "uslov": lambda p: "Drugo/nisam siguran" in p["alergije"],
        "preporuka": "Ne predlaži nove aktivne sastojke dok korisnik ne proveri tačan alergen i deklaracije.",
        "razlog": "Nedovoljno precizna informacija o alergiji zahteva oprez."
    },
    {
        "id": "R23",
        "naziv": "Osetljiva koža i piling",
        "prioritet": 95,
        "kategorija": "konflikt",
        "uslov": lambda p: p["osetljiva"] and "Piling" in p["postojeci_proizvodi"],
        "preporuka": "Ne dodaj nove piling proizvode; postojeći koristi samo ako ga dobro podnosiš i prema deklaraciji.",
        "razlog": "Bezbednosno pravilo ima prednost nad preporukom dodatne eksfolijacije."
    },
    {
        "id": "R24",
        "naziv": "Crvenilo i piling",
        "prioritet": 95,
        "kategorija": "konflikt",
        "uslov": lambda p: p["crvenilo"] and "Piling" in p["postojeci_proizvodi"],
        "preporuka": "Pauziraj razmatranje dodatnih piling proizvoda dok se crvenilo ne smiri; kod trajnih tegoba obrati se stručnjaku.",
        "razlog": "Sistem daje prednost oprezu kada su prisutni crvenilo i piling."
    },
    {
        "id": "R25",
        "naziv": "Nema dodatnih simptoma",
        "prioritet": 20,
        "kategorija": "rutina",
        "uslov": lambda p: not any([
            p["osetljiva"], p["akne"], p["crvenilo"], p["zatezanje"]
        ]),
        "preporuka": "Zadrži jednostavnu rutinu: čišćenje, hidratacija i dnevna zaštita.",
        "razlog": "Nisu prijavljene dodatne potrebe koje bi zahtevale složeniju rutinu."
    },
    {
        "id": "R26",
        "naziv": "Nedovoljno informacija o alergijama",
        "prioritet": 90,
        "kategorija": "oprez",
        "uslov": lambda p: p["alergije_nepoznate"],
        "preporuka": "Pre uvođenja novog proizvoda proveri sastav i testiraj ga oprezno; ne pretpostavljaj da je bez alergena.",
        "razlog": "Korisnik nije siguran u podatke o alergijama."
    },
    {
        "id": "R27",
        "naziv": "Nema poznatih alergija",
        "prioritet": 15,
        "kategorija": "oprez",
        "uslov": lambda p: not p["alergije"] and not p["alergije_nepoznate"],
        "preporuka": "I dalje proveravaj deklaraciju svakog proizvoda i obrati pažnju na neželjenu reakciju.",
        "razlog": "Nepostojanje poznate alergije nije garancija da reakcija nije moguća."
    },
    {
        "id": "R28",
        "naziv": "Nema pogodnog predloga zbog nepoznatih podataka",
        "prioritet": 98,
        "kategorija": "oprez",
        "uslov": lambda p: p["tip_koze"] == "Nisam siguran" and p["alergije_nepoznate"],
        "preporuka": "Sistem ne daje specifičnu preporuku proizvoda dok se ne razjasne tip kože i alergije.",
        "razlog": "Kombinacija nedovoljnih podataka ne omogućava dovoljno pouzdanu personalizaciju."
    }
]


OBAVEZNA_POLJA = {
    "tip_koze", "osetljiva", "akne", "crvenilo", "zatezanje",
    "koristi_spf", "izlaganje_suncu", "alergije",
    "alergije_nepoznate", "postojeci_proizvodi"
}

DOZVOLJENI_TIPOVI = {
    "Masna", "Suva", "Mešovita", "Normalna", "Nisam siguran"
}

DOZVOLJENO_IZLAGANJE = {
    "Nisko", "Umereno", "Visoko", "Nisam siguran"
}

DOZVOLJENE_ALERGIJE = {
    "Mirisi/parfemi", "Lanolin", "Aloe vera",
    "Salicilna kiselina", "Drugo/nisam siguran"
}

DOZVOLJENI_PROIZVODI = {
    "Sredstvo za čišćenje", "Hidratantna krema",
    "SPF", "Piling", "Serum", "Nijedan"
}


def validiraj_podatke(p):
    if not isinstance(p, dict):
        raise ValueError("Podaci moraju biti uneti u obliku rečnika.")

    nedostaju = OBAVEZNA_POLJA - set(p)

    if nedostaju:
        raise ValueError("Nedostaju polja: " + ", ".join(sorted(nedostaju)))

    if p["tip_koze"] not in DOZVOLJENI_TIPOVI:
        raise ValueError("Nepoznat tip kože.")

    if p["izlaganje_suncu"] not in DOZVOLJENO_IZLAGANJE:
        raise ValueError("Nepoznat nivo izlaganja suncu.")

    for polje in [
        "osetljiva", "akne", "crvenilo",
        "zatezanje", "koristi_spf", "alergije_nepoznate"
    ]:
        if not isinstance(p[polje], bool):
            raise ValueError(f"Polje {polje} mora biti True ili False.")

    if (
        not isinstance(p["alergije"], (list, set))
        or not set(p["alergije"]).issubset(DOZVOLJENE_ALERGIJE)
    ):
        raise ValueError("Lista alergija sadrži nedozvoljenu vrednost.")

    if (
        not isinstance(p["postojeci_proizvodi"], (list, set))
        or not set(p["postojeci_proizvodi"]).issubset(DOZVOLJENI_PROIZVODI)
    ):
        raise ValueError("Lista postojećih proizvoda sadrži nedozvoljenu vrednost.")


def analiziraj_kozu(p):
    """Forward Chaining: pravila se proveravaju nad činjenicama; sukobi se rešavaju prioritetom."""

    validiraj_podatke(p)

    aktivirana = [
        r for r in BAZA_PRAVILA
        if r["uslov"](p)
    ]

    aktivirana.sort(
        key=lambda r: (-r["prioritet"], r["id"])
    )

    alergijska = [
        r for r in aktivirana
        if r["kategorija"] == "alergija"
    ]

    upozorenja = [
        r["preporuka"]
        for r in aktivirana
        if r["kategorija"] in {"alergija", "konflikt", "oprez"}
    ]

    preporuke = []

    if p["tip_koze"] == "Nisam siguran" and p["alergije_nepoznate"]:
        preporuke.append(
            "Nema specifične preporuke: prvo razjasni tip kože i podatke o alergijama."
        )
    else:
        for r in aktivirana:
            if r["kategorija"] not in {"alergija", "konflikt", "oprez"}:
                preporuke.append(r["preporuka"])

        preporuke.extend(
            r["preporuka"] for r in alergijska
        )

    preporuke = list(dict.fromkeys(preporuke))

    razlozi = [
        r["razlog"] for r in aktivirana
    ]

    jutarnja = [
        "1. Blago čišćenje lica, ako je potrebno.",
        "2. Hidratantna krema koja odgovara koži.",
        "3. Širokospektralni SPF 30 ili više."
    ]

    vecernja = [
        "1. Uklanjanje SPF-a/nečistoća blagim sredstvom za čišćenje.",
        "2. Hidratantna krema koja odgovara koži."
    ]

    if p["osetljiva"] or p["crvenilo"]:
        vecernja.append(
            "3. Izbegavaj nove aktivne sastojke i grube pilinge."
        )

    if (
        "Piling" in p["postojeci_proizvodi"]
        and (p["osetljiva"] or p["crvenilo"])
    ):
        vecernja.append(
            "4. Ne dodaj piling; preispitaj postojeći proizvod ako izaziva nelagodnost."
        )

    if p["izlaganje_suncu"] == "Visoko":
        jutarnja.append(
            "4. Obnavljaj SPF prema deklaraciji, naročito tokom boravka napolju."
        )

    if p["tip_koze"] == "Nisam siguran":
        upozorenja.append(
            "Tip kože nije poznat: prikazana je samo neutralna osnovna rutina."
        )

    if p["alergije_nepoznate"]:
        upozorenja.append(
            "Alergije nisu razjašnjene: proveri sastav pre upotrebe novog proizvoda."
        )

    if p["izlaganje_suncu"] == "Nisam siguran":
        upozorenja.append(
            "Nivo izlaganja suncu nije poznat; SPF je zadržan kao opšta preporuka."
        )

    return {
        "preporuke": preporuke,
        "razlozi": razlozi,
        "aktivirana_pravila": [
            r["id"] + " - " + r["naziv"]
            for r in aktivirana
        ],
        "jutarnja_rutina": jutarnja,
        "vecernja_rutina": vecernja,
        "upozorenja": list(dict.fromkeys(upozorenja)),
        "broj_aktiviranih": len(aktivirana),
        "primenjeni_prioriteti": [
            r["prioritet"] for r in aktivirana
        ]
    }


def napravi_test(
    ime,
    tip="Normalna",
    o=False,
    a=False,
    c=False,
    z=False,
    spf=False,
    sunce="Umereno",
    alergije=None,
    nepoznate=False,
    proizvodi=None
):
    return {
        "ime": ime,
        "tip_koze": tip,
        "osetljiva": o,
        "akne": a,
        "crvenilo": c,
        "zatezanje": z,
        "koristi_spf": spf,
        "izlaganje_suncu": sunce,
        "alergije": alergije or [],
        "alergije_nepoznate": nepoznate,
        "postojeci_proizvodi": proizvodi or []
    }


TESTNI_KORISNICI = [
    napravi_test("01 Masna koža", "Masna"),
    napravi_test("02 Suva koža", "Suva"),
    napravi_test("03 Mešovita koža", "Mešovita"),
    napravi_test("04 Normalna koža", "Normalna"),
    napravi_test("05 Osetljiva koža", o=True),
    napravi_test("06 Akne", "Masna", a=True),
    napravi_test("07 Crvenilo", "Suva", c=True),
    napravi_test("08 Zatezanje", "Suva", z=True),
    napravi_test("09 Više simptoma", "Masna", o=True, a=True, c=True, z=True),
    napravi_test("10 Bez dodatnih simptoma"),
    napravi_test("11 Osetljiva i akne", "Mešovita", o=True, a=True),
    napravi_test("12 Crvenilo i zatezanje", c=True, z=True),
    napravi_test("13 Svi simptomi", "Suva", o=True, a=True, c=True, z=True, spf=True),
    napravi_test("14 Masna i osetljiva", "Masna", o=True),
    napravi_test("15 Mešovita, akne i crvenilo", "Mešovita", a=True, c=True),
    napravi_test("16 Alergija na parfeme", alergije=["Mirisi/parfemi"]),
    napravi_test("17 Alergija na lanolin", "Suva", alergije=["Lanolin"]),
    napravi_test("18 Alergija na aloe", "Normalna", alergije=["Aloe vera"]),
    napravi_test("19 Alergija na salicilnu", "Masna", a=True, alergije=["Salicilna kiselina"]),
    napravi_test("20 Visoko izlaganje suncu", sunce="Visoko"),
    napravi_test("21 Piling i osetljiva koža", o=True, proizvodi=["Piling"]),
    napravi_test("22 Crvenilo i piling", c=True, proizvodi=["Piling"]),
    napravi_test("23 Nepoznat tip kože", "Nisam siguran"),
    napravi_test("24 Nepoznate alergije", "Normalna", nepoznate=True),
    napravi_test("25 Nepoznat tip i alergije", "Nisam siguran", nepoznate=True),
    napravi_test("26 Nisko izlaganje suncu", sunce="Nisko"),
    napravi_test(
        "27 Više postojećih proizvoda",
        spf=True,
        proizvodi=["Sredstvo za čišćenje", "Hidratantna krema", "SPF", "Piling"]
    ),
    napravi_test("28 Neprecizno navedena alergija", alergije=["Drugo/nisam siguran"])
]


def testiraj_sistem():

    # Očekivana pravila su unapred definisana za svaki scenario.
    # Sistem se proverava poređenjem očekivanih i stvarno aktiviranih pravila.

    OCEKIVANA_PRAVILA = {
        "01 Masna koža": {"R02", "R10", "R12", "R25", "R27"},
        "02 Suva koža": {"R03", "R10", "R12", "R25", "R27"},
        "03 Mešovita koža": {"R04", "R10", "R12", "R25", "R27"},
        "04 Normalna koža": {"R05", "R10", "R12", "R25", "R27"},
        "05 Osetljiva koža": {"R05", "R06", "R10", "R12", "R27"},
        "06 Akne": {"R02", "R07", "R10", "R12", "R27"},
        "07 Crvenilo": {"R03", "R08", "R10", "R12", "R27"},
        "08 Zatezanje": {"R03", "R09", "R10", "R12", "R27"},
        "09 Više simptoma": {"R02", "R06", "R07", "R08", "R09", "R10", "R12", "R27"},
        "10 Bez dodatnih simptoma": {"R05", "R10", "R12", "R25", "R27"},
        "11 Osetljiva i akne": {"R04", "R06", "R07", "R10", "R12", "R27"},
        "12 Crvenilo i zatezanje": {"R05", "R08", "R09", "R10", "R12", "R27"},
        "13 Svi simptomi": {"R03", "R06", "R07", "R08", "R09", "R10", "R12", "R16", "R27"},
        "14 Masna i osetljiva": {"R02", "R06", "R10", "R12", "R27"},
        "15 Mešovita, akne i crvenilo": {"R04", "R07", "R08", "R10", "R12", "R27"},
        "16 Alergija na parfeme": {"R05", "R10", "R12", "R18", "R25"},
        "17 Alergija na lanolin": {"R03", "R10", "R12", "R19", "R25"},
        "18 Alergija na aloe": {"R05", "R10", "R12", "R20", "R25"},
        "19 Alergija na salicilnu": {"R02", "R07", "R10", "R12", "R21"},
        "20 Visoko izlaganje suncu": {"R05", "R10", "R11", "R25", "R27"},
        "21 Piling i osetljiva koža": {"R05", "R06", "R10", "R12", "R17", "R23", "R27"},
        "22 Crvenilo i piling": {"R05", "R08", "R10", "R12", "R17", "R24", "R27"},
        "23 Nepoznat tip kože": {"R01", "R10", "R12", "R25", "R27"},
        "24 Nepoznate alergije": {"R05", "R10", "R12", "R25", "R26"},
        "25 Nepoznat tip i alergije": {"R01", "R10", "R12", "R25", "R26", "R28"},
        "26 Nisko izlaganje suncu": {"R05", "R10", "R13", "R25", "R27"},
        "27 Više postojećih proizvoda": {"R05", "R10", "R12", "R14", "R15", "R16", "R17", "R25", "R27"},
        "28 Neprecizno navedena alergija": {"R05", "R10", "R12", "R22", "R25"}
    }

    redovi = []

    for korisnik in TESTNI_KORISNICI:
        p = {
            k: v for k, v in korisnik.items()
            if k != "ime"
        }

        start = time.perf_counter()
        rezultat = analiziraj_kozu(p)
        ms = (time.perf_counter() - start) * 1000

        ocekivana = OCEKIVANA_PRAVILA[korisnik["ime"]]

        dobijena = {
            pravilo.split(" - ")[0]
            for pravilo in rezultat["aktivirana_pravila"]
        }

        nedostaju = ocekivana - dobijena
        neocekivana = dobijena - ocekivana

        uspesan = (
            len(nedostaju) == 0
            and len(neocekivana) == 0
        )

        redovi.append({
            "Scenario": korisnik["ime"],
            "Očekivana pravila": ", ".join(sorted(ocekivana)),
            "Dobijena pravila": ", ".join(sorted(dobijena)),
            "Nedostajuća pravila": ", ".join(sorted(nedostaju)) or "-",
            "Neočekivana pravila": ", ".join(sorted(neocekivana)) or "-",
            "Broj aktiviranih": len(dobijena),
            "Provera": "Prošao" if uspesan else "Nije prošao",
            "Vreme (ms)": round(ms, 4)
        })

    return pd.DataFrame(redovi)


def evaluiraj_sistem():
    """Dodatne metrike: pokrivenost pravila, konzistentnost i poređenje prioriteta."""
    sva_aktivirana = set()
    redovi_poredjenja = []
    konzistentni = 0
    konfliktni = 0

    for korisnik in TESTNI_KORISNICI:
        p = {k: v for k, v in korisnik.items() if k != "ime"}
        rezultat = analiziraj_kozu(p)
        aktivna_imena = rezultat["aktivirana_pravila"]
        aktivni_id = [x.split(" - ")[0] for x in aktivna_imena]
        sva_aktivirana.update(aktivni_id)

        # Strategija A: redosled pravila u bazi znanja.
        redosled_baze = [r["id"] for r in BAZA_PRAVILA if r["id"] in aktivni_id]

        # Strategija B: ista aktivirana pravila, sortirana po opadajućem prioritetu.
        po_prioritetu = sorted(
            [r for r in BAZA_PRAVILA if r["id"] in aktivni_id],
            key=lambda r: (-r["prioritet"], r["id"])
        )
        redosled_prioriteta = [r["id"] for r in po_prioritetu]

        redovi_poredjenja.append({
            "Scenario": korisnik["ime"],
            "Redosled baze": ", ".join(redosled_baze),
            "Redosled po prioritetu": ", ".join(redosled_prioriteta),
            "Promenjen redosled": "Da" if redosled_baze != redosled_prioriteta else "Ne",
            "Najviši prioritet": po_prioritetu[0]["prioritet"] if po_prioritetu else "-"
        })

        # Ponovljena identična analiza mora dati identičan niz aktiviranih pravila.
        ponovljeni = []
        for _ in range(3):
            ponovljeni.append(analiziraj_kozu(p)["aktivirana_pravila"])
        if all(x == ponovljeni[0] for x in ponovljeni[1:]):
            konzistentni += 1

        if any(x in aktivni_id for x in ("R23", "R24")):
            konfliktni += 1

    df_testovi = testiraj_sistem()
    broj_uspesnih = int((df_testovi["Provera"] == "Prošao").sum())
    procenat = broj_uspesnih / len(df_testovi) * 100 if len(df_testovi) else 0
    pokrivenost = len(sva_aktivirana) / len(BAZA_PRAVILA) * 100

    return {
        "broj_scenarija": len(df_testovi),
        "uspesni": broj_uspesnih,
        "procenat_uspesnosti": round(procenat, 2),
        "aktivirana_pravila": len(sva_aktivirana),
        "ukupno_pravila": len(BAZA_PRAVILA),
        "pokrivenost": round(pokrivenost, 2),
        "konzistentni": konzistentni,
        "konfliktni": konfliktni,
        "poredjenje": pd.DataFrame(redovi_poredjenja)
    }


def testiraj_neispravan_unos():
    p = napravi_test("Neispravan", "Nepoznat")

    try:
        analiziraj_kozu({
            k: v for k, v in p.items()
            if k != "ime"
        })
    except ValueError:
        return True

    return False


# =============================== INTERFEJS ===============================

st.markdown(
    '<div class="glavni-naslov">🧴 SkinExpert</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="podnaslov">Ekspertski sistem za formiranje osnovne nege kože</div>',
    unsafe_allow_html=True
)

st.divider()

st.sidebar.title("🧴 SkinExpert")

stranica = st.sidebar.radio(
    "Izaberi stranicu:",
    [
        "Analiza kože",
        "Baza znanja",
        "Eksperimenti i rezultati",
        "O projektu"
    ]
)


if stranica == "Analiza kože":

    st.header("Analiza tipa kože")

    st.write(
        "Unesi podatke kako bi sistem formirao osnovnu, nemedicinsku rutinu."
    )

    leva, desna = st.columns(2)

    with leva:
        tip = st.selectbox(
            "Koji je tvoj tip kože?",
            ["Nisam siguran", "Masna", "Suva", "Mešovita", "Normalna"]
        )

        osetljiva = st.radio(
            "Da li imaš osetljivu kožu?",
            ["Ne", "Da"]
        )

        akne = st.radio(
            "Da li imaš kožu sklonu aknama?",
            ["Ne", "Da"]
        )

        crvenilo = st.radio(
            "Da li imaš crvenilo?",
            ["Ne", "Da"]
        )

        zatezanje = st.radio(
            "Da li osećaš zatezanje/suvoću?",
            ["Ne", "Da"]
        )

    with desna:
        sunce = st.selectbox(
            "Koliko si izložen/a suncu?",
            ["Nisam siguran", "Nisko", "Umereno", "Visoko"]
        )

        spf = st.radio(
            "Da li trenutno koristiš SPF?",
            ["Ne", "Da"]
        )

        alergije = st.multiselect(
            "Poznate alergije/sastojci koje izbegavaš:",
            sorted(DOZVOLJENE_ALERGIJE)
        )

        nepoznate = st.checkbox(
            "Nisam siguran/na da li imam alergije ili ne znam tačan sastojak"
        )

        proizvodi = st.multiselect(
            "Koje proizvode već koristiš?",
            sorted(DOZVOLJENI_PROIZVODI)
        )

    if st.button("Analiziraj moju kožu", use_container_width=True):

        podaci = {
            "tip_koze": tip,
            "osetljiva": osetljiva == "Da",
            "akne": akne == "Da",
            "crvenilo": crvenilo == "Da",
            "zatezanje": zatezanje == "Da",
            "koristi_spf": spf == "Da",
            "izlaganje_suncu": sunce,
            "alergije": alergije,
            "alergije_nepoznate": nepoznate,
            "postojeci_proizvodi": proizvodi
        }

        try:
            r = analiziraj_kozu(podaci)

            st.success("Analiza je završena.")

            c1, c2, c3 = st.columns(3)

            c1.metric("Tip kože", tip)
            c2.metric("Aktivirana pravila", r["broj_aktiviranih"])
            c3.metric("Poznate alergije", len(alergije))

            st.subheader("Preporuke")

            for i, x in enumerate(r["preporuke"], 1):
                st.markdown(f"**{i}. {x}**")

            if r["upozorenja"]:
                st.subheader("Upozorenja i ograničenja")

                for x in r["upozorenja"]:
                    st.warning(x)

            st.subheader("🌞 Jutarnja rutina")

            for x in r["jutarnja_rutina"]:
                st.write(x)

            st.subheader("🌙 Večernja rutina")

            for x in r["vecernja_rutina"]:
                st.write(x)

            st.subheader("Tok zaključivanja – aktivirana pravila")

            for x in r["aktivirana_pravila"]:
                st.write("✅ " + x)

            with st.expander("Objašnjenje zaključivanja"):

                for naziv, razlog in zip(
                    r["aktivirana_pravila"],
                    r["razlozi"]
                ):
                    st.markdown(f"**{naziv}** — {razlog}")

                st.write(
                    "Konflikti se rešavaju prioritetima: alergijska i "
                    "bezbednosna pravila imaju prednost nad opštim preporukama."
                )

            st.caption(
                "Edukativni sistem, nije medicinska dijagnoza niti terapija. "
                "Kod alergijske reakcije ili trajnih/ozbiljnih tegoba "
                "obrati se zdravstvenom stručnjaku."
            )

        except ValueError as e:
            st.error(str(e))


elif stranica == "Baza znanja":

    st.header("Baza znanja ekspertskog sistema")

    st.write(
        f"Baza sadrži {len(BAZA_PRAVILA)} IF-THEN pravila."
    )

    st.info(
        "IF predstavlja uslov, THEN predstavlja zaključak/preporuku. "
        "Pravila se proveravaju Forward Chaining metodom."
    )

    tabela = pd.DataFrame([
        {
            "ID": r["id"],
            "Pravilo": r["naziv"],
            "Prioritet": r["prioritet"],
            "Kategorija": r["kategorija"],
            "THEN – zaključak": r["preporuka"],
            "Obrazloženje": r["razlog"]
        }
        for r in BAZA_PRAVILA
    ])

    st.dataframe(
        tabela,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Činjenice koje sistem koristi")

    st.write(
        "Tip kože, osetljivost, akne, crvenilo, zatezanje, SPF navika, "
        "nivo izlaganja suncu, poznate alergije, nepoznate alergije "
        "i postojeće kategorije proizvoda."
    )

    st.subheader("Mehanizam zaključivanja i rešavanje konflikata")

    st.markdown("""
    1. Korisnik unosi činjenice.
    2. Forward Chaining prolazi kroz bazu i proverava uslove pravila.
    3. Pravila čiji su uslovi ispunjeni postaju aktivna.
    4. Aktivna pravila sortiraju se po prioritetu, od najvećeg ka najmanjem.
    5. Alergijska i bezbednosna pravila imaju prednost; sistem izbegava nebezbedne ili suprotstavljene preporuke.
    6. Ako nedostaju ključne informacije, prikazuje se neutralna rutina ili upozorenje umesto specifične preporuke.
    """)


elif stranica == "Eksperimenti i rezultati":

    st.header("Eksperimenti i rezultati")

    st.write(
        "Testiranje obuhvata 28 unapred definisanih scenarija, "
        "kombinacije činjenica, alergije i granične slučajeve."
    )

    df = testiraj_sistem()

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    uspesni = int(
        (df["Provera"] == "Prošao").sum()
    )

    neuspesni = len(df) - uspesni

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Uspešni testovi",
        f"{uspesni}/{len(df)}"
    )

    m2.metric(
        "Neuspešni testovi",
        neuspesni
    )

    m3.metric(
        "Prosečno vreme (ms)",
        round(float(df["Vreme (ms)"].mean()), 4)
    )

    if neuspesni == 0:
        st.success(
            "Svi definisani testovi prošli su proveru očekivanih pravila."
        )
    else:
        st.error(
            "Neki testovi nisu prošli; proveri nedostajuća i neočekivana pravila u tabeli."
        )

    st.subheader("Metrike evaluacije")

    evaluacija = evaluiraj_sistem()
    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Tačnost prema očekivanim pravilima", f"{evaluacija['procenat_uspesnosti']}%")
    e2.metric("Pokrivenost baze pravila", f"{evaluacija['aktivirana_pravila']}/{evaluacija['ukupno_pravila']}")
    e3.metric("Konzistentni scenariji", f"{evaluacija['konzistentni']}/{evaluacija['broj_scenarija']}")
    e4.metric("Konfliktni scenariji", evaluacija["konfliktni"])

    st.write(
        f"Sistem je aktivirao {evaluacija['aktivirana_pravila']} od "
        f"{evaluacija['ukupno_pravila']} pravila ({evaluacija['pokrivenost']}% pokrivenosti). "
        "Konzistentnost je proverena ponavljanjem svake identične analize tri puta."
    )

    st.subheader("Poređenje strategija rešavanja konflikata")
    st.write(
        "Obe strategije koriste isti Forward Chaining i aktiviraju ista pravila. "
        "Razlikuju se samo u redosledu prikaza: osnovni redosled baze ili opadajući prioritet. "
        "Prioritetna strategija prikazuje bezbednosna i alergijska pravila pre opštih preporuka."
    )
    st.dataframe(
        evaluacija["poredjenje"],
        use_container_width=True,
        hide_index=True
    )

    broj_promena = int((evaluacija["poredjenje"]["Promenjen redosled"] == "Da").sum())
    st.info(
        f"Sortiranje po prioritetu promenilo je redosled aktiviranih pravila "
        f"u {broj_promena} od {evaluacija['broj_scenarija']} scenarija. "
        "Broj aktiviranih pravila ostaje isti; menja se njihov redosled i prioritet prikaza."
    )

    st.subheader("Granični test")

    st.write(
        "Nepoznat tip kože mora biti odbijen kada je vrednost van dozvoljenog skupa."
    )

    st.success(
        "Granični test je prošao."
        if testiraj_neispravan_unos()
        else "Granični test nije prošao."
    )

    st.subheader("Broj aktiviranih pravila po scenariju")

    fig, ax = plt.subplots(figsize=(11, 4))

    ax.bar(
        df["Scenario"],
        df["Broj aktiviranih"]
    )

    ax.tick_params(
        axis="x",
        labelrotation=70
    )

    ax.set_ylabel("Broj aktiviranih pravila")
    ax.set_title("Aktivirana pravila po testnom scenariju")
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    st.download_button(
        "Preuzmi rezultate u CSV",
        df.to_csv(index=False).encode("utf-8-sig"),
        file_name="rezultati_testiranja.csv",
        mime="text/csv"
    )

    st.caption(
        "Rezultati proveravaju logičko ponašanje implementiranih pravila, "
        "ne medicinsku efikasnost preporuka."
    )


elif stranica == "O projektu":

    st.header("O projektu")

    st.markdown("""
    **Naziv:** Ekspertski sistem za formiranje osnovne nege kože

    **Predmet:** CS360 – Veštačka inteligencija

    **Tehnologije:** Python, Streamlit, Pandas, Matplotlib

    **Pristup:** Klasični ekspertski sistem zasnovan na pravilima.
    """)

    st.subheader("Cilj")

    st.write(
        "Formiranje osnovne, nemedicinske rutine na osnovu činjenica o tipu "
        "i stanju kože, alergijama, izlaganju suncu i postojećim proizvodima."
    )

    st.subheader("Veštačka inteligencija")

    st.write(
        "Sistem koristi bazu od 28 IF-THEN pravila i Forward Chaining. "
        "Aktivirana pravila se rangiraju prema prioritetu radi rešavanja konflikata."
    )

    st.subheader("Eksperimenti")

    st.write(
        "Definisano je 28 testnih scenarija, uključujući alergije, "
        "kombinacije simptoma, nepoznate podatke i konfliktne slučajeve."
    )

    st.subheader("Ograničenja")

    st.markdown("""
    - Sistem daje samo opšte edukativne preporuke.
    - Ne postavlja dijagnoze i ne preporučuje terapiju.
    - Ne može pouzdano proceniti alergiju niti zameniti stručni savet.
    - Kvalitet rezultata zavisi od tačnosti unetih činjenica.
    - Pravila su ručno definisana i mogu se proširivati.
    """)

    st.success(
        "SkinExpert – ekspertski sistem za osnovnu negu kože."
    )