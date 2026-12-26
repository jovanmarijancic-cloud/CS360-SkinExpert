import time
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="SkinExpert - Ekspertski sistem", page_icon="🧴", layout="wide")

st.markdown("""
<style>
/* Osnovna pozadina i tamniji tekst */
.stApp {
    background-color: #f7f4f1;
    color: #211816 !important;
}

/* Tekst, naslovi i opisi */
.stApp, .stApp p, .stApp span, .stApp label,
.stApp li, .stApp div, .stMarkdown, .stText,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #211816;
}

h1, h2, h3, h4, h5, h6,
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: #241513 !important;
    font-weight: 700 !important;
}

.glavni-naslov {
    color: #492522 !important;
    font-size: 38px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 5px;
}
.podnaslov {
    color: #382b29 !important;
    text-align: center;
    font-size: 17px;
    margin-bottom: 30px;
}

/* Kartice i polja */
div[data-testid="stMetric"],
div[data-testid="stExpander"] {
    background: #fff;
    border: 1px solid #ded4d0;
    border-radius: 12px;
    padding: 12px;
}
div[data-testid="stMetric"] *,
div[data-testid="stExpander"] * {
    color: #211816 !important;
}

/* Unosna polja */
.stSelectbox, .stRadio, .stCheckbox, .stTextInput,
.stTextArea, .stNumberInput, .stSlider {
    color: #211816 !important;
}
.stSelectbox div, .stRadio label, .stCheckbox label {
    color: #211816 !important;
}

/* Dugmad zadržavaju beli tekst */
.stButton > button {
    background: #855b58;
    color: #fff !important;
    border-radius: 9px;
    border: 0;
    font-weight: 700;
}
.stButton > button:hover {
    background: #68413f;
    color: #fff !important;
}

/* Bočna traka */
section[data-testid="stSidebar"] {
    background: #eee5e1;
}
section[data-testid="stSidebar"] * {
    color: #211816 !important;
}

/* Tabela */
[data-testid="stDataFrame"], [data-testid="stTable"] {
    color: #211816 !important;
}
</style>
""", unsafe_allow_html=True)

# BAZA ZNANJA: IF uslov THEN preporuka
BAZA_PRAVILA = [
    {"naziv":"Pravilo 1 - Masna koza","uslov":lambda p:p["tip_koze"]=="Masna",
     "preporuka":"Koristi lagane proizvode na bazi vode i nekomedogene preparate.",
     "razlog":"Masna koza proizvodi vise sebuma, pa teske kreme nekim osobama mogu smetati."},
    {"naziv":"Pravilo 2 - Suva koza","uslov":lambda p:p["tip_koze"]=="Suva",
     "preporuka":"Koristi hidratantnu kremu koja sadrzi glicerin ili hijaluronsku kiselinu.",
     "razlog":"Suvoj kozi moze prijati dodatna hidratacija i nega zastitne barijere."},
    {"naziv":"Pravilo 3 - Mesovita koza","uslov":lambda p:p["tip_koze"]=="Mesovita",
     "preporuka":"Koristi laganu hidratantnu kremu i prilagodi negu razlicitim delovima lica.",
     "razlog":"Mesovita koza moze imati masnije i suvlje regije."},
    {"naziv":"Pravilo 4 - Normalna koza","uslov":lambda p:p["tip_koze"]=="Normalna",
     "preporuka":"Odrzavaj jednostavnu rutinu sa blagim ciscenjem i hidratacijom.",
     "razlog":"Normalnoj kozi uglavnom odgovara osnovna nega i odrzavanje ravnoteze."},
    {"naziv":"Pravilo 5 - Osetljiva koza","uslov":lambda p:p["osetljiva"],
     "preporuka":"Biraj blage proizvode bez parfema i uvodi nove proizvode postepeno.",
     "razlog":"Osetljiva koza moze burnije reagovati na mirise i agresivne sastojke."},
    {"naziv":"Pravilo 6 - Akne","uslov":lambda p:p["akne"],
     "preporuka":"Biraj nekomedogene proizvode i blago sredstvo za ciscenje. Nemoj cediti bubuljice.",
     "razlog":"Koza sklona aknama zahteva pazljivu negu i proizvode koji ne zapusavaju pore."},
    {"naziv":"Pravilo 7 - Crvenilo","uslov":lambda p:p["crvenilo"],
     "preporuka":"Koristi umirujuce preparate i izbegavaj agresivne proizvode.",
     "razlog":"Crvenilo moze biti povezano sa iritacijom ili osetljivoscu koze."},
    {"naziv":"Pravilo 8 - Zatezanje","uslov":lambda p:p["zatezanje"],
     "preporuka":"Pojacaj hidrataciju i koristi kremu koja pomaze u ocuvanju vlage.",
     "razlog":"Osecaj zatezanja moze ukazivati na nedovoljnu hidrataciju ili iritaciju."},
    {"naziv":"Pravilo 9 - Zastita od sunca","uslov":lambda p:True,
     "preporuka":"Koristi kremu sa zastitnim faktorom SPF 30 ili 50 svakog jutra.",
     "razlog":"Zastita od UV zracenja vazna je za sve tipove koze."}
]

