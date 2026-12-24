# ARABLE · documentazione

Un sito statico (HTML, CSS e JavaScript senza librerie) più un piccolo server Python. Tutti i contenuti stanno in file Python leggibili in `tools/dati/`; `tools/build.py` li controlla, genera gli esercizi e scrive `dati.js`.

## Le due versioni

Arable contiene **Libanle** (il libanese) e **MSArable** (l'arabo standard). Ogni capitolo ha una versione: `"tutti"` (alfabeto, lettura, confronto), `"leb"` o `"msa"`. Il sito mostra solo i capitoli, le lezioni e gli esercizi della versione scelta (`S.ver` in `app.js`, `data-ver` su `<html>`, che in CSS cambia il colore delle bande con `--band`).

- **Parole**: le parole di `parole.py` hanno il libanese e, quasi sempre, l'MSA. Un tema ha il capitolo di Libanle in `parole.TEMI` (o `None`) e quello di MSArable in `msa.TEMI_ESISTENTI`. In MSArable una forma MSA compare una volta sola: `build.py` segna con `mp` la prima. Le parole solo MSA stanno in `msa.PAROLE` e hanno `solo`.
- **Esercizi**: gli id degli esercizi di MSArable cominciano con `ms-` (parole), `om-`/`fm-` (frasi), `pl-`/`ps-` (plurali), `dm-`/`dp-` (maṣdar e participi), `cm-<verbo>-` (coniugazioni), `gc-` (frasi da completare).
- **Corso**: ogni modulo di `corso.py` ha `v`.
- **Salvataggio**: le flashcard di MSArable hanno la chiave `m` + id della parola; filtri, sfida del giorno e prove sono per versione.
- Aprendo un indirizzo dell'altra versione (`#impara-…`, `#es-…`, `#corso-…`) il sito cambia versione da solo.

## I file

| File | Che cosa fa |
| --- | --- |
| `index.html` | Le sei sezioni (Oggi, Impara, Allenamento, Corso, Parole, Prova), la scheda dell'esercizio e le finestre. |
| `style.css` | La grafica: i colori della bandiera, il tema chiaro e quello scuro, il telefono. |
| `app.js` | Tutta l'app: indirizzi, esercizi, sfida del giorno, flashcard, prova a tempo, corso, salvataggio. |
| `dati.js` | Generato da `tools/build.py`: **non modificarlo a mano**. |
| `serve.py` | Server locale sulla porta 8779: niente cache, richieste Range per i video, `/api/media`. Con `--rete` si apre anche agli altri dispositivi della rete Wi-Fi e scrive l'indirizzo da usare sull'iPhone. |
| `Mac/Apri ARABLE.command`, `Windows/Avvia ARABLE.bat`, `avvia.sh` | Accendono il server e aprono il browser. |
| `icon.svg` | L'icona: la bandiera con il cedro. |
| `icone/` | L'icona in PNG per l'iPhone (`apple-touch-icon.png`, 180 px) e per il manifest (192 e 512 px), senza angoli: li arrotonda il telefono. |
| `manifest.webmanifest` | Nome, colori e icone per installare il sito sulla schermata Home. |
| `sw.js` | Il service worker: prima la rete, poi la copia salvata; non salva i video di `media/`. Funziona su `https` e su `localhost`. |
| `media/` | I video scaricati (`<id YouTube>.mp4`) e i loro sottotitoli (`.vtt`). |
| `tools/dati/*.py` | I contenuti. |
| `tools/build.py` | Controlla i contenuti e genera `dati.js`. |
| `tools/scarica.py` | Scarica con yt-dlp le lezioni di un modulo in `media/`. |

## I contenuti

| File | Dentro |
| --- | --- |
| `alfabeto.py` | Le 28 lettere (nome, forma, arabizi, suono, che cosa cambia in libanese, se è solare, se si lega, un esempio), hamza, tā' marbūṭa e alif maqṣūra, le harakāt, le cifre, ~60 parole vocalizzate per imparare a leggere, 20 regole di pronuncia MSA → libanese. |
| `parole.py` | 728 parole in 33 temi: libanese in arabo, arabizi (le varianti separate da ` / `), italiano, MSA in arabo e in trascrizione, livello 1–3. `TEMI` dà il capitolo di Libanle (`None` se il tema è solo di MSArable). |
| `msa.py` | MSArable: i 22 capitoli, il capitolo MSA dei temi di `parole.py`, 9 temi solo MSA (204 parole), 103 frasi, 41 frasi da completare, 35 plurali, 24 maṣdar e participi, 26 verbi regolari (forme I–X, le vocali le calcola `build.py`), 8 verbi deboli scritti a mano, 6 dialoghi, 20 curiosità. |
| `msa_lezioni.py` | Le 39 lezioni di MSArable; il blocco `("coniugam", id)` mostra la tabella di un verbo MSA. |
| `verbi.py` | 22 verbi libanesi coniugati al presente e al passato per le otto persone; il futuro lo calcola `build.py` (ra7 + presente senza b-). |
| `frasi.py` | 140 frasi libanesi per capitolo (per «Metti in ordine» e «Capisci la frase») e 23 coppie MSA / libanese. |
| `dialoghi.py` | 15 dialoghi con tre domande ciascuno: sono i boss dei capitoli. |
| `libri.py` | Gli esercizi nati dai libri: 27 frasi MSA da completare (connettivi e negazione), 27 verbi da riconoscere per forma (I–X), 20 parole da ricondurre alla radice, 17 formule con la risposta fissa. |
| `lezioni.py` | I capitoli di Libanle e quelli comuni, con la versione (`"tutti"` o `"leb"`), e 55 lezioni fatte di blocchi: `p`, `ex`, `tab`, `box`, `alfabeto`, `harakat`, `coniuga`, `parole`, `video`. |
| `corso.py` | Gli 8 canali YouTube e i 15 moduli del Corso, con gli id dei video e gli appunti. |
| `fonti.py` | Libri, corsi e siti citati. |

Dopo ogni modifica:

```bash
python3 tools/build.py
```

Il build si ferma con un messaggio in italiano se trova un errore: una parola senza arabo o senza MSA, una parola solo MSA che c'è già in `parole.py`, un id di video scritto male o ripetuto, una lezione che rimanda a un tema, a un verbo o a un capitolo che non esiste o che non c'è nella sua versione, un capitolo senza esercizi, due opzioni uguali nella stessa domanda. Gli esercizi sono generati con un caso «con il seme» (l'id dell'esercizio), quindi lo stesso contenuto dà sempre le stesse domande e i progressi salvati restano validi.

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

`speechSynthesis` con la prima voce `ar-LB`, poi `ar-SY`, `ar-JO`, `ar-PS`, poi qualunque voce araba. Le voci di sistema leggono l'arabo standard, quindi sul libanese l'accento non è quello giusto (per esempio leggono la qāf dove un libanese fa il colpo di glottide). Su iPhone Safari fa parlare la pagina solo dopo un tocco: al primo clic `app.js` pronuncia una frase vuota e muta, e da lì il ▶ funziona. Ogni frase passa da `utt()`, che la tiene in memoria (Chrome altrimenti perde gli eventi) e controlla che parta davvero: se finisce in meno di 150 ms senza l'evento `start`, il browser non ha parlato (succede nel browser dell'app Claude) e un avviso dice di aprire il sito in Safari o in Chrome. Le frasi interrotte da `zitto()` non contano come guasti. «Prova la voce», nella finestra di aiuto, mostra lo stato.

## iPhone

`index.html` ha `viewport-fit=cover`, le meta `apple-mobile-web-app-*`, l'icona `apple-touch-icon` e il manifest. In `style.css` la barra in alto usa `env(safe-area-inset-top)`, quella in basso `env(safe-area-inset-bottom)`; sui telefoni (`hover: none` e `pointer: coarse`) i bottoni salgono a 42–50 px e il suggerimento dei tasti sparisce. Sotto i 430 px il nome «Arable» lascia posto all'interruttore delle versioni. Le flashcard si girano con un tocco e si valutano scorrendo.

## Grafica

Pantone ufficiali della bandiera: rosso 485 C `#DA291C`, verde 356 C `#007A3D`. In MSArable le bande sono verdi (`--band`). Le due bande rosse incorniciano ogni pagina (barra e piede) e la prima schermata di Oggi è la bandiera 1:2:1 con il cedro che tocca le due bande. Il verde è l'unico colore acceso; il rosso sui dati vuol dire solo «sbagliato». Caratteri: Anton per i titoli (come in PYTHONLE), Inter per il testo, Noto Naskh Arabic per l'arabo. Il cedro è disegnato in `app.js` (`cedarPaths`).
