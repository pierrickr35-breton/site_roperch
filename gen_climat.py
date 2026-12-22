#!/usr/bin/env python3
"""Génère les pages « Stations » du site Climat à partir des figures.

Source : Figures/Images_Climat/<code>_temp et <code>_pluie (sorties des scripts
climat). Pour chaque région (département, pays) : une page avec, par station,
la figure de température, la figure max/min, la figure de pluie et les PDF,
en français (page.md) et en anglais (page.en.md).

Les figures sont réduites (1200 px) dans docs/climat/stations/img ; seules les
figures nouvelles ou modifiées sont recalculées. Le dossier docs/climat/stations
est régénéré à chaque fois et n'est pas suivi par git. Le menu Climat de
mkdocs.yml est réécrit entre les marqueurs « # climat-auto ».

Usage : python3 gen_climat.py
"""
import os
import re
import shutil
import sys
import unicodedata

from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "Figures", "Images_Climat")
OUT = os.path.join(ICI, "docs", "climat", "stations")
IMG = os.path.join(OUT, "img")
PDF = os.path.join(OUT, "pdf")
LARGEUR = 1200

REGIONS = {
    "06": "Alpes-Maritimes", "13": "Bouches-du-Rhône", "14": "Calvados", "15": "Cantal",
    "16": "Charente", "17": "Charente-Maritime", "22": "Côtes-d'Armor", "29": "Finistère",
    "30": "Gard", "31": "Haute-Garonne", "33": "Gironde", "34": "Hérault",
    "35": "Ille-et-Vilaine", "44": "Loire-Atlantique", "49": "Maine-et-Loire", "50": "Manche",
    "53": "Mayenne", "56": "Morbihan", "61": "Orne", "68": "Haut-Rhin", "72": "Sarthe",
    "76": "Seine-Maritime", "79": "Deux-Sèvres", "83": "Var", "85": "Vendée", "86": "Vienne",
    "974": "La Réunion", "975": "Saint-Pierre-et-Miquelon", "987": "Polynésie française",
    "Chili": "Chili", "Espagne": "Espagne", "Irlande": "Irlande", "Islande": "Islande",
    "Perou": "Pérou", "Sahara": "Sahara",
}
# noms anglais (les autres régions gardent leur nom français)
REGIONS_EN = {
    "974": "Réunion", "987": "French Polynesia", "Chili": "Chile", "Espagne": "Spain",
    "Irlande": "Ireland", "Islande": "Iceland", "Perou": "Peru",
}
LEGENDES_EN = {
    "temp": "Temperature", "tmaxmin": "Maximum and minimum temperature", "pluie": "Rainfall",
    "pdf_temp": "Temperature summary (PDF)", "pdf_pluie": "Rainfall summary (PDF)",
}
# note affichée en haut de certaines pages : (français, anglais)
NOTES = {
    "Perou": (
        "Séries issues de la réanalyse ERA5 (Open-Meteo), et non de mesures en station. "
        "Sur la côte, les pluies y sont nettement surestimées ; voir la page "
        "[El Niño 2026](../el-nino-2026.md) pour les pluies mesurées. Dans les Andes et en Amazonie, "
        "les températures maximales sont sous-estimées de 2 à 6 °C.",
        "These series come from the ERA5 reanalysis (Open-Meteo), not from station measurements. "
        "On the coast, they strongly overestimate rainfall; see the "
        "[El Niño 2026](../el-nino-2026.md) page for measured rainfall. In the Andes and Amazonia, "
        "maximum temperatures are underestimated by 2 to 6 °C."),
    "Espagne": (
        "Séries issues de la réanalyse ERA5 (Open-Meteo), et non de mesures en station. "
        "Les températures maximales y sont en général sous-estimées, d'environ 1 °C en moyenne.",
        "These series come from the ERA5 reanalysis (Open-Meteo), not from station measurements. "
        "They generally underestimate maximum temperatures, by about 1 °C on average."),
    "Irlande": (
        "Séries issues de la réanalyse ERA5 (Open-Meteo), et non de mesures en station. "
        "Les températures maximales y sont en général sous-estimées, d'environ 1 °C en moyenne.",
        "These series come from the ERA5 reanalysis (Open-Meteo), not from station measurements. "
        "They generally underestimate maximum temperatures, by about 1 °C on average."),
    "Islande": (
        "Séries issues de la réanalyse ERA5 (Open-Meteo), et non de mesures en station. "
        "Les températures maximales y sont en général sous-estimées, de 1 à 3 °C en moyenne, et les pluies peuvent y être surestimées.",
        "These series come from the ERA5 reanalysis (Open-Meteo), not from station measurements. "
        "They generally underestimate maximum temperatures, by 1 to 3 °C on average, and may overestimate rainfall."),
    "Sahara": (
        "Séries issues de la réanalyse ERA5 (Open-Meteo), et non de mesures en station. "
        "Les températures maximales y sont en général sous-estimées, de 1 à 3 °C en moyenne. Les fortes pluies des années 1960 à Assouan, Kharga, Dongola et Wadi Halfa ne sont pas crédibles.",
        "These series come from the ERA5 reanalysis (Open-Meteo), not from station measurements. "
        "They generally underestimate maximum temperatures, by 1 to 3 °C on average. The heavy rains of the 1960s at Aswan, Kharga, Dongola and Wadi Halfa are not credible."),
}
TYPES = [  # (suffixe, clé, légende)
    ("_plot_temp-1.jpg", "temp", "Températures"),
    ("_plot_temp_max_min-1.jpg", "tmaxmin", "Températures maximales et minimales"),
    ("_plot_RR-1.jpg", "pluie", "Précipitations"),
    ("_TN_TX_synthese_Max-Min.pdf", "pdf_temp", "Synthèse températures (PDF)"),
    ("_synthese_RR.pdf", "pdf_pluie", "Synthèse précipitations (PDF)"),
]


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def nom_station(s):
    s = s.replace("_", " ").title()
    return re.sub(r"\bSt\b", "St", s)


