#!/bin/zsh
# Aperçu local du site : ouvre http://127.0.0.1:8000 et se met à jour à chaque modification d'un fichier .md
cd "$(dirname "$0")"
.venv/bin/python gen_climat.py
export NO_MKDOCS_2_WARNING=1
( sleep 2; open http://127.0.0.1:8000 ) &
.venv/bin/mkdocs serve -a 127.0.0.1:8000
