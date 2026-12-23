"""Esercizi nati dai libri: grammatica dell'MSA, connettivi, modi di dire.

Le frasi sono scritte per Arable sui temi dei libri, non copiate.

COMPLETA: frasi in MSA con un buco (___). (capitolo, frase, trascrizione, italiano, giusta, [sbagliate], spiegazione)
  Le sbagliate sono scelte perché non vanno bene né per il senso né per la grammatica.
  Fonti: Hassanein e Al-Warraki, *The Connectors in Modern Standard Arabic*; Schulz, *A Student Grammar of MSA*.
FORME: verbi da riconoscere per forma (I–X). (verbo, trascrizione, italiano, forma) · Schulz, tavole 6–16.
RADICI: parole da ricondurre alla radice. (parola, trascrizione, italiano, radice) · Schulz, «radical, root, pattern».
RISPOSTE: le formule di cortesia con la risposta fissa. (frase, arabizi, quando, risposta, arabizi della risposta)
  Fonti: Hussein Maxos, *Arabic Idioms* («espressioni di dialogo»); JK Styles; Hiba Najem.
VERBI_MSA: sei verbi regolari dell'MSA al passato e al presente, otto persone come in verbi.py.
"""

COMPLETA = [
    # connettivi (capitolo 21)
    (21, "ذهبتُ إلى السوق ___ اشتريتُ خبزًا.", "dhahabtu ila s-suq ___ shtaraytu khubzan.", "Sono andato al mercato e poi ho comprato il pane.",
     "ثمّ", ["لأنّ", "إذا", "لكي"], "ثمّ (thumma) mette due azioni una dopo l'altra: «e poi»."),
    (21, "أحبّ القهوة ___ لا أحبّ الشاي.", "u7ibbu l-qahwa ___ la u7ibbu sh-shay.", "Mi piace il caffè, ma non mi piace il tè.",
     "لكن", ["لأنّ", "ثمّ", "كي"], "لكن (lakin) oppone due frasi: «ma». Il libanese dice bas."),
    (21, "لم أذهب إلى العمل ___ كنتُ مريضًا.", "lam adhhab ila l-3amal ___ kuntu maridan.", "Non sono andato al lavoro perché ero malato.",
     "لأنّني", ["لكي", "رغم", "أمّا"], "لأنّ (li-anna) dà la causa; vuole un pronome attaccato: li-annani, perché io…"),
    (21, "أدرس العربية ___ أفهمَ الأخبار.", "adrusu l-3arabiyya ___ afhama l-akhbar.", "Studio l'arabo per capire le notizie.",
     "لكي", ["لأنّ", "لكنّ", "بل"], "لكي (li-kay) dà lo scopo, e il verbo dopo prende la -a del congiuntivo: afhama."),
    (21, "___ درستَ جيدًا نجحتَ.", "___ darasta jayyidan naja7ta.", "Se studi bene, sarai promosso.",
     "إذا", ["لكنّ", "كي", "بل"], "إذا (idha) + passato è il «se» delle cose possibili, come iza in libanese."),
    (21, "___ المطر، خرجنا إلى البحر.", "___ l-matar, kharajna ila l-ba7r.", "Nonostante la pioggia, siamo andati al mare.",
     "رغم", ["بسبب", "لأنّ", "إذا"], "رغم (raghma) + nome: «nonostante». Bi-sabab (a causa di) qui direbbe il contrario."),
    (21, "لا أشرب القهوة ___ الشاي.", "la ashrabu l-qahwa ___ sh-shay.", "Non bevo né caffè né tè.",
     "ولا", ["لكن", "ثمّ", "كي"], "لا… ولا (la… wala): «né… né», uguale in libanese."),
    (21, "هذا ليس كتابي ___ كتاب أخي.", "hadha laysa kitabi ___ kitabu akhi.", "Questo non è il mio libro, ma quello di mio fratello.",
     "بل", ["كي", "إذا", "لأنّ"], "بل (bal) corregge dopo una negazione: «non… ma, bensì»."),
    (21, "شربتُ القهوة ___ أذهبَ إلى العمل.", "sharibtu l-qahwa ___ adhhaba ila l-3amal.", "Ho bevuto il caffè prima di andare al lavoro.",
     "قبل أن", ["بل", "لكنّ", "أمّا"], "قبل أن (qabla an) + congiuntivo: «prima di». In libanese 2abel ma."),
    (21, "___ أنا فأحبّ الصيف.", "___ ana fa-u7ibbu s-sayf.", "Quanto a me, amo l'estate.",
     "أمّا", ["لأنّ", "كي", "ثمّ"], "أمّا… فـ (amma… fa): «quanto a…». La fa- davanti alla seconda parte è obbligatoria."),
    (21, "أتريد قهوة ___ شايًا؟", "aturidu qahwatan ___ shayan?", "Vuoi caffè o tè?",
     "أم", ["لكن", "لأنّ", "كي"], "أم (am) è la «o» delle domande con due scelte. In libanese walla."),
    (21, "___ الجوّ جميل، سنذهب إلى الجبل.", "___ l-jawwu jamil, sa-nadhhabu ila l-jabal.", "Visto che il tempo è bello, andremo in montagna.",
     "بما أنّ", ["لكنّ", "كي", "بل"], "بما أنّ (bima anna): «visto che, dato che». In libanese bima ennu."),
    (21, "كنتُ متعبًا، ___ نمتُ باكرًا.", "kuntu mut3aban, ___ nimtu bakiran.", "Ero stanco, perciò sono andato a dormire presto.",
     "لذلك", ["لكنّ", "كي", "أمّا"], "لذلك (li-dhalika): «perciò», la conseguenza. In libanese la-hek."),
    (21, "___ وصلتُ إلى البيت، اتصلتُ بأمّي.", "___ wasaltu ila l-bayt, ittasaltu bi-ummi.", "Quando sono arrivato a casa, ho chiamato mia madre.",
     "عندما", ["لكنّ", "كي", "بل"], "عندما (3indama): «quando», fuori dalle domande. In libanese lamma."),
    (21, "انتظرتُه ___ الساعة العاشرة.", "intazartuhu ___ s-sa3ati l-3ashira.", "L'ho aspettato fino alle dieci.",
     "حتى", ["لكنّ", "لأنّ", "أمّا"], "حتى (7atta) + nome: «fino a»."),
    (21, "ما كدتُ أصلُ ___ بدأ المطر.", "ma kidtu asilu ___ bada2a l-matar.", "Ero appena arrivato che cominciò a piovere.",
     "حتى", ["لكي", "أمّا", "بل"], "ما كاد… حتى (ma kada… 7atta): «era appena… che». È una lezione intera di Hassanein."),
    (21, "لا أتكلّم العربية فحسب، ___ الفرنسية أيضًا.", "la atakallamu l-3arabiyya fa-7asb, ___ l-faransiyya aydan.", "Non parlo solo l'arabo, ma anche il francese.",
     "بل", ["كي", "لأنّ", "إذا"], "لا… فحسب، بل… أيضًا: «non solo… ma anche». In libanese mish bas… kamen."),
    (21, "___ كان عندي وقت لزرتُك.", "___ kana 3indi waqt la-zurtuk.", "Se avessi tempo, verrei a trovarti.",
     "لو", ["لأنّ", "لكنّ", "كي"], "لو… لـ (law… la-): il «se» delle cose irreali. La la- apre la seconda parte."),
    (21, "أغلقتُ النافذة ___ يدخلَ البرد.", "aghlaqtu n-nafidha ___ yadkhula l-bard.", "Ho chiuso la finestra perché non entrasse il freddo.",
     "لئلّا", ["لأنّ", "بل", "أمّا"], "لئلّا (li-alla) = لكي لا: «perché non, per evitare che»."),
    (21, "كان يقرأ ___ كانت تكتب.", "kana yaqra2u ___ kanat taktubu.", "Lui leggeva mentre lei scriveva.",
     "بينما", ["لكي", "لئلّا", "أمّا"], "بينما (baynama): «mentre», due cose nello stesso tempo o messe a confronto."),
    # negazione (capitolo 22)
    (22, "___ أذهبْ إلى المدرسة أمس.", "___ adhhab ila l-madrasa ams.", "Ieri non sono andato a scuola.",
     "لم", ["لن", "ليس", "لستُ"], "لم (lam) nega il passato, ma il verbo resta al presente senza vocale finale: lam adhhab."),
    (22, "___ أذهبَ غدًا.", "___ adhhaba ghadan.", "Domani non andrò.",
     "لن", ["لم", "ليس", "لستُ"], "لن (lan) nega il futuro, con il verbo al congiuntivo: lan adhhaba."),
    (22, "أنا ___ طالبًا.", "ana ___ taliban.", "Non sono uno studente.",
     "لستُ", ["لم", "لن", "لا"], "ليس si coniuga come un verbo: lastu (io non sono). Dopo, il nome va all'accusativo: taliban."),
    (22, "___ أفهمُ هذا الدرس.", "___ afhamu hadha d-dars.", "Non capisco questa lezione.",
     "لا", ["لم", "لن", "لستُ"], "لا (la) nega il presente: la afhamu. In libanese ma befham."),
    (22, "هي ___ مريضة.", "hiya ___ marida.", "Lei non è malata.",
     "ليست", ["لن", "لم", "لا"], "ليست (laysat) è «non è» al femminile, per le frasi senza verbo."),
    (22, "___ تكتبْ على الطاولة!", "___ taktub 3ala t-tawila!", "Non scrivere sul tavolo!",
     "لا", ["لن", "ليس", "لستَ"], "لا + presente senza vocale finale è il divieto: la taktub, non scrivere."),
    (22, "نحن ___ لبنانيين.", "na7nu ___ lubnaniyyin.", "Non siamo libanesi.",
     "لسنا", ["لم", "لن", "لا"], "لسنا (lasna): «non siamo». Il nome dopo va all'accusativo."),
]