def collecte():
    stations = {}  # (region, station) -> {clé: chemin}
    for dossier in sorted(os.listdir(SRC)):
        m = re.fullmatch(r"(.+)_(temp|pluie)", dossier)
        if not m:
            continue
        for f in sorted(os.listdir(os.path.join(SRC, dossier))):
            for suf, cle, _ in TYPES:
                if f.endswith(suf):
                    base = f[: -len(suf)]
                    region, _, station = base.partition("_")
                    if region not in REGIONS or not station:
                        continue
                    d = stations.setdefault((region, station), {})
                    chemin = os.path.join(SRC, dossier, f)
                    # un même fichier présent dans deux dossiers : garder le plus récent
                    if cle not in d or os.path.getmtime(chemin) > os.path.getmtime(d[cle]):
                        d[cle] = chemin
                    break
    return stations


def reduit(src, dst):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    im = Image.open(src).convert("RGB")
    if im.width > LARGEUR:
        im = im.resize((LARGEUR, round(im.height * LARGEUR / im.width)), Image.LANCZOS)
    im.save(dst, quality=75, optimize=True)


def main():
    stations = collecte()
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(PDF, exist_ok=True)
    gardes = set()
    par_region = {}
    for (region, station), d in sorted(stations.items()):
        par_region.setdefault(region, []).append((station, d))

    for region, liste in par_region.items():
        n = len(liste)
        lignes = [f"# {REGIONS[region]}", "",
                  f"{n} station{'s' if n > 1 else ''}. Cliquer sur une figure pour l'agrandir.", ""]
        en = [f"# {REGIONS_EN.get(region, REGIONS[region])}", "",
              f"{n} station{'s' if n > 1 else ''}. Click on a figure to enlarge it.", ""]
        if region in NOTES:
            lignes += [NOTES[region][0], ""]
            en += [NOTES[region][1], ""]
        for station, d in liste:
            lignes += [f"## {nom_station(station)}", ""]
            en += [f"## {nom_station(station)}", ""]
            liens = []
            liens_en = []
            for suf, cle, legende in TYPES:
                if cle not in d:
                    continue
                nom = os.path.basename(d[cle])
                gardes.add(nom)
                if nom.endswith(".jpg"):
                    reduit(d[cle], os.path.join(IMG, nom))
                    lignes += [f"![{legende} – {nom_station(station)}](img/{nom})", ""]
                    en += [f"![{LEGENDES_EN[cle]} – {nom_station(station)}](img/{nom})", ""]
                else:
                    dst = os.path.join(PDF, nom)
                    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(d[cle]):
                        shutil.copy2(d[cle], dst)
                    liens.append(f"[{legende}](pdf/{nom})")
                    liens_en.append(f"[{LEGENDES_EN[cle]}](pdf/{nom})")
            if liens:
                lignes += [" · ".join(liens), ""]
                en += [" · ".join(liens_en), ""]
        with open(os.path.join(OUT, f"{slug(REGIONS[region])}.md"), "w") as fh:
            fh.write("\n".join(lignes))
        with open(os.path.join(OUT, f"{slug(REGIONS[region])}.en.md"), "w") as fh:
            fh.write("\n".join(en))

    # nettoyage des figures et PDF qui n'existent plus à la source
    for dossier in (IMG, PDF):
        for f in os.listdir(dossier):
            if f not in gardes:
                os.remove(os.path.join(dossier, f))
    for f in os.listdir(OUT):
        pages = {f"{slug(REGIONS[r])}{x}.md" for r in par_region for x in ("", ".en")}
        if f.endswith(".md") and f not in pages | {"index.md", "index.en.md"}:
            os.remove(os.path.join(OUT, f))

    # page d'index des stations
    fr = [r for r in par_region if r[0].isdigit() and len(r) == 2]
    om = [r for r in par_region if r[0].isdigit() and len(r) == 3]
    et = [r for r in par_region if not r[0].isdigit()]
    idx = ["# Les stations", "",
           "Pour chaque station : l'évolution des températures, des maximales et minimales, "
           "et des précipitations, avec une synthèse en PDF. Données Météo-France pour la France.", ""]
    for titre, groupe in (("France métropolitaine", fr), ("Outre-mer", om), ("Autres pays", et)):
        if groupe:
            idx += [f"## {titre}", ""]
            for r in groupe:
                n = len(par_region[r])
                lab = f"{r} – {REGIONS[r]}" if r[0].isdigit() else REGIONS[r]
                idx.append(f"* [{lab}]({slug(REGIONS[r])}.md) ({n} station{'s' if n > 1 else ''})")
            idx.append("")
    with open(os.path.join(OUT, "index.md"), "w") as fh:
        fh.write("\n".join(idx))
    idx = ["# The stations", "",
           "For each station: temperature, maximum and minimum temperature, and rainfall "
           "over time, with a PDF summary. Météo-France data for France.", ""]
    for titre, groupe in (("Metropolitan France", fr), ("Overseas", om), ("Other countries", et)):
        if groupe:
            idx += [f"## {titre}", ""]
            for r in groupe:
                n = len(par_region[r])
                nom = REGIONS_EN.get(r, REGIONS[r])
                lab = f"{r} – {nom}" if r[0].isdigit() else nom
                idx.append(f"* [{lab}]({slug(REGIONS[r])}.md) ({n} station{'s' if n > 1 else ''})")
            idx.append("")
    with open(os.path.join(OUT, "index.en.md"), "w") as fh:
        fh.write("\n".join(idx))

    # menu Climat dans mkdocs.yml
    nav = ["          - climat/stations/index.md"]
    for groupe in (fr, om, et):
        for r in groupe:
            lab = f"{r} {REGIONS[r]}" if r[0].isdigit() else REGIONS[r]
            nav.append(f"          - \"{lab}\": climat/stations/{slug(REGIONS[r])}.md")
    yml = os.path.join(ICI, "mkdocs.yml")
    s = open(yml).read()
    bloc = "# climat-auto début\n" + "\n".join(nav) + "\n          # climat-auto fin"
    s2 = re.sub(r"# climat-auto début\n.*?# climat-auto fin", bloc, s, flags=re.S)
    if s2 == s and "# climat-auto début" not in s:
        sys.exit("Marqueurs « # climat-auto » absents de mkdocs.yml")
    open(yml, "w").write(s2)
    n_img = len([f for f in gardes if f.endswith(".jpg")])
    print(f"{len(stations)} stations, {len(par_region)} régions, {n_img} figures")


if __name__ == "__main__":
    main()
