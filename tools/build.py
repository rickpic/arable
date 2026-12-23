#!/usr/bin/env python3
"""ARABLE — genera dati.js da tools/dati/*.py.

Come tools/build.py di Pythonle: i dati si scrivono a mano nei moduli di tools/dati, questo script li
controlla, ricava tutti gli esercizi (scelta multipla, scrittura, ascolto, frasi da ordinare, coniugazioni,
dialoghi) e scrive dati.js, che il sito carica. Arable ha due versioni: Libanle (il libanese) e MSArable
(l'arabo standard). Ogni capitolo dice a quale versione appartiene; il sito mostra solo i suoi. Uso:

    python3 tools/build.py

Gli id degli esercizi dipendono dal contenuto, non dall'ordine: aggiungere parole non cambia i progressi
già salvati nel browser.
"""
import hashlib
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
sys.path.insert(0, str(QUI / "dati"))

import alfabeto  # noqa: E402
import corso  # noqa: E402
import dialoghi  # noqa: E402
import fonti  # noqa: E402
import frasi  # noqa: E402
import lezioni  # noqa: E402
import libri  # noqa: E402
import msa  # noqa: E402
import msa_lezioni  # noqa: E402
import parole  # noqa: E402
import verbi  # noqa: E402

ARABO = re.compile(r"[\u0600-\u06ff]")
errori = []


def errore(msg):
    errori.append(msg)


def hid(*parti):
    return hashlib.sha1("|".join(parti).encode("utf-8")).hexdigest()[:8]


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:24] or "x"


def prima(tr):
    """La forma principale di un arabizi con varianti («mni7 / mnih» → «mni7»)."""
    return tr.split(" / ")[0].strip()


def varianti(tr):
    return [v.strip() for v in tr.split(" / ") if v.strip()]


# ---------------------------------------------------------------- vocabolario
VOCAB = []
visti = set()
msa_viste = set()   # le forme MSA già usate in MSArable: la prima volta che una forma compare, la parola ha mp
for k in msa.TEMI_ESISTENTI:
    if k not in parole.TEMI:
        errore(f"msa.TEMI_ESISTENTI: tema {k} inesistente in parole.py")
for k in msa.TEMI:
    if k in parole.TEMI:
        errore(f"il tema {k} è sia in parole.py sia in msa.py")
for tema, voci in parole.PAROLE.items():
    if tema not in parole.TEMI:
        errore(f"tema sconosciuto: {tema}")
        continue
    titolo, cap = parole.TEMI[tema]
    capm = msa.TEMI_ESISTENTI.get(tema)
    for ar, tr, it, msa_ar, msatr, liv in voci:
        msa_f = msa_ar
        if not ARABO.search(ar):
            errore(f"{tema}: «{it}» non ha l'arabo")
        if msa_f and not ARABO.search(msa_f):
            errore(f"{tema}: «{it}» ha l'MSA senza caratteri arabi")
        if bool(msa_f) != bool(msatr):
            errore(f"{tema}: «{it}» ha l'MSA a metà")
        if liv not in (1, 2, 3):
            errore(f"{tema}: «{it}» ha il livello {liv}")
        chiave = (ar, it)
        if chiave in visti:
            errore(f"doppione: {ar} {it}")
        visti.add(chiave)
        mp = bool(msa_f) and capm is not None and msa_f not in msa_viste
        if mp:
            msa_viste.add(msa_f)
        w = dict(id="w" + hid(tema, ar, it), tema=tema, cap=cap, capm=capm, ar=ar, tr=prima(tr), alt=varianti(tr),
                 it=it, msa=msa_f, msatr=msatr, liv=liv)
        if mp:
            w["mp"] = True
        VOCAB.append(w)
# le parole solo di MSArable
for tema, voci in msa.PAROLE.items():
    if tema not in msa.TEMI:
        errore(f"msa.py: tema sconosciuto: {tema}")
        continue
    capm = msa.TEMI[tema][1]
    for ar, tr, it, liv in voci:
        if not ARABO.search(ar):
            errore(f"msa.py, {tema}: «{it}» non ha l'arabo")
        if liv not in (1, 2, 3):
            errore(f"msa.py, {tema}: «{it}» ha il livello {liv}")
        if ar in msa_viste:
            errore(f"msa.py, {tema}: {ar} c'è già in parole.py (o in un altro tema)")
        if (ar, it) in visti:
            errore(f"doppione: {ar} {it}")
        visti.add((ar, it))
        msa_viste.add(ar)
        VOCAB.append(dict(id="w" + hid(tema, ar, it), tema=tema, cap=None, capm=capm, ar=ar, tr=tr, alt=[tr],
                          it=it, msa=ar, msatr=tr, liv=liv, solo=True, mp=True))

PER_TEMA = {}
for w in VOCAB:
    PER_TEMA.setdefault(w["tema"], []).append(w)

# ---------------------------------------------------------------- verbi: il futuro si ricava dal presente


def futuro(forma):
    if forma.startswith("mn"):
        base = "n" + forma[2:]
    elif forma.startswith("b"):
        base = forma[1:]
    else:
        base = forma
    return "ra7 " + base


VERBI = []
for v in verbi.VERBI:
    if len(v["pres"]) != 8 or (v["pass_"] and len(v["pass_"]) != 8):
        errore(f"il verbo {v['id']} non ha 8 persone")
    VERBI.append(dict(id=v["id"], it=v["it"], ar=v["ar"], msa=v["msa"], pres=v["pres"],
                      pass_=v["pass_"], fut=[futuro(f) for f in v["pres"]]))
VERBI_ID = {v["id"]: v for v in VERBI}

# ---------------------------------------------------------------- lettere


def forme(l, lega):
    zwj = "\u200d"
    if lega:
        return [l, l + zwj, zwj + l + zwj, zwj + l]
    return [l, l, zwj + l, zwj + l]


LETTERE = []
for x in alfabeto.LETTERE + alfabeto.SEGNI:
    d = dict(x)
    d["forme"] = forme(x["l"], x["lega"])
    d["segno"] = x in alfabeto.SEGNI
    LETTERE.append(d)
if len(alfabeto.LETTERE) != 28:
    errore(f"le lettere sono {len(alfabeto.LETTERE)}, non 28")

# famiglie di forma: le lettere che cambiano solo per i punti, distrattori migliori
FAMIGLIE = [["ba", "ta", "tha", "nun", "ya"], ["jim", "ha7", "kha"], ["dal", "dhal"], ["ra", "zay"],
            ["sin", "shin"], ["sad", "dad"], ["tta", "zza"], ["ayn", "ghayn"], ["fa", "qaf"],
            ["alif", "lam", "kaf"], ["mim", "ha", "waw"]]
FAM = {i: f for f in FAMIGLIE for i in f}

# ---------------------------------------------------------------- esercizi
ES = []


