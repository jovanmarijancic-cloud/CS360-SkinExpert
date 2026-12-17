
# SkinExpert – Ekspertski sistem za negu kože

## 1. Opis projekta

SkinExpert je ekspertski sistem razvijen u Python-u koji na osnovu
informacija o tipu i stanju kože daje preporuke za osnovnu negu lica.

Sistem koristi bazu znanja i skup IF-THEN pravila za donošenje preporuka.

## 2. Cilj projekta

Cilj projekta je demonstracija primene veštačke inteligencije kroz
ekspertski sistem koji analizira korisničke odgovore i formira
personalizovanu osnovnu rutinu nege kože.

## 3. Korišćene tehnologije

- Python
- Streamlit
- Pandas
- Matplotlib
- Git i GitHub

## 4. Funkcionalnosti

- Unos podataka o tipu kože.
- Analiza osetljivosti kože.
- Provera prisustva akni i crvenila.
- Preporuke za osnovnu negu.
- Formiranje jutarnje i večernje rutine.
- Objašnjenje aktiviranih pravila.
- Prikaz baze znanja.
- Testiranje sistema na unapred definisanim primerima.
- Grafički prikaz rezultata testiranja.

## 5. Pokretanje projekta

Potrebno je imati instaliran Python.

Klonirati repozitorijum i otvoriti folder projekta.

Napraviti virtuelno okruženje:

```bash
python -m venv .venv
```

Aktivirati okruženje u Windows PowerShell-u:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalirati potrebne biblioteke:

```bash
pip install -r requirements.txt
```

Pokrenuti aplikaciju:

```bash
streamlit run app.py
```

## 6. Struktura projekta

- app.py – glavni kod aplikacije.
- requirements.txt – potrebne Python biblioteke.
- README.md – dokumentacija projekta.
- .gitignore – fajlovi koji se ne postavljaju na GitHub.

## 7. Ograničenja

Sistem je edukativnog karaktera i ne predstavlja medicinsku
dijagnozu niti zamenu za savet dermatologa.

## 8. Upotreba AI alata

ChatGPT je korišćen kao pomoć pri razvoju koda,
organizaciji projekta, otklanjanju grešaka i razumevanju
implementiranih funkcionalnosti.