FORME = [
    ("كتب", "kataba", "scrivere", "I"), ("شرب", "shariba", "bere", "I"), ("درس", "darasa", "studiare", "I"),
    ("درّس", "darrasa", "insegnare", "II"), ("علّم", "3allama", "insegnare", "II"), ("كلّم", "kallama", "parlare a qualcuno", "II"),
    ("سافر", "safara", "viaggiare", "III"), ("ساعد", "sa3ada", "aiutare", "III"), ("شاهد", "shahada", "guardare", "III"),
    ("أرسل", "arsala", "mandare", "IV"), ("أخبر", "akhbara", "informare", "IV"), ("أعلن", "a3lana", "annunciare", "IV"),
    ("تكلّم", "takallama", "parlare", "V"), ("تعلّم", "ta3allama", "imparare", "V"), ("تذكّر", "tadhakkara", "ricordarsi", "V"),
    ("تعاون", "ta3awana", "collaborare", "VI"), ("تقابل", "taqabala", "incontrarsi", "VI"), ("تبادل", "tabadala", "scambiarsi", "VI"),
    ("انكسر", "inkasara", "rompersi", "VII"), ("انقطع", "inqata3a", "interrompersi", "VII"), ("انتقل", "intaqala", "trasferirsi", "VIII"),
    ("اجتمع", "ijtama3a", "riunirsi", "VIII"), ("انتظر", "intazara", "aspettare", "VIII"), ("اشتغل", "ishtaghala", "lavorare", "VIII"),
    ("استعمل", "ista3mala", "usare", "X"), ("استقبل", "istaqbala", "accogliere", "X"), ("استخدم", "istakhdama", "utilizzare", "X"),
]
SCHEMI = {"I": "faʿala", "II": "faʿʿala", "III": "fāʿala", "IV": "afʿala", "V": "tafaʿʿala", "VI": "tafāʿala",
          "VII": "infaʿala", "VIII": "iftaʿala", "X": "istafʿala"}

