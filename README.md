# ARABLE

La sorella di PYTHONLE, per imparare **il libanese** (l'arabo che si parla a Beirut) e **l'arabo standard** (MSA, quello che si legge in tutto il mondo arabo). Gira sul tuo computer e salva i progressi nel browser. Contiene:

- **Impara**: 51 lezioni in italiano divise in 24 capitoli, dall'alfabeto fino ai modi di dire, ai connettivi, alla grammatica dell'MSA e alla lingua dei giornali. Ogni parola ha il ▶ per sentirla. Nella lezione sulle 28 lettere puoi ascoltare tutto l'alfabeto, sentire ogni lettera da sola, con le tre vocali e nella parola d'esempio, e giocare a «che lettera senti?».
- **Allenamento**: 3509 esercizi di 13 tipi (lettere, leggi, suoni del libanese, significato, traduci, scrivi in arabizi, ascolto, metti in ordine, coniuga in libanese e in MSA, MSA → libanese, grammatica, botta e risposta e undici dialoghi «boss»), con filtri per capitolo, livello, tipo e stato.
- **Corso**: 143 lezioni video gratuite di YouTube in 15 moduli che seguono i capitoli, con gli appunti in italiano e la spunta per le lezioni viste.
- **Parole**: 589 parole libanesi in 27 temi, con la forma MSA accanto, in flashcard a cinque scatole e in un dizionario da cercare.
- **Oggi**: la sfida del giorno, dieci domande uguali per tutti, con il risultato da copiare come in Wordle.
- **Prova**: un test a tempo con il punteggio in percentuale.

I colori sono quelli della bandiera libanese: le due bande rosse sono la barra in alto e il piede di ogni pagina, il bianco è dove si studia e il cedro verde segna l'azione principale e le risposte giuste.

## Aprire il sito

Serve **Python 3** ([python.org](https://www.python.org/downloads/)).

- **Mac**: doppio clic su `Mac/Apri ARABLE.command`. La prima volta macOS può bloccarlo: clic destro → Apri → Apri. Si apre il browser su `http://localhost:8779`; lascia aperta la finestra del Terminale mentre usi il sito.
- **Windows**: doppio clic su `Windows/Avvia ARABLE.bat`.
- **A mano**: `python3 serve.py` e poi apri `http://localhost:8779`.

Va aperto dal server e non con un doppio clic su `index.html`: YouTube non mostra i video nelle pagine aperte come file, e il server serve anche i video che scarichi.

PYTHONLE usa la porta 8778 e ARABLE la 8779, quindi possono stare accesi tutti e due.

## La voce

Il ▶ usa la voce araba del sistema. Su Mac: Impostazioni di Sistema → Accessibilità → Contenuti letti → Voce di sistema → Gestisci voci → Arabo. Legge con l'accento dell'arabo standard: per il suono vero del libanese ci sono i video del Corso.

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

- Eckehard Schulz, *A Student Grammar of Modern Standard Arabic* (Cambridge University Press): radici, schemi, forme del verbo, casi
- Samia Louis, *Lughatuna al-Fusha*, libri 1–5 (AUC Press): il percorso dell'MSA fino ai testi di politica e media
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
