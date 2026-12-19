# Logiciels de paléomagnétisme

Trois programmes libres (licence MIT), écrits en Python 3. Ils fonctionnent sous Windows, Linux et macOS, et une application prête à l'emploi est fournie pour les Mac à processeur Apple Silicon. Ils prolongent les programmes développés depuis les années 1980 au laboratoire de paléomagnétisme de Rennes, puis en Fortran sur Mac (Starmac), reconstruits en Python après la disparition du compilateur Absoft en 2022. Ils s'appuient sur [PmagPy](https://github.com/PmagPy/PmagPy) pour certains calculs et pour les échanges avec la base de données [MagIC](https://www.earthref.org/MagIC).

<div class="grid cards" markdown>

-   :material-magnet: **[STARpaleomag_Py](star.md)**

    ---

    Analyse des données de paléomagnétisme et de magnétisme des roches : diagrammes de désaimantation, calcul des composantes, moyennes par site, paléointensités, anisotropie de rémanence, import et export MagIC.

    [:material-text-box-outline: Résumé](star.md) · [:material-github: GitHub](https://github.com/pierrickr35-breton/STARpaleomag_Py) · [DOI 10.5281/zenodo.24170591](https://doi.org/10.5281/zenodo.24170591)

-   :material-earth: **[StereoUtils_Py](stereo.md)**

    ---

    Projections stéréographiques et utilitaires : tracé et statistiques des directions, pôles géomagnétiques virtuels et pôles, rotations, courbes de champ prédites, cartes.

    [:material-text-box-outline: Résumé](stereo.md) · [:material-github: GitHub](https://github.com/pierrickr35-breton/StereoUtils_Py) · [DOI 10.5281/zenodo.24170593](https://doi.org/10.5281/zenodo.24170593)

-   :material-ellipse-outline: **[AMS_Py](ams.md)**

    ---

    Anisotropie de susceptibilité magnétique (ASM) : import des fichiers des kappabridges AGICO, stéréogrammes, tenseurs moyens et statistiques, sélection pour l'export MagIC.

    [:material-text-box-outline: Résumé](ams.md) · [:material-github: GitHub](https://github.com/pierrickr35-breton/AMS_Py) · [DOI 10.5281/zenodo.24170595](https://doi.org/10.5281/zenodo.24170595)

</div>

## Installation

Les instructions détaillées (en anglais) se trouvent sur la page GitHub de chaque programme. En résumé : installer Python 3, récupérer le programme avec `git clone` (ou télécharger le fichier zip), installer les bibliothèques indiquées avec `pip`, puis lancer `python3 app.py`. Les mises à jour se font avec `git pull`.

Sous Windows, un manuel pas à pas décrit toute l'installation : Python, GitHub Desktop, environnement virtuel, bibliothèques, lancement d'un double clic et mises à jour. Il est adapté du manuel préparé au LAMP (Universidad de Chile).

- [Manuel d'installation sous Windows (français, PDF)](installation/Manuel_installation_Windows_FR.pdf)
- [Manual de instalación en Windows (español, PDF)](installation/Manual_instalacion_Windows_ES.pdf)
- [Installation guide for Windows (English, PDF)](installation/Installation_guide_Windows_EN.pdf)

## Citer ces logiciels

Chaque programme a un DOI Zenodo. Le DOI indiqué ci-dessus désigne toujours la dernière version ; la page Zenodo donne aussi le DOI de chaque version.
