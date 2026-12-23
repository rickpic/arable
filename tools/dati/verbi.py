"""I verbi libanesi coniugati: presente (con il prefisso b-) e passato.

Il futuro si ricava dal presente: raḥ + il verbo senza b- (mn- diventa n-), quindi build.py lo genera da solo:
bektob → raḥ ektob, mnektob → raḥ nektob. Il progressivo è ʿam + presente: ʿam bektob.

Persone, sempre in quest'ordine: ana, enta, enti, huwwe, hiyye, ne7na, entu, henne.

Fonti: Matthew Aldrich, *Levantine Arabic Verbs* (Lingualism); Maksoud N. Feghali, *Spoken Lebanese*;
Lutfi Hussein, *Levantine Arabic for Non-Natives* (appendice A, le classi dei verbi);
le lezioni di Hiba Najem «Verb To Go», «Verb To Eat», «Verb To Have», «Verb To Love» e il video
«100+ Examples of the Present Tense» di Angela (Learn Levantine Arabic).
"""

PERSONE = ["ana", "enta", "enti", "huwwe", "hiyye", "ne7na", "entu", "henne"]
PERSONE_IT = ["io", "tu (m)", "tu (f)", "lui", "lei", "noi", "voi", "loro"]
PERSONE_MSA = ["أنا", "أنتَ", "أنتِ", "هو", "هي", "نحن", "أنتم", "هم"]