RADICI = [
    ("مكتبة", "maktaba", "biblioteca", "ك ت ب"), ("كاتب", "katib", "scrittore", "ك ت ب"),
    ("مدرسة", "madrasa", "scuola", "د ر س"), ("مدرّس", "mudarris", "insegnante", "د ر س"),
    ("معلّم", "mu3allim", "maestro", "ع ل م"), ("تعليم", "ta3lim", "istruzione", "ع ل م"),
    ("مطبخ", "matbakh", "cucina", "ط ب خ"), ("ملعب", "mal3ab", "stadio", "ل ع ب"),
    ("مفتاح", "mifta7", "chiave", "ف ت ح"), ("مشروب", "mashrub", "bevanda", "ش ر ب"),
    ("مسافر", "musafir", "viaggiatore", "س ف ر"), ("سفارة", "sifara", "ambasciata", "س ف ر"),
    ("اجتماع", "ijtima3", "riunione", "ج م ع"), ("جامعة", "jami3a", "università", "ج م ع"),
    ("مستقبل", "mustaqbal", "futuro", "ق ب ل"), ("استقبال", "istiqbal", "accoglienza", "ق ب ل"),
    ("محكمة", "ma7kama", "tribunale", "ح ك م"), ("حكومة", "7ukuma", "governo", "ح ك م"),
    ("مسكن", "maskan", "abitazione", "س ك ن"), ("سكّان", "sukkan", "abitanti", "س ك ن"),
]