def aggiungi(e):
    if not re.match(r"^[A-Za-z0-9-]+$", e["id"]):
        errore(f"l'id {e['id']} va negli indirizzi (#es-…): solo lettere, cifre e trattini")
    opz = e.get("opz")
    if opz is not None:
        testi = [o if isinstance(o, str) else o["t"] for o in opz]
        if len(set(testi)) != len(testi):
            errore(f"opzioni doppie in {e['id']}: {testi}")
        if not (0 <= e["ok"] < len(opz)):
            errore(f"risposta fuori dalle opzioni in {e['id']}")
    ES.append(e)


def scegli(rng, giusta, candidati, n=3, chiave=lambda x: x):
    """n distrattori diversi dalla risposta giusta e tra loro (per testo)."""
    usati = {chiave(giusta)}
    out = []
    pool = list(candidati)
    rng.shuffle(pool)
    for c in pool:
        k = chiave(c)
        if k in usati:
            continue
        usati.add(k)
        out.append(c)
        if len(out) == n:
            break
    return out


def mcq(eid, giusta, sbagliate, rng):
    """Mescola le opzioni in modo stabile e restituisce (opzioni, indice giusto)."""
    tutte = [giusta] + sbagliate
    ordine = list(range(len(tutte)))
    rng.shuffle(ordine)
    opz = [tutte[i] for i in ordine]
    return opz, ordine.index(0)


lettere_vere = [l for l in LETTERE if not l["segno"]]
NOMI_FORMA = ["isolata", "iniziale", "centrale", "finale"]
for l in LETTERE:
    rng = random.Random(l["id"])
    vicini = [x for x in lettere_vere if x["id"] in FAM.get(l["id"], []) and x["id"] != l["id"]]
    altri = vicini + [x for x in lettere_vere if x not in vicini and x["id"] != l["id"]]
    # 1. che lettera è (forma isolata)
    for fi in ([0] if l["segno"] else [0, 1, 2, 3]):
        if fi > 0 and not l["lega"] and fi == 1:
            continue
        eid = f"lt-{l['id']}-{fi}"
        sb = scegli(rng, l, altri[:6] if fi == 0 else altri, chiave=lambda x: x["nome"])
        opz, ok = mcq(eid, l["nome"], [x["nome"] for x in sb], rng)
        aggiungi(dict(id=eid, cap=1, liv=1 if fi == 0 else 2, tipo="lettere",
                      titolo="Che lettera è?", q=f"Questa lettera, in forma {NOMI_FORMA[fi]}, si chiama…",
                      big=l["forme"][fi], opz=opz, ok=ok, audio=l["ar"],
                      spiega=f"È la {l['nome']} ({l['l']}): {l['suono']}"))
    # 2. che suono fa
    if not l["segno"]:
        eid = f"ls-{l['id']}"
        sb = scegli(rng, l, altri, chiave=lambda x: x["az"])
        opz, ok = mcq(eid, l["az"], [x["az"] for x in sb], rng)
        aggiungi(dict(id=eid, cap=1, liv=1, tipo="lettere", titolo="Che suono fa?",
                      q="Come si scrive in arabizi il suono di questa lettera?", big=l["l"], opz=opz, ok=ok,
                      audio=l["ar"], spiega=f"{l['nome']}: {l['suono']} In libanese: {l['leb']}"))
        # 3. trova la lettera dal nome
        eid = f"ln-{l['id']}"
        sb = scegli(rng, l, altri[:6], chiave=lambda x: x["l"])
        opz, ok = mcq(eid, l["l"], [x["l"] for x in sb], rng)
        aggiungi(dict(id=eid, cap=1, liv=1, tipo="lettere", titolo="Trova la lettera",
                      q=f"Quale di queste è la {l['nome']}?", opz=opz, ok=ok, opzAr=True,
                      spiega=f"La {l['nome']} è {l['l']}. Esempio: {l['es'][0]} ({l['es'][1]}, {l['es'][2]})."))
    # 4. la parola d'esempio comincia con… (solo se comincia davvero con questa lettera: alif e thā' no)
    if not l["segno"] and l["es"][0][0] == l["l"]:
        eid = f"le-{l['id']}"
        sb = scegli(rng, l, altri, chiave=lambda x: x["nome"])
        opz, ok = mcq(eid, l["nome"], [x["nome"] for x in sb], rng)
        aggiungi(dict(id=eid, cap=1, liv=2, tipo="lettere", titolo="Con che lettera comincia?",
                      q=f"«{l['es'][2]}» si dice {l['es'][1]}. Con che lettera comincia?", big=l["es"][0],
                      opz=opz, ok=ok, audio=l["es"][0],
                      spiega=f"{l['es'][0]} comincia con la {l['nome']} ({l['l']})."))

# lettere che all'orecchio si confondono: i distrattori migliori per gli esercizi di ascolto
VICINI_SUONO = [["alif", "ayn", "ha"], ["ta", "tta"], ["dal", "dad"], ["dhal", "zay", "zza"], ["sin", "sad", "tha"],
                ["ha7", "ha", "kha"], ["kaf", "qaf"], ["ghayn", "kha", "ra"], ["ba", "fa", "mim"], ["nun", "lam", "mim"],
                ["jim", "shin", "ya"], ["waw", "ba", "fa"]]
VS = {}
for f in VICINI_SUONO:
    for i in f:
        VS.setdefault(i, []).extend(x for x in f if x != i)
for l in lettere_vere:
    rng = random.Random("ascolto-" + l["id"])
    vicini = [x for x in lettere_vere if x["id"] in VS.get(l["id"], [])]
    altri = vicini + [x for x in lettere_vere if x not in vicini and x["id"] != l["id"]]
    # 5. che lettera senti (il nome)
    eid = f"al-{l['id']}"
    sb = scegli(rng, l, altri[:5], chiave=lambda x: x["l"])
    opz, ok = mcq(eid, l["l"], [x["l"] for x in sb], rng)
    aggiungi(dict(id=eid, cap=1, liv=1, tipo="ascolto", titolo="Che lettera senti?",
                  q="Ascolta il nome della lettera e trovala.", opz=opz, ok=ok, opzAr=True,
                  audio=l["ar"], nascondi=l["ar"], sub=l["nome"],
                  spiega=f"Era la {l['nome']} ({l['l']}): {l['suono']}"))
    # 6. con che lettera comincia la parola che senti
    if l["es"][0][0] != l["l"]:
        continue
    eid = f"ap-{l['id']}"
    sb = scegli(rng, l, altri[:6], chiave=lambda x: x["l"])
    opz, ok = mcq(eid, l["l"], [x["l"] for x in sb], rng)
    aggiungi(dict(id=eid, cap=1, liv=2, tipo="ascolto", titolo="Con che lettera comincia?",
                  q="Ascolta la parola: con che lettera comincia?", opz=opz, ok=ok, opzAr=True,
                  audio=l["es"][0], nascondi=l["es"][0], sub=l["es"][1],
                  spiega=f"{l['es'][0]} ({l['es'][1]}, «{l['es'][2]}») comincia con la {l['nome']} ({l['l']})."))

for cifra, n in alfabeto.CIFRE:
    rng = random.Random("cifra" + cifra)
    eid = f"cf-{n}"
    sb = rng.sample([str(x) for x in range(10) if x != n], 3)
    opz, ok = mcq(eid, str(n), sb, rng)
    aggiungi(dict(id=eid, cap=1, liv=1, tipo="lettere", titolo="Che numero è?", q="Che cifra è questa?",
                  big=cifra, opz=opz, ok=ok, spiega=f"{cifra} è {n}."))

