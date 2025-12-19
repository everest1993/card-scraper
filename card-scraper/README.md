# Card-Scraper – Ricerca di Carte TCG con Scraping (Selenium)

Card-Scraper è uno script Python che combina:

- **scraping** (con Selenium)
- **filtri strutturati** (condizione, lingua, prezzo massimo)
- **deduplica dei risultati** (miglior prezzo per URL)

per trovare **inserzioni che rispettano i criteri di ricerca**.

---

## Disclaimer sullo Scraping

> Lo scraping con Selenium è incluso **solo a scopo dimostrativo ed educativo**.  
> Fare scraping reale su siti in produzione può:
> - violare i **Termini di Servizio**,
> - violare le **policy** del sito,
> - in alcuni casi entrare in conflitto con la **normativa vigente**.
>
> Automatizzare l’accesso a siti web senza permesso **non è una buona pratica**: può causare problemi legali, etici e tecnici (ban IP, carico eccessivo sui server, ecc.).

---

## Funzionalità Principali

- **Navigazione automatica** tramite **Selenium**
  - chiusura banner cookie (se presente)
- **Ricerca per nome** tramite la search bar della pagina
- Estrazione dei dati:
  - **condition**
  - **language**
  - **price**
  - **url**
- **Filtri**:
  - condizione (es. `NM`)
  - lingua (case-insensitive)
  - prezzo massimo (`max_price`)
- **Deduplica**: per ogni URL mantiene il **prezzo più basso** trovato

---

## Come Funziona

1. **Input dell’utente**  
   L’utente specifica:
   - nome carta (`card_name`)
   - condizione (`condition`)
   - lingua (`language`)
   - prezzo massimo (`max_price`)
   - categoria (tramite URL configurato, es. `MAGIC_URL`)

2. **Apertura pagina (Selenium)**  
   - Lo script apre il browser (Chrome) in modalità:
     - **incognito**
     - **headless**
   - Naviga verso l’URL scelto (definito in `config.py`).

3. **Chiusura cookie (se presenti)**  
   - Se il banner cookie è presente, lo script prova a chiuderlo.
   - Se non è presente, continua senza bloccare l’esecuzione.

4. **Ricerca e raccolta URL risultati**  
   - Compila la search bar con `card_name`.
   - Raccoglie i link dei risultati (href delle card).

5. **Parsing delle pagine e filtri**  
   - Per ogni URL trovato, apre la pagina e cerca la tabella delle vendite.
   - Per ogni riga:
     - legge condizione, lingua e prezzo
     - converte il prezzo in `float`
     - salva solo gli elementi che rispettano i criteri:
       - `item_condition == condition`
       - `item_language.lower() == language.lower()`
       - `item_price <= max_price`

6. **Output**  
   - Ritorna la lista dei risultati filtrati.

---

## Avvio

1.	Seleziona la categoria di TCG da ricercare tramite le costanti:
	•	MAGIC_URL
	•	POKEMON_URL
	•	ONE_PIECE_URL

2.	Modifica i filtri nella funzione chiamata nel main (es. nome carta, condizione, lingua, prezzo massimo).
	
3.	Avvia lo script python price_advisor.py

4.	Attendi la visualizzazione dei risultati in output.

---

## Licenza

Questo progetto è rilasciato sotto licenza MIT￼.

La licenza MIT consente di:
-	usare il software per qualsiasi scopo,
-	copiarlo, modificarlo, fonderlo in altri progetti,
-	pubblicarlo, distribuirlo, sublicenziarlo e venderlo,

a condizione di conservare il copyright e il testo della licenza.

---

## Contribuire

Contributi, bugfix e idee sono benvenuti.

Linee guida di base:
1.	Forka il repository su GitHub.
2.	Crea un branch dedicato.
3.	Assicurati che il codice:
   -	non introduca regressioni evidenti,
   -	mantenga il focus didattico,
   -	non incoraggi scraping aggressivo su siti reali.
4.	Fai commit chiari (messaggi esplicativi).
5.	Fai push del branch e apri una Pull Request descrivendo:
   -	cosa hai cambiato,
   -	perché,
   -	come testare la modifica.

---

## Nota Legale ed Etica (Reminder Finale)

1. Rispetta sempre i Termini di Servizio dei siti che non controlli.
2. Quando possibile, preferisci:
-	API ufficiali messe a disposizione dal sito,
-	dataset open data,
-	sandbox / siti di test.
3. Limita il numero di richieste, evita scraping aggressivo, rispetta i server altrui.
4.	Considera questo progetto come un esempio didattico.