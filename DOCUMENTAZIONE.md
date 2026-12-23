# ARABLE · documentazione

Un sito statico (HTML, CSS e JavaScript senza librerie) più un piccolo server Python. Tutti i contenuti stanno in file Python leggibili in `tools/dati/`; `tools/build.py` li controlla, genera gli esercizi e scrive `dati.js`.

## I file

| File | Che cosa fa |
| --- | --- |
| `index.html` | Le sei sezioni (Oggi, Impara, Allenamento, Corso, Parole, Prova), la scheda dell'esercizio e le finestre. |
| `style.css` | La grafica: i colori della bandiera, il tema chiaro e quello scuro, il telefono. |
| `app.js` | Tutta l'app: indirizzi, esercizi, sfida del giorno, flashcard, prova a tempo, corso, salvataggio. |
| `dati.js` | Generato da `tools/build.py`: **non modificarlo a mano**. |
| `serve.py` | Server locale sulla porta 8779: niente cache, richieste Range per i video, `/api/media`. |
| `Mac/Apri ARABLE.command`, `Windows/Avvia ARABLE.bat`, `avvia.sh` | Accendono il server e aprono il browser. |
| `icon.svg` | L'icona: la bandiera con il cedro. |
| `media/` | I video scaricati (`<id YouTube>.mp4`) e i loro sottotitoli (`.vtt`). |
| `tools/dati/*.py` | I contenuti. |
| `tools/build.py` | Controlla i contenuti e genera `dati.js`. |
| `tools/scarica.py` | Scarica con yt-dlp le lezioni di un modulo in `media/`. |

## I contenuti

| File | Dentro |
| --- | --- |
| `alfabeto.py` | Le 28 lettere (nome, forma, arabizi, suono, che cosa cambia in libanese, se è solare, se si lega, un esempio), hamza, tā' marbūṭa e alif maqṣūra, le harakāt, le cifre, ~60 parole vocalizzate per imparare a leggere, 20 regole di pronuncia MSA → libanese. |
| `parole.py` | 589 parole in 27 temi: libanese in arabo, arabizi (le varianti separate da ` / `), italiano, MSA in arabo e in trascrizione, livello 1–3. |
| `verbi.py` | 22 verbi libanesi coniugati al presente e al passato per le otto persone; il futuro lo calcola `build.py` (ra7 + presente senza b-). |
| `frasi.py` | 121 frasi per capitolo (per «Metti in ordine» e «Capisci la frase») e 23 coppie MSA / libanese. |
| `dialoghi.py` | 11 dialoghi con tre domande ciascuno: sono i boss dei capitoli. |
| `libri.py` | Gli esercizi nati dai libri: 27 frasi MSA da completare (connettivi e negazione), 27 verbi da riconoscere per forma (I–X), 20 parole da ricondurre alla radice, 17 formule con la risposta fissa, 6 verbi MSA da coniugare (le forme con le vocali le calcola `build.py` dallo schema). |
| `lezioni.py` | I 24 capitoli e le 51 lezioni di Impara, fatte di blocchi: `p`, `ex`, `tab`, `box`, `alfabeto`, `harakat`, `coniuga`, `parole`, `video`. |
| `corso.py` | Gli 8 canali YouTube e i 15 moduli del Corso, con gli id dei video e gli appunti. |
| `fonti.py` | Libri, corsi e siti citati. |

Dopo ogni modifica:

```bash
python3 tools/build.py
```

Il build si ferma con un messaggio in italiano se trova un errore: una parola senza arabo o senza MSA, un id di video scritto male o ripetuto, una lezione che rimanda a un tema o a un verbo che non esiste, un capitolo senza esercizi, due opzioni uguali nella stessa domanda. Gli esercizi sono generati con un caso «con il seme» (l'id dell'esercizio), quindi lo stesso contenuto dà sempre le stesse domande e i progressi salvati restano validi.

## Gli esercizi

Ogni esercizio in `dati.js` ha `id`, `cap`, `liv` (1 facile, 2 medio, 3 difficile, 4 boss), `tipo`, `titolo`, `q` e, secondo il tipo:

- a scelta (`lettere`, `leggi`, `suoni`, `significato`, `traduci`, `ascolto`, `confronto`, `coniuga`, `grammatica`, `risposta`): `opz` (testi, oppure `{t, ar}` per arabizi e arabo) e `ok`, l'indice giusto; `opzAr` scrive le opzioni con il carattere arabo; `big` è il testo grande da leggere, `audio` quello che legge il ▶; con `nascondiAudio` il ▶ compare solo dopo la risposta, perché la frase letta conterrebbe la soluzione;
- `scrivi`: `acc`, le risposte accettate. Il confronto ignora maiuscole, trattini, spazi e apostrofi, tratta e/i e o/u come uguali e le lettere doppie come semplici, e conta come giusta una risposta a una lettera di distanza (due per le parole lunghe), mostrando come si scrive;
- `ordina`: `tessere`, le parole nell'ordine giusto, e `frase` in arabo;
- `dialogo`: `battute` (chi, arabo, arabizi, italiano) e tre `domande`.

## Ascoltare le lettere

Nella lezione `#impara-lettere` il blocco `alfabeto` ha tre modi:

- **toccare una lettera**: ne dice il nome e apre la scheda, con le tre sillabe (fatha, kasra, damma) e i tasti «Il nome», «Con le tre vocali», «L'esempio»;
- **Ascolta tutto l'alfabeto**: legge le 28 lettere in fila e illumina quella che sta leggendo; lo stesso tasto la ferma;
- **Gioca: che lettera senti?**: dice una lettera a caso e tu tocchi quella giusta sulla tabella.

In Allenamento ci sono anche due esercizi d'ascolto per lettera: «Che lettera senti?» (con le lettere che si confondono più facilmente come opzioni) e «Con che lettera comincia?» sulla parola d'esempio.

## Indirizzi

`#oggi`, `#impara-<lezione>`, `#allenamento`, `#es-<esercizio>`, `#corso-<modulo>`, `#parole`, `#prova`. Sono tutti semplici, quindi funzionano anche quando il sito è pubblicato come artifact.

## Salvataggio

Tutto in `localStorage`, chiave `arable.v1`: esercizi risolti e da ripassare, scatole delle flashcard, video visti, lezioni lette, giorni di studio (per la serie), sfide del giorno, prove, filtri, tema. Cambiando browser si riparte da zero.

- **Da ripassare**: un esercizio la cui ultima risposta era sbagliata.
- **Parole imparate**: una parola nella scatola 3 o oltre delle flashcard, oppure con almeno due esercizi risolti.
- **Flashcard**: cinque scatole; la parola torna dopo 0, 1, 3, 7 e 21 giorni; sbagliata, torna nella prima.
- **Sfida del giorno**: un esercizio per tipo, di livello 1 o 2, scelto con il seme della data: è la stessa per tutti. Conta la prima risposta.

## Video

Il Corso mostra, in quest'ordine:

1. il file in `media/<id>.mp4` (o `.webm`, `.m4v`), se `serve.py` lo trova: `/api/media` restituisce `{id: {video, subs}}`;
2. il video di YouTube nella pagina (youtube-nocookie), quando il sito è aperto da `http://localhost`;
3. un rimando a YouTube quando il sito è aperto come file o come artifact, dove i video di altri siti non si possono incorporare.

## Voce

`speechSynthesis` con la prima voce `ar-LB`, poi `ar-SY`, `ar-JO`, `ar-PS`, poi qualunque voce araba. Le voci di sistema leggono l'arabo standard, quindi sul libanese l'accento non è quello giusto (per esempio leggono la qāf dove un libanese fa il colpo di glottide).

## Grafica

Pantone ufficiali della bandiera: rosso 485 C `#DA291C`, verde 356 C `#007A3D`. Le due bande rosse incorniciano ogni pagina (barra e piede) e la prima schermata di Oggi è la bandiera 1:2:1 con il cedro che tocca le due bande. Il verde è l'unico colore acceso; il rosso sui dati vuol dire solo «sbagliato». Caratteri: Anton per i titoli (come in PYTHONLE), Inter per il testo, Noto Naskh Arabic per l'arabo. Il cedro è disegnato in `app.js` (`cedarPaths`).
