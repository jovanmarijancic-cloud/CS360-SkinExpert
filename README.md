# SkinExpert – Ekspertski sistem za formiranje osnovne nege kože

## Opis
SkinExpert je edukativni ekspertski sistem koji na osnovu tipa i stanja kože daje osnovne preporuke i predlog jutarnje i večernje rutine.

## Tehnologije
- Python
- Streamlit
- Pandas
- Matplotlib
- Git i GitHub

## Metod veštačke inteligencije
Sistem koristi bazu znanja sa IF-THEN pravilima i zaključivanje unapred (Forward Chaining). Sistem prolazi kroz pravila i aktivira svako čiji je uslov ispunjen. Pravilo za SPF je univerzalno i daje preporuku svim korisnicima. Odgovor o trenutnom korišćenju SPF-a beleži naviku korisnika i ne utiče na aktiviranje pravila.

## Funkcionalnosti
- Unos tipa kože i dodatnih karakteristika.
- Prikaz aktiviranih pravila, preporuka i objašnjenja.
- Formiranje jutarnje i večernje rutine.
- Prikaz baze znanja.
- Testiranje na 15 scenarija.
- Provera očekivanih i stvarnih aktiviranih pravila.
- Merenje vremena izvršavanja i prikaz grafikona.
- Provera neispravnog/graničnog unosa.

## Pokretanje na Windows-u
```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Ako je virtuelno okruženje već aktivirano, dovoljno je pokrenuti instalaciju biblioteka i aplikaciju.

## Testiranje
```powershell
python -m unittest -v
```

## Struktura
- `app.py` – Streamlit aplikacija i baza pravila.
- `test_app.py` – automatski testovi.
- `requirements.txt` – Python zavisnosti.
- `.gitignore` – izuzeti lokalni fajlovi.

## Ograničenja
Sistem je edukativan i ne predstavlja medicinsku dijagnozu niti zamenu za savet dermatologa. Preporuke su opšte i ograničene pravilima koja su ručno definisana.

## Upotreba AI alata
ChatGPT je korišćen kao pomoć pri planiranju, pisanju i proveri koda i dokumentacije. Autor projekta treba da razume i može da objasni sve implementirane funkcionalnosti.