# leggere con le vocali
for i, (ar, tr, it) in enumerate(alfabeto.LETTURA):
    rng = random.Random("leggi" + ar)
    eid = "rd-" + hid(ar)
    altri = [x for x in alfabeto.LETTURA if x[0] != ar]
    sb = scegli(rng, (ar, tr, it), altri, chiave=lambda x: x[1])
    opz, ok = mcq(eid, tr, [x[1] for x in sb], rng)
    liv = 1 if len(ar) <= 6 else 2
    aggiungi(dict(id=eid, cap=2, liv=liv, tipo="leggi", titolo="Leggi la parola",
                  q="Come si legge?", big=ar, opz=opz, ok=ok, audio=ar,
                  spiega=f"{ar} si legge {tr} e vuol dire «{it}»."))
    eid = "rm-" + hid(ar)
    sb = scegli(rng, (ar, tr, it), altri, chiave=lambda x: x[2])
    opz, ok = mcq(eid, it, [x[2] for x in sb], rng)
    aggiungi(dict(id=eid, cap=2, liv=2, tipo="leggi", titolo="Leggi e capisci",
                  q="Leggila senza aiuti: che cosa vuol dire?", big=ar, opz=opz, ok=ok, audio=ar,
                  spiega=f"{ar} ({tr}) vuol dire «{it}»."))
# solare o lunare
for ar, tr, it in alfabeto.LETTURA:
    if not ar.startswith("ال"):
        continue
    solare = "\u0651" in ar[2:5]
    eid = "sl-" + hid(ar)
    rng = random.Random(eid)
    opz, ok = mcq(eid, "solare: la l non si legge" if solare else "lunare: la l si legge",
                  ["lunare: la l si legge" if solare else "solare: la l non si legge"], rng)
    aggiungi(dict(id=eid, cap=2, liv=2, tipo="leggi", titolo="Solare o lunare?",
                  q=f"«{it}»: la lettera dopo l'articolo è solare o lunare?", big=ar, opz=opz, ok=ok, audio=ar,
                  spiega=f"Si legge {tr}: " + ("la l si assimila e la lettera dopo raddoppia." if solare else "la l si sente.")))

# i suoni del libanese (capitolo 3)
for ar, msatr, lebtr, it, regola, sbagliate in alfabeto.SUONI:
    eid = "sn-" + hid(msatr)
    rng = random.Random(eid)
    opz, ok = mcq(eid, lebtr, [s for s in sbagliate if s != lebtr][:3], rng)
    aggiungi(dict(id=eid, cap=3, liv=1 if len(msatr) <= 5 else 2, tipo="suoni", titolo="Come lo dice un libanese?",
                  q=f"In arabo standard «{it}» si dice {msatr}. Come lo pronuncia un libanese?", big=ar, opz=opz, ok=ok,
                  audio=ar, spiega=f"{msatr} → {lebtr}: {regola}."))
    eid = "sr-" + hid(msatr)
    altre = [x[4] for x in alfabeto.SUONI if x[4] != regola]
    sb = scegli(rng, regola, altre)
    opz, ok = mcq(eid, regola, sb, rng)
    aggiungi(dict(id=eid, cap=3, liv=3, tipo="suoni", titolo="Quale regola?",
                  q=f"{msatr} (MSA) → {lebtr} (libanese). Che cosa è cambiato?", big=ar, opz=opz, ok=ok,
                  spiega=f"{msatr} → {lebtr}: {regola}."))

# vocabolario: significato, traduci, scrivi, ascolto, confronto
VOCAB_LEB = [w for w in VOCAB if w["cap"] is not None]
for w in VOCAB_LEB:
    pool = PER_TEMA[w["tema"]] + [x for x in VOCAB_LEB if x["cap"] == w["cap"] and x["tema"] != w["tema"]]
    pool = [x for x in pool if x["it"] != w["it"]]
    rng = random.Random(w["id"])
    # significato: arabo → italiano
    sb = scegli(rng, w, pool, chiave=lambda x: x["it"])
    if len(sb) == 3:
        eid = "sg-" + w["id"]
        opz, ok = mcq(eid, w["it"], [x["it"] for x in sb], rng)
        aggiungi(dict(id=eid, cap=w["cap"], liv=w["liv"], tipo="significato", titolo="Che cosa vuol dire?",
                      q="Che cosa vuol dire?", big=w["ar"], sub=w["tr"], opz=opz, ok=ok, audio=w["ar"], parola=w["id"],
                      spiega=f"{w['ar']} · {w['tr']} = «{w['it']}»" + (f". In MSA: {w['msa']} ({w['msatr']})." if w["msa"] and w["msatr"] != w["tr"] else ".")))
    # traduci: italiano → libanese
    sb = scegli(rng, w, pool, chiave=lambda x: x["tr"])
    if len(sb) == 3 and w["liv"] <= 2:
        eid = "tr-" + w["id"]
        opz, ok = mcq(eid, {"t": w["tr"], "ar": w["ar"]}, [{"t": x["tr"], "ar": x["ar"]} for x in sb], rng)
        aggiungi(dict(id=eid, cap=w["cap"], liv=w["liv"], tipo="traduci", titolo="Come si dice in libanese?",
                      q=f"Come si dice «{w['it']}»?", opz=opz, ok=ok, audio=w["ar"], parola=w["id"],
                      spiega=f"«{w['it']}» si dice {w['ar']} ({w['tr']})."))
    # scrivi: italiano → arabizi
    if w["liv"] <= 2 and len(w["tr"].split()) <= 3:
        eid = "sc-" + w["id"]
        aggiungi(dict(id=eid, cap=w["cap"], liv=w["liv"] + 1, tipo="scrivi", titolo="Scrivi in arabizi",
                      q=f"Scrivi in arabizi: «{w['it']}»", acc=w["alt"], audio=w["ar"], parola=w["id"],
                      spiega=f"{w['ar']} · {w['tr']}" + (f" (anche {', '.join(w['alt'][1:])})" if len(w["alt"]) > 1 else "")))
    # ascolto
    if w["liv"] == 1:
        sb = scegli(rng, w, pool, chiave=lambda x: x["it"])
        if len(sb) == 3:
            eid = "as-" + w["id"]
            opz, ok = mcq(eid, w["it"], [x["it"] for x in sb], rng)
            aggiungi(dict(id=eid, cap=w["cap"], liv=2, tipo="ascolto", titolo="Ascolta",
                          q="Ascolta e scegli il significato.", opz=opz, ok=ok, audio=w["ar"], nascondi=w["ar"],
                          sub=w["tr"], parola=w["id"], spiega=f"Era {w['ar']} ({w['tr']}): «{w['it']}»."))
    # confronto MSA → libanese
    if w["msa"] and w["msatr"] != w["tr"] and w["msa"] != w["ar"]:
        cpool = [x for x in VOCAB_LEB if x["msa"] and x["tr"] != w["tr"] and x["cap"] == w["cap"]] or [x for x in VOCAB_LEB if x["tr"] != w["tr"]]
        sb = scegli(rng, w, cpool, chiave=lambda x: x["tr"])
        if len(sb) == 3:
            eid = "cm-" + w["id"]
            opz, ok = mcq(eid, {"t": w["tr"], "ar": w["ar"]}, [{"t": x["tr"], "ar": x["ar"]} for x in sb], rng)
            aggiungi(dict(id=eid, cap=19, liv=w["liv"], tipo="confronto", titolo="Dall'MSA al libanese",
                          q=f"In arabo standard «{w['it']}» è {w['msatr']}. E in libanese?", big=w["msa"], opz=opz, ok=ok,
                          audio=w["ar"], parola=w["id"], spiega=f"MSA {w['msa']} ({w['msatr']}) → libanese {w['ar']} ({w['tr']})."))

