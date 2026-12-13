# AMS_Py

**Anisotropie de susceptibilité magnétique (ASM).**

[:material-github: Code et installation](https://github.com/pierrickr35-breton/AMS_Py){ .md-button } [:material-book-open-variant: Guide d'utilisation (anglais)](guides/AMS_Py_Guide.html){ .md-button } [DOI 10.5281/zenodo.24170595](https://doi.org/10.5281/zenodo.24170595)

## Origine

AMS_Py est le programme frère de STARpaleomag_Py, issu du même laboratoire de paléomagnétisme de Rennes et du même héritage Fortran. Il est consacré à l'anisotropie de susceptibilité magnétique, qui décrit la « fabrique » magnétique d'une roche : orientation des minéraux, direction d'écoulement d'une lave, déformation tectonique. Il travaille sur les mêmes fichiers que STARpaleomag_Py (`.prmag` et `.pmagani`).

## Ce que fait le programme

**Données**

* Import des fichiers des susceptibilimètres AGICO (kappabridges), protocoles à 6 ou 15 positions.
* Sélection des mesures, affichage dans le repère de l'échantillon, géographique ou corrigé du pendage.

**Calculs**

* Tenseur moyen selon Jelinek (1978) et ellipses de confiance.
* Test F de Hext (1963), calculé avec la bibliothèque [PmagPy](https://github.com/PmagPy/PmagPy).
* Paramètres d'anisotropie : degré d'anisotropie P′ et paramètre de forme T.

**Graphiques**

* Stéréogrammes des axes principaux K1, K2 et K3, individuels et moyens.
* Diagrammes de forme : diagramme de Flinn, diagramme T–P′.

**Export**

* Export des mesures et des moyennes par site vers la base de données [MagIC](https://www.earthref.org/MagIC).