VERBI = [
    dict(id="katab", it="scrivere", ar="كتب", msa="كَتَبَ / يَكْتُبُ",
         pres=["bektob", "btektob", "btektbe", "byektob", "btektob", "mnektob", "btektbo", "byektbo"],
         pass_=["katabt", "katabt", "katabte", "katab", "katbet", "katabna", "katabto", "katabo"]),
    dict(id="akal", it="mangiare", ar="أكل", msa="أَكَلَ / يَأْكُلُ",
         pres=["bekol", "btekol", "btekle", "byekol", "btekol", "mnekol", "bteklo", "byeklo"],
         pass_=["akalt", "akalt", "akalte", "akal", "aklet", "akalna", "akalto", "akalo"]),
    dict(id="sherib", it="bere", ar="شرب", msa="شَرِبَ / يَشْرَبُ",
         pres=["beshrab", "bteshrab", "bteshrabe", "byeshrab", "bteshrab", "mneshrab", "bteshrabo", "byeshrabo"],
         pass_=["shrebt", "shrebt", "shrebte", "sherib", "sherbet", "shrebna", "shrebto", "sherbo"]),
    dict(id="ra7", it="andare", ar="راح", msa="ذَهَبَ / يَذْهَبُ",
         pres=["bru7", "btru7", "btru7e", "byru7", "btru7", "mnru7", "btru7o", "byru7o"],
         pass_=["ri7t", "ri7t", "ri7te", "ra7", "ra7et", "ri7na", "ri7to", "ra7o"]),
    dict(id="eja", it="venire", ar="إجا", msa="جَاءَ / يَجِيءُ",
         pres=["beje", "bteje", "bteje", "byeje", "bteje", "mneje", "btejo", "byejo"],
         pass_=["jit", "jit", "jite", "eja", "ejet", "jina", "jito", "ejo"]),
    dict(id="shaf", it="vedere", ar="شاف", msa="رَأَى / يَرَى",
         pres=["bshuf", "btshuf", "btshufe", "byshuf", "btshuf", "mnshuf", "btshufo", "byshufo"],
         pass_=["shift", "shift", "shifte", "shef", "shefet", "shifna", "shifto", "shefo"]),
    dict(id="nem", it="dormire", ar="نام", msa="نَامَ / يَنَامُ",
         pres=["bnem", "btnem", "btneme", "bynem", "btnem", "mnnem", "btnemo", "bynemo"],
         pass_=["nimt", "nimt", "nimte", "nem", "nemet", "nimna", "nimto", "nemo"]),
    dict(id="3emel", it="fare", ar="عمل", msa="فَعَلَ / يَفْعَلُ",
         pres=["ba3mel", "bta3mel", "bta3mle", "bya3mel", "bta3mel", "mna3mel", "bta3mlo", "bya3mlo"],
         pass_=["3melt", "3melt", "3melte", "3emel", "3emlet", "3melna", "3melto", "3emlo"]),
    dict(id="3eref", it="sapere, conoscere", ar="عرف", msa="عَرَفَ / يَعْرِفُ",
         pres=["ba3ref", "bta3ref", "bta3rfe", "bya3ref", "bta3ref", "mna3ref", "bta3rfo", "bya3rfo"],
         pass_=["3reft", "3reft", "3refte", "3eref", "3erfet", "3refna", "3refto", "3erfo"]),
    dict(id="seme3", it="sentire, ascoltare", ar="سمع", msa="سَمِعَ / يَسْمَعُ",
         pres=["besma3", "btesma3", "btesma3e", "byesma3", "btesma3", "mnesma3", "btesma3o", "byesma3o"],
         pass_=["sme3t", "sme3t", "sme3te", "seme3", "sem3et", "sme3na", "sme3to", "sem3o"]),
    dict(id="fehem", it="capire", ar="فهم", msa="فَهِمَ / يَفْهَمُ",
         pres=["befham", "btefham", "btefhame", "byefham", "btefham", "mnefham", "btefhamo", "byefhamo"],
         pass_=["fhemt", "fhemt", "fhemte", "fehem", "fehmet", "fhemna", "fhemto", "fehmo"]),
    dict(id="daras", it="studiare", ar="درس", msa="دَرَسَ / يَدْرُسُ",
         pres=["bedros", "btedros", "btedrse", "byedros", "btedros", "mnedros", "btedrso", "byedrso"],
         pass_=["darast", "darast", "daraste", "daras", "darset", "darasna", "darasto", "darso"]),
    dict(id="sakan", it="abitare", ar="سكن", msa="سَكَنَ / يَسْكُنُ",
         pres=["beskon", "bteskon", "bteskne", "byeskon", "bteskon", "mneskon", "btesknu", "byesknu"],
         pass_=["sakant", "sakant", "sakante", "sakan", "saknet", "sakanna", "sakanto", "sakano"]),
    dict(id="eshtaghal", it="lavorare", ar="اشتغل", msa="عَمِلَ / يَعْمَلُ",
         pres=["beshteghel", "bteshteghel", "bteshteghle", "byeshteghel", "bteshteghel", "mneshteghel", "bteshteghlo", "byeshteghlo"],
         pass_=["eshtaghalt", "eshtaghalt", "eshtaghalte", "eshtaghal", "eshtaghlet", "eshtaghalna", "eshtaghalto", "eshtaghalo"]),
    dict(id="7abb", it="amare, piacere", ar="حبّ", msa="أَحَبَّ / يُحِبُّ",
         pres=["b7ebb", "bt7ebb", "bt7ebbe", "by7ebb", "bt7ebb", "mn7ebb", "bt7ebbo", "by7ebbo"],
         pass_=None),
    dict(id="7eke", it="parlare", ar="حكي", msa="تَكَلَّمَ / يَتَكَلَّمُ",
         pres=["be7ke", "bte7ke", "bte7ke", "bye7ke", "bte7ke", "mne7ke", "bte7ko", "bye7ko"],
         pass_=["7kit", "7kit", "7kite", "7eke", "7ekyet", "7kina", "7kito", "7eko"]),
    # dalle classi dell'appendice A di Lutfi Hussein, «Levantine Arabic for Non-Natives», nella forma libanese
    dict(id="2ara", it="leggere", ar="قرا", msa="قَرَأَ / يَقْرَأُ",
         pres=["be2ra", "bte2ra", "bte2re", "bye2ra", "bte2ra", "mne2ra", "bte2ro", "bye2ro"],
         pass_=["2rit", "2rit", "2rite", "2ara", "2aret", "2rina", "2rito", "2aro"]),
    dict(id="eshtara", it="comprare", ar="اشترى", msa="اشْتَرَى / يَشْتَرِي",
         pres=["beshtere", "bteshtere", "bteshtere", "byeshtere", "bteshtere", "mneshtere", "bteshtero", "byeshtero"],
         pass_=["shtarit", "shtarit", "shtarite", "shtara", "shtaret", "shtarina", "shtarito", "shtaro"]),
    dict(id="estanna", it="aspettare", ar="استنّى", msa="انْتَظَرَ / يَنْتَظِرُ",
         pres=["bestanna", "btestanna", "btestanne", "byestanna", "btestanna", "mnestanna", "btestanno", "byestanno"],
         pass_=["stannayt", "stannayt", "stannayte", "stanna", "stannet", "stannayna", "stannayto", "stanno"]),
    dict(id="2a3ad", it="sedersi, restare", ar="قعد", msa="جَلَسَ / يَجْلِسُ",
         pres=["bo23od", "bto23od", "bto23de", "byo23od", "bto23od", "mno23od", "bto23do", "byo23do"],
         pass_=["2a3adt", "2a3adt", "2a3adte", "2a3ad", "2a3det", "2a3adna", "2a3adto", "2a3do"]),
    dict(id="2al", it="dire", ar="قال", msa="قَالَ / يَقُولُ",
         pres=["b2ul", "bt2ul", "bt2ule", "by2ul", "bt2ul", "mn2ul", "bt2ulo", "by2ulo"],
         pass_=["2elt", "2elt", "2elte", "2al", "2alet", "2elna", "2elto", "2alo"]),
    dict(id="akhad", it="prendere", ar="أخد", msa="أَخَذَ / يَأْخُذُ",
         pres=["bekhod", "btekhod", "btekhde", "byekhod", "btekhod", "mnekhod", "btekhdo", "byekhdo"],
         pass_=["akhadt", "akhadt", "akhadte", "akhad", "akhdet", "akhadna", "akhadto", "akhado"]),
]

# Le parole che si attaccano davanti al verbo, con un esempio ciascuna
PARTICELLE = [
    ("b-", "presente abituale", "bektob kell yom", "scrivo ogni giorno"),
    ("3am", "sto facendo adesso", "3am bektob", "sto scrivendo"),
    ("ra7", "futuro", "ra7 ektob bukra", "scriverò domani"),
    ("ma", "negazione del verbo", "ma bektob", "non scrivo"),
    ("badde", "voglio + verbo senza b-", "badde ektob", "voglio scrivere"),
    ("fiyye", "posso + verbo senza b-", "fiyye ektob", "posso scrivere"),
    ("lezem", "devo + verbo senza b-", "lezem ektob", "devo scrivere"),
    ("ken", "imperfetto: ken + presente", "ken yektob", "scriveva"),
]