# frasi: ordina e capisci
for cap, ar, tr, it in frasi.FRASI:
    toks = tr.split()
    eid = "or-" + hid(tr)
    rng = random.Random(eid)
    if len(toks) >= 3:
        liv = 1 if len(toks) <= 3 else 2 if len(toks) <= 5 else 3
        aggiungi(dict(id=eid, cap=cap, liv=liv, tipo="ordina", titolo="Metti in ordine",
                      q=f"Componi in libanese: «{it}»", tessere=toks, audio=ar, frase=ar,
                      spiega=f"{ar} · {tr}"))
    altre = [f for f in frasi.FRASI if f[3] != it]
    vicine = [f for f in altre if f[0] == cap] + [f for f in altre if f[0] != cap]
    sb = scegli(rng, (cap, ar, tr, it), vicine[:8], chiave=lambda x: x[3])
    if len(sb) == 3:
        eid = "fr-" + hid(tr)
        opz, ok = mcq(eid, it, [x[3] for x in sb], rng)
        aggiungi(dict(id=eid, cap=cap, liv=2, tipo="significato", titolo="Capisci la frase",
                      q="Che cosa vuol dire questa frase?", big=ar, sub=tr, opz=opz, ok=ok, audio=ar,
                      spiega=f"{ar} · {tr} = «{it}»"))

