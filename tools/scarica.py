# ARABLE — scarica le lezioni di un modulo del Corso nella cartella media/, per guardarle senza internet.
# Serve yt-dlp (https://github.com/yt-dlp/yt-dlp): su Mac  brew install yt-dlp,  altrimenti  pip install yt-dlp.
#
#   python3 tools/scarica.py                elenca i moduli e quante lezioni hai già scaricato
#   python3 tools/scarica.py m1             scarica il modulo m1 (video mp4 + sottotitoli it/en/ar se ci sono)
#   python3 tools/scarica.py m1 m2 --dry    mostra soltanto che cosa scaricherebbe
#
# I video restano degli autori dei canali: scaricali solo per studiare tu.
import os, shutil, subprocess, sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "dati"))
import corso  # noqa: E402

MEDIA = os.path.join(QUI, "..", "media")
VIDEO = (".mp4", ".m4v", ".webm", ".mov")


def gia(vid):
    return any(os.path.exists(os.path.join(MEDIA, vid + ext)) for ext in VIDEO)


def main(argv):
    dry = "--dry" in argv
    scelti = [a for a in argv if not a.startswith("--")]
    moduli = {m["id"]: m for m in corso.MODULI}
    if not scelti:
        for m in corso.MODULI:
            n = sum(gia(v[0]) for v in m["video"])
            print(f"{m['id']:>4}  {m['titolo']:<44} {n}/{len(m['video'])} scaricate")
        print("\nScegli un modulo:  python3 tools/scarica.py m1")
        return 0
    ignoti = [s for s in scelti if s not in moduli]
    if ignoti:
        print("Moduli sconosciuti:", ", ".join(ignoti))
        return 1
    ids = [v[0] for s in scelti for v in moduli[s]["video"] if not gia(v[0])]
    if not ids:
        print("Hai già tutte le lezioni di questi moduli.")
        return 0
    print(f"{len(ids)} lezioni da scaricare in media/")
    ytdlp = shutil.which("yt-dlp")
    cmd = [ytdlp or "yt-dlp", "-f", "bv*[ext=mp4][height<=720]+ba[ext=m4a]/b[ext=mp4]/b",
           "--merge-output-format", "mp4", "-o", os.path.join(MEDIA, "%(id)s.%(ext)s"),
           "--write-subs", "--write-auto-subs", "--sub-langs", "it,en,ar", "--convert-subs", "vtt",
           "--no-playlist"] + ["https://www.youtube.com/watch?v=" + i for i in ids]
    if dry:
        print(" ".join(cmd))
        return 0
    if not ytdlp:
        print("Non trovo yt-dlp. Installalo (brew install yt-dlp oppure pip install yt-dlp) e riprova.")
        return 1
    os.makedirs(MEDIA, exist_ok=True)
    return subprocess.call(cmd)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
