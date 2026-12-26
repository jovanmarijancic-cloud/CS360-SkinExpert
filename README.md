# SkinExpert – Ekspertski sistem za formiranje osnovne nege kože

## 1. Osnovne informacije

- **Student:** Jovan Marijancic
- **Broj indeksa:** 6494
- **Predmet:** CS360 – Veštačka inteligencija
- **Školska godina:** 2026/2027.
- **Šifra teme:** CS360-P15
- **Naziv projekta:** Ekspertski sistem za formiranje osnovne nege kože
- **Tehnologije:** Python, Streamlit, Pandas, Matplotlib, Git i GitHub

## 2. Opis problema i cilj projekta

Cilj projekta je razvoj ekspertskog sistema koji na osnovu karakteristika kože, simptoma, poznatih alergija i postojećih proizvoda formira predlog osnovne jutarnje i večernje rutine nege kože.

Sistem koristi ručno definisanu bazu znanja i pravila zaključivanja kako bi na osnovu unetih činjenica generisao preporuke i upozorenja.

Aplikacija je edukativnog karaktera i namenjena je prikazu primene metoda klasične veštačke inteligencije.

## 3. Činjenice i reprezentacija znanja

Sistem koristi sledeće činjenice:

- Tip kože (masna, suva, mešovita, normalna ili nepoznata).
- Osetljivost kože.
- Prisustvo akni.
- Prisustvo crvenila.
- Osećaj zatezanja kože.
- Korišćenje proizvoda sa SPF zaštitom.
- Nivo izlaganja suncu.
- Poznate alergije.
- Nepoznate ili nepotvrđene alergije.
- Kategorije proizvoda koje korisnik već koristi.

Znanje je predstavljeno pomoću **28 dokumentovanih IF-THEN pravila**.

Svako pravilo sadrži uslov koji se proverava i zaključak koji se aktivira kada su uslovi ispunjeni.

## 4. Metod veštačke inteligencije

U projektu je implementiran metod **Forward Chaining (ulančavanje unapred)**.

Sistem započinje sa činjenicama koje je korisnik uneo. Zatim proverava uslove definisanih pravila i aktivira sva pravila čiji su uslovi ispunjeni.

Na osnovu aktiviranih pravila formiraju se preporuke, jutarnja i večernja rutina i upozorenja.

Za rešavanje konflikata koristi se sistem prioriteta. Alergijska i bezbednosna pravila imaju najviši prioritet kako bi se potencijalno problematične preporuke posebno istakle.

Sistem prikazuje aktivirana pravila i objašnjenja, što omogućava korisniku da razume kako je dobijen rezultat.

## 5. Funkcionalnosti aplikacije

Aplikacija omogućava:

- Unos karakteristika i stanja kože.
- Izbor poznatih alergija.
- Evidenciju postojećih kategorija proizvoda.
- Uzimanje u obzir nivoa izlaganja suncu.
- Formiranje jutarnje rutine nege.
- Formiranje večernje rutine nege.
- Prikaz upozorenja i bezbednosnih ograničenja.
- Obradu nedovoljnih ili nepoznatih informacija.
- Prikaz aktiviranih pravila i objašnjenja zaključivanja.
- Izvršavanje testnih scenarija.
- Prikaz rezultata eksperimenata i grafikona.
- Izvoz rezultata u CSV formatu.

## 6. Eksperimenti i evaluacija

Za proveru ispravnosti sistema definisano je **28 testnih scenarija**.

Scenariji obuhvataju različite kombinacije tipova kože, simptoma, alergija, izlaganja suncu, postojećih proizvoda i nedovoljno poznatih informacija.

Za svaki scenario definisana su očekivana aktivirana pravila. Dobijeni rezultati porede se sa očekivanim rezultatima kako bi se proverila ispravnost logike sistema.

Evaluacija obuhvata:

- Broj uspešno izvršenih testova.
- Broj neuspešnih testova.
- Poređenje očekivanih i stvarnih aktiviranih pravila.
- Pokrivenost baze pravila.
- Konzistentnost rezultata pri ponovljenom izvršavanju.
- Proveru ponašanja sistema u konfliktnim i graničnim slučajevima.
- Obradu neispravnih ulaznih podataka.

### Rezultati evaluacije

Na osnovu izvršenih eksperimenata dobijeni su sledeći rezultati:

| Metrika | Rezultat |
|---|---:|
| Ukupan broj testnih scenarija | 28 |
| Uspešno obrađeni scenariji | 28/28 (100%) |
| Poklapanje očekivanih i aktiviranih pravila | 28/28 (100%) |
| Pokrivenost baze pravila | 28/28 (100%) |
| Konzistentni scenariji pri ponovljenom izvršavanju | 28/28 (100%) |
| Scenariji sa aktiviranim konfliktnim pravilima | 2 |

Svaki od 28 scenarija izvršen je tri puta radi provere ponovljivosti rezultata. Svih 28 scenarija dalo je konzistentne rezultate.

Dodatno je provereno ponašanje sistema sa neispravnim ulaznim podacima. Takav unos je prepoznat kao nevažeći, umesto da se tretira kao regularan rezultat analize.

Eksperiment sa redosledom aktiviranih pravila poredi osnovni redosled i prikaz prema prioritetu. Ova provera ispituje način organizovanja i prikaza aktiviranih pravila; ne predstavlja poređenje dva različita algoritma zaključivanja. Mehanizam zaključivanja u oba slučaja ostaje Forward Chaining.

Rezultati eksperimenata, tabele i grafikoni dostupni su u odeljku „Eksperimenti i rezultati“ Streamlit aplikacije.

## 7. Korišćene tehnologije i biblioteke

Projekat je realizovan korišćenjem sledećih tehnologija:

- **Python 3.15.3** – programski jezik.
- **Streamlit** – izrada korisničkog interfejsa.
- **Pandas** – obrada i prikaz podataka.
- **Matplotlib** – vizuelizacija rezultata eksperimenata.
- **Unittest** – testiranje funkcionalnosti.
- **Git i GitHub** – kontrola verzija i čuvanje izvornog koda.

## 8. Virtuelno Python okruženje

Projekat koristi virtuelno Python okruženje radi izolacije biblioteka i zavisnosti od ostalih Python projekata.

Za kreiranje virtuelnog okruženja koristi se:

```bash
python -m venv .venv
```

Aktiviranje na Windows PowerShell-u:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ako PowerShell blokira izvršavanje skripte, potrebno je pokrenuti:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Zatim ponovo aktivirati okruženje:

```powershell
.\.venv\Scripts\Activate.ps1
```

Nakon aktiviranja okruženja, naziv `(.venv)` prikazuje se u terminalu.

## 9. Instalacija zavisnosti

Nakon aktiviranja virtuelnog okruženja, potrebno je instalirati biblioteke iz datoteke `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

## 10. Pokretanje aplikacije

U terminalu, iz glavnog direktorijuma projekta, pokrenuti:

```bash
python -m streamlit run app.py
```

Nakon pokretanja, Streamlit otvara aplikaciju u internet pregledaču.

## 11. Testiranje projekta

Testiranje se pokreće sledećom komandom:

```bash
python -m unittest -v
```

Testovi proveravaju osnovne funkcionalnosti sistema, uključujući obradu činjenica, aktiviranje pravila i ponašanje u različitim situacijama.

U trenutnoj verziji projekta uspešno je izvršeno svih **15 automatskih testova**.

## 12. Struktura projekta

```text
CS360-SkinExpert/
│
├── app.py
├── test_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

Virtuelna okruženja `.venv` i `.venv_test` ne postavljaju se na GitHub, već se koriste lokalno.

## 13. Ograničenja i odgovorna upotreba

SkinExpert je edukativni ekspertski sistem za formiranje osnovne rutine nege kože.

Sistem ne postavlja medicinske dijagnoze, ne preporučuje terapiju i ne zamenjuje dermatologa ili drugog zdravstvenog stručnjaka.

Preporuke su zasnovane na unapred definisanim pravilima i ograničenom skupu činjenica. Sistem ne može da obuhvati sve moguće karakteristike kože, reakcije i sastojke kozmetičkih proizvoda.

Korisnik treba da proverava deklaracije proizvoda i prisustvo poznatih alergena.

## 14. Korišćenje AI alata

Generativni AI alat korišćen je kao pomoć pri razradi projekta, pisanju i proveri programskog koda, otklanjanju grešaka i pripremi dokumentacije.

Implementacija je proveravana izvršavanjem aplikacije i testnih scenarija.

Autor projekta odgovoran je za razumevanje i objašnjenje korišćenih metoda, baze znanja, pravila zaključivanja, prioriteta i rezultata testiranja.

## 15. GitHub repozitorijum

Izvorni kod projekta, dokumentacija i istorija izmena dostupni su na sledećoj adresi:

[https://github.com/jovanmarijancic-cloud/CS360-SkinExpert](https://github.com/jovanmarijancic-cloud/CS360-SkinExpert)