OBAVEZNA_POLJA = {"tip_koze","osetljiva","akne","crvenilo","zatezanje","koristi_spf"}
DOZVOLJENI_TIPOVI = {"Masna","Suva","Mesovita","Normalna"}

def validiraj_podatke(podaci):
    if not isinstance(podaci, dict):
        raise ValueError("Podaci moraju biti uneti u odgovarajucem obliku.")
    nedostaju = OBAVEZNA_POLJA - set(podaci)
    if nedostaju:
        raise ValueError("Nedostaju polja: " + ", ".join(sorted(nedostaju)))
    if podaci["tip_koze"] not in DOZVOLJENI_TIPOVI:
        raise ValueError("Nepoznat tip koze.")
    for polje in OBAVEZNA_POLJA - {"tip_koze"}:
        if not isinstance(podaci[polje], bool):
            raise ValueError(f"Polje {polje} mora biti True ili False.")

def analiziraj_kozu(podaci):
    """Forward Chaining: proverava pravila i aktivira svako ispunjeno pravilo."""
    validiraj_podatke(podaci)
    preporuke, razlozi, aktivirana = [], [], []
    for pravilo in BAZA_PRAVILA:
        if pravilo["uslov"](podaci):
            aktivirana.append(pravilo["naziv"])
            preporuke.append(pravilo["preporuka"])
            razlozi.append(pravilo["razlog"])

    jutarnja = [
        "1. Blago ciscenje lica.",
        "2. Hidratantna krema prilagodjena tipu koze.",
        "3. Krema sa zastitnim faktorom SPF 30 ili 50."
    ]
    vecernja = [
        "1. Blago ciscenje lica.",
        "2. Nega prilagodjena potrebama koze.",
        "3. Hidratantna krema."
    ]
    if podaci["akne"]:
        vecernja.append("4. Preparat za kozu sklonu aknama, prema uputstvu proizvoda.")
    if podaci["osetljiva"]:
        jutarnja.append("4. Izbegavaj proizvode sa jakim mirisima i potencijalnim iritansima.")

    return {"preporuke":preporuke,"razlozi":razlozi,"aktivirana_pravila":aktivirana,
            "jutarnja_rutina":jutarnja,"vecernja_rutina":vecernja}

def napravi_test(ime, tip, o=False, a=False, c=False, z=False, spf=False):
    return {"ime":ime,"tip_koze":tip,"osetljiva":o,"akne":a,"crvenilo":c,
            "zatezanje":z,"koristi_spf":spf}

TESTNI_KORISNICI = [
    napravi_test("Test 1 - Masna koza","Masna"),
    napravi_test("Test 2 - Suva koza","Suva"),
    napravi_test("Test 3 - Mesovita koza","Mesovita"),
    napravi_test("Test 4 - Normalna koza","Normalna"),
    napravi_test("Test 5 - Osetljiva koza","Normalna",o=True),
    napravi_test("Test 6 - Akne","Masna",a=True),
    napravi_test("Test 7 - Crvenilo","Suva",c=True),
    napravi_test("Test 8 - Zatezanje","Suva",z=True),
    napravi_test("Test 9 - Vise simptoma","Masna",o=True,a=True,c=True,z=True),
    napravi_test("Test 10 - Bez dodatnih simptoma","Normalna"),
    napravi_test("Test 11 - Osetljiva i sklona aknama","Mesovita",o=True,a=True),
    napravi_test("Test 12 - Crvenilo i zatezanje","Normalna",c=True,z=True),
    napravi_test("Test 13 - Svi simptomi","Suva",o=True,a=True,c=True,z=True,spf=True),
    napravi_test("Test 14 - Masna i osetljiva","Masna",o=True),
    napravi_test("Test 15 - Mesovita, akne i crvenilo","Mesovita",a=True,c=True)
]

