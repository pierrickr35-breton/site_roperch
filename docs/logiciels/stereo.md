# StereoUtils_Py

**Projections stéréographiques, statistiques directionnelles et outils de paléomagnétisme.**

[:material-github: Code et installation](https://github.com/pierrickr35-breton/StereoUtils_Py){ .md-button } [:material-book-open-variant: Guide d'utilisation (anglais)](guides/StereoUtils_Py_Guide.html){ .md-button } [DOI 10.5281/zenodo.24170593](https://doi.org/10.5281/zenodo.24170593)

## Origine

StereoUtils_Py est la version Python de Stereo, un programme Fortran du même laboratoire de paléomagnétisme de Rennes que STARpaleomag_Py et AMS_Py. Là où ces deux programmes traitent les mesures des échantillons, StereoUtils_Py est la boîte à outils générale : on y travaille sur des directions, des moyennes et des pôles, quelle que soit leur origine. Il intègre aussi les menus de Curie, un autre programme du laboratoire, pour les courbes thermomagnétiques et l'hystérésis.

## Ce que fait le programme

**Stéréogrammes**

* Projections de Wulff et de Schmidt, en « couches » superposées : directions individuelles, moyennes avec leurs cônes de confiance, grands cercles.
* Projets multi-couches avec symboles et couleurs, export des figures.

**Statistiques**

* Moyennes de Fisher et méthodes dérivées, combinaison de droites et de plans.
* Tests structuraux et de cohérence : test du pli, test d'inversion des polarités (PmagPy).
* Corrections de pendage, de plongement de pli et d'orientation des carottes de forage.

**Outils de paléomagnétisme (« Pmag Utilities »)**

* Conversions entre directions et pôles géomagnétiques virtuels, paléolatitudes.
* Rotations tectoniques et aplatissement de l'inclinaison par rapport à un pôle de référence, rotations d'Euler, export pour GMT.
* Cartes des sites (KML pour Google Earth, GMT, figures), champ de référence IGRF.
* Appels directs aux fonctions de la bibliothèque [PmagPy](https://github.com/PmagPy/PmagPy).

**Magnétisme des roches**

* Susceptibilité en fonction de la température (courbes K-T), température de Curie.
* Cycles d'hystérésis (AGM, VSM, VFTB).
* Rémanence à basse température mesurée au MPMS (cycles de l'aimantation rémanente à saturation, courbes ZFC et FC, transition de Verwey de la magnétite, goethite).
* Export de ces mesures vers la base de données MagIC.
