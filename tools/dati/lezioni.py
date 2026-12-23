"""Impara: le spiegazioni, in italiano semplice, per chi parte da zero.

CAPITOLI: (numero, titolo, sottotitolo, versione)
ARTICOLI: un argomento ciascuno, con blocchi:
  ("p", testo)                       un paragrafo (si può usare <b> e <i>)
  ("ex", [(arabo, arabizi, italiano)]) esempi da ascoltare
  ("tab", [intestazioni], [[celle]]) una tabella; le celle in caratteri arabi si riconoscono da sole
  ("box", tipo, titolo, testo)       tipo: immagina · msa (in arabo standard) · libro (nei libri) · attenzione
  ("alfabeto",)                      le 28 lettere, da toccare e ascoltare
  ("harakat",)                       le vocali brevi e gli altri segni
  ("coniuga", id del verbo)          la tabella di un verbo (presente, passato, futuro)
  ("parole", tema)                   il vocabolario di un tema, libanese e MSA
  ("video", id del modulo)           il modulo del corso video che spiega questo argomento
"""

CAPITOLI = [
    # (numero, titolo, sottotitolo, versione): "tutti" sta in Libanle e in MSArable, "leb" solo in Libanle.
    # I capitoli di MSArable sono in msa.py. L'ordine di Impara è: questi fino al 24, poi quelli di MSArable, poi il 19.
    (0, "Prima di cominciare", "Che arabo stai imparando", "tutti"),
    (1, "L'alfabeto", "28 lettere, da destra a sinistra", "tutti"),
    (2, "Vocali e lettura", "I segni sopra e sotto le lettere", "tutti"),
    (3, "I suoni del libanese", "Cosa cambia rispetto all'MSA", "leb"),
    (4, "Saluti e cortesia", "Marḥaba, kīfak, shukran", "leb"),
    (5, "Pronomi e presentarsi", "Io, tu, lui; questo e quello", "leb"),
    (6, "Numeri", "Contare, i prezzi, l'età", "leb"),
    (7, "Domande", "Shu, mīn, wēn, lēsh", "leb"),
    (8, "Avere, volere, potere", "ʿande, badde, fiyye, lēzem", "leb"),
    (9, "Il presente", "Il prefisso b- e il progressivo ʿam", "leb"),
    (10, "La negazione", "Mā e mish", "leb"),
    (11, "Il passato", "Katabt, katab, katbet", "leb"),
    (12, "Il futuro", "Raḥ + verbo", "leb"),
    (13, "Aggettivi e colori", "Maschile, femminile, plurale", "leb"),
    (14, "Famiglia, casa e possessivi", "Bayye, emme, bēte", "leb"),
    (15, "Cibo, spesa e vestiti", "Ordinare, pagare, trattare", "leb"),
    (16, "In città e dal medico", "Strade, taxi, salute", "leb"),
    (17, "Giorni, mesi e meteo", "Il tempo che passa e quello che fa", "leb"),
    (18, "Espressioni libanesi", "Yalla, khalaṣ, walla", "leb"),
    (20, "Modi di dire", "Akal asabi3o wara: parlare per immagini", "leb"),
    (21, "I connettivi", "W, bas, la2ennu, iza", "leb"),
    (24, "Lavoro e tempo libero", "Shu btishteghel? Shu bta3mel bel-weekend?", "leb"),
    (19, "MSA e libanese a confronto", "Le stesse frasi nelle due lingue", "tutti"),
]

