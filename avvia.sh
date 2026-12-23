#!/bin/sh
# ARABLE — avvia il server locale in sottofondo (se non è già acceso) e apre il sito nel browser.
cd "$(dirname "$0")" || exit 1
URL=http://localhost:8779/
if ! /usr/bin/curl -s -o /dev/null "$URL"; then
  PY=$(command -v python3)
  nohup "$PY" serve.py 8779 > /dev/null 2>&1 &
  for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
    sleep 0.3
    /usr/bin/curl -s -o /dev/null "$URL" && break
  done
fi
open "$URL"
