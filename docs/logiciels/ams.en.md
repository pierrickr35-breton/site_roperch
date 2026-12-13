# AMS_Py

**Anisotropy of magnetic susceptibility (AMS).**

[:material-github: Code and installation](https://github.com/pierrickr35-breton/AMS_Py){ .md-button } [:material-book-open-variant: User guide](guides/AMS_Py_Guide.html){ .md-button } [DOI 10.5281/zenodo.24170595](https://doi.org/10.5281/zenodo.24170595)

## Origin

AMS_Py is the sibling program of STARpaleomag_Py, from the same Rennes paleomagnetism laboratory and the same Fortran heritage. It is dedicated to the anisotropy of magnetic susceptibility, which describes the magnetic "fabric" of a rock: mineral orientation, lava flow direction, tectonic deformation. It works on the same files as STARpaleomag_Py (`.prmag` and `.pmagani`).

## What the program does

**Data**

* Import of files from AGICO susceptibility bridges (kappabridges), 6- or 15-position protocols.
* Measurement selection, display in specimen, geographic or bedding-corrected coordinates.

**Calculations**

* Mean tensor following Jelinek (1978) and confidence ellipses.
* Hext (1963) F-test, computed with the [PmagPy](https://github.com/PmagPy/PmagPy) library.
* Anisotropy parameters: degree of anisotropy P′ and shape parameter T.

**Plots**

* Stereoplots of the principal axes K1, K2 and K3, individual and mean.
* Shape diagrams: Flinn diagram, T–P′ diagram.

**Export**

* Export of measurements and site means to the [MagIC](https://www.earthref.org/MagIC) database.