ARTICOLI = [
    # ------------------------------------------------------------------ 0
    dict(id="due-arabi", cap=0, titolo="Due arabi in uno", blocchi=[
        ("p", "Chi impara l'arabo impara in realtà <b>due lingue sorelle</b>. La prima è l'<b>arabo standard moderno</b> (MSA, in arabo <i>al-fuṣḥā</i>): è uguale dal Marocco all'Iraq e si usa per scrivere, nei libri, nei giornali, al telegiornale e nei discorsi ufficiali. Nessuno però la parla a casa."),
        ("p", "La seconda è il <b>dialetto</b> (<i>ʿāmmiyye</i>): la lingua di tutti i giorni, diversa da paese a paese. In Libano si parla il <b>libanese</b> (<i>lebnēne</i>), che fa parte del gruppo <b>levantino</b> insieme al siriano, al palestinese e al giordano: chi parla libanese si fa capire da circa 40 milioni di persone, e il levantino è tra i dialetti più capiti in tutto il mondo arabo grazie alle serie TV e alla musica."),
        ("tab", ["", "Arabo standard (MSA)", "Libanese"], [
            ["Dove", "libri, giornali, TV, scuola", "casa, strada, amici, social"],
            ["Come stai?", "كيف حالك؟ · kayfa 7aluk?", "كيفك؟ · kifak?"],
            ["Voglio un caffè", "أريد قهوة · uridu qahwa", "بدي قهوة · badde 2ahwe"],
            ["Grammatica", "casi, duale, molte desinenze", "più corta, quasi senza casi"],
        ]),
        ("p", "Arable segue la strada dei corsi moderni (come <i>Al-Kitaab</i>): <b>impari a leggere con l'alfabeto dell'MSA, poi parli in libanese</b>, e alla fine metti le due lingue una accanto all'altra. Le parole che hanno una forma standard diversa te le mostriamo sempre insieme."),
        ("box", "libro", "Nei libri", "Brustad, Al-Batal e Al-Tonsi (<i>Al-Kitaab</i>, terza edizione) insegnano MSA e dialetto insieme fin dalla prima lezione: «gli arabi usano tutte e due, e chi impara solo l'MSA parla come un libro»."),
    ]),
    dict(id="arabizi", cap=0, titolo="L'arabizi: l'arabo con le lettere latine", blocchi=[
        ("p", "I libanesi scrivono spesso l'arabo con le <b>lettere latine</b>, soprattutto nei messaggi: si chiama <b>arabizi</b>. Per i suoni che l'italiano non ha si usano dei numeri che assomigliano alla lettera araba."),
        ("tab", ["Numero", "Lettera araba", "Suono", "Esempio"], [
            ["2", "ء / ق", "il colpo di glottide, la pausa di «uh-oh»", "2ahwe · caffè"],
            ["3", "ع", "la ʿayn, una stretta della gola", "3arabe · arabo"],
            ["7", "ح", "una h forte e soffiata", "7elo · bello"],
            ["kh (o 5)", "خ", "la j spagnola", "khebez · pane"],
            ["gh (o 8)", "غ", "la r francese", "ghale · caro"],
            ["sh", "ش", "sc di «scena»", "shu · cosa"],
        ]),
        ("p", "In Arable ogni parola ha <b>tre forme</b>: in caratteri arabi, in arabizi e in italiano. Negli esercizi dove scrivi, puoi rispondere in arabizi: il sito accetta le varianti più comuni (<i>mni7</i> o <i>mnih</i>, <i>kifak</i> o <i>keefak</i>)."),
        ("box", "attenzione", "Attenzione", "L'arabizi è comodo ma non ti fa leggere un cartello. Impara l'alfabeto (capitoli 1 e 2) già dalla prima settimana: con i caratteri arabi capisci anche l'MSA."),
    ]),
    dict(id="come-usare", cap=0, titolo="Come usare Arable", blocchi=[
        ("p", "<b>Oggi</b> ti dà dieci domande al giorno, sempre diverse, prese dai capitoli che hai già studiato. <b>Impara</b> spiega gli argomenti nell'ordine giusto. <b>Allenamento</b> ha tutti gli esercizi, filtrabili per capitolo, livello e tipo. <b>Corso</b> raccoglie le lezioni video gratuite su YouTube, divise in moduli. <b>Parole</b> è il mazzo di flashcard che ti ripropone le parole che sbagli. <b>Prova</b> è un test a tempo."),
        ("p", "Una buona settimana: un capitolo di Impara, i due o tre video del suo modulo, gli esercizi del capitolo, dieci minuti di Parole al giorno. Il tasto <b>▶</b> accanto alle parole le fa leggere alla voce araba del tuo computer."),
        ("box", "attenzione", "La voce del computer", "Le voci di sintesi parlano arabo standard: leggono il libanese scritto in caratteri arabi, ma con l'accento dell'MSA (per esempio dicono la qāf invece del colpo di glottide). Per l'accento vero di Beirut ascolta i video del corso."),
    ]),
    # ------------------------------------------------------------------ 1
    dict(id="scrittura", cap=1, titolo="Come funziona la scrittura", blocchi=[
        ("p", "L'arabo si scrive <b>da destra a sinistra</b>, in corsivo: le lettere di una parola si legano tra loro come nella nostra scrittura a mano. Non ci sono maiuscole. Le lettere sono <b>28</b>, tutte consonanti tranne tre (ا و ي) che fanno anche da vocali lunghe."),
        ("p", "Ogni lettera ha fino a <b>quattro forme</b>, a seconda di dove sta: <b>isolata</b>, <b>iniziale</b>, <b>centrale</b> e <b>finale</b>. Non spaventarti: la forma cambia poco, quasi sempre si «accorcia» la coda per legarsi alla lettera dopo."),
        ("tab", ["Lettera", "Isolata", "Iniziale", "Centrale", "Finale"], [
            ["bā'", "ب", "بـ", "ـبـ", "ـب"],
            ["ʿayn", "ع", "عـ", "ـعـ", "ـع"],
            ["hā'", "ه", "هـ", "ـهـ", "ـه"],
        ]),
        ("p", "Sei lettere (<b>ا د ذ ر ز و</b>) <b>non si legano a quella che viene dopo</b>: la parola si interrompe e riprende. Per questo in دار (dār, casa) le tre lettere sono staccate."),
        ("box", "immagina", "Immagina", "Le lettere come vagoni di un treno: quasi tutti hanno il gancio da entrambi i lati, sei hanno il gancio solo dietro. Dopo uno di quei sei, il treno ricomincia."),
        ("video", "m0"),
    ]),
    dict(id="lettere", cap=1, titolo="Le 28 lettere", blocchi=[
        ("p", "Tocca una lettera per vedere le sue quattro forme, come si pronuncia, cosa cambia in libanese e una parola d'esempio. Il tasto ▶ la fa leggere."),
        ("alfabeto",),
        ("p", "Molte lettere hanno <b>la stessa forma e cambiano solo i punti</b>: ب ت ث (bā', tā', thā'), ج ح خ (jīm, ḥā', khā'), د ذ, ر ز, س ش, ص ض, ط ظ, ع غ. Impara le famiglie e conti la metà delle forme."),
        ("box", "libro", "Nei libri", "Imran Alawiye (<i>Fast Track to Reading and Writing Arabic</i>) insegna l'alfabeto proprio per famiglie di forma, e in otto lezioni arriva a far leggere parole intere."),
    ]),
    dict(id="cifre", cap=1, titolo="Le cifre", blocchi=[
        ("p", "In Libano si usano sia le cifre che conosciamo (1, 2, 3) sia quelle <b>arabe orientali</b>. Attenzione: i numeri si scrivono <b>da sinistra a destra</b>, anche dentro un testo arabo."),
        ("tab", ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"], [["٠", "١", "٢", "٣", "٤", "٥", "٦", "٧", "٨", "٩"]]),
        ("p", "Il 5 (٥) sembra uno zero e lo zero (٠) è un puntino. Su prezzi e targhe libanesi vedrai entrambe le serie."),
    ]),
    # ------------------------------------------------------------------ 2
    dict(id="vocali", cap=2, titolo="Vocali brevi e segni", blocchi=[
        ("p", "Le <b>vocali brevi</b> (a, i, u) non sono lettere: sono piccoli segni sopra o sotto la consonante, e <b>nei testi normali non si scrivono</b>. Si trovano nei libri per bambini, nel Corano e nei manuali: servono per imparare."),
        ("harakat",),
        ("p", "Le <b>vocali lunghe</b> invece si scrivono con una lettera: ā con alif (ا), ī con yā' (ي), ū con wāw (و). In بَاب (bāb, porta) la fatḥa sulla bā' più l'alif fanno una a lunga."),
        ("ex", [("كَتَبَ", "kataba", "ha scritto"), ("كِتَاب", "kitab", "libro"), ("كُتُب", "kutub", "libri"), ("مَكْتَب", "maktab", "ufficio, scrivania")]),
        ("box", "immagina", "Immagina", "Leggere senza vocali è come leggere «grz mll»: se conosci la parola la riconosci subito. Per questo si impara prima con le vocali, poi senza."),
    ]),
    dict(id="articolo", cap=2, titolo="L'articolo e le lettere solari", blocchi=[
        ("p", "L'articolo determinativo è uno solo per tutti i generi e numeri: <b>ال</b> (<i>al-</i> in MSA, <i>el-</i> o <i>l-</i> in libanese), attaccato alla parola. Il «il, lo, la, i, gli, le» dell'italiano diventa sempre ال."),
        ("p", "Davanti a 14 lettere, dette <b>solari</b> (ت ث د ذ ر ز س ش ص ض ط ظ ل ن), la l dell'articolo <b>non si pronuncia</b> e la lettera dopo raddoppia: الشمس si scrive al-shams ma si legge <b>ash-shams</b>. Davanti alle altre 14, le <b>lunari</b>, la l si sente: القمر, <b>al-qamar</b>."),
        ("ex", [("الشَّمْس", "ash-shams", "il sole (lettera solare)"), ("القَمَر", "al-qamar", "la luna (lettera lunare)"), ("الرَّجُل", "ar-rajul", "l'uomo"), ("البَيْت", "al-bayt", "la casa")]),
        ("p", "In libanese vale la stessa regola: <i>esh-shams</i>, <i>er-rejjal</i>, ma <i>el-bet</i>. Spesso la e iniziale cade: <i>l-bet</i>. Con 3a (su, a) e b- (in) l'articolo si fonde: <i>3al-bet</i> (a casa), <i>bel-bet</i> (in casa)."),
    ]),
    dict(id="tamarbuta", cap=2, titolo="Tā' marbūṭa, hamza e alif maqṣūra", blocchi=[
        ("p", "Tre segni che incontri subito. La <b>tā' marbūṭa</b> (ة) sta solo in fondo e segna quasi sempre il femminile: si legge -a (in libanese spesso -e). La <b>hamza</b> (ء) è il colpo di glottide, e si appoggia su un'altra lettera: أ إ ؤ ئ. La <b>alif maqṣūra</b> (ى) è una yā' senza punti in fondo alla parola e si legge ā."),
        ("ex", [("مدرسة", "madrase", "scuola"), ("سيارة", "siyyara", "macchina"), ("سماء", "sama2", "cielo"), ("مستشفى", "mestashfa", "ospedale")]),
        ("box", "msa", "In arabo standard", "La tā' marbūṭa si legge -at davanti a un'altra parola: madrasat al-bint, «la scuola della ragazza». Il libanese fa lo stesso: madraset el-bent."),
    ]),
    # ------------------------------------------------------------------ 3
    dict(id="suoni", cap=3, titolo="I suoni che il libanese cambia", blocchi=[
        ("p", "Il libanese usa le stesse lettere dell'MSA ma <b>ne pronuncia alcune in modo diverso</b>. Se le conosci, riconosci subito le parole standard dentro quelle libanesi."),
        ("tab", ["Lettera", "In MSA", "In libanese", "Esempio"], [
            ["ق qāf", "q profonda", "colpo di glottide (2)", "قهوة · qahwa → 2ahwe"],
            ["ث thā'", "th di «think»", "t (o s)", "ثلاثة · thalātha → tlēte"],
            ["ذ dhāl", "th di «this»", "d (o z)", "ذهب · dhahab → dahab"],
            ["ظ ẓā'", "dh enfatica", "z o ḍ enfatica", "ظهر · ẓuhr → ḍuhr"],
            ["ج jīm", "g di «gelato»", "j di «jour»", "جبل · jabal → zhabal"],
        ]),
        ("p", "Anche le vocali cambiano: la <b>ā lunga</b> diventa spesso <b>ē</b> (bāb → bēb, kitāb → ktēb), <b>ay</b> diventa <b>ē</b> (bayt → bēt), <b>aw</b> diventa <b>ō</b> (yawm → yōm), e la <b>-a finale</b> del femminile diventa <b>-e</b> (madrasa → madrase). Le vocali brevi a inizio parola spesso cadono: kabīr → kbīr."),
        ("box", "attenzione", "Attenzione", "In libanese la parola si accorcia: kitāb (MSA) → ktēb, kabīr → kbīr, thalātha → tlēte. Quando non riconosci una parola, prova ad aggiungere le vocali che mancano."),
        ("video", "m2"),
    ]),
    dict(id="gola", cap=3, titolo="ʿAyn, ḥā' e i suoni di gola", blocchi=[
        ("p", "Tre suoni non esistono in italiano e sono quelli che fanno «sentire» l'accento: <b>ʿayn</b> (ع, scritta 3), <b>ḥā'</b> (ح, scritta 7) e <b>khā'</b> (خ). Più la hamza (2), che invece usiamo senza accorgercene in «uh-oh»."),
        ("ex", [("عين", "3ayn", "occhio"), ("حليب", "7alib", "latte"), ("خبز", "khebez", "pane"), ("قلب", "2alb", "cuore"), ("حلو", "7elo", "bello"), ("هلق", "halla2", "adesso")]),
        ("box", "immagina", "Come si fa", "Per la ḥā' (7): sussurra «ha» come per appannare gli occhiali, ma stringendo la gola. Per la ʿayn (3): di' «a» mentre premi leggermente sotto il mento, come se cominciassi a fare un gargarismo."),
    ]),
    # ------------------------------------------------------------------ 4
    dict(id="saluti", cap=4, titolo="Salutare", blocchi=[
        ("p", "A Beirut ci si saluta in tre lingue: <b>mar7aba</b> (arabo), <b>bonjour</b> (francese), <b>hi</b> (inglese). La frase tipica è «<i>Hi, kifak, ça va?</i>». A un saluto si risponde con un saluto un po' «più grande»."),
        ("tab", ["Dici", "Ti rispondono", "Vuol dire"], [
            ["مرحبا · mar7aba", "مرحبتين · mar7abten", "ciao (lett. «due ciao»)"],
            ["أهلا · ahla", "أهلين · ahlen", "ciao, benvenuto"],
            ["صباح الخير · saba7 el-khayr", "صباح النور · saba7 el-nour", "buongiorno (del bene / della luce)"],
            ["مسا الخير · masa el-khayr", "مسا النور · masa el-nour", "buonasera"],
            ["مع السلامة · ma3 el-salame", "الله معك · alla ma3ak", "arrivederci / Dio sia con te"],
        ]),
        ("p", "<b>Come stai?</b> cambia con chi ascolti: <b>kifak?</b> a un uomo, <b>kifik?</b> a una donna, <b>kifkon?</b> a più persone. Si risponde <b>mni7</b> (bene, se sei un uomo), <b>mni7a</b> (se sei una donna), oppure <b>el-7amdella</b>, «grazie a Dio»."),
        ("parole", "saluti"),
        ("video", "m1"),
    ]),
    dict(id="cortesia", cap=4, titolo="Per favore, grazie, scusa", blocchi=[
        ("p", "<b>Shukran</b> è il grazie standard; a Beirut si dice moltissimo <b>merci</b>, e tra amici <b>yeslamo</b> («che tu stia bene»). A grazie si risponde <b>3afwan</b> o <b>walaw</b> («ma figurati»)."),
        ("ex", [("من فضلك", "men fadlak", "per favore (a un uomo)"), ("يسلمو", "yeslamo", "grazie"), ("ولو", "walaw", "figurati"), ("آسف", "asef", "mi dispiace"), ("معليش", "ma3lesh", "non fa niente"), ("تفضل", "tfaddal", "prego, accomodati")]),
        ("p", "<b>Tfaddal</b> è la parola dell'ospitalità: la dici quando offri qualcosa, quando fai passare qualcuno, quando inviti a sedersi. Alla donna: <b>tfaddale</b>; a più persone: <b>tfaddalo</b>."),
        ("parole", "cortesia"),
    ]),
    # ------------------------------------------------------------------ 5
    dict(id="pronomi", cap=5, titolo="I pronomi e il verbo essere che non c'è", blocchi=[
        ("p", "In arabo il «tu» e il «voi» distinguono il maschile e il femminile. Ecco i pronomi personali:"),
        ("tab", ["Italiano", "Libanese", "MSA"], [
            ["io", "أنا · ana", "أنا · ana"],
            ["tu (m)", "إنت · enta", "أنتَ · anta"],
            ["tu (f)", "إنتِ · enti", "أنتِ · anti"],
            ["lui", "هو · huwwe", "هو · huwa"],
            ["lei", "هي · hiyye", "هي · hiya"],
            ["noi", "نحنا · ne7na", "نحن · na7nu"],
            ["voi", "إنتو · entu", "أنتم · antum"],
            ["loro", "هني · henne", "هم · hum"],
        ]),
        ("p", "Al presente <b>il verbo essere non si dice</b>: si mettono vicini il soggetto e quello che si dice di lui. <i>Ana italye</i> = io (sono) italiano. <i>Hiyye ta3bane</i> = lei (è) stanca. <i>El-bet kbir</i> = la casa (è) grande."),
        ("ex", [("أنا إيطالي", "ana italye", "sono italiano"), ("هي لبنانية", "hiyye lebnaniyye", "lei è libanese"), ("نحنا مبسوطين", "ne7na mabsutin", "siamo contenti"), ("البيت كبير", "el-bet kbir", "la casa è grande")]),
        ("parole", "pronomi"),
    ]),
    dict(id="presentarsi", cap=5, titolo="Presentarsi", blocchi=[
        ("p", "Le domande dei primi cinque minuti, in ordine. Prova a rispondere ad alta voce."),
        ("ex", [("شو اسمك؟", "shu esmak?", "come ti chiami?"), ("اسمي ماركو", "esmi marko", "mi chiamo Marco"), ("من وين إنت؟", "mn wen enta?", "di dove sei?"), ("أنا من إيطاليا", "ana mn italya", "vengo dall'Italia"), ("قديش عمرك؟", "2addesh 3omrak?", "quanti anni hai?"), ("عمري عشرين سنة", "3omre 3eshrin sene", "ho vent'anni"), ("تشرفنا", "tsharrafna", "piacere")]),
        ("p", "Per dire «questo è…» si usa <b>hayda</b> (questo), <b>hayde</b> (questa), <b>haydol</b> (questi). <i>Hayda khayye</i>, questo è mio fratello. <i>Hayde ekhte</i>, questa è mia sorella."),
        ("box", "msa", "In arabo standard", "Ma smuka? (come ti chiami?), min ayna anta? (di dove sei?), hādhā / hādhihi (questo / questa)."),
        ("parole", "presentarsi"),
        ("video", "m3"),
    ]),
    # ------------------------------------------------------------------ 6
    dict(id="numeri", cap=6, titolo="Contare da 0 a 1000", blocchi=[
        ("parole", "numeri"),
        ("p", "<b>Da 3 a 10 davanti a un nome</b> il numero perde la -e o la -a finale e il nome va al plurale: <i>tlete</i> → <i>tlat wled</i> (tre figli), <i>khamse</i> → <i>khams snin</i> (cinque anni)."),
        ("p", "<b>Da 11 in su</b> il nome torna al singolare: <i>3eshrin sene</i> (vent'anni, lett. «venti anno»), <i>miyye lira</i> (cento lire). Il 2 davanti a un nome di solito non si dice: si usa il duale, <i>sentein</i> (due anni)."),
        ("ex", [("تلات ولاد", "tlat wled", "tre figli"), ("خمس دقايق", "khams d2aye2", "cinque minuti"), ("عشرين سنة", "3eshrin sene", "vent'anni"), ("مية ألف ليرة", "miyt alf lira", "centomila lire")]),
        ("box", "attenzione", "Prezzi in Libano", "La lira libanese ha perso molto valore: i prezzi si dicono in migliaia (<i>alf</i>) o in dollari (<i>dollar</i>). «Bi-2addesh?» o «2addesh 7a22o?» vuol dire «quanto costa?»."),
        ("p", "<b>Le unità di tempo</b> seguono la stessa regola, con quattro forme: una per «uno», il <b>duale</b> in <i>-en</i> per «due», il plurale da 3 a 10 e di nuovo il singolare da 11 in su. Da 11 a 19, davanti a un nome, il numero prende <i>-ar</i>: <i>7da3sh</i> → <i>7da3shar sene</i>, undici anni."),
        ("tab", ["", "1", "2", "da 3 a 10", "da 11 in su"], [
            ["minuto", "d2i2a", "d2i2ten", "tlat d2aye2", "khamsta3shar d2i2a"],
            ["ora", "se3a", "se3ten", "khams se3at", "3eshrin se3a"],
            ["giorno", "yom / nhar", "yomen / nharen", "tlet tiyyem", "7da3shar yom"],
            ["settimana", "jem3a", "jem3ten", "arba3 jma3", "tna3shar jem3a"],
            ["mese", "shahr", "shahren", "sett eshhor", "tna3shar shahr"],
            ["anno", "sene", "senten", "3ashr snin", "3eshrin sene"],
        ]),
        ("p", "Per dire <b>da quanto tempo</b> si usa <i>sarle</i> («mi è passato»): <i>sarle senten 3am bet3allam 3arabe</i>, studio l'arabo da due anni. Con le altre persone cambia il suffisso: <i>sarlak</i> (tu), <i>sarlo</i> (lui), <i>sarla</i> (lei)."),
        ("parole", "contare"),
        ("box", "libro", "Nei libri", "JK Styles, <i>Learn Lebanese Arabic in 30 Minutes</i>, chiama questa regola «peculiare» e la riassume in una riga: singolare per uno e da undici in su, duale per due, plurale da tre a dieci. È la regola anche dell'MSA, con le desinenze in più."),
        ("video", "m4"),
    ]),
    # ------------------------------------------------------------------ 7
    dict(id="domande", cap=7, titolo="Le parole per domandare", blocchi=[
        ("p", "In libanese la parola interrogativa va <b>all'inizio o in fondo</b> alla frase, e l'ordine delle altre parole non cambia. Per una domanda sì/no basta alzare il tono della voce: <i>baddak 2ahwe?</i> (vuoi un caffè?)."),
        ("parole", "domande"),
        ("ex", [("شو بدك؟", "shu baddak?", "cosa vuoi?"), ("وين البيت؟", "wen el-bet?", "dov'è la casa?"), ("مين هيدا؟", "min hayda?", "chi è questo?"), ("ليش زعلان؟", "lesh za3len?", "perché sei triste?"), ("إيمتى رح تجي؟", "emta ra7 teje?", "quando verrai?"), ("كيف بروح؟", "kif bru7?", "come ci vado?")]),
        ("box", "msa", "In arabo standard", "mādhā / mā (cosa), man (chi), ayna (dove), matā (quando), limādhā (perché), kayfa (come), kam (quanto). Per le domande sì/no l'MSA mette hal davanti: hal turīd qahwa?"),
        ("video", "m7"),
    ]),
    # ------------------------------------------------------------------ 8
    dict(id="suffissi", cap=8, titolo="I suffissi: mio, tuo, suo", blocchi=[
        ("p", "In arabo «mio, tuo, suo» non sono parole separate: sono <b>suffissi</b> che si attaccano alla fine. Gli stessi suffissi servono per <i>badde</i> (voglio), <i>3ande</i> (ho), <i>fiyye</i> (posso), <i>ma3e</i> (con me)."),
        ("tab", ["", "suffisso", "bet (casa)", "3and (avere)", "badd (volere)"], [
            ["io", "-e / -i", "bete", "3ande", "badde"],
            ["tu (m)", "-ak", "betak", "3andak", "baddak"],
            ["tu (f)", "-ik", "betik", "3andik", "baddik"],
            ["lui", "-o", "beto", "3ando", "baddo"],
            ["lei", "-a", "beta", "3anda", "badda"],
            ["noi", "-na", "betna", "3anna", "baddna"],
            ["voi", "-kon", "betkon", "3andkon", "baddkon"],
            ["loro", "-on", "beton", "3andon", "baddon"],
        ]),
    ]),
    dict(id="avere", cap=8, titolo="Avere, volere, potere, dovere", blocchi=[
        ("p", "Quattro parole che <b>non sono verbi</b> ma si usano come verbi. Dopo <i>badde</i>, <i>fiyye</i> e <i>lezem</i> il verbo va <b>senza il b-</b> del presente."),
        ("ex", [("عندي سيارة", "3ande siyyara", "ho una macchina"), ("بدي قهوة", "badde 2ahwe", "voglio un caffè"), ("بدي روح", "badde ru7", "voglio andare"), ("فيني ساعدك", "fiyye se3dak", "posso aiutarti"), ("لازم نام", "lezem nem", "devo dormire"), ("في مي؟", "fi may?", "c'è acqua?"), ("ما في", "ma fi", "non c'è")]),
        ("box", "msa", "In arabo standard", "Avere: ʿindī (ho), ladayya; volere: urīdu (voglio), un vero verbo; potere: astaṭīʿu; dovere: yajibu ʿalayya. C'è: hunāka; non c'è: laysa hunāka."),
        ("parole", "avere"),
        ("video", "m5"),
    ]),
    dict(id="preposizioni", cap=8, titolo="Con me, per te, dimmi", blocchi=[
        ("p", "Gli stessi suffissi di <i>bete</i> e <i>3ande</i> si attaccano alle <b>preposizioni</b>: <i>ma3e</i> (con me), <i>ma3ak</i> (con te), <i>elak</i> (per te, è tuo), <i>3layye</i> (su di me), <i>menne</i> (da me), <i>2eddeme</i> (davanti a me)."),
        ("p", "E si attaccano ai <b>verbi</b>. «Me» diventa <b>-ne</b>: <i>shufne</i> (guardami), <i>khedne</i> (portami). «A me» diventa <b>-le</b>: <i>2elle</i> (dimmi), <i>jeble</i> (portami una cosa). Lui e lei sono <i>-o</i> e <i>-a</i>, come nei possessivi: <i>b7ebbo</i> (gli voglio bene), <i>b7ebba</i> (le voglio bene)."),
        ("ex", [("تعا معي", "ta3a ma3e", "vieni con me"), ("هيدا إلك", "hayda elak", "questo è per te"), ("قلّي شو بدك", "2elle shu baddak", "dimmi cosa vuoi"), ("شوفني", "shufne", "guardami"), ("بحبَّك", "b7ebbak", "ti voglio bene"), ("كرمالك", "kermelak", "per te, per farti piacere")]),
        ("tab", ["", "con", "per, di", "verbo + me"], [
            ["io", "ma3e", "ele", "shufne (guardami)"],
            ["tu (m)", "ma3ak", "elak", "b7ebbak (ti voglio bene)"],
            ["tu (f)", "ma3ik", "elik", "b7ebbik"],
            ["lui", "ma3o", "elo", "b7ebbo"],
            ["lei", "ma3a", "ela", "b7ebba"],
            ["noi", "ma3na", "elna", "b7ebbna"],
            ["voi", "ma3kon", "elkon", "b7ebbkon"],
            ["loro", "ma3on", "elon", "b7ebbon"],
        ]),
        ("parole", "preposizioni"),
        ("box", "libro", "Nei libri", "Yatir Nitzany, nel volume sul libanese di <i>Conversational Arabic Quick and Easy</i>, mette questi suffissi nelle prime pagine: «love me» è <i>7ebbne</i>, «tell me» è <i>2elle</i>. E distingue due «per te»: <i>elak</i> (è tuo) e <i>kermelak</i> (lo faccio per te)."),
    ]),
    # ------------------------------------------------------------------ 9
    dict(id="presente", cap=9, titolo="Il presente con b-", blocchi=[
        ("p", "Il verbo arabo si costruisce su una <b>radice di tre consonanti</b>: K-T-B è l'idea dello scrivere (katab, ha scritto; ktēb, libro; maktab, ufficio). Il presente libanese si forma così: <b>b-</b> + un prefisso che dice la persona + la radice + a volte una desinenza."),
        ("coniuga", "katab"),
        ("p", "Le persone si riconoscono dai prefissi: <b>b-</b> io, <b>bt-</b> tu e lei, <b>by-</b> lui e loro, <b>mn-</b> noi. La desinenza <b>-e</b> segna «tu» femminile, <b>-o</b> segna il plurale («voi» e «loro»)."),
        ("box", "immagina", "Un trucco", "Btektob vuol dire sia «tu scrivi» sia «lei scrive»: si capisce dal contesto, come in italiano «scrive» per «lui» e «lei» e «Lei» di cortesia."),
        ("video", "m6"),
    ]),
    dict(id="progressivo", cap=9, titolo="ʿAm: sto facendo adesso", blocchi=[
        ("p", "Il presente con b- vale per le abitudini (<i>bektob kell yom</i>, scrivo ogni giorno). Per dire che lo stai facendo <b>adesso</b> metti <b>3am</b> davanti: <i>3am bektob</i>, sto scrivendo."),
        ("ex", [("شو عم تعمل؟", "shu 3am ta3mel?", "cosa stai facendo?"), ("عم بحكي عالتلفون", "3am be7ke 3al-telefon", "sto parlando al telefono"), ("عم ياكل", "3am yekol", "sta mangiando"), ("عم بتعلم عربي", "3am bet3allam 3arabe", "sto imparando l'arabo")]),
        ("p", "Altri verbi utili, da imparare come tabelle:"),
        ("coniuga", "ra7"),
        ("coniuga", "akal"),
        ("coniuga", "7abb"),
    ]),
    # ------------------------------------------------------------------ 10
    dict(id="negazione", cap=10, titolo="Mā e mish", blocchi=[
        ("p", "Il libanese ha due parole per «non». <b>Ma</b> si mette davanti ai <b>verbi</b> e a <b>3ande, badde, fi</b>. <b>Mish</b> si mette davanti ad <b>aggettivi, nomi, avverbi</b> e al <b>futuro</b>."),
        ("tab", ["Con ma", "Con mish"], [
            ["ما بعرف · ma ba3ref · non so", "مش تعبان · mish ta3ban · non sono stanco"],
            ["ما بدي · ma badde · non voglio", "مش هون · mish hon · non è qui"],
            ["ما في · ma fi · non c'è", "مش رح روح · mish ra7 ru7 · non andrò"],
            ["ما شفت شي · ma shift shi · non ho visto niente", "مش غالي · mish ghale · non è caro"],
        ]),
        ("p", "<b>Niente</b> e <b>nessuno</b> sono <i>shi</i> e <i>7ada</i>, sempre con ma: <i>ma fi 7ada</i> (non c'è nessuno), <i>ma badde shi</i> (non voglio niente)."),
        ("box", "msa", "In arabo standard", "L'MSA ha più negazioni: lā + presente (lā aʿrif, non so), lam + verbo (lam afham, non ho capito), lan + verbo (lan adhhab, non andrò), laysa per «non essere» (laysa ghāliyan, non è caro)."),
    ]),
    # ------------------------------------------------------------------ 11
    dict(id="passato", cap=11, titolo="Il passato", blocchi=[
        ("p", "Il passato è più semplice del presente: si parte dalla forma del verbo per «lui» (<i>katab</i>, ha scritto) e si aggiungono <b>desinenze</b> alla fine. Niente prefissi."),
        ("coniuga", "katab"),
        ("p", "Le desinenze sono le stesse per tutti i verbi regolari: <b>-t</b> io e tu (m), <b>-te</b> tu (f), niente per lui, <b>-et</b> per lei, <b>-na</b> noi, <b>-to</b> voi, <b>-o</b> loro. I verbi con la vocale lunga in mezzo (ra7, shef, nem) cambiano la vocale: <i>ra7</i> ma <i>ri7t</i> (sono andato)."),
        ("coniuga", "shaf"),
        ("box", "msa", "In arabo standard", "Il passato MSA ha le desinenze piene: katabtu (io), katabta (tu m), katabti (tu f), kataba (lui), katabat (lei), katabnā (noi), katabtum (voi), katabū (loro)."),
        ("video", "m13"),
    ]),
    # ------------------------------------------------------------------ 12
    dict(id="futuro", cap=12, titolo="Il futuro con raḥ", blocchi=[
        ("p", "Il futuro è la cosa più facile del libanese: <b>ra7</b> + il presente <b>senza b-</b>. <i>Bektob</i> → <i>ra7 ektob</i> (scriverò). Con «noi», mn- diventa n-: <i>mnektob</i> → <i>ra7 nektob</i>."),
        ("coniuga", "eja"),
        ("ex", [("رح روح بكرا", "ra7 ru7 bukra", "domani andrò"), ("شو رح تعمل؟", "shu ra7 ta3mel?", "cosa farai?"), ("رح نشوفك", "ra7 nshufak", "ti vedremo"), ("مش رح إجي", "mish ra7 eje", "non verrò")]),
        ("box", "msa", "In arabo standard", "In MSA il futuro si fa con sa- attaccato al verbo (sa-adhhabu, andrò) o con sawfa (sawfa adhhabu). La negazione è lan: lan adhhaba."),
    ]),
    # ------------------------------------------------------------------ 13
    dict(id="aggettivi", cap=13, titolo="Aggettivi: dopo il nome, con il genere", blocchi=[
        ("p", "L'aggettivo viene <b>dopo il nome</b> e si accorda: al femminile prende <b>-e</b> o <b>-a</b>. Se il nome ha l'articolo, anche l'aggettivo lo prende: <i>el-bet el-kbir</i> (la casa grande). Senza articolo sull'aggettivo è una frase: <i>el-bet kbir</i> (la casa è grande)."),
        ("ex", [("بيت كبير", "bet kbir", "una casa grande"), ("سيارة كبيرة", "siyyara kbire", "una macchina grande"), ("البيت الكبير", "el-bet el-kbir", "la casa grande"), ("البيت كبير", "el-bet kbir", "la casa è grande")]),
        ("parole", "aggettivi"),
    ]),
    dict(id="colori", cap=13, titolo="I colori e come ti senti", blocchi=[
        ("p", "I colori principali hanno un femminile speciale: <i>a7mar</i> → <i>7amra</i>, <i>akhdar</i> → <i>khadra</i>, <i>abyad</i> → <i>bayda</i>. La bandiera libanese è <i>7amra w bayda</i> con una <i>arze khadra</i>: rossa e bianca con un cedro verde."),
        ("parole", "colori"),
        ("parole", "emozioni"),
        ("video", "m11"),
    ]),
    # ------------------------------------------------------------------ 14
    dict(id="famiglia", cap=14, titolo="La famiglia", blocchi=[
        ("p", "La famiglia (<i>3ayle</i>) è al centro della vita libanese. Le parole di famiglia si usano quasi sempre con il possessivo già attaccato: <i>bayye</i> (mio padre), <i>emme</i> (mia madre). Gli zii si distinguono: <i>3amm</i> è il fratello del padre, <i>khal</i> quello della madre."),
        ("parole", "famiglia"),
        ("video", "m8"),
    ]),
    dict(id="casa", cap=14, titolo="La casa e dove stanno le cose", blocchi=[
        ("parole", "casa"),
        ("p", "Per dire dove sta qualcosa: <i>fo2</i> (sopra), <i>ta7t</i> (sotto), <i>7add</i> (accanto), <i>2eddem</i> (davanti), <i>wara</i> (dietro), <i>jewwa</i> (dentro), <i>barra</i> (fuori). <b>3a</b> vuol dire «su» e «a»: <i>3al-tawle</i>, sul tavolo; <i>3al-bet</i>, a casa."),
        ("ex", [("المفتاح عالطاولة", "el-mefte7 3al-tawle", "la chiave è sul tavolo"), ("المطبخ حد الصالون", "el-matbakh 7add el-salon", "la cucina è accanto al salotto"), ("الولاد برا", "el-wled barra", "i bambini sono fuori")]),
    ]),
    # ------------------------------------------------------------------ 15
    dict(id="cibo", cap=15, titolo="A tavola e al mercato", blocchi=[
        ("p", "Per ordinare basta <b>badde</b> + quello che vuoi + <b>men fadlak</b>. Il cameriere risponde <i>tekram</i> (volentieri) e porta il piatto dicendo <i>tfaddal</i>. Prima di mangiare si dice <i>sa7ten</i> (buon appetito), e si risponde <i>3a albak</i> (anche a te)."),
        ("ex", [("بدي منقوشة زعتر", "badde man2ushe za3tar", "vorrei una man'ushe allo za'tar"), ("الحساب من فضلك", "el-7sab men fadlak", "il conto, per favore"), ("قديش حقه؟", "2addesh 7a22o?", "quanto costa?"), ("غالي كتير!", "ghale ktir!", "è troppo caro!"), ("صحتين", "sa7ten", "buon appetito")]),
        ("parole", "cibo"),
        ("video", "m9"),
    ]),
    # ------------------------------------------------------------------ 16
    dict(id="citta", cap=16, titolo="Orientarsi in città", blocchi=[
        ("p", "Le indicazioni sono sempre le stesse quattro parole: <i>dighre</i> (dritto), <i>yamin</i> (destra), <i>shmel</i> (sinistra), <i>ba3den</i> (poi). E i taxi: <i>khedne 3a…</i> (portami a…)."),
        ("ex", [("وين المطار؟", "wen el-matar?", "dov'è l'aeroporto?"), ("روح دغري وبعدين يمين", "ru7 dighre w ba3den yamin", "vai dritto e poi a destra"), ("خدني عالحمرا", "khedne 3al-7amra", "portami a Hamra"), ("قريب من هون؟", "2rib mn hon?", "è vicino a qui?")]),
        ("parole", "citta"),
        ("video", "m10"),
    ]),
    dict(id="medico", cap=16, titolo="Dal medico", blocchi=[
        ("p", "Per dire cosa ti fa male: la parte del corpo con il possessivo + <i>3am biwja3ne</i> (mi sta facendo male). <i>Rase 3am biwja3ne</i>, mi fa male la testa. A chi sta male si augura <i>salemtak</i> (a lui) o <i>salemtik</i> (a lei)."),
        ("parole", "corpo"),
        ("video", "m12"),
    ]),
    dict(id="viaggio", cap=16, titolo="Hotel, banca e soldi", blocchi=[
        ("p", "In albergo bastano tre frasi: <i>3ande 7ajz</i> (ho una prenotazione), <i>fi ude fadye?</i> (c'è una camera libera?), <i>el-layle b2addesh?</i> (quanto costa a notte?). Dal cambiavalute (<i>sarraf</i>) si dice <i>badde sarref</i>, voglio cambiare."),
        ("p", "In Libano si paga in <b>dollari</b> o in <b>lire</b>, spesso tutti e due nello stesso conto, e molti negozi preferiscono i contanti (<i>cash</i>). Attenzione a <i>bosta</i>: sembra «posta», ma in libanese è l'autobus. La posta è <i>el-barid</i>."),
        ("ex", [("عندي حجز باسم ماركو", "3ande 7ajz b-esm marko", "ho una prenotazione a nome Marco"), ("في أوضة فاضية؟", "fi ude fadye?", "c'è una camera libera?"), ("فيني إدفع بالدولار؟", "fiyye edfa3 bel-dolar?", "posso pagare in dollari?"), ("وين في صرّاف قريب؟", "wen fi sarraf 2rib?", "dove c'è un cambiavalute qui vicino?")]),
        ("parole", "viaggio"),
        ("box", "libro", "Nei libri", "Lutfi Hussein, <i>Levantine Arabic for Non-Natives</i>, costruisce intere unità su queste situazioni: la banca, l'albergo, l'ufficio postale, una casa da affittare. Il levantino del libro è quello di Amman e Gerusalemme: le parole sono le stesse, la pronuncia cambia un poco (<i>?addees</i> contro il libanese <i>2addesh</i>)."),
    ]),
    dict(id="emergenze", cap=16, titolo="Se qualcosa va storto", blocchi=[
        ("p", "Le frasi che speri di non usare, ma che è meglio sapere. In Libano l'ambulanza è della <b>Croce Rossa</b> (<i>el-salib el-a7mar</i>, numero 140) e la polizia risponde al 112."),
        ("p", "Se ti perdi: <i>di3t</i> (mi sono perso). Se hai perso qualcosa: <i>dayya3t…</i> (ho perso…). Se non capisci: <i>ma be7ke 3arabe mni7</i>, e quasi sempre qualcuno ti risponderà in inglese o in francese."),
        ("parole", "emergenze"),
        ("box", "libro", "Nei libri", "JK Styles, <i>Learn Lebanese Arabic in 30 Minutes</i>: un frasario tascabile in arabizi libanese, con le frasi per i problemi, la salute, la polizia e i soldi."),
    ]),
    # ------------------------------------------------------------------ 17
    dict(id="tempo", cap=17, titolo="Giorni, ore e stagioni", blocchi=[
        ("p", "I giorni della settimana sono quasi numeri: <i>el-a7ad</i> (domenica, «il primo»), <i>el-tanen</i> (lunedì, «il secondo»), <i>el-talata</i> (martedì, «il terzo»), <i>el-arba3a</i>, <i>el-khamis</i>. Il venerdì è <i>el-jem3a</i> («il giorno della riunione») e il sabato <i>el-sabt</i>."),
        ("p", "L'ora: <i>2addesh el-se3a?</i> (che ore sono?) · <i>el-se3a tlete</i> (sono le tre) · <i>w nos</i> (e mezza) · <i>w rob3</i> (e un quarto) · <i>ella rob3</i> (meno un quarto)."),
        ("parole", "tempo"),
        ("video", "m4"),
    ]),
    # ------------------------------------------------------------------ 18
    dict(id="espressioni", cap=18, titolo="Le parole che senti ovunque", blocchi=[
        ("p", "Ogni lingua ha parole che non si traducono bene ma che si sentono in ogni frase. In libanese sono queste: impara a riconoscerle e capirai il tono di una conversazione anche quando le altre parole ti sfuggono."),
        ("parole", "espressioni"),
        ("box", "immagina", "Una conversazione vera", "«Yalla, khalas, mnru7!» (dai, basta, andiamo!) · «3an jadd?» (sul serio?) · «Walla!» (giuro!) · «Ya3ne… inshalla» (insomma… speriamo). Ascoltale nel video di Lebanese Made Easy del modulo 7."),
        ("video", "m7"),
    ]),
    # ------------------------------------------------------------------ 19
    dict(id="confronto", cap=19, titolo="Le stesse frasi in MSA e in libanese", blocchi=[
        ("p", "Ora che conosci il libanese, l'MSA ti sembrerà «il libanese con tutte le lettere». Le differenze principali:"),
        ("tab", ["", "MSA", "Libanese"], [
            ["cosa?", "ماذا · madha", "شو · shu"],
            ["dove?", "أين · ayna", "وين · wen"],
            ["voglio", "أريد · uridu", "بدي · badde"],
            ["adesso", "الآن · al-2an", "هلق · halla2"],
            ["questo", "هذا · hadha", "هيدا · hayda"],
            ["molto", "كثيرًا · kathiran", "كتير · ktir"],
            ["presente", "أكتب · aktubu", "بكتب · bektob"],
            ["futuro", "سأكتب · sa-aktubu", "رح إكتب · ra7 ektob"],
            ["negazione", "لا أكتب · la aktubu", "ما بكتب · ma bektob"],
        ]),
        ("p", "Nell'Allenamento, il capitolo 19 ti mostra una frase in un arabo e ti chiede l'altra."),
        ("box", "libro", "Nei libri", "Al-Kitaab mette in ogni lezione le stesse parole in MSA, in levantino e in egiziano: il levantino del libro è quello di Damasco, molto vicino al libanese."),
        ("video", "m14"),
    ]),
    # ------------------------------------------------------------------ 20
    dict(id="modi-di-dire", cap=20, titolo="Parlare per immagini", blocchi=[
        ("p", "Un modo di dire è una frase che non vuol dire quello che dicono le sue parole: <i>akal asabi3o wara</i> è «si è mangiato le dita», ma vuol dire che era buonissimo. In libanese se ne usano tantissimi, a casa, al mercato e nelle serie TV: capirli ti fa capire anche il tono di chi parla."),
        ("p", "Molti vengono dalla casa e dalla campagna: il grappolo d'uva (il figlio più piccolo è «l'ultimo del grappolo»), la cipolla che brucia sul fuoco, il ravanello che costa poco. Imparali come parole intere, senza tradurli parola per parola."),
        ("parole", "modididire"),
        ("box", "libro", "Nei libri", "Hussein Maxos, <i>Arabic Idioms</i> (Damasco): circa 1600 modi di dire comuni in Siria e nel mondo arabo, ognuno con la traduzione letterale e il significato. Quasi tutti si usano uguali in Libano: qui li trovi nella pronuncia di Beirut, con la traduzione letterale tra parentesi."),
        ("box", "attenzione", "In compagnia", "Alcuni modi di dire hanno anche una versione volgare, che il libro segnala senza riportarla. Quelli di Arable si possono usare con chiunque."),
    ]),
    dict(id="botta-e-risposta", cap=20, titolo="Botta e risposta", blocchi=[
        ("p", "In arabo molte frasi di cortesia hanno <b>una risposta fissa</b>, come il nostro «salute!» → «grazie». Se qualcuno ti dice <i>sa7ten</i> mentre mangi, non rispondi «grazie»: rispondi <i>3a 2albak</i>, «sul tuo cuore». Spesso la risposta restituisce l'augurio, un po' più grande."),
        ("tab", ["Ti dicono", "Quando", "Rispondi"], [
            ["صحتين · sa7ten", "mentre mangi", "على قلبك · 3a 2albak"],
            ["نعيمًا · na3iman", "dopo la doccia o il barbiere", "الله ينعم عليك · alla yen3em 3alek"],
            ["مبروك · mabruk", "per una novità: casa, lavoro, nozze", "الله يبارك فيك · alla ybarek fik"],
            ["يعطيك العافية · ya3tik el-3afye", "mentre lavori", "الله يعافيك · alla y3afik"],
            ["سلامتك · salemtak", "quando stai male", "الله يسلمك · alla ysallmak"],
            ["أهلا وسهلا · ahla w sahla", "quando arrivi da qualcuno", "أهلا فيك · ahla fik"],
            ["مرحبا · mar7aba", "per salutarti", "مرحبتين · mar7abten"],
            ["تصبح على خير · tesba7 3a khayr", "per la buonanotte", "وإنت من أهلو · w enta mn ahlo"],
            ["كل سنة وإنت سالم · kell sene w enta salem", "a una festa o al compleanno", "وإنت سالم · w enta salem"],
        ]),
        ("box", "libro", "Nei libri", "Maxos le chiama «espressioni di dialogo»: servono due persone, e la seconda deve conoscere la formula giusta. Sono tra le prime cose che un libanese nota in chi impara la lingua."),
        ("p", "Nell'Allenamento, gli esercizi «Botta e risposta» del capitolo 20 ti dicono la frase e ti chiedono la risposta giusta."),
    ]),
    # ------------------------------------------------------------------ 21
    dict(id="legare-frasi", cap=21, titolo="Legare le frasi in libanese", blocchi=[
        ("p", "I connettivi sono le parole che legano due frasi: <i>e</i>, <i>ma</i>, <i>perché</i>, <i>se</i>, <i>quando</i>. Con una decina di loro passi dalle frasi corte («voglio un caffè») ai discorsi («vorrei un caffè, ma non ho tempo perché devo andare»)."),
        ("tab", ["", "Libanese", "Esempio"], [
            ["e", "w", "ana w enta · io e te"],
            ["ma", "bas", "badde ru7 bas ma fiyye · vorrei andare ma non posso"],
            ["perché", "la2ennu", "ma jit la2ennu kent mrid · non sono venuto perché ero malato"],
            ["se", "iza", "iza btiji mnru7 sawa · se vieni andiamo insieme"],
            ["quando", "lamma", "lamma wselt talfantellak · quando sono arrivato ti ho chiamato"],
            ["per (+ verbo)", "la7atta", "bedros la7atta efham · studio per capire"],
            ["prima di", "2abel ma", "2abel ma tnem · prima di dormire"],
            ["o? (domanda)", "walla", "2ahwe walla shay? · caffè o tè?"],
        ]),
        ("p", "Attenzione a <b>bas</b>: vuol dire «ma», ma anche «solo» (<i>bas wa7ad</i>, solo uno) e «basta!». E a <b>lesh?</b> / <b>la2ennu</b>: la domanda «perché?» e la risposta «perché…» sono due parole diverse, come in inglese <i>why</i> e <i>because</i>."),
        ("parole", "connettivi"),
        ("box", "libro", "Nei libri", "Nitzany e Styles insegnano i connettivi dentro frasi d'uso. Nitzany, per esempio, spiega i due «se» del libanese: <i>iza</i> per quello che può succedere, <i>law</i> per quello che non è successo."),
    ]),
    dict(id="se", cap=21, titolo="Se: iza, law e il condizionale", blocchi=[
        ("p", "Il libanese ha due «se». <b>Iza</b> è il se delle cose possibili: <i>iza btiji, mnru7 sawa</i> (se vieni, andiamo insieme). <b>Law</b> è il se delle cose che non sono andate così: <i>law ba3ref, kent 2eltellak</i> (se lo avessi saputo, te l'avrei detto)."),
        ("p", "Dopo <i>law</i>, la seconda metà della frase usa <b>kent</b> + il verbo, e vuol dire «sarei, avrei»: <i>law 3ande masare, kent sefert</i> (se avessi i soldi, avrei viaggiato)."),
        ("ex", [("إذا بتجي منروح سوا", "iza btiji mnru7 sawa", "se vieni andiamo insieme"), ("إذا بدك", "iza baddak", "se vuoi"), ("لو بعرف كنت قلتلك", "law ba3ref kent 2eltellak", "se lo avessi saputo te l'avrei detto"), ("لو عندي مصاري كنت سافرت", "law 3ande masare kent sefert", "se avessi i soldi avrei viaggiato")]),
        ("box", "msa", "In arabo standard", "<i>idhā</i> + passato per il se possibile (<i>idhā jiʾta dhahabnā maʿan</i>); <i>in</i> nei testi più formali; <i>law</i> … <i>la-</i> per l'irreale (<i>law kāna ʿindī māl, la-sāfartu</i>); <i>lawlā</i>, «se non fosse per»: <i>lawlā l-maṭar la-kharajnā</i>, se non fosse per la pioggia saremmo usciti."),
    ]),
    dict(id="connettivi-msa", cap=50, titolo="I connettivi dell'arabo standard", blocchi=[
        ("p", "Nell'MSA scritto i connettivi sono più numerosi e più precisi: un articolo di giornale ne usa uno quasi in ogni frase. Qui trovi i più comuni, divisi per funzione, con l'equivalente libanese."),
        ("tab", ["Serve a", "MSA", "Libanese"], [
            ["e poi", "ثمّ · thumma", "w ba3den"],
            ["anche", "أيضًا · aydan", "kamen"],
            ["inoltre", "بالإضافة إلى ذلك · bil-idafa ila dhalika", "w kamen, bel-idafe la-hek"],
            ["ma", "لكنّ · lakinna", "bas"],
            ["bensì", "بل · bal", "bal, ella"],
            ["nonostante", "رغم · raghma", "ma3 ennu, raghm"],
            ["perché", "لأنّ · li-anna", "la2ennu"],
            ["a causa di", "بسبب · bi-sabab", "bi-sabab"],
            ["perciò", "لذلك · li-dhalika", "la-hek"],
            ["per (scopo)", "لكي · li-kay", "la7atta, mshen"],
            ["quando", "عندما · 3indama", "lamma"],
            ["mentre", "بينما · baynama", "w + 3am: w ana 3am emshe"],
            ["visto che", "بما أنّ · bima anna", "bima ennu"],
            ["quanto a", "أمّا… فـ · amma… fa", "amma"],
        ]),
        ("p", "Due costruzioni tipiche dei testi: <b>mā kāda… ḥattā</b> (era appena… che: <i>mā kāda yaṣilu ḥattā badaʾa l-maṭar</i>, era appena arrivato che cominciò a piovere) e <b>lā… fa-ḥasb, bal… ayḍan</b> (non solo… ma anche: <i>lā yatakallamu l-ʿarabiyya fa-ḥasb, bal al-faransiyya ayḍan</i>)."),
        ("p", "Attenzione a <b>lākinna</b> e <b>li-anna</b>: vogliono dopo di sé un nome o un pronome attaccato, non un verbo. Si dice <i>li-annanī mutʿab</i> (perché sono stanco) o <i>li-anna l-jawwa bārid</i> (perché fa freddo)."),
        ("box", "libro", "Nei libri", "Ahmed Taher Hassanein e Nariman Naili Al-Warraki, <i>The Connectors in Modern Standard Arabic</i> (American University in Cairo Press): 27 lezioni, ognuna con un testo autentico in cui i connettivi sono sottolineati e con esercizi graduati. La scaletta di questa pagina segue la loro."),
        ("p", "Gli esercizi «Grammatica» del capitolo ti danno una frase in MSA con un buco: scegli il connettivo giusto."),
    ]),
    # ------------------------------------------------------------------ 22
    dict(id="radici", cap=22, titolo="Radici e schemi", blocchi=[
        ("p", "Quasi ogni parola araba nasce da una <b>radice</b> di tre consonanti, che porta il significato di base. K-T-B è l'idea di «scrivere»: <i>kataba</i> (ha scritto), <i>kitāb</i> (libro), <i>kātib</i> (scrittore), <i>maktab</i> (ufficio), <i>maktaba</i> (biblioteca), <i>maktūb</i> (scritto). Le vocali e le lettere aggiunte formano uno <b>schema</b>, e lo schema dice che tipo di parola è."),
        ("tab", ["Schema", "Che cosa indica", "Da K-T-B", "Da D-R-S"], [
            ["fāʿil", "chi fa l'azione", "كاتب · katib, scrittore", "دارس · daris, chi studia"],
            ["mafʿūl", "ciò che subisce l'azione", "مكتوب · maktub, scritto", "مدروس · madrus, studiato"],
            ["mafʿal, mafʿala", "il luogo dell'azione", "مكتب · maktab, ufficio", "مدرسة · madrasa, scuola"],
            ["fiʿāla", "l'azione come nome", "كتابة · kitaba, scrittura", "دراسة · dirasa, studio"],
            ["mufaʿʿil", "chi fa fare (forma II)", "معلّم · mu3allim, maestro (da 3-L-M)", "مدرّس · mudarris, insegnante"],
        ]),
        ("p", "Il libanese usa le stesse radici e quasi gli stessi schemi: <i>maktab</i>, <i>madrase</i>, <i>mdarres</i>, <i>matbakh</i> (da T-B-KH, cucinare). Riconoscere la radice ti fa indovinare parole che non hai mai visto."),
        ("parole", "radici"),
        ("box", "libro", "Nei libri", "Eckehard Schulz, <i>A Student Grammar of Modern Standard Arabic</i> (Cambridge University Press), apre la grammatica con radice e schema, prima ancora dei verbi: è la chiave di tutto il vocabolario arabo."),
    ]),
    dict(id="frase-msa", cap=31, titolo="Frase nominale e frase verbale", blocchi=[
        ("p", "In MSA le frasi sono di due tipi. La <b>frase nominale</b> comincia con un nome e spesso non ha verbo: <i>al-baytu kabīrun</i> (la casa è grande). Il verbo «essere» al presente non si dice, proprio come in libanese (<i>el-bet kbir</i>)."),
        ("p", "La <b>frase verbale</b> comincia con il verbo, poi viene il soggetto: <i>kataba ṭ-ṭālibu d-darsa</i> (lo studente ha scritto la lezione, alla lettera «ha scritto lo studente la lezione»). Se il verbo viene prima resta al singolare anche con un soggetto plurale: <i>kataba ṭ-ṭullābu</i>, gli studenti hanno scritto. In libanese il soggetto di solito viene prima: <i>el-tlemiz katabo</i>."),
        ("ex", [("البيتُ كبيرٌ", "al-baytu kabirun", "la casa è grande"), ("الطالبةُ لبنانيةٌ", "at-taliba lubnaniyya", "la studentessa è libanese"), ("كتبَ الطالبُ الدرسَ", "kataba t-talibu d-darsa", "lo studente ha scritto la lezione"), ("ذهبَ الأولادُ إلى المدرسة", "dhahaba l-awladu ila l-madrasa", "i ragazzi sono andati a scuola")]),
        ("box", "libro", "Nei libri", "<i>Lughatuna al-Fusha</i> di Samia Louis comincia proprio così, nel libro uno: frasi nominali per presentarsi e chiedere delle persone (<i>man hādhā? hādhā Wagdī</i>), prima di arrivare ai verbi."),
    ]),
    dict(id="casi", cap=34, titolo="I casi e il tanwīn", blocchi=[
        ("p", "L'MSA ha tre <b>casi</b>, segnati dalla vocale finale: <b>-u</b> per il soggetto (nominativo), <b>-a</b> per l'oggetto (accusativo), <b>-i</b> dopo una preposizione o dopo un altro nome (genitivo). Senza articolo il nome prende il <b>tanwīn</b>, la vocale finale con una -n: <i>kitābun, kitāban, kitābin</i>."),
        ("tab", ["Caso", "Con al-", "Senza al-", "Quando"], [
            ["nominativo", "الكتابُ · al-kitabu", "كتابٌ · kitabun", "soggetto; frase nominale"],
            ["accusativo", "الكتابَ · al-kitaba", "كتابًا · kitaban", "oggetto del verbo; dopo inna"],
            ["genitivo", "الكتابِ · al-kitabi", "كتابٍ · kitabin", "dopo una preposizione; secondo nome dell'iḍāfa"],
        ]),
        ("p", "Nei testi le vocali finali non si scrivono, tranne la <i>-an</i> dell'accusativo, che si vede (<b>ـًا</b>). Al telegiornale molti le saltano in fondo alla frase. Il libanese le ha perse tutte: <i>ktab</i>, sempre uguale. Per leggere basta riconoscerle; per parlare un MSA corretto vanno imparate."),
        ("box", "attenzione", "Le hai già sentite", "La <i>-an</i> dell'accusativo resta anche in libanese, nelle parole venute dall'MSA: <i>shukran</i>, <i>ahlan</i>, <i>abadan</i>, <i>tab3an</i> (certo), <i>dayman</i> (sempre)."),
    ]),
    dict(id="idafa", cap=34, titolo="L'iḍāfa: il libro dello studente", blocchi=[
        ("p", "Per dire «il libro dello studente» l'arabo mette i due nomi uno dopo l'altro: <i>kitābu ṭ-ṭālibi</i>. Il primo nome <b>non prende l'articolo</b> né il tanwīn; il secondo va al genitivo. La costruzione si chiama <b>iḍāfa</b>, «aggiunta»."),
        ("p", "Se il primo nome finisce in <i>-a</i> (tā' marbūṭa), la t si pronuncia: <i>madrasa</i> → <i>madrasatu l-banāt</i>, la scuola delle ragazze. In libanese è uguale: <i>bet Rami</i> (la casa di Rami), <i>madraset el-banet</i>. L'iḍāfa fa anche i nomi composti: <i>maktab al-barīd</i> (ufficio postale), <i>jawāz safar</i> (passaporto)."),
        ("ex", [("كتابُ الطالبِ", "kitabu t-talibi", "il libro dello studente"), ("بابُ البيتِ", "babu l-bayti", "la porta della casa"), ("مدرسةُ البناتِ", "madrasatu l-banati", "la scuola delle ragazze"), ("مكتب البريد", "maktab al-barid", "l'ufficio postale"), ("بيت رامي", "bet rami", "la casa di Rami (libanese)")]),
    ]),
    dict(id="verbo-msa", cap=36, titolo="Il verbo in MSA: passato e presente", blocchi=[
        ("p", "Il verbo dell'MSA funziona come quello libanese, con più desinenze. Il <b>passato</b> aggiunge suffissi: <i>katab-tu</i> (ho scritto), <i>katab-a</i> (ha scritto). Il <b>presente</b> aggiunge prefissi e a volte suffissi: <i>a-ktub-u</i> (scrivo), <i>ta-ktub-īna</i> (scrivi, a una donna). Non c'è il <i>b-</i> del libanese: <i>aktubu</i>, non <i>bektob</i>."),
        ("tab", ["", "Passato", "Presente", "Libanese"], [
            ["أنا · ana", "كتبتُ · katabtu", "أكتبُ · aktubu", "bektob"],
            ["أنتَ · anta", "كتبتَ · katabta", "تكتبُ · taktubu", "btektob"],
            ["أنتِ · anti", "كتبتِ · katabti", "تكتبين · taktubina", "btektbe"],
            ["هو · huwa", "كتبَ · kataba", "يكتبُ · yaktubu", "byektob"],
            ["هي · hiya", "كتبتْ · katabat", "تكتبُ · taktubu", "btektob"],
            ["نحن · na7nu", "كتبنا · katabna", "نكتبُ · naktubu", "mnektob"],
            ["أنتم · antum", "كتبتم · katabtum", "تكتبون · taktubuna", "btektbo"],
            ["هم · hum", "كتبوا · katabu", "يكتبون · yaktubuna", "byektbo"],
        ]),
        ("p", "Il <b>futuro</b> mette <i>sa-</i> o <i>sawfa</i> davanti al presente: <i>sa-aktubu</i>, scriverò (in libanese <i>ra7 ektob</i>). L'MSA ha anche il <b>duale</b> (voi due, loro due) e il femminile plurale: li trovi nelle tabelle delle grammatiche, ma nei testi di tutti i giorni si incontrano poco."),
        ("box", "libro", "Nei libri", "Schulz dedica una tabella a ogni tipo di verbo: regolari, con la hamza, doppi, deboli (con w o y nella radice). L'Allenamento ti fa coniugare sei verbi regolari: scrivere, studiare, andare, bere, fare e capire."),
    ]),
    dict(id="forme", cap=22, titolo="Le dieci forme del verbo", blocchi=[
        ("p", "Dalla stessa radice l'MSA ricava fino a <b>dieci forme</b> di verbo, ognuna con un'idea in più. Le grammatiche le numerano con i numeri romani. Non serve impararle a memoria subito: basta riconoscere lo schema per capire che tipo di azione è."),
        ("tab", ["Forma", "Schema", "Idea", "Esempio"], [
            ["I", "faʿala", "l'azione semplice", "كتب · kataba, scrivere"],
            ["II", "faʿʿala", "far fare, fare con forza", "درّس · darrasa, insegnare"],
            ["III", "fāʿala", "fare con qualcuno", "سافر · safara, viaggiare"],
            ["IV", "afʿala", "far fare", "أرسل · arsala, mandare"],
            ["V", "tafaʿʿala", "riflessivo della II", "تعلّم · ta3allama, imparare"],
            ["VI", "tafāʿala", "fare insieme, a vicenda", "تعاون · ta3awana, collaborare"],
            ["VII", "infaʿala", "subire, «si»", "انكسر · inkasara, rompersi"],
            ["VIII", "iftaʿala", "fare per sé", "اجتمع · ijtama3a, riunirsi"],
            ["X", "istafʿala", "chiedere, considerare", "استعمل · ista3mala, usare"],
        ]),
        ("p", "La forma IX (<i>ifʿalla</i>) si usa quasi solo per i colori: <i>iḥmarra</i>, diventare rosso. In libanese le forme ci sono tutte, più corte: <i>t3allam</i> (imparare), <i>sefar</i> (viaggiare), <i>esta3mal</i> (usare)."),
        ("box", "libro", "Nei libri", "Nelle tavole di Schulz le forme II–X stanno una accanto all'altra, con passato, presente, participio e nome verbale: è il modo più veloce per vederle tutte insieme. Gli esercizi «Che forma è?» del capitolo ti allenano a riconoscerle."),
    ]),
    dict(id="negazione-msa", cap=38, titolo="Negare in MSA: lā, lam, lan, laysa", blocchi=[
        ("p", "Il libanese nega quasi tutto con <i>ma</i> e <i>mish</i>. L'MSA ha una parola diversa per ogni tempo:"),
        ("tab", ["Parola", "Nega", "Esempio", "Libanese"], [
            ["لا · la", "il presente", "لا أفهم · la afhamu, non capisco", "ma befham"],
            ["لم · lam", "il passato (con il verbo al presente)", "لم أذهبْ · lam adhhab, non sono andato", "ma ri7t"],
            ["لن · lan", "il futuro", "لن أذهبَ · lan adhhaba, non andrò", "ma ra7 ru7"],
            ["ليس · laysa", "le frasi senza verbo", "لستُ متعبًا · lastu mut3aban, non sono stanco", "mish ta3ben"],
            ["ما · ma", "il passato, in stile più classico", "ما ذهبتُ · ma dhahabtu, non sono andato", "ma ri7t"],
            ["لا · la + comando", "il divieto", "لا تكتبْ · la taktub, non scrivere", "ma tektob"],
        ]),
        ("p", "Il trucco di <i>lam</i>: il verbo va al <b>presente</b> ma il significato è passato. <i>Lam aktub</i> = non ho scritto. <i>Laysa</i> invece si coniuga come un verbo al passato: <i>lastu</i> (non sono), <i>lasta</i> (non sei), <i>laysa</i> (non è), <i>laysat</i> (lei non è)."),
    ]),
    # ------------------------------------------------------------------ 23
    dict(id="notizie", cap=23, titolo="Leggere una notizia", blocchi=[
        ("p", "L'MSA è la lingua del telegiornale e dei giornali, da Beirut al Cairo. Le notizie usano poche costruzioni che tornano sempre: il verbo all'inizio (<i>qāla r-raʾīs</i>, ha detto il presidente), il futuro con <i>sa-</i>, i numeri con <i>bil-miʾa</i> (per cento) e i connettivi."),
        ("p", "Le parole qui sotto sono tra le più frequenti nei titoli. In libanese si dicono quasi uguali, con la pronuncia del dialetto: <i>ḥukūma</i> → <i>7ukume</i>, <i>dawla</i> → <i>dawle</i>."),
        ("ex", [("قال الرئيس إنّ الحكومة ستجتمع غدًا", "qala r-ra2isu inna l-7ukumata sa-tajtami3u ghadan", "il presidente ha detto che il governo si riunirà domani"), ("ارتفعت نسبة البطالة إلى عشرين بالمئة", "irtafa3at nisbatu l-batalati ila 3ishrina bil-mi2a", "la disoccupazione è salita al venti per cento"), ("تجري الانتخابات في شهر أيار", "tajri l-intikhabatu fi shahri ayyar", "le elezioni si tengono a maggio")]),
        ("parole", "notizie"),
        ("box", "libro", "Nei libri", "Samia Louis, <i>Lughatuna al-Fusha</i> (cinque libri, American University in Cairo Press): i primi tre portano dall'alfabeto alla conversazione in MSA, il quarto e il quinto lavorano su testi veri di politica, media, statistiche, istruzione e lavoro. Queste parole vengono dai temi del libro quattro."),
    ]),
    dict(id="opinione", cap=23, titolo="Dire la tua: d'accordo o no", blocchi=[
        ("p", "Per discutere in MSA servono poche formule: per dire che cosa pensi, per essere d'accordo o no, per dare una ragione. Il libro quattro di Lughatuna le insegna con i dibattiti su internet e sui media; qui le trovi con la versione libanese accanto."),
        ("ex", [("في رأيي الإنترنت مفيد جدًا", "fi ra2yi l-intirnit mufid jiddan", "secondo me internet è molto utile"), ("أتّفق معك، لكنّ هناك مشكلة", "attafiqu ma3aka, lakinna hunaka mushkila", "sono d'accordo con te, però c'è un problema"), ("برأيي معك حق", "b-ra2ye ma3ak 7a22", "secondo me hai ragione (libanese)")]),
        ("parole", "opinione"),
        ("p", "Nell'Allenamento il capitolo finisce con un «boss»: un notiziario in MSA da ascoltare e capire."),
    ]),
    # ------------------------------------------------------------------ 15, 17, 24: le lezioni aggiunte con la divisione in Libanle e MSArable
    dict(id="vestiti", cap=15, titolo="Vestiti e negozi", blocchi=[
        ("p", "In un negozio di Beirut il libanese si mescola con il francese e l'inglese: la taglia è <i>medium</i> o <i>large</i>, il camerino a volte è la <i>cabine</i>. Le parole di base però sono arabe, e molte sono diverse dall'MSA: <i>tyeb</i> (vestiti) invece di <i>malābis</i>, <i>ṣabbāṭ</i> (scarpe) invece di <i>ḥidhāʾ</i>."),
        ("ex", [("عم دوّر على كنزة للشتي", "3am dawwer 3ala kanze lal-sheti", "cerco un maglione per l'inverno"), ("فيّي جرّبو؟", "fiyye jarrbo?", "posso provarlo?"), ("شوي زغير عليّ، في أكبر؟", "shway zghir 3alayye, fi akbar?", "mi sta un po' piccolo, c'è più grande?"), ("بيلبقلك كتير", "byilba2lak ktir", "ti sta molto bene")]),
        ("p", "Per chiedere il prezzo vale quello che hai visto al mercato: <i>2addesh?</i> o <i>2addesh 7a22o?</i> (quanto costa?, lett. «quanto è il suo diritto?»). Per un oggetto femminile come <i>kanze</i> si dice <i>7a22a</i>."),
        ("parole", "vestiti"),
        ("box", "attenzione", "Il genere", "Anche i vestiti hanno un genere, e l'aggettivo lo segue: <i>kanze zar2a</i> (un maglione blu, femminile), <i>2amis azra2</i> (una camicia blu, maschile). <i>Tyeb</i> e <i>kalset</i> sono plurali."),
    ]),
    dict(id="mesi-meteo", cap=17, titolo="I mesi e il tempo che fa", blocchi=[
        ("p", "In Libano i mesi hanno nomi antichi, presi dal calendario siriaco: <i>kānūn</i>, <i>shbāṭ</i>, <i>ādār</i>… Li usano la radio, i giornali e le persone. I nomi «internazionali» (<i>yanāyir</i>, <i>fibrāyir</i>) li senti in Egitto e nel Golfo; a Beirut molti dicono anche il numero del mese: <i>shahr tlēte</i>, il mese tre, marzo."),
        ("tab", ["Mese", "Libanese", "Mese", "Libanese"], [
            ["gennaio", "كانون التاني · kanun el-tene", "luglio", "تمّوز · tammuz"],
            ["febbraio", "شباط · shbat", "agosto", "آب · ab"],
            ["marzo", "آدار · adar", "settembre", "أيلول · aylul"],
            ["aprile", "نيسان · nisan", "ottobre", "تشرين الأوّل · teshrin el-awwal"],
            ["maggio", "أيار · ayyar", "novembre", "تشرين التاني · teshrin el-tene"],
            ["giugno", "حزيران · 7zayran", "dicembre", "كانون الأوّل · kanun el-awwal"],
        ]),
        ("parole", "mesi"),
        ("p", "Per il tempo che fa si usa <i>el-dene</i>, «il mondo»: <i>el-dene shob</i> (fa caldo), <i>el-dene bard</i> (fa freddo), <i>el-dene 3am teshte</i> (sta piovendo). In MSA si dice <i>al-jaww</i>, l'aria: <i>al-jaww ḥārr</i>."),
        ("ex", [("الدني حلوة اليوم", "el-dene 7elwe el-yom", "oggi fa bel tempo"), ("بكرا رح تشتي عالجبل", "bukra ra7 teshte 3al-jabal", "domani pioverà in montagna"), ("خود الشمسيّة معك", "khod el-shamsiyye ma3ak", "prendi l'ombrello")]),
        ("parole", "meteo"),
        ("box", "libro", "Nei libri", "Yatir Nitzany, nel volume sul libanese di <i>Conversational Arabic Quick and Easy</i>, dà i mesi con i nomi del Levante; Eckehard Schulz chiude la sua grammatica dell'MSA con la tabella delle due serie di nomi e dei mesi islamici."),
    ]),
    dict(id="lavoro", cap=24, titolo="Che lavoro fai?", blocchi=[
        ("p", "Per chiedere il lavoro si dice <i>shu btishteghel?</i> (a un uomo) o <i>shu btishteghle?</i> (a una donna), dal verbo <i>ishtaghal</i>, lavorare. Per rispondere basta il nome del mestiere, senza verbo: <i>ana mhandes</i>, sono ingegnere. Al femminile si aggiunge <i>-e</i> o <i>-a</i>: <i>mhandse</i>, <i>m7amiye</i>, <i>sa7afiyye</i>."),
        ("ex", [("شو بتشتغل؟ — أنا مهندس", "shu btishteghel? — ana mhandes", "che lavoro fai? — sono ingegnere"), ("بشتغل بشركة بالأشرفيّة", "bishteghel b-sharike bel-ashrafiyye", "lavoro in un'azienda ad Achrafieh"), ("الدوام من تسعة لخمسة", "el-dawem men tes3a la-khamse", "l'orario è dalle nove alle cinque"), ("المعاش ما بيكفّي", "el-ma3ash ma bikaffe", "lo stipendio non basta")]),
        ("parole", "lavoro"),
        ("p", "Molti mestieri sono participi, come in MSA: <i>mhandes</i> (ingegnere), <i>mtarjem</i> (traduttore), <i>mwazzaf</i> (impiegato). Il libanese li accorcia: la <i>mu-</i> iniziale dell'MSA diventa una <i>m</i> sola (<i>muhandis</i> → <i>mhandes</i>)."),
        ("box", "msa", "In arabo standard", "«Che lavoro fai?» è <i>mādhā taʿmal?</i>; «lavoro in un'azienda» è <i>aʿmalu fī sharika</i>. Lo stipendio è <i>rātib</i>, non <i>maʿāsh</i> (che in MSA vuol dire soprattutto pensione)."),
    ]),
    dict(id="tempo-libero", cap=24, titolo="Il tempo libero", blocchi=[
        ("p", "Il fine settimana libanese ha i suoi riti: il mare d'estate, la montagna e la neve d'inverno (Faraya è a un'ora da Beirut), le serate (<i>sahra</i>) fuori, il narghilè (<i>argīle</i>) e il backgammon (<i>ṭāwle</i>) al caffè. Per invitare qualcuno: <i>baddak nitla3 sawa?</i>, vuoi che usciamo insieme?"),
        ("ex", [("شو بتعمل بالويكند؟", "shu bta3mel bel-weekend?", "che fai nel fine settimana?"), ("بدّك نطلع عالجبل؟", "baddak nitla3 3al-jabal?", "ti va di andare in montagna?"), ("بحبّ إسمع موسيقى", "b7ebb isma3 musi2a", "mi piace ascoltare la musica"), ("مين ربح؟", "min rebe7?", "chi ha vinto?")]),
        ("parole", "svago"),
        ("p", "Dopo <i>b7ebb</i> (mi piace), <i>badde</i> (voglio) e <i>fiyye</i> (posso) il secondo verbo va al presente senza la <i>b-</i>: <i>b7ebb el3ab</i> (mi piace giocare), non <i>b7ebb bel3ab</i>."),
        ("p", "Il capitolo finisce con due dialoghi da ascoltare: una chiacchierata sul lavoro e un invito per il sabato."),
    ]),
]