def testiraj_sistem():
    rezultati = []
    for korisnik in TESTNI_KORISNICI:
        pocetak = time.perf_counter()
        rezultat = analiziraj_kozu(korisnik)
        trajanje = (time.perf_counter() - pocetak) * 1000
        # Ocekivana pravila se izvode iz definisanih uslova, nezavisno od funkcije zakljucivanja.
        ocekivana = {
            "Pravilo 1 - Masna koza": korisnik["tip_koze"]=="Masna",
            "Pravilo 2 - Suva koza": korisnik["tip_koze"]=="Suva",
            "Pravilo 3 - Mesovita koza": korisnik["tip_koze"]=="Mesovita",
            "Pravilo 4 - Normalna koza": korisnik["tip_koze"]=="Normalna",
            "Pravilo 5 - Osetljiva koza": korisnik["osetljiva"],
            "Pravilo 6 - Akne": korisnik["akne"],
            "Pravilo 7 - Crvenilo": korisnik["crvenilo"],
            "Pravilo 8 - Zatezanje": korisnik["zatezanje"],
            "Pravilo 9 - Zastita od sunca": True
        }
        ocekivana_pravila = {naziv for naziv, uslov in ocekivana.items() if uslov}
        uspesan = set(rezultat["aktivirana_pravila"]) == ocekivana_pravila
        rezultati.append({
            "Test":korisnik["ime"],"Tip koze":korisnik["tip_koze"],
            "Aktivirana pravila":len(rezultat["aktivirana_pravila"]),
            "Broj preporuka":len(rezultat["preporuke"]),
            "SPF navika":"Da" if korisnik["koristi_spf"] else "Ne",
            "Provera pravila":"Prosao" if uspesan else "Nije prosao",
            "Vreme (ms)":round(trajanje,4)
        })
    return pd.DataFrame(rezultati)

def testiraj_neispravan_unos():
    neispravan = napravi_test("Neispravan unos","Nepoznat")
    try:
        analiziraj_kozu(neispravan)
    except ValueError:
        return True
    return False

st.markdown('<div class="glavni-naslov">🧴 SkinExpert</div>',unsafe_allow_html=True)
st.markdown('<div class="podnaslov">Ekspertski sistem za formiranje osnovne nege koze</div>',unsafe_allow_html=True)
st.divider()

st.sidebar.title("🧴 SkinExpert")
stranica = st.sidebar.radio("Izaberi stranicu:",[
    "Analiza koze","Baza znanja","Eksperimenti i rezultati","O projektu"
])

if stranica == "Analiza koze":
    st.header("Analiza tipa koze")
    st.write("Odgovori na pitanja kako bi sistem formirao osnovnu rutinu nege.")
    leva, desna = st.columns(2)
    with leva:
        tip = st.selectbox("Koji je tvoj tip koze?",sorted(DOZVOLJENI_TIPOVI))
        osetljiva = st.radio("Da li imas osetljivu kozu?",["Da","Ne"])
        akne = st.radio("Da li imas problema sa aknama?",["Da","Ne"])
    with desna:
        crvenilo = st.radio("Da li imas crvenilo na licu?",["Da","Ne"])
        zatezanje = st.radio("Da li osecas zatezanje ili suvoću koze?",["Da","Ne"])
        spf = st.radio("Da li trenutno koristis kremu sa SPF zastitom?",["Da","Ne"])
    if st.button("Analiziraj moju kozu",use_container_width=True):
        podaci = {"tip_koze":tip,"osetljiva":osetljiva=="Da","akne":akne=="Da",
                  "crvenilo":crvenilo=="Da","zatezanje":zatezanje=="Da","koristi_spf":spf=="Da"}
        try:
            rezultat = analiziraj_kozu(podaci)
            st.success("Analiza je uspesno zavrsena!")
            c1,c2 = st.columns(2)
            c1.metric("Tip koze",tip)
            c2.metric("Aktivirana pravila",len(rezultat["aktivirana_pravila"]))
            st.subheader("Preporuke za tvoju kozu")
            for i, preporuka in enumerate(rezultat["preporuke"],1):
                st.markdown(f"**{i}. {preporuka}**")
            st.subheader("Zasto su preporuke izabrane?")
            for i, razlog in enumerate(rezultat["razlozi"]):
                with st.expander(f"Objasnjenje: {rezultat['aktivirana_pravila'][i]}"):
                    st.write(razlog)
            st.subheader("🌞 Jutarnja rutina")
            for korak in rezultat["jutarnja_rutina"]: st.write(korak)
            st.subheader("🌙 Vecernja rutina")
            for korak in rezultat["vecernja_rutina"]: st.write(korak)
            st.subheader("Aktivirana pravila")
            for pravilo in rezultat["aktivirana_pravila"]: st.write("✅ "+pravilo)
            if podaci["koristi_spf"]:
                st.info("Vec koristis SPF zastitu. Nastavi da je primenjujes svakog jutra.")
            else:
                st.warning("Trenutno ne koristis SPF. Razmotri svakodnevnu zastitu od sunca.")
            st.caption("Edukativni sistem, nije medicinska dijagnoza. Za uporne ili ozbiljne probleme obrati se dermatologu.")
        except ValueError as greska:
            st.error(str(greska))