RISPOSTE = [
    ("صحتين", "sa7ten", "Te lo dicono mentre mangi.", "على قلبك", "3a 2albak"),
    ("نعيمًا", "na3iman", "Te lo dicono dopo la doccia o il barbiere.", "الله ينعم عليك", "alla yen3em 3alek"),
    ("مبروك", "mabruk", "Ti fanno gli auguri per una novità.", "الله يبارك فيك", "alla ybarek fik"),
    ("يعطيك العافية", "ya3tik el-3afye", "Te lo dicono mentre lavori.", "الله يعافيك", "alla y3afik"),
    ("سلامتك", "salemtak", "Te lo dicono quando stai male.", "الله يسلمك", "alla ysallmak"),
    ("الحمد لله عالسلامة", "el-7amdella 3al-salame", "Te lo dicono quando torni da un viaggio.", "الله يسلمك", "alla ysallmak"),
    ("أهلا وسهلا", "ahla w sahla", "Ti accolgono a casa loro.", "أهلا فيك", "ahla fik"),
    ("مرحبا", "mar7aba", "Ti salutano.", "مرحبتين", "mar7abten"),
    ("صباح الخير", "saba7 el-khayr", "Ti danno il buongiorno.", "صباح النور", "saba7 el-nour"),
    ("مسا الخير", "masa el-khayr", "Ti danno la buonasera.", "مسا النور", "masa el-nour"),
    ("كل سنة وإنت سالم", "kell sene w enta salem", "Ti fanno gli auguri per una festa.", "وإنت سالم", "w enta salem"),
    ("شكرًا", "shukran", "Ti ringraziano.", "عفوًا", "3afwan"),
    ("تفضّل", "tfaddal", "Ti offrono qualcosa.", "يسلمو", "yeslamo"),
    ("مع السلامة", "ma3 el-salame", "Ti salutano mentre te ne vai.", "الله معك", "alla ma3ak"),
    ("كيفك؟", "kifak?", "Ti chiedono come stai.", "منيح، الحمد لله", "mni7, el-7amdella"),
    ("تصبح على خير", "tesba7 3a khayr", "Ti augurano la buonanotte.", "وإنت من أهلو", "w enta mn ahlo"),
    ("رمضان كريم", "ramadan karim", "Ti fanno gli auguri per il Ramadan.", "الله أكرم", "alla akram"),
]

# MSA: otto persone come in verbi.py (anā, anta, anti, huwa, hiya, naḥnu, antum, hum)
PERSONE_MSA_TR = ["ana", "anta", "anti", "huwa", "hiya", "na7nu", "antum", "hum"]
# radice (tre lettere), vocale del passato, vocale del presente; il resto si ricava dallo schema
VERBI_MSA = [
    dict(id="kataba", it="scrivere", radice="كتب", tr=("k", "t", "b"), vp="a", vi="u"),
    dict(id="darasa", it="studiare", radice="درس", tr=("d", "r", "s"), vp="a", vi="u"),
    dict(id="dhahaba", it="andare", radice="ذهب", tr=("dh", "h", "b"), vp="a", vi="a"),
    dict(id="shariba", it="bere", radice="شرب", tr=("sh", "r", "b"), vp="i", vi="a"),
    dict(id="3amila", it="fare, lavorare", radice="عمل", tr=("3", "m", "l"), vp="i", vi="a"),
    dict(id="fahima", it="capire", radice="فهم", tr=("f", "h", "m"), vp="i", vi="a"),
]
