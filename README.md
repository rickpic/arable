# ARABLE

La sorella di PYTHONLE, per imparare l'arabo in italiano. Gira sul tuo computer (e sull'iPhone) e salva i progressi nel browser. Ha due versioni, che si scelgono con l'interruttore in alto:

- **Libanle**: il libanese, l'arabo che si parla a Beirut, scritto anche in arabizi. 23 capitoli, 45 lezioni, 692 parole in 31 temi, 3778 esercizi, 14 dialoghi, 131 video.
- **MSArable**: l'arabo standard (MSA), quello dei libri, dei giornali e del telegiornale in tutto il mondo arabo. 26 capitoli, 59 lezioni, 842 parole in 40 temi, 3892 esercizi, 8 dialoghi, 34 verbi coniugati dalla forma I alla X e nei verbi deboli.

L'alfabeto, la lettura e il capitolo «MSA e libanese a confronto» stanno in tutte e due. Ogni parola mostra accanto la forma dell'altra versione, quando c'è. I progressi delle due versioni sono separati: flashcard, sfida del giorno, filtri e prove.

In ogni versione ci sono:

- **Impara**: le lezioni in italiano, dall'alfabeto ai modi di dire (Libanle) o alla grammatica e ai testi di giornale (MSArable). Ogni parola ha il ▶ per sentirla. Nella lezione sulle 28 lettere puoi ascoltare tutto l'alfabeto, sentire ogni lettera da sola, con le tre vocali e nella parola d'esempio, e giocare a «che lettera senti?».
- **Allenamento**: in tutto 6870 esercizi di 13 tipi (lettere, leggi, suoni del libanese, significato, traduci, scrivi, ascolto, metti in ordine, coniuga, MSA → libanese, grammatica, botta e risposta, dialoghi «boss»), con filtri per capitolo, livello, tipo e stato.
- **Corso**: 143 lezioni video gratuite di YouTube in 15 moduli che seguono i capitoli, con gli appunti in italiano e la spunta per le lezioni viste.
- **Parole**: le flashcard a cinque scatole e un dizionario da cercare.
- **Oggi**: la sfida del giorno, dieci domande uguali per tutti, con il risultato da copiare come in Wordle.
- **Prova**: un test a tempo con il punteggio in percentuale.

I colori sono quelli della bandiera libanese: le bande sono la barra in alto e il piede di ogni pagina, il bianco è dove si studia e il cedro verde segna l'azione principale e le risposte giuste. In Libanle le bande sono rosse, in MSArable verdi, così si vede subito in che versione sei.

## Aprire il sito

