# STARpaleomag_Py

**Paleomagnetic and rock-magnetic data processing.**

[:material-github: Code and installation](https://github.com/pierrickr35-breton/STARpaleomag_Py){ .md-button } [:material-book-open-variant: User guide](guides/STARpaleomag_Py_Guide.html){ .md-button } [DOI 10.5281/zenodo.24170591](https://doi.org/10.5281/zenodo.24170591){ .md-button }

## A program built over forty years

STAR stands for "Système de Traitement des Aimantations Rémanentes" (remanent magnetization processing system). In the early 1980s, researchers at the paleomagnetism laboratory of the Institut de Géologie de Rennes (N. Bonhommet, H. Perroud, P. Roperch, J.-P. Cogné, A. Chauvin, among others) developed their own data-processing programs. With the arrival of the Mac II in the late 1980s, I turned them into a Mac application with menus and graphics, Starmac, first in C, then in Fortran with the Absoft compilers.

The closure of the Absoft company in 2022 doomed these applications. They were rebuilt in Python with the help of the AI Claude (Anthropic). The program now runs unmodified on macOS, Windows and Linux. The scientific choices of the original code (algorithms, conventions) have been kept, and the community's standard statistics (MagIC) are computed with the [PmagPy](https://github.com/PmagPy/PmagPy) library.

## What the program does

**Data**

* `.prmag` working file: one measurement per line, readable and editable in a plain text editor.
* Import of contributions from the [MagIC](https://www.earthref.org/MagIC) database, PMAG2 files from [paleomagnetism.org](https://www.paleomagnetism.org) (Utrecht), JR6 (AGICO) and PMD files; export to MagIC to deposit results, with a check of the contribution before upload.
* Sample orientation: specimen, geographic, or bedding-corrected coordinates.

**Demagnetization interpretation**

* Zijderveld diagrams, stereographic projections and normalized demagnetization curves (thermal and alternating-field treatments shown separately).
* Line and plane (great circle) fitting, interactively specimen by specimen or automatically, and Fisher means.
* Automatic interpretation: segmentation of demagnetization data into components, detection of outlier measurements, lightning-induced magnetizations and spurious alternating-field magnetizations.
* Quality control of all saved interpretations, recomputed from the measurements.

**Site results**

* Site means (Fisher, combination of lines and planes), virtual geomagnetic poles and confidence ellipses.
* Magnetostratigraphy plot: declination, inclination and pole latitude versus stratigraphic position.

**Paleointensity**

* Arai diagrams for the Thellier and IZZI protocols, with interactive slope fitting and standard selection criteria.
* Automatic interpretation and site means.
* Anisotropy corrections of thermoremanence (ATRM) and anhysteretic remanence (AARM).

**Rock magnetism**

* Anisotropy of remanence, isothermal remanent magnetization (IRM) acquisition curves and susceptibility curves.
