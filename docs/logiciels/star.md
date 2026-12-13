# STARpaleomag_Py

**Traitement des données de paléomagnétisme et de magnétisme des roches.**

[:material-github: Code et installation](https://github.com/pierrickr35-breton/STARpaleomag_Py){ .md-button } [:material-book-open-variant: Guide d'utilisation (anglais)](guides/STARpaleomag_Py_Guide.html){ .md-button } [DOI 10.5281/zenodo.24170591](https://doi.org/10.5281/zenodo.24170591){ .md-button }

## Un programme construit sur quarante ans

STAR signifie « Système de Traitement des Aimantations Rémanentes ». Au début des années 1980, les chercheurs du laboratoire de paléomagnétisme de l'Institut de Géologie de Rennes (N. Bonhommet, H. Perroud, P. Roperch, J.-P. Cogné, A. Chauvin, entre autres) ont développé leurs propres programmes de traitement des données. Avec l'arrivée du Mac II à la fin des années 1980, j'en ai fait une application Mac avec menus et graphiques, Starmac, d'abord en C, puis en Fortran avec les compilateurs Absoft.

La fermeture de la société Absoft en 2022 condamnait ces applications. Elles ont été reconstruites en Python avec l'aide de l'IA Claude (Anthropic). Le programme fonctionne désormais sans modification sous macOS, Windows et Linux. Les choix scientifiques du code d'origine (algorithmes, conventions) ont été conservés, et les statistiques standard de la communauté (MagIC) sont calculées avec la bibliothèque [PmagPy](https://github.com/PmagPy/PmagPy).

## Ce que fait le programme

**Données**

* Fichier de travail `.prmag` : une mesure par ligne, lisible et modifiable dans un simple éditeur de texte.
* Import des contributions de la base [MagIC](https://www.earthref.org/MagIC), des fichiers PMAG2 de [paleomagnetism.org](https://www.paleomagnetism.org) (Utrecht), des fichiers JR6 (AGICO) et PMD ; export vers MagIC pour déposer les résultats, avec vérification de la contribution avant envoi.
* Orientation des échantillons : repère de l'échantillon, géographique, ou corrigé du pendage des couches.

**Interprétation des désaimantations**

* Diagrammes de Zijderveld, projections stéréographiques et courbes de désaimantation normalisées (traitements thermique et par champ alternatif séparés).
* Ajustement de droites et de plans (grands cercles), interactif échantillon par échantillon ou automatique, et moyennes de Fisher.
* Interprétation automatique : découpage des désaimantations en composantes, détection des mesures aberrantes, des aimantations dues à la foudre et des aimantations parasites en champ alternatif.
* Contrôle de qualité de toutes les interprétations enregistrées, recalculées à partir des mesures.

**Résultats par site**

* Moyennes par site (Fisher, combinaison de droites et de plans), pôles géomagnétiques virtuels et ellipses de confiance.
* Diagramme de magnétostratigraphie : déclinaison, inclinaison et latitude du pôle en fonction de la position stratigraphique.

**Paléointensité**

* Diagrammes d'Arai pour les protocoles Thellier et IZZI, avec ajustement interactif de la pente et critères de sélection standard.
* Interprétation automatique et moyennes par site.
* Corrections d'anisotropie de la thermorémanence (ATRM) et de la rémanence anhystérétique (AARM).

**Magnétisme des roches**

* Anisotropie de rémanence, courbes d'acquisition d'aimantation rémanente isotherme (IRM) et de susceptibilité.
