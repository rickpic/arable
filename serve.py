# ARABLE — server locale senza cache (così il browser vede sempre i file aggiornati),
# con le richieste Range (servono per spostarsi avanti e indietro nei video scaricati)
# e /api/media, che dice al sito quali video hai messo nella cartella media/.
# Uso:  python3 serve.py           poi apri http://localhost:8779
#       python3 serve.py --rete    anche dagli altri dispositivi della tua rete Wi-Fi (per esempio l'iPhone)
import http.server, json, os, re, sys

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
RETE = "--rete" in sys.argv
PORT = int(ARGS[0]) if ARGS else 8779
QUI = os.path.dirname(os.path.abspath(__file__))
YTID = re.compile(r"^[A-Za-z0-9_-]{11}$")
VIDEO = (".mp4", ".m4v", ".webm", ".mov")


def media():
    """media/<id YouTube>.mp4 (o .webm) e i sottotitoli media/<id>.vtt, media/<id>.it.vtt …"""
    cartella = os.path.join(QUI, "media")
    trovati = {}
    if not os.path.isdir(cartella):
        return trovati
    for nome in sorted(os.listdir(cartella)):
        vid = nome.split(".")[0]
        if not YTID.match(vid):
            continue
        voce = trovati.setdefault(vid, {"video": None, "subs": []})
        low = nome.lower()
        if low.endswith(VIDEO) and not voce["video"]:
            voce["video"] = "media/" + nome
        elif low.endswith(".vtt"):
            voce["subs"].append("media/" + nome)
    return {k: v for k, v in trovati.items() if v["video"]}


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # niente righe a ogni richiesta nella finestra del Terminale

    def do_GET(self):
        if self.path.split("?")[0] == "/api/media":
            data = json.dumps(media()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        return super().do_GET()

    def send_head(self):
        rng = self.headers.get("Range")
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return super().send_head()
        m = re.match(r"bytes=(\d*)-(\d*)", rng)
        size = os.path.getsize(path)
        start = int(m.group(1)) if m and m.group(1) else 0
        end = int(m.group(2)) if m and m.group(2) else size - 1
        if m and not m.group(1) and m.group(2):  # bytes=-N: gli ultimi N byte
            start, end = size - int(m.group(2)), size - 1
        end = min(end, size - 1)
        if start > end or start >= size:
            self.send_error(416)
            return None
        f = open(path, "rb")
        f.seek(start)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.end_headers()
        self._left = end - start + 1
        return f

    def copyfile(self, source, outputfile):
        left = getattr(self, "_left", None)
        if left is None:
            return super().copyfile(source, outputfile)
        try:
            while left > 0:
                buf = source.read(min(1 << 16, left))
                if not buf:
                    break
                outputfile.write(buf)
                left -= len(buf)
        except (BrokenPipeError, ConnectionResetError):
            pass  # il browser interrompe spesso il download del video quando ci si sposta: è normale


Handler.extensions_map = {**Handler.extensions_map, ".vtt": "text/vtt", ".mp4": "video/mp4",
                          ".webm": "video/webm", ".svg": "image/svg+xml", ".js": "text/javascript",
                          ".webmanifest": "application/manifest+json"}


def ip_locale():
    """L'indirizzo di questo computer nella rete Wi-Fi (nessun dato esce: il socket UDP non spedisce niente)."""
    import socket
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()

if __name__ == "__main__":
    os.chdir(QUI)
    print(f"ARABLE su http://localhost:{PORT}")
    if RETE:
        ip = ip_locale()
        print(f"Dall'iPhone, nella stessa rete Wi-Fi: http://{ip or 'indirizzo-di-questo-computer'}:{PORT}")
        print("Chiunque sia nella tua rete può aprirlo finché questa finestra resta aperta.")
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    # senza --rete, solo da questo computer: il sito non si vede dagli altri dispositivi
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
