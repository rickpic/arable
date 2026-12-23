"""Libri, corsi e siti da cui vengono gli appunti di Arable. Gratis o a pagamento, sempre segnato.

(tipo, titolo, autore, per cosa, link, gratis)
"""

FONTI = [
    ("Libro", "Spoken Lebanese: A Phonetic Textbook", "Maksoud N. Feghali", "La grammatica del libanese parlato, con dialoghi in trascrizione fonetica. Su archive.org c'è l'edizione del 1999 in prestito.", "https://archive.org/details/spokenlebanese00maks", False),
    ("Libro", "Levantine Arabic Verbs", "Matthew Aldrich (Lingualism)", "Le tabelle di coniugazione dei verbi levantini, presente, passato, imperativo.", "https://lingualism.com", False),
    ("Libro", "Levantine Colloquial Arabic Vocabulary", "Matthew Aldrich (Lingualism)", "Vocabolario per temi; l'audio (oltre quattro ore, voce libanese) si scarica gratis.", "https://lingualism.com/products/levantine-colloquial-arabic-vocabulary", False),
    ("Libro", "Lebanese Arabic Dardashi", "Lingualism", "25 conversazioni libanesi con trascrizione e vocabolario; il campione PDF è gratuito.", "https://media2.lingualism.com/wp-content/uploads/SAMPLE-Lebanese-Arabic-Dardashi-Lingualism.pdf", True),
    ("Libro", "Lebanese Arabic Phrasebook", "Hiba Najem", "Il frasario dell'autrice delle 41 lezioni su YouTube.", "https://www.youtube.com/watch?v=hTP3-Ywdw0o", False),
    ("Libro", "Alif Baa", "Brustad, Al-Batal, Al-Tonsi", "Il manuale universitario per l'alfabeto e i suoni dell'arabo standard.", "https://press.georgetown.edu", False),
    ("Libro", "Al-Kitaab fii Taʿallum al-ʿArabiyya", "Brustad, Al-Batal, Al-Tonsi", "Il corso di arabo standard più usato nelle università, con il dialetto levantino accanto.", "https://press.georgetown.edu", False),
    ("Libro", "Fast Track to Reading and Writing Arabic", "Imran Alawiye", "Leggere e scrivere in 8 lezioni: il libro delle sue lezioni su YouTube.", "https://www.youtube.com/playlist?list=PLWl0zRDk50wKgPaMbjzzF4MhDWIi5YRRc", False),
    ("Corso", "FSI Levantine Arabic (pronuncia)", "Foreign Service Institute", "Il corso di pronuncia levantina del Dipartimento di Stato americano: di pubblico dominio, testo e audio gratis.", "https://www.fsi-language-courses.org/fsi-levantine-arabic-course/", True),
    ("Corso", "Levantine Arabic (Wikibooks)", "Wikibooks", "Un manuale aperto di levantino: grammatica, pronomi, verbi.", "https://en.wikibooks.org/wiki/Levantine_Arabic", True),
    ("Corso", "Madinah Arabic", "madinaharabic.com", "Corsi gratuiti di arabo standard: lettura, grammatica, vocabolario.", "https://www.madinaharabic.com/arabic-course", True),
    ("Corso", "Five College Center: Levantine", "Five Colleges", "Video di parlanti levantini con trascrizioni, per l'ascolto.", "https://langmedia.fivecolleges.edu/legacy/arabic/levantine/index.html", True),
    ("Corso", "UCLA Phonetics Archive: North Levantine", "UCLA", "Registrazioni di parole dette da parlanti del Levante del nord (libanese e siriano).", "https://archive.phonetics.ucla.edu/Language/APC/apc.html", True),
    ("Corso", "Lebanese Arabic Institute", "Beirut", "Scuola di libanese e MSA con corsi online a pagamento; materiali «Lebanese Arabic from Scratch».", "https://lebanesearabicinstitute.com/", False),
    ("Corso", "Arabic for Beginners (LAU)", "Lebanese American University", "Corso online che collega l'MSA al dialetto libanese.", "https://online.lau.edu.lb/programs/arabic-beginners/", False),
    ("Corso", "Speaking Lebanese (Angela)", "Learn Levantine Arabic", "Il programma completo dell'autrice del corso per principianti su YouTube.", "https://speakinglebanese.learnworlds.com/", False),
    ("Sito", "Talk In Arabic: YouTuber levantini", "talkinarabic.com", "Una lista di canali in levantino da guardare per abituare l'orecchio.", "https://talkinarabic.com/levantine-arabic-youtube-channels", True),
    ("Sito", "Talk In Arabic: serie per chi impara il libanese", "talkinarabic.com", "Programmi e serie libanesi consigliati per livello.", "https://talkinarabic.com/shows-to-learn-lebanese-arabic", True),
    # i libri che hai dato ad Arable: usati come fonte per regole, temi e vocabolario; i testi di Arable sono scritti da noi
    ("Libro", "A Student Grammar of Modern Standard Arabic", "Eckehard Schulz", "La grammatica di riferimento dell'MSA: radice e schema, le tabelle dei verbi (forme I–X, verbi deboli), i nomi derivati. Base del capitolo 22.", "https://www.cambridge.org/", False),
    ("Libro", "Lughatuna al-Fusha, libri 1–5", "Samia Louis", "Un corso di MSA in cinque volumi: dall'alfabeto e dalle presentazioni (libro 1) ai testi di politica, media e società (libri 4 e 5). Base dei capitoli 22 e 23.", "https://aucpress.com/", False),
    ("Libro", "The Connectors in Modern Standard Arabic", "Ahmed Taher Hassanein, Nariman Naili Al-Warraki", "27 lezioni sui connettivi dell'MSA scritto, con testi autentici ed esercizi graduati. Base del capitolo 21.", "https://aucpress.com/", False),
    ("Libro", "Arabic Idioms (The Art of Speech)", "Hussein Maxos", "Un dizionario di circa 1600 modi di dire siriani e arabi, con traduzione letterale e significato. Base del capitolo 20.", "https://www.google.com/search?tbm=bks&q=Hussein+Maxos+Arabic+Idioms", False),
    ("Libro", "Levantine Arabic for Non-Natives: A Proficiency-Oriented Approach", "Lutfi Hussein", "Un corso di levantino per situazioni (banca, albergo, posta, casa) con le tabelle delle classi di verbi. Usato per i verbi nuovi e per il capitolo 16.", "https://www.google.com/search?tbm=bks&q=Levantine+Arabic+for+Non-Natives+Lutfi+Hussein", False),
    ("Libro", "Conversational Arabic Quick and Easy: Lebanese Dialect", "Yatir Nitzany", "Vocabolario e frasi del libanese con il metodo della «traduzione a specchio»; note sui suffissi e sui due «se». Usato per i capitoli 8 e 21.", "https://www.google.com/search?tbm=bks&q=Conversational+Arabic+Quick+and+Easy+Lebanese+Nitzany", False),
    ("Libro", "Learn Lebanese Arabic in 30 Minutes", "JK Styles", "Un frasario tascabile in arabizi libanese: saluti, problemi, numeri e durate, soldi, viaggio. Usato per i capitoli 6 e 16.", "https://www.google.com/search?tbm=bks&q=Learn+Lebanese+Arabic+in+30+Minutes+Styles", False),
]