elif stranica == "Baza znanja":
    st.header("Baza znanja ekspertskog sistema")
    st.write("Baza znanja sadrzi IF-THEN pravila koja sistem koristi za donosenje preporuka.")
    st.info("IF je uslov koji sistem proverava, a THEN je preporuka koja se aktivira kada je uslov ispunjen.")
    st.dataframe(pd.DataFrame([{"Pravilo":p["naziv"],"Preporuka":p["preporuka"],"Objasnjenje":p["razlog"]} for p in BAZA_PRAVILA]),
                 use_container_width=True,hide_index=True)
    st.subheader("Kako sistem zakljucuje?")
    st.markdown("""
    1. Korisnik unosi cinjenice o tipu i stanju koze.
    2. Sistem prolazi kroz bazu pravila.
    3. Svako pravilo ciji je uslov ispunjen se aktivira.
    4. Preporuka i objasnjenje aktiviranog pravila dodaju se u rezultat.
    5. Na kraju se prikazuju preporuke i rutina.

    Ovaj postupak predstavlja **zakljucivanje unapred (Forward Chaining)**.
    Pravilo 9 je univerzalno pravilo: preporuka SPF zastite prikazuje se za svaki tip koze.
    Odgovor o trenutnom koriscenju SPF-a predstavlja naviku korisnika, a ne uslov za aktiviranje preporuke.
    """)

elif stranica == "Eksperimenti i rezultati":
    st.header("Eksperimenti i rezultati")
    st.write("Sistem se proverava na 15 unapred definisanih scenarija, ukljucujuci pojedinacne uslove i njihove kombinacije.")
    rezultati = testiraj_sistem()
    st.subheader("Tabela rezultata testiranja")
    st.dataframe(rezultati,use_container_width=True,hide_index=True)
    uspesni = int((rezultati["Provera pravila"]=="Prosao").sum())
    neuspesni = len(rezultati)-uspesni
    prosecno_vreme = float(rezultati["Vreme (ms)"].mean())
    m1,m2,m3 = st.columns(3)
    m1.metric("Uspesni testovi",f"{uspesni}/{len(rezultati)}")
    m2.metric("Neuspesni testovi",neuspesni)
    m3.metric("Prosecno vreme (ms)",round(prosecno_vreme,4))
    if neuspesni == 0: st.success("Sva ocekivana pravila aktivirana su u testnim scenarijima.")
    else: st.error("Postoje testovi koji nisu prosli. Proveri tabelu.")
    if testiraj_neispravan_unos(): st.success("Granicni test je prosao: nepoznat tip koze je odbijen.")
    else: st.error("Granicni test nije prosao.")
    st.subheader("Broj aktiviranih pravila po testu")
    fig,ax = plt.subplots(figsize=(10,4))
    ax.bar(rezultati["Test"],rezultati["Aktivirana pravila"])
    ax.tick_params(axis="x",labelrotation=65)
    ax.set_ylabel("Broj aktiviranih pravila")
    ax.set_title("Aktivirana pravila ekspertskog sistema")
    ax.grid(axis="y",alpha=.25)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    a,b,c = st.columns(3)
    a.metric("Broj testnih scenarija",len(rezultati))
    b.metric("Ukupno aktiviranih pravila",int(rezultati["Aktivirana pravila"].sum()))
    c.metric("Prosecno aktiviranih pravila",round(rezultati["Aktivirana pravila"].mean(),2))
    st.download_button("Preuzmi rezultate u CSV formatu",
        rezultati.to_csv(index=False).encode("utf-8-sig"),
        file_name="rezultati_testiranja.csv",mime="text/csv")
    st.caption("Provera poredi aktivirana pravila sa ocekivanim pravilima. Ovo nije klinicka provera niti dokaz medicinske tacnosti.")

elif stranica == "O projektu":
    st.header("O projektu")
    st.write("""
    **Naziv:** Ekspertski sistem za formiranje osnovne nege koze  
    **Predmet:** CS360 - Vestacka inteligencija  
    **Tehnologije:** Python, Streamlit, Pandas, Matplotlib  
    **Vrsta sistema:** Ekspertski sistem zasnovan na pravilima.
    """)
    st.subheader("Cilj projekta")
    st.write("Cilj je razvoj sistema koji na osnovu unetih cinjenica daje osnovne preporuke za negu koze.")
    st.subheader("Metod zakljucivanja")
    st.write("Koristi se Forward Chaining: sistem proverava pravila u bazi znanja i aktivira svako pravilo ciji je uslov ispunjen.")
    st.subheader("Ogranicenja")
    st.markdown("""
    - Sistem koristi unapred definisana pravila.
    - Ne postavlja medicinske dijagnoze.
    - Preporuke su osnovne i edukativnog karaktera.
    - Rezultat zavisi od tacnosti unetih informacija.
    """)
    st.success("SkinExpert - Ekspertski sistem za osnovnu negu koze.")