for cap, msa_ar, msa_tr, leb_ar, leb_tr, it in frasi.CONFRONTO:
    eid = "cf2-" + hid(msa_tr)
    rng = random.Random(eid)
    altre = [x for x in frasi.CONFRONTO if x[4] != leb_tr]
    sb = scegli(rng, None, altre, chiave=lambda x: x[4] if x else "")
    opz, ok = mcq(eid, {"t": leb_tr, "ar": leb_ar}, [{"t": x[4], "ar": x[3]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=19, liv=2, tipo="confronto", titolo="Dall'MSA al libanese",
                  q=f"«{it}» in MSA è così. Come lo diresti in libanese?", big=msa_ar, sub=msa_tr, opz=opz, ok=ok,
                  audio=leb_ar, spiega=f"MSA: {msa_ar} ({msa_tr}) · libanese: {leb_ar} ({leb_tr})"))
    eid = "cf3-" + hid(leb_tr)
    sb = scegli(rng, None, altre, chiave=lambda x: x[2] if x else "")
    opz, ok = mcq(eid, {"t": msa_tr, "ar": msa_ar}, [{"t": x[2], "ar": x[1]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=19, liv=3, tipo="confronto", titolo="Dal libanese all'MSA",
                  q=f"«{it}» in libanese è così. E in arabo standard?", big=leb_ar, sub=leb_tr, opz=opz, ok=ok,
                  audio=msa_ar, spiega=f"Libanese: {leb_ar} ({leb_tr}) · MSA: {msa_ar} ({msa_tr})"))
    if len(leb_tr.split()) >= 3:
        eid = "or-" + hid(leb_tr)
        if not any(e["id"] == eid for e in ES):
            aggiungi(dict(id=eid, cap=19, liv=2, tipo="ordina", titolo="Metti in ordine",
                          q=f"Componi in libanese: «{it}»", tessere=leb_tr.split(), audio=leb_ar, frase=leb_ar,
                          spiega=f"{leb_ar} · {leb_tr} (in MSA: {msa_tr})"))

# coniugazioni
TEMPI = [("pres", "presente", 9, 2), ("pass_", "passato", 11, 2), ("fut", "futuro", 12, 3)]
for v in VERBI:
    for chiave, nome, cap, liv in TEMPI:
        forme_v = v[chiave]
        if not forme_v:
            continue
        for p, (pron, pit) in enumerate(zip(verbi.PERSONE, verbi.PERSONE_IT)):
            eid = f"cj-{v['id']}-{chiave.rstrip('_')}-{p}"  # gli id finiscono negli indirizzi (#es-…): solo lettere, cifre e trattini
            rng = random.Random(eid)
            giusta = forme_v[p]
            sb = scegli(rng, giusta, forme_v + [x for k in ("pres", "pass_", "fut") if k != chiave and v[k] for x in v[k]])
            if len(sb) < 3:
                continue
            opz, ok = mcq(eid, giusta, sb, rng)
            aggiungi(dict(id=eid, cap=cap, liv=liv + (1 if p in (2, 6, 7) else 0) if liv < 3 else 3, tipo="coniuga",
                          titolo=f"Coniuga «{v['it']}» al {nome}",
                          q=f"{pron} ___ ({pit}, {v['it']}, {nome})", opz=opz, ok=ok,
                          spiega=f"{v['it']} al {nome}: " + ", ".join(f"{a} {b}" for a, b in zip(verbi.PERSONE, forme_v)) + "."))

# ---------------------------------------------------------------- dai libri: grammatica, forme, radici, risposte
TITOLI_COMPLETA = {50: "Scegli il connettivo", 38: "Scegli la negazione", 31: "Scegli il dimostrativo", 32: "Scegli la parola per domandare",
                   33: "Scegli il numero", 46: "Kāna, inna e sorelle", 47: "Relative e condizionali", 43: "Congiuntivo e jussivo"}
NIENTE = "(nessuna parola)"
difficili = ("كاد", "فحسب", "لئلّا", "أمّا", "لو", "بينما", "لسنا", "بما أنّ", "ليست", "ليتَ", "لعلّ", "لمّا", "أصبح", NIENTE)
for cap, frase, tr, it, giusta, sbagliate, spiega in libri.COMPLETA + msa.COMPLETA:
    eid = "gc-" + hid(frase)
    rng = random.Random(eid)
    if "___" not in frase or "___" not in tr:
        errore(f"manca il buco in {frase}")
    opz, ok = mcq(eid, giusta, list(sbagliate), rng)
    intera = re.sub(r"\s+", " ", frase.replace("___", "" if giusta == NIENTE else giusta)).replace(" .", ".").strip()
    liv = 3 if any(d in frase or d == giusta for d in difficili) else 2
    aggiungi(dict(id=eid, cap=cap, liv=liv, tipo="grammatica",
                  titolo=TITOLI_COMPLETA.get(cap, "Completa la frase"), q=f"Completa la frase in arabo standard: «{it}»", big=frase, sub=tr,
                  opz=opz, ok=ok, opzAr=True, audio=intera, nascondiAudio=True,
                  spiega=f"{spiega} La frase intera: {intera}"))

ROMANI = list(libri.SCHEMI)
for ar, tr, it, forma in libri.FORME:
    if forma not in libri.SCHEMI:
        errore(f"forma sconosciuta: {forma}")
    eid = "gf-" + hid(ar, forma)
    rng = random.Random(eid)
    vicine = [f for f in ROMANI if f != forma]
    rng.shuffle(vicine)
    etich = lambda f: f"{f} · {libri.SCHEMI[f]}"
    opz, ok = mcq(eid, etich(forma), [etich(f) for f in vicine[:3]], rng)
    aggiungi(dict(id=eid, cap=22, liv=2 if ROMANI.index(forma) < 5 else 3, tipo="grammatica", titolo="Che forma è?",
                  q=f"Questo verbo vuol dire «{it}». Di che forma è?", big=ar, sub=tr, opz=opz, ok=ok, audio=ar,
                  spiega=f"{ar} ({tr}) è di forma {forma}, schema {libri.SCHEMI[forma]}."))

for ar, tr, it, rad in libri.RADICI:
    eid = "gr-" + hid(ar)
    rng = random.Random(eid)
    altre = sorted({r for _, _, _, r in libri.RADICI if r != rad})
    sb = scegli(rng, rad, altre)
    opz, ok = mcq(eid, rad, sb, rng)
    aggiungi(dict(id=eid, cap=22, liv=2, tipo="grammatica", titolo="Qual è la radice?",
                  q=f"«{it}»: da quale radice viene?", big=ar, sub=tr, opz=opz, ok=ok, opzAr=True, audio=ar,
                  spiega=f"{ar} ({tr}) viene dalla radice {rad}."))

for ar, tr, quando, risp, risptr in libri.RISPOSTE:
    eid = "rs-" + hid(tr)
    rng = random.Random(eid)
    altre = [x for x in libri.RISPOSTE if x[4] != risptr]
    sb = scegli(rng, None, altre, chiave=lambda x: x[4] if x else "")
    opz, ok = mcq(eid, {"t": risptr, "ar": risp}, [{"t": x[4], "ar": x[3]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=20, liv=1 if len(tr) < 12 else 2, tipo="risposta", titolo="Botta e risposta",
                  q=f"{quando} Che cosa rispondi?", big=ar, sub=tr, opz=opz, ok=ok, audio=ar,
                  spiega=f"A «{tr}» si risponde {risp} ({risptr})."))

# coniugazioni dell'MSA: i verbi regolari si ricavano dallo schema della loro forma (I–X)
SUK, FAT, KAS, DAM, SHA = "\u0652", "\u064E", "\u0650", "\u064F", "\u0651"
HAR = {"a": FAT, "i": KAS, "u": DAM}
PASS_SUF = [(SUK + "ت" + DAM, "tu"), (SUK + "ت" + FAT, "ta"), (SUK + "ت" + KAS, "ti"), (FAT, "a"), (FAT + "ت" + SUK, "at"),
            (SUK + "نا", "na"), (SUK + "ت" + DAM + "م" + SUK, "tum"), (DAM + "وا", "u")]
PRES_PRE = [("أ", ""), ("ت", "t"), ("ت", "t"), ("ي", "y"), ("ت", "t"), ("ن", "n"), ("ت", "t"), ("ي", "y")]
PRES_SUF = [(DAM, "u"), (DAM, "u"), (KAS + "ين" + FAT, "ina"), (DAM, "u"), (DAM, "u"), (DAM, "u"), (DAM + "ون" + FAT, "una"), (DAM + "ون" + FAT, "una")]
WASL_I = "ا" + KAS   # l'alif d'appoggio delle forme VII, VIII e X


def schema(forma, c, t, vp="a", vi="a"):
    """(passato senza la vocale finale, sua trascrizione), (vocale del prefisso, presente senza prefisso né desinenza, trascrizione)."""
    c1, c2, c3 = c
    t1, t2, t3 = t
    if forma == "I":
        return ((c1 + FAT + c2 + HAR[vp] + c3, t1 + "a" + t2 + vp + t3),
                ("a", c1 + SUK + c2 + HAR[vi] + c3, t1 + t2 + vi + t3))
    if forma == "II":
        return ((c1 + FAT + c2 + SHA + FAT + c3, t1 + "a" + t2 + t2 + "a" + t3),
                ("u", c1 + FAT + c2 + SHA + KAS + c3, t1 + "a" + t2 + t2 + "i" + t3))
    if forma == "III":
        return ((c1 + FAT + "ا" + c2 + FAT + c3, t1 + "a" + t2 + "a" + t3),
                ("u", c1 + FAT + "ا" + c2 + KAS + c3, t1 + "a" + t2 + "i" + t3))
    if forma == "IV":
        return (("أ" + FAT + c1 + SUK + c2 + FAT + c3, "a" + t1 + t2 + "a" + t3),
                ("u", c1 + SUK + c2 + KAS + c3, t1 + t2 + "i" + t3))
    if forma == "V":
        return (("ت" + FAT + c1 + FAT + c2 + SHA + FAT + c3, "ta" + t1 + "a" + t2 + t2 + "a" + t3),
                ("a", "ت" + FAT + c1 + FAT + c2 + SHA + FAT + c3, "ta" + t1 + "a" + t2 + t2 + "a" + t3))
    if forma == "VI":
        return (("ت" + FAT + c1 + FAT + "ا" + c2 + FAT + c3, "ta" + t1 + "a" + t2 + "a" + t3),
                ("a", "ت" + FAT + c1 + FAT + "ا" + c2 + FAT + c3, "ta" + t1 + "a" + t2 + "a" + t3))
    if forma == "VII":
        return ((WASL_I + "ن" + SUK + c1 + FAT + c2 + FAT + c3, "in" + t1 + "a" + t2 + "a" + t3),
                ("a", "ن" + SUK + c1 + FAT + c2 + KAS + c3, "n" + t1 + "a" + t2 + "i" + t3))
    if forma == "VIII":
        return ((WASL_I + c1 + SUK + "ت" + FAT + c2 + FAT + c3, "i" + t1 + "ta" + t2 + "a" + t3),
                ("a", c1 + SUK + "ت" + FAT + c2 + KAS + c3, t1 + "ta" + t2 + "i" + t3))
    if forma == "X":
        return ((WASL_I + "س" + SUK + "ت" + FAT + c1 + SUK + c2 + FAT + c3, "ista" + t1 + t2 + "a" + t3),
                ("a", "س" + SUK + "ت" + FAT + c1 + SUK + c2 + KAS + c3, "sta" + t1 + t2 + "i" + t3))
    raise ValueError(forma)


VERBI_MSA = []
for v in msa.VERBI:
    if len(v["radice"]) != 3 or len(v["tr"]) != 3:
        errore(f"il verbo MSA {v['id']} non ha tre radicali")
        continue
    if v["forma"] not in libri.SCHEMI:
        errore(f"il verbo MSA {v['id']} ha una forma sconosciuta: {v['forma']}")
        continue
    (pst, pst_t), (pv, prs, prs_t) = schema(v["forma"], v["radice"], v["tr"], v.get("vp", "a"), v.get("vi", "a"))
    pas = [dict(ar=pst + s_ar, t=pst_t + s_tr) for s_ar, s_tr in PASS_SUF]
    pre = [dict(ar=p_ar + HAR[pv] + prs + s_ar, t=p_tr + pv + prs_t + s_tr) for (p_ar, p_tr), (s_ar, s_tr) in zip(PRES_PRE, PRES_SUF)]
    VERBI_MSA.append(dict(id=v["id"], it=v["it"], ar=pas[3]["ar"] + " / " + pre[3]["ar"], forma=v["forma"], pass_=pas, pres=pre,
                          caps=(36, 37) if v["forma"] == "I" else (22, 22), livs=(2, 3) if v["forma"] == "I" else (3, 3)))
for v in msa.VERBI_DEBOLI:
    if len(v["pass_"]) != 8 or len(v["pres"]) != 8:
        errore(f"il verbo debole {v['id']} non ha 8 persone")
        continue
    pas = [dict(ar=a, t=t) for a, t in v["pass_"]]
    pre = [dict(ar=a, t=t) for a, t in v["pres"]]
    VERBI_MSA.append(dict(id=v["id"], it=v["it"], ar=pas[3]["ar"] + " / " + pre[3]["ar"], forma="I", tipo=v["tipo"], pass_=pas, pres=pre,
                          caps=(44, 44), livs=(3, 3)))
for v in VERBI_MSA:
    caps, livs = v.pop("caps"), v.pop("livs")
    for chiave, nome, forme_v, cap in (("pass", "passato", v["pass_"], caps[0]), ("pres", "presente", v["pres"], caps[1])):
        tutte = v["pass_"] + v["pres"]
        for p, (pron, prtr, pit) in enumerate(zip(verbi.PERSONE_MSA, libri.PERSONE_MSA_TR, verbi.PERSONE_IT)):
            eid = f"cm-{v['id']}-{chiave}-{p}"
            rng = random.Random(eid)
            giusta = forme_v[p]
            sb = scegli(rng, giusta, [x for x in forme_v if x["t"] != giusta["t"]] + tutte, chiave=lambda x: x["t"])
            if len(sb) < 3:
                continue
            opz, ok = mcq(eid, giusta, sb, rng)
            liv = livs[0] if chiave == "pass" or p in (0, 3) else livs[1]
            aggiungi(dict(id=eid, cap=cap, liv=liv, tipo="coniuga",
                          titolo=f"Coniuga «{v['it']}» in MSA, al {nome}",
                          q=f"{prtr} ___ ({pit}, {v['it']}, {nome})", big=pron, opz=opz, ok=ok, audio=pron + " " + giusta["ar"], nascondiAudio=True,
                          spiega=f"{v['it']} al {nome} in MSA: " + ", ".join(f"{a} {b['t']}" for a, b in zip(libri.PERSONE_MSA_TR, forme_v)) + "."))
VERBI_MSA_ID = {v["id"] for v in VERBI_MSA}

# ---------------------------------------------------------------- MSArable: le parole in arabo standard
VOCAB_MSA = [w for w in VOCAB if w.get("mp")]
for w in VOCAB_MSA:
    pool = [x for x in VOCAB_MSA if x["capm"] == w["capm"] and x["msa"] != w["msa"] and x["it"] != w["it"]]
    rng = random.Random("msa" + w["id"])
    altro = f" In libanese: {w['ar']} ({w['tr']})." if not w.get("solo") and w["ar"] != w["msa"] else ""
    sb = scegli(rng, w, pool, chiave=lambda x: x["it"])
    if len(sb) == 3:
        eid = "ms-sg-" + w["id"]
        opz, ok = mcq(eid, w["it"], [x["it"] for x in sb], rng)
        aggiungi(dict(id=eid, cap=w["capm"], liv=w["liv"], tipo="significato", titolo="Che cosa vuol dire?",
                      q="Che cosa vuol dire in arabo standard?", big=w["msa"], sub=w["msatr"], opz=opz, ok=ok, audio=w["msa"], parola=w["id"],
                      spiega=f"{w['msa']} · {w['msatr']} = «{w['it']}».{altro}"))
    sb = scegli(rng, w, pool, chiave=lambda x: x["msatr"])
    if len(sb) == 3 and w["liv"] <= 2:
        eid = "ms-tr-" + w["id"]
        opz, ok = mcq(eid, {"t": w["msatr"], "ar": w["msa"]}, [{"t": x["msatr"], "ar": x["msa"]} for x in sb], rng)
        aggiungi(dict(id=eid, cap=w["capm"], liv=w["liv"], tipo="traduci", titolo="Come si dice in arabo standard?",
                      q=f"Come si dice «{w['it']}»?", opz=opz, ok=ok, audio=w["msa"], parola=w["id"],
                      spiega=f"«{w['it']}» in MSA si dice {w['msa']} ({w['msatr']}).{altro}"))
    if w["liv"] == 1:
        sb = scegli(rng, w, pool, chiave=lambda x: x["it"])
        if len(sb) == 3:
            eid = "ms-as-" + w["id"]
            opz, ok = mcq(eid, w["it"], [x["it"] for x in sb], rng)
            aggiungi(dict(id=eid, cap=w["capm"], liv=2, tipo="ascolto", titolo="Ascolta",
                          q="Ascolta e scegli il significato.", opz=opz, ok=ok, audio=w["msa"], nascondi=w["msa"],
                          sub=w["msatr"], parola=w["id"], spiega=f"Era {w['msa']} ({w['msatr']}): «{w['it']}»."))
        if len(w["msatr"].split()) <= 2 and "?" not in w["msatr"]:
            eid = "ms-sc-" + w["id"]
            aggiungi(dict(id=eid, cap=w["capm"], liv=2, tipo="scrivi", titolo="Scrivi la trascrizione",
                          q=f"Scrivi in caratteri latini, in arabo standard: «{w['it']}»", acc=[w["msatr"]], audio=w["msa"], parola=w["id"],
                          spiega=f"{w['msa']} · {w['msatr']}"))

# frasi in arabo standard: ordina e capisci
for cap, ar, tr, it in msa.FRASI:
    toks = tr.split()
    eid = "om-" + hid(tr)
    rng = random.Random(eid)
    if len(toks) >= 3:
        liv = 1 if len(toks) <= 3 else 2 if len(toks) <= 5 else 3
        aggiungi(dict(id=eid, cap=cap, liv=liv, tipo="ordina", titolo="Metti in ordine",
                      q=f"Componi in arabo standard: «{it}»", tessere=toks, audio=ar, frase=ar, spiega=f"{ar} · {tr}"))
    altre = [f for f in msa.FRASI if f[3] != it]
    vicine = [f for f in altre if f[0] == cap] + [f for f in altre if f[0] != cap]
    sb = scegli(rng, (cap, ar, tr, it), vicine[:8], chiave=lambda x: x[3])
    if len(sb) == 3:
        eid = "fm-" + hid(tr)
        opz, ok = mcq(eid, it, [x[3] for x in sb], rng)
        aggiungi(dict(id=eid, cap=cap, liv=2, tipo="significato", titolo="Capisci la frase",
                      q="Che cosa vuol dire questa frase?", big=ar, sub=tr, opz=opz, ok=ok, audio=ar, spiega=f"{ar} · {tr} = «{it}»"))

# plurali (capitolo 40)
for sg, sgt, pl, plt, it in msa.PLURALI:
    eid = "pl-" + hid(sg, pl)
    rng = random.Random(eid)
    altri = [x for x in msa.PLURALI if x[3] != plt]
    sb = scegli(rng, None, altri, chiave=lambda x: x[3] if x else "")
    opz, ok = mcq(eid, {"t": plt, "ar": pl}, [{"t": x[3], "ar": x[2]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=40, liv=2, tipo="grammatica", titolo="Qual è il plurale?",
                  q=f"«{it}» è {sgt}. Qual è il plurale?", big=sg, sub=sgt, opz=opz, ok=ok, audio=sg,
                  spiega=f"{sg} ({sgt}) → {pl} ({plt})."))
    eid = "ps-" + hid(sg, pl)
    sb = scegli(rng, None, altri, chiave=lambda x: x[1] if x else "")
    opz, ok = mcq(eid, {"t": sgt, "ar": sg}, [{"t": x[1], "ar": x[0]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=40, liv=3, tipo="grammatica", titolo="Di che parola è il plurale?",
                  q="Questo è un plurale. Qual è il suo singolare?", big=pl, sub=plt, opz=opz, ok=ok, audio=pl,
                  spiega=f"{pl} ({plt}) è il plurale di {sg} ({sgt}), «{it}»."))

# maṣdar e participi (capitolo 45)
for vb, vbt, vit, md, mdt, pa, pat, pait in msa.DERIVATI:
    eid = "dm-" + hid(vb, vbt)
    rng = random.Random(eid)
    altri = [x for x in msa.DERIVATI if x[1] != vbt]
    sb = scegli(rng, None, altri, chiave=lambda x: x[4] if x else "")
    opz, ok = mcq(eid, {"t": mdt, "ar": md}, [{"t": x[4], "ar": x[3]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=45, liv=2, tipo="grammatica", titolo="Qual è il maṣdar?",
                  q=f"{vbt} vuol dire «{vit}». Qual è il nome dell'azione?", big=vb, sub=vbt, opz=opz, ok=ok, audio=vb,
                  spiega=f"Il maṣdar di {vb} ({vbt}) è {md} ({mdt})."))
    eid = "dp-" + hid(vb, vbt)
    sb = scegli(rng, None, altri, chiave=lambda x: x[6] if x else "")
    opz, ok = mcq(eid, {"t": pat, "ar": pa}, [{"t": x[6], "ar": x[5]} for x in sb], rng)
    aggiungi(dict(id=eid, cap=45, liv=3, tipo="grammatica", titolo="Chi fa l'azione?",
                  q=f"{vbt} vuol dire «{vit}». Qual è il participio attivo, chi fa l'azione?", big=vb, sub=vbt, opz=opz, ok=ok, audio=vb,
                  spiega=f"Il participio attivo di {vb} ({vbt}) è {pa} ({pat}): «{pait}»."))

# dialoghi (boss)
for d in dialoghi.DIALOGHI + getattr(msa, "DIALOGHI", []):
    rng = random.Random("dlg" + d["id"])
    domande = []
    for q, giusta, sbagliate in d["domande"]:
        opz, ok = mcq(d["id"] + q, giusta, list(sbagliate), rng)
        domande.append(dict(q=q, opz=opz, ok=ok))
    aggiungi(dict(id="dl-" + d["id"], cap=d["cap"], liv=4, tipo="dialogo", titolo=d["titolo"],
                  q=d["luogo"], battute=[dict(chi=a, ar=b, tr=c, it=e) for a, b, c, e in d["battute"]],
                  domande=domande, spiega="Rileggi il dialogo con la traduzione: tocca una battuta per ascoltarla."))

# ---------------------------------------------------------------- controlli incrociati
ids = [e["id"] for e in ES]
dup = {i for i in ids if ids.count(i) > 1}
if dup:
    errore(f"id doppi: {sorted(dup)[:5]}")
MODULI_ID = {m["id"] for m in corso.MODULI}

# i capitoli: quelli di lezioni.py fino al 24, poi quelli di MSArable, infine il confronto (19), che sta in tutte e due
CAPITOLI = [c for c in lezioni.CAPITOLI if c[0] != 19] + [(n, t, s_, "msa") for n, t, s_ in msa.CAPITOLI] + [c for c in lezioni.CAPITOLI if c[0] == 19]
CAP_V = {}
for n, t, s_, v in CAPITOLI:
    if v not in ("tutti", "leb", "msa"):
        errore(f"il capitolo {n} ha la versione {v}")
    if n in CAP_V:
        errore(f"il capitolo {n} c'è due volte")
    CAP_V[n] = v
TEMI_OUT = {k: dict(t=t, cap=c, capm=msa.TEMI_ESISTENTI.get(k)) for k, (t, c) in parole.TEMI.items()}
TEMI_OUT.update({k: dict(t=t, cap=None, capm=c) for k, (t, c) in msa.TEMI.items()})
for k, t in TEMI_OUT.items():
    for c in (t["cap"], t["capm"]):
        if c is not None and c not in CAP_V:
            errore(f"il tema {k} punta al capitolo {c}, che non esiste")

# le lezioni: nei capitoli di MSArable prima quelle di msa_lezioni.py, tranne dove la pagina di lezioni.py fa da introduzione
ORDINE_CAP = {n: i for i, (n, *_r) in enumerate(CAPITOLI)}
INTRO_PRIMA = {22, 23, 50}
ARTICOLI = sorted([(a, 1) for a in lezioni.ARTICOLI] + [(a, 0) for a in msa_lezioni.ARTICOLI],
                  key=lambda x: (ORDINE_CAP.get(x[0]["cap"], 999), (1 - x[1]) if x[0]["cap"] in INTRO_PRIMA else x[1]))
ARTICOLI = [a for a, _ in ARTICOLI]
art_ids = [a["id"] for a in ARTICOLI]
for i in {i for i in art_ids if art_ids.count(i) > 1}:
    errore(f"lezione doppia: {i}")
for a in ARTICOLI:
    v = CAP_V.get(a["cap"])
    if v is None:
        errore(f"{a['id']}: capitolo {a['cap']} inesistente")
        continue
    for b in a["blocchi"]:
        if b[0] == "video" and b[1] not in MODULI_ID:
            errore(f"{a['id']}: modulo {b[1]} inesistente")
        if b[0] == "parole":
            t = TEMI_OUT.get(b[1])
            if not t:
                errore(f"{a['id']}: tema {b[1]} inesistente")
            elif (v == "msa" and t["capm"] is None) or (v == "leb" and t["cap"] is None):
                errore(f"{a['id']}: il tema {b[1]} non c'è nella versione {v}")
        if b[0] == "coniuga" and b[1] not in VERBI_ID:
            errore(f"{a['id']}: verbo {b[1]} inesistente")
        if b[0] == "coniugam" and b[1] not in VERBI_MSA_ID:
            errore(f"{a['id']}: verbo MSA {b[1]} inesistente")
for e in ES:
    if e["cap"] not in CAP_V:
        errore(f"{e['id']}: capitolo {e['cap']} inesistente")
for m in corso.MODULI:
    if m.get("v") not in ("tutti", "leb", "msa"):
        errore(f"il modulo {m['id']} non dice la versione")
video_visti = set()
for m in corso.MODULI:
    for vid, tit, ch in m["video"]:
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
            errore(f"id video strano: {vid}")
        if vid in video_visti:
            errore(f"video ripetuto: {vid}")
        if ch not in corso.CANALI:
            errore(f"canale sconosciuto: {ch}")
        video_visti.add(vid)
caps_esercizi = {e["cap"] for e in ES}
for n, *_r in CAPITOLI:
    if n and n not in caps_esercizi:
        errore(f"il capitolo {n} non ha esercizi")

if errori:
    print("ERRORI:")
    for e in errori:
        print(" -", e)
    sys.exit(1)

# ---------------------------------------------------------------- uscita
FATTI = [
    "In libanese «grazie» si dice in tre lingue: shukran, merci e thank you.",
    "La qāf dell'arabo standard in libanese diventa un colpo di glottide: qahwa → 2ahwe.",
    "Il cedro della bandiera libanese si dice arze.",
    "L'arabo si scrive da destra a sinistra, ma i numeri da sinistra a destra.",
    "Tre lettere arabe fanno anche da vocali lunghe: ا و ي.",
    "In libanese il futuro è una parola sola davanti al verbo: ra7.",
    "Kifak a un uomo, kifik a una donna, kifkon a più persone.",
    "Yalla viene da «yā Allāh», «o Dio»: oggi vuol dire semplicemente «dai, andiamo».",
    "Il levantino è parlato da circa 40 milioni di persone tra Libano, Siria, Palestina e Giordania.",
    "Sei lettere non si legano a quella dopo: ا د ذ ر ز و.",
    "Ai saluti si risponde con un saluto più grande: saba7 el-khayr → saba7 el-nour.",
    "Le parole arabe nascono da radici di tre consonanti: K-T-B è scrivere, libro, ufficio.",
    "Nei testi normali le vocali brevi non si scrivono.",
    "Bayt (MSA) diventa bēt in libanese: ay → ē.",
    "Sa7ten! si dice a chi mangia; si risponde 3a albak.",
    "In arabizi il 3 è la ʿayn, il 7 è la ḥā' e il 2 è la hamza.",
    "Il presente libanese comincia con b-: bektob, scrivo.",
    "In libanese il verbo essere al presente non si dice: ana mabsut, sono contento.",
    "Badde (voglio) non è un verbo: è badd + il suffisso -e, «il mio volere».",
    "El-sheti vuol dire sia «l'inverno» sia «la pioggia».",
    "Tfaddal è la parola dell'ospitalità: prego, accomodati, prendi.",
    "Il venerdì, el-jem3a, è «il giorno della riunione».",
    "Mish nega aggettivi e futuro, ma nega i verbi: mish ta3ban, ma ba3ref.",
    "La tā' marbūṭa (ة) sta solo in fondo e segna il femminile.",
    "A Beirut si dice «Hi, kifak, ça va?»: tre lingue in un saluto.",
    "In MSA «cosa?» è mādhā, in libanese shu.",
    "L'articolo è uno solo per tutto: al- in MSA, el- in libanese.",
    "14 lettere sono solari: con loro la l dell'articolo non si legge.",
    "«Una mano sola non applaude»: el-id el-wa7de ma bitza22ef, da soli non si fa niente.",
    "In MSA lam nega il passato, lan il futuro e laysa le frasi senza verbo; il libanese usa ma e mish per tutto.",
    "Dalla radice K-T-B vengono kitāb (libro), kātib (scrittore), maktab (ufficio) e maktaba (biblioteca).",
    "Da 11 a 19, davanti a un nome, il numero libanese prende -ar: 7da3shar sene, undici anni.",
    "In Libano la bosta è l'autobus, non la posta: la posta è el-barid.",
    "A chi ti dice sa7ten mentre mangi si risponde 3a 2albak, «sul tuo cuore».",
    "Iza è il «se» delle cose possibili, law quello delle cose che non sono andate così.",
    "Il figlio più piccolo è akher el-3an2ud, «l'ultimo del grappolo».",
]

dati = dict(
    versione=hid(*ids),
    capitoli=[dict(n=n, t=t, s=s_, v=v) for n, t, s_, v in CAPITOLI],
    articoli=ARTICOLI,
    temi=TEMI_OUT,
    parole=VOCAB,
    lettere=LETTERE,
    harakat=alfabeto.HARAKAT,
    cifre=alfabeto.CIFRE,
    verbi=VERBI,
    verbiMsa=VERBI_MSA,
    persone=verbi.PERSONE, personeIt=verbi.PERSONE_IT, personeMsa=verbi.PERSONE_MSA,
    particelle=verbi.PARTICELLE,
    canali=corso.CANALI,
    moduli=corso.MODULI,
    fonti=[dict(tipo=a, t=b, chi=c, cosa=d, url=e, gratis=f) for a, b, c, d, e, f in fonti.FONTI],
    esercizi=ES,
    fatti=FATTI,
    fattiMsa=msa.FATTI,
)
js = "/* generato da tools/build.py: non modificare a mano */\nwindow.ARABLE = " + json.dumps(dati, ensure_ascii=False, separators=(",", ":")) + ";\n"
(RADICE / "dati.js").write_text(js, encoding="utf-8")

conta = {}
for e in ES:
    conta[e["tipo"]] = conta.get(e["tipo"], 0) + 1
leb = [e for e in ES if CAP_V[e["cap"]] in ("tutti", "leb")]
msa_es = [e for e in ES if CAP_V[e["cap"]] in ("tutti", "msa")]
print(f"dati.js: {len(js) // 1024} KB · {len(VOCAB)} parole · {len(VERBI)} verbi libanesi · {len(VERBI_MSA)} verbi MSA · {len(ES)} esercizi")
print(f"  Libanle: {sum(1 for c in CAP_V.values() if c != 'msa')} capitoli, {len(VOCAB_LEB)} parole, {len(leb)} esercizi"
      f" · MSArable: {sum(1 for c in CAP_V.values() if c != 'leb')} capitoli, {len(VOCAB_MSA)} parole, {len(msa_es)} esercizi")
print("  " + " · ".join(f"{k} {v}" for k, v in sorted(conta.items(), key=lambda x: -x[1])))
print(f"  {sum(len(m['video']) for m in corso.MODULI)} video in {len(corso.MODULI)} moduli · {len(ARTICOLI)} lezioni")
