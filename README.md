# SkinExpert – ekspertski sistem za osnovnu negu kože

## Opis
Python/Streamlit aplikacija koja koristi ručno definisanu bazu od 28 IF-THEN pravila za formiranje osnovne, nemedicinske rutine nege kože.

## Činjenice
Tip kože, osetljivost, akne, crvenilo, zatezanje, korišćenje SPF-a, nivo izlaganja suncu, poznate alergije, nepoznate alergije i postojeće kategorije proizvoda.

## Metod veštačke inteligencije
Sistem koristi Forward Chaining: proverava uslove pravila nad unetim činjenicama i aktivira sva pravila čiji su uslovi ispunjeni. Konflikti se rešavaju prioritetima. Alergijska i bezbednosna pravila imaju najveći prioritet.

## Funkcionalnosti
- 28 dokumentovanih IF-THEN pravila
- jutarnja i večernja rutina
- upozorenja za alergije i nedovoljno informacija
- postojeći proizvodi i nivo izlaganja suncu
- prikaz aktiviranih pravila i objašnjenja
- 25 testnih scenarija i granični test
- CSV izvoz rezultata

## Pokretanje
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Testiranje
```bash
python -m unittest -v
```

## Ograničenja i odgovorna upotreba
Sistem je edukativan i nije medicinski alat. Ne postavlja dijagnoze, ne preporučuje terapiju i ne zamenjuje dermatologa ili drugog zdravstvenog stručnjaka. Korisnik treba da proverava deklaracije proizvoda i poznate alergene.

## Korišćenje AI alata
AI alat je korišćen kao pomoć pri razradi, pisanju i proveri programskog koda i dokumentacije. Autor treba da razume i može da objasni implementaciju, bazu pravila, Forward Chaining, prioritete i rezultate testiranja.