Il modo più semplice: **[rickpic.github.io/arable](https://rickpic.github.io/arable/)**, dal computer o dall'iPhone, senza installare niente. I progressi restano nel browser che usi.

Per averlo sul tuo computer (e per guardare i video scaricati in `media/`):

Serve **Python 3** ([python.org](https://www.python.org/downloads/)).

- **Mac**: doppio clic su `Mac/Apri ARABLE.command`. La prima volta macOS può bloccarlo: clic destro → Apri → Apri. Si apre il browser su `http://localhost:8779`; lascia aperta la finestra del Terminale mentre usi il sito.
- **Windows**: doppio clic su `Windows/Avvia ARABLE.bat`.
- **A mano**: `python3 serve.py` e poi apri `http://localhost:8779`.

Va aperto dal server e non con un doppio clic su `index.html`: YouTube non mostra i video nelle pagine aperte come file, e il server serve anche i video che scarichi.

PYTHONLE usa la porta 8778 e ARABLE la 8779, quindi possono stare accesi tutti e due.

## Sull'iPhone

Il sito è fatto anche per il telefono: le sezioni stanno in una barra in basso, a portata di pollice, la banda in alto passa sotto la tacca e le flashcard si girano con un tocco e si valutano scorrendo (a destra «la sapevo», a sinistra «non la sapevo»).

Per aprirlo dall'iPhone, con il telefono e il computer nella stessa rete Wi-Fi:

```bash
python3 serve.py --rete
```

Il server scrive l'indirizzo da aprire in Safari (per esempio `http://192.168.1.20:8779`). Poi Condividi → **Aggiungi alla schermata Home**: Arable diventa un'icona con il cedro e si apre a tutto schermo. Con `--rete` il sito si vede da tutti i dispositivi della tua rete finché il server è acceso; senza, solo dal computer.

Ancora più semplice: apri [rickpic.github.io/arable](https://rickpic.github.io/arable/) in Safari e aggiungilo alla schermata Home da lì. Su quell'indirizzo il service worker (`sw.js`) salva il sito alla prima visita, e poi funziona anche **senza internet** (i video del Corso no: quelli vengono da YouTube). Da `http://192.168.…` l'iPhone non permette il funzionamento offline.

Per la voce sull'iPhone: Impostazioni → Accessibilità → Contenuti letti → Voci → Arabo. Il ▶ parte dopo il primo tocco sulla pagina: è una regola di Safari.

## La voce

Il ▶ usa la voce araba del sistema. Su Mac: Impostazioni di Sistema → Accessibilità → Contenuti letti → Voce di sistema → Gestisci voci → Arabo (sull'iPhone vedi sopra). Legge con l'accento dell'arabo standard: per MSArable va bene, per il suono vero del libanese ci sono i video del Corso.

Se il ▶ non si sente:

- **sull'iPhone** togli il silenzioso (il tasto sul lato) e alza il volume: il silenzioso spegne anche la voce di Safari;
- **nel browser dentro l'app Claude** la voce non c'è proprio: apri il sito in Safari o in Chrome;
- in **?** (Come funziona) c'è il tasto «Prova la voce», che dice quale voce usa il browser e se parte davvero.

## Guardare i video senza internet

Metti un video nella cartella `media` con l'id YouTube come nome (`media/<id>.mp4`, e se vuoi i sottotitoli `media/<id>.it.vtt`): il Corso lo riproduce da lì. Per scaricare un modulo intero, con [yt-dlp](https://github.com/yt-dlp/yt-dlp) installato:

```bash
python3 tools/scarica.py
```

```bash
python3 tools/scarica.py m1
```

Il primo comando elenca i moduli, il secondo scarica il modulo `m1`. I video restano dei loro autori: scaricali solo per studiare.

## Le fonti

I canali delle lezioni video:

- [Lebanese Arabic with Hiba](https://www.youtube.com/@lebanesearabicwithhiba), Hiba Najem
- [Learn Levantine Arabic](https://www.youtube.com/@spokenlevantinelebanesearabic), Angela
- [freelanguagevideos](https://www.youtube.com/@freelanguagevideos), «500 Lebanese Phrases for Beginners»
- [Lebanese Made Easy](https://www.youtube.com/@Lebanesemadeeasy)
- Shami Speaker
- [Imran Alawiye](https://www.youtube.com/@ImranAlawiye-gatewaytoarabic), autore di «Gateway to Arabic»
- [ArabicPod101](https://www.youtube.com/@ArabicPod101)
- [Learn Arabic with Asmae](https://www.youtube.com/@learnarabicwithasmae1)

I libri e i corsi da cui vengono gli appunti (l'elenco completo, con i link, è nel Corso):

- Eckehard Schulz, *A Student Grammar of Modern Standard Arabic* (Cambridge University Press): l'ordine della grammatica di MSArable, dai pronomi ai verbi deboli, ai participi, a kāna e inna, alle relative e alle condizionali, ai numeri e ai mesi
- Samia Louis, *Lughatuna al-Fusha*, libri 1–5 (AUC Press): i temi di MSArable, dal presentarsi, la giornata e la città fino a politica, media, disoccupazione, istruzione, povertà
- Ahmed Taher Hassanein e Nariman Naili Al-Warraki, *The Connectors in Modern Standard Arabic* (AUC Press): i connettivi
- Hussein Maxos, *Arabic Idioms*: i modi di dire e le formule con la risposta fissa
- Lutfi Hussein, *Levantine Arabic for Non-Natives*: situazioni e verbi del levantino
- Yatir Nitzany, *Conversational Arabic Quick and Easy: Lebanese Dialect*, e JK Styles, *Learn Lebanese Arabic in 30 Minutes*: frasi, preposizioni, numeri e viaggio

- Maksoud N. Feghali, [*Spoken Lebanese*](https://archive.org/details/spokenlebanese00maks)
- Matthew Aldrich, *Levantine Arabic Verbs* e *Levantine Colloquial Arabic Vocabulary* ([Lingualism](https://lingualism.com)), e [*Lebanese Arabic Dardashi*](https://media2.lingualism.com/wp-content/uploads/SAMPLE-Lebanese-Arabic-Dardashi-Lingualism.pdf)
- Brustad, Al-Batal, Al-Tonsi, *Alif Baa* e *Al-Kitaab* (Georgetown University Press)
- [FSI Levantine Arabic](https://www.fsi-language-courses.org/fsi-levantine-arabic-course/), [Wikibooks: Levantine Arabic](https://en.wikibooks.org/wiki/Levantine_Arabic), [Madinah Arabic](https://www.madinaharabic.com/arabic-course), [Five College Center](https://langmedia.fivecolleges.edu/legacy/arabic/levantine/index.html), [UCLA Phonetics Archive](https://archive.phonetics.ucla.edu/Language/APC/apc.html)
- [Lebanese Arabic Institute](https://lebanesearabicinstitute.com/), [LAU Arabic for Beginners](https://online.lau.edu.lb/programs/arabic-beginners/), [Talk In Arabic](https://talkinarabic.com/levantine-arabic-youtube-channels)

I testi di Arable sono scritti apposta: dai libri vengono le regole, i temi e il vocabolario, non le pagine. I libri non sono nel progetto.

Come funziona dentro, e come aggiungere parole, frasi, lezioni o video: [DOCUMENTAZIONE.md](DOCUMENTAZIONE.md).
