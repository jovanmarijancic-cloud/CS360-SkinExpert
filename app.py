
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# PODESAVANJE STRANICE
# ============================================================

st.set_page_config(
    page_title="SkinExpert - Ekspertski sistem",
    page_icon="🧴",
    layout="wide"
)

# ============================================================
# CSS - DIZAJN I CITLJIVOST TEKSTA
# ============================================================

st.markdown("""
<style>

/* Osnovna pozadina */
.stApp {
    background-color: #f7f4f1;
    color: #242424;
}

/* Glavni tekst */
p, span, label, li, div {
    color: #292929;
}

/* Naslovi */
h1, h2, h3, h4 {
    color: #30201f !important;
    font-weight: 700 !important;
}

/* Naslov aplikacije */
.glavni-naslov {
    color: #593735;
    font-size: 38px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 5px;
}

/* Podnaslov */
.podnaslov {
    color: #514442;
    text-align: center;
    font-size: 17px;
    margin-bottom: 30px;
}

/* Kartice */
div[data-testid="stMetric"],
div[data-testid="stExpander"],
.kartica {
    background-color: #ffffff;
    border: 1px solid #ded4d0;
    border-radius: 12px;
    padding: 15px;
}

/* Tekst u poljima */
.stSelectbox label,
.stRadio label,
.stCheckbox label,
.stSlider label,
.stTextInput label {
    color: #292020 !important;
    font-weight: 600 !important;
}

/* Unutrašnjost polja za unos */
div[data-baseweb="select"] *,
div[data-baseweb="popover"] *,
div[data-baseweb="input"] *,
div[data-baseweb="textarea"] * {
    color: #242424 !important;
}

/* Dugmići */
.stButton > button {
    background-color: #855b58;
    color: white !important;
    border-radius: 9px;
    border: none;
    font-weight: 700;
    padding: 10px 22px;
}

.stButton > button:hover {
    background-color: #68413f;
    color: white !important;
}

/* Tekst unutar dugmića */
.stButton > button p {
    color: white !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #eee5e1;
}

section[data-testid="stSidebar"] * {
    color: #302321 !important;
}

/* Tabele */
.stDataFrame, [data-testid="stTable"] {
    background-color: white;
}

/* Tabovi */
button[data-baseweb="tab"] {
    color: #302321 !important;
    font-weight: 600;
}

/* Informativne poruke */
div[data-testid="stAlert"] {
    color: #242424 !important;
}

/* Linkovi */
a {
    color: #704441 !important;
    font-weight: 600;
}

/* Razdvajanje sekcija */
hr {
    border-color: #d8c8c2;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# BAZA ZNANJA - PRAVILA EKSPERTNOG SISTEMA
# ============================================================

BAZA_PRAVILA = [
    {
        "naziv": "Pravilo 1 - Masna koza",
        "uslov": lambda p: p["tip_koze"] == "Masna",
        "preporuka": "Koristi lagane proizvode na bazi vode i nekomedogene preparate.",
        "razlog": "Masna koza proizvodi vise sebuma, pa teske kreme mogu dodatno opteretiti kozu."
    },
    {
        "naziv": "Pravilo 2 - Suva koza",
        "uslov": lambda p: p["tip_koze"] == "Suva",
        "preporuka": "Koristi hidratantnu kremu koja sadrzi glicerin ili hijaluronsku kiselinu.",
        "razlog": "Suvoj kozi je potrebna dodatna hidratacija i obnavljanje zastitne barijere."
    },
    {
        "naziv": "Pravilo 3 - Mesovita koza",
        "uslov": lambda p: p["tip_koze"] == "Mesovita",
        "preporuka": "Koristi laganu hidratantnu kremu i prilagodi negu razlicitim delovima lica.",
        "razlog": "Mesovita koza ima masnije i suvlje regije koje zahtevaju razlicit pristup."
    },
    {
        "naziv": "Pravilo 4 - Normalna koza",
        "uslov": lambda p: p["tip_koze"] == "Normalna",
        "preporuka": "Odrzavaj jednostavnu rutinu sa blagim ciscenjem i hidratacijom.",
        "razlog": "Normalnoj kozi uglavnom je potrebna osnovna nega i odrzavanje ravnoteze."
    },
    {
        "naziv": "Pravilo 5 - Osetljiva koza",
        "uslov": lambda p: p["osetljiva"],
        "preporuka": "Biraj blage proizvode bez parfema i izbegavaj uvodjenje vise novih proizvoda odjednom.",
        "razlog": "Osetljiva koza moze burnije reagovati na mirise i agresivne sastojke."
    },
    {
        "naziv": "Pravilo 6 - Akne",
        "uslov": lambda p: p["akne"],
        "preporuka": "Koristi nekomedogene proizvode i blago sredstvo za ciscenje. Nemoj cediti bubuljice.",
        "razlog": "Koza sklona aknama zahteva pazljivu negu i proizvode koji ne zapusavaju pore."
    },
    {
        "naziv": "Pravilo 7 - Crvenilo",
        "uslov": lambda p: p["crvenilo"],
        "preporuka": "Koristi umirujuce preparate i izbegavaj pilinge i agresivne proizvode.",
        "razlog": "Crvenilo moze biti povezano sa iritacijom i osetljivoscu koze."
    },
    {
        "naziv": "Pravilo 8 - Zatezanje",
        "uslov": lambda p: p["zatezanje"],
        "preporuka": "Pojacaj hidrataciju i koristi kremu koja pomaze u ocuvanju vlage.",
        "razlog": "Osecaj zatezanja moze ukazivati na nedovoljnu hidrataciju ili narusenu zastitnu barijeru."
    },
    {
        "naziv": "Pravilo 9 - Zastita od sunca",
        "uslov": lambda p: True,
        "preporuka": "Koristi kremu sa zastitnim faktorom SPF 30 ili 50 svakog jutra.",
        "razlog": "Zastita od UV zracenja vazna je za sve tipove koze."
    }
]


# ============================================================
# FUNKCIJA ZA ZAKLJUCIVANJE
# ============================================================

def analiziraj_kozu(podaci):

    preporuke = []
    razlozi = []
    aktivirana_pravila = []

    for pravilo in BAZA_PRAVILA:

        if pravilo["uslov"](podaci):

            aktivirana_pravila.append(pravilo["naziv"])
            preporuke.append(pravilo["preporuka"])
            razlozi.append(pravilo["razlog"])

    jutarnja_rutina = [
        "1. Blago ciscenje lica.",
        "2. Hidratantna krema prilagodjena tipu koze.",
        "3. Krema sa zastitnim faktorom SPF 30 ili 50."
    ]

    vecernja_rutina = [
        "1. Blago ciscenje lica.",
        "2. Nega prilagodjena potrebama koze.",
        "3. Hidratantna krema."
    ]

    if podaci["akne"]:
        vecernja_rutina.append(
            "4. Preparat za kozu sklonu aknama, prema uputstvu proizvoda."
        )

    if podaci["osetljiva"]:
        jutarnja_rutina.append(
            "4. Izbegavaj proizvode sa jakim mirisima i potencijalnim iritansima."
        )

    return {
        "preporuke": preporuke,
        "razlozi": razlozi,
        "aktivirana_pravila": aktivirana_pravila,
        "jutarnja_rutina": jutarnja_rutina,
        "vecernja_rutina": vecernja_rutina
    }


# ============================================================
# TESTNI PRIMERI
# ============================================================

TESTNI_KORISNICI = [
    {
        "ime": "Korisnik 1",
        "tip_koze": "Masna",
        "osetljiva": False,
        "akne": True,
        "crvenilo": False,
        "zatezanje": False,
        "koristi_spf": False
    },
    {
        "ime": "Korisnik 2",
        "tip_koze": "Suva",
        "osetljiva": True,
        "akne": False,
        "crvenilo": True,
        "zatezanje": True,
        "koristi_spf": False
    },
    {
        "ime": "Korisnik 3",
        "tip_koze": "Mesovita",
        "osetljiva": False,
        "akne": True,
        "crvenilo": False,
        "zatezanje": True,
        "koristi_spf": True
    },
    {
        "ime": "Korisnik 4",
        "tip_koze": "Normalna",
        "osetljiva": False,
        "akne": False,
        "crvenilo": False,
        "zatezanje": False,
        "koristi_spf": True
    },
    {
        "ime": "Korisnik 5",
        "tip_koze": "Masna",
        "osetljiva": True,
        "akne": True,
        "crvenilo": True,
        "zatezanje": False,
        "koristi_spf": False
    }
]


# ============================================================
# FUNKCIJA ZA TESTIRANJE SISTEMA
# ============================================================

def testiraj_sistem():

    rezultati = []

    for korisnik in TESTNI_KORISNICI:

        rezultat = analiziraj_kozu(korisnik)

        rezultati.append({
            "Korisnik": korisnik["ime"],
            "Tip koze": korisnik["tip_koze"],
            "Broj aktiviranih pravila": len(
                rezultat["aktivirana_pravila"]
            ),
            "Broj preporuka": len(rezultat["preporuke"]),
            "Preporuka za SPF": "Da"
        })

    return pd.DataFrame(rezultati)


# ============================================================
# NASLOV APLIKACIJE
# ============================================================

st.markdown(
    '<div class="glavni-naslov">🧴 SkinExpert</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="podnaslov">Ekspertski sistem za formiranje osnovne nege koze</div>',
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# NAVIGACIJA
# ============================================================

st.sidebar.title("🧴 SkinExpert")
st.sidebar.markdown("**Navigacija kroz aplikaciju**")

stranica = st.sidebar.radio(
    "Izaberi stranicu:",
    [
        "Analiza koze",
        "Baza znanja",
        "Eksperimenti i rezultati",
        "O projektu"
    ]
)


# ============================================================
# STRANICA 1 - ANALIZA KOZE
# ============================================================

if stranica == "Analiza koze":

    st.header("Analiza tipa koze")

    st.write(
        "Odgovori na nekoliko pitanja kako bi ekspertski sistem "
        "formirao osnovnu rutinu nege tvoje koze."
    )

    st.divider()

    leva, desna = st.columns(2)

    with leva:

        tip_koze = st.selectbox(
            "Koji je tvoj tip koze?",
            ["Masna", "Suva", "Mesovita", "Normalna"]
        )

        osetljiva = st.radio(
            "Da li imas osetljivu kozu?",
            ["Da", "Ne"]
        )

        akne = st.radio(
            "Da li imas problema sa aknama?",
            ["Da", "Ne"]
        )

    with desna:

        crvenilo = st.radio(
            "Da li imas crvenilo na licu?",
            ["Da", "Ne"]
        )

        zatezanje = st.radio(
            "Da li osecas zatezanje ili suvoću koze?",
            ["Da", "Ne"]
        )

        koristi_spf = st.radio(
            "Da li trenutno koristis kremu sa SPF zastitom?",
            ["Da", "Ne"]
        )

    st.divider()

    if st.button("Analiziraj moju kozu", use_container_width=True):

        podaci = {
            "tip_koze": tip_koze,
            "osetljiva": osetljiva == "Da",
            "akne": akne == "Da",
            "crvenilo": crvenilo == "Da",
            "zatezanje": zatezanje == "Da",
            "koristi_spf": koristi_spf == "Da"
        }

        rezultat = analiziraj_kozu(podaci)

        st.success("Analiza je uspesno zavrsena!")

        st.header("Rezultati analize")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Tip koze", tip_koze)

        with col2:
            st.metric(
                "Aktivirana pravila",
                len(rezultat["aktivirana_pravila"])
            )

        st.subheader("Preporuke za tvoju kozu")

        for i, preporuka in enumerate(rezultat["preporuke"]):
            st.markdown(f"**{i + 1}. {preporuka}**")

        st.divider()

        st.subheader("Zasto su ove preporuke izabrane?")

        for i, razlog in enumerate(rezultat["razlozi"]):
            with st.expander(
                f"Objasnjenje {i + 1}: {rezultat['aktivirana_pravila'][i]}"
            ):
                st.write(razlog)

        st.divider()

        st.subheader("🌞 Jutarnja rutina")

        for korak in rezultat["jutarnja_rutina"]:
            st.write(korak)

        st.divider()

        st.subheader("🌙 Vecernja rutina")

        for korak in rezultat["vecernja_rutina"]:
            st.write(korak)

        st.divider()

        st.subheader("Aktivirana pravila ekspertskog sistema")

        for pravilo in rezultat["aktivirana_pravila"]:
            st.write("✅ " + pravilo)

        if koristi_spf == "Da":
            st.info("Vec koristis SPF zastitu. Nastavi da je primenjujes svakog jutra.")
        else:
            st.warning("Trenutno ne koristis SPF. Uvedi svakodnevnu zastitu od sunca.")

        st.caption(
            "Napomena: Ovo je edukativni sistem za osnovnu negu koze, "
            "a ne medicinska dijagnoza. Kod upornih ili ozbiljnih problema "
            "obrati se dermatologu."
        )


# ============================================================
# STRANICA 2 - BAZA ZNANJA
# ============================================================

elif stranica == "Baza znanja":

    st.header("Baza znanja ekspertskog sistema")

    st.write(
        "Baza znanja sadrzi skup IF-THEN pravila koja sistem koristi "
        "za donosenje preporuka."
    )

    st.info(
        "IF predstavlja uslov koji sistem proverava, "
        "a THEN predstavlja preporuku koju sistem daje kada je uslov ispunjen."
    )

    podaci_pravila = []

    for pravilo in BAZA_PRAVILA:

        podaci_pravila.append({
            "Pravilo": pravilo["naziv"],
            "Preporuka": pravilo["preporuka"],
            "Objasnjenje": pravilo["razlog"]
        })

    tabela = pd.DataFrame(podaci_pravila)

    st.dataframe(
        tabela,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Kako sistem funkcionise?")

    st.write("""
    1. Korisnik unosi informacije o svojoj kozi.
    2. Sistem proverava uslove definisane u bazi znanja.
    3. Pravila koja ispunjavaju uslove se aktiviraju.
    4. Sistem formira preporuke na osnovu aktiviranih pravila.
    5. Korisnik dobija jutarnju i vecernju rutinu.
    """)


# ============================================================
# STRANICA 3 - EKSPERIMENTI I REZULTATI
# ============================================================

elif stranica == "Eksperimenti i rezultati":

    st.header("Eksperimenti i rezultati")

    st.write(
        "Na ovoj stranici prikazani su rezultati testiranja "
        "ekspertskog sistema na pet unapred definisanih testnih primera."
    )

    rezultati = testiraj_sistem()

    st.subheader("Tabela rezultata testiranja")

    st.dataframe(
        rezultati,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Broj aktiviranih pravila po korisniku")

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.bar(
        rezultati["Korisnik"],
        rezultati["Broj aktiviranih pravila"]
    )

    ax.set_xlabel("Testni korisnik")
    ax.set_ylabel("Broj aktiviranih pravila")
    ax.set_title("Aktivirana pravila ekspertskog sistema")

    ax.set_ylim(
        0,
        max(rezultati["Broj aktiviranih pravila"]) + 2
    )

    ax.grid(axis="y", alpha=0.25)

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Broj testnih korisnika", len(rezultati))

    with col2:
        st.metric(
            "Ukupno aktiviranih pravila",
            int(rezultati["Broj aktiviranih pravila"].sum())
        )

    with col3:
        st.metric(
            "Prosecno aktiviranih pravila",
            round(rezultati["Broj aktiviranih pravila"].mean(), 2)
        )

    st.divider()

    st.subheader("Preuzimanje rezultata")

    csv = rezultati.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Preuzmi rezultate u CSV formatu",
        data=csv,
        file_name="rezultati_testiranja.csv",
        mime="text/csv"
    )

    st.caption(
        "Napomena: Ovo testiranje prikazuje ponasanje pravila na "
        "definisanim primerima. Broj aktiviranih pravila nije isto "
        "sto i medicinska tacnost preporuka."
    )


# ============================================================
# STRANICA 4 - O PROJEKTU
# ============================================================

elif stranica == "O projektu":

    st.header("O projektu")

    st.write("""
    **Naziv projekta:** Ekspertski sistem za formiranje osnovne nege koze

    **Predmet:** CS360 - Vestacka inteligencija

    **Tehnologija:** Python i Streamlit

    **Vrsta sistema:** Ekspertski sistem zasnovan na pravilima.
    """)

    st.divider()

    st.subheader("Cilj projekta")

    st.write("""
    Cilj projekta je razvoj jednostavnog ekspertskog sistema koji na osnovu
    informacija o tipu i stanju koze daje osnovne preporuke za negu.
    Sistem koristi unapred definisanu bazu znanja i skup IF-THEN pravila.
    """)

    st.subheader("Koriscene tehnologije")

    st.write("""
    - Python - programski jezik.
    - Streamlit - razvoj korisnickog interfejsa.
    - Pandas - obrada i prikaz podataka.
    - Matplotlib - vizuelizacija rezultata.
    """)

    st.subheader("Metod rada")

    st.write("""
    Sistem koristi pristup zakljucivanja unapred (Forward Chaining).
    Na osnovu korisnickih odgovora proveravaju se uslovi u bazi znanja.
    Kada je uslov ispunjen, odgovarajuce pravilo se aktivira i njegova
    preporuka se dodaje u rezultat analize.
    """)

    st.divider()

    st.subheader("Ogranicenja sistema")

    st.write("""
    - Sistem koristi unapred definisana pravila.
    - Ne postavlja medicinske dijagnoze.
    - Preporuke su osnovne i edukativnog karaktera.
    - Rezultati zavise od tacnosti informacija koje korisnik unese.
    """)

    st.success("SkinExpert - Ekspertski sistem za osnovnu negu koze.")
