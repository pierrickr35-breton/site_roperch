#!/bin/zsh
# Publie le site sur https://pierrickroperch.fr (GitHub Pages, branche gh-pages)
cd "$(dirname "$0")"
export NO_MKDOCS_2_WARNING=1
git add -A && git commit -m "Mise à jour du site" || true
git push
.venv/bin/mkdocs gh-deploy --force --strict
echo; echo "Publié. En ligne d'ici 1 à 2 minutes : https://pierrickroperch.fr"
read -k1 "?Appuyez sur une touche pour fermer."
