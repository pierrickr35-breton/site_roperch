# StereoUtils_Py

**Stereonets, directional statistics and paleomagnetic tools.**

[:material-github: Code and installation](https://github.com/pierrickr35-breton/StereoUtils_Py){ .md-button } [:material-book-open-variant: User guide](guides/StereoUtils_Py_Guide.html){ .md-button } [DOI 10.5281/zenodo.24170593](https://doi.org/10.5281/zenodo.24170593)

## Origin

StereoUtils_Py is the Python version of Stereo, a Fortran program from the same Rennes paleomagnetism laboratory as STARpaleomag_Py and AMS_Py. Whereas those two programs process specimen measurements, StereoUtils_Py is the general toolbox: it works on directions, means and poles, whatever their origin. It also includes the menus of Curie, another program from the laboratory, for thermomagnetic curves and hysteresis.

## What the program does

**Stereonets**

* Wulff and Schmidt projections, in superimposed "layers": individual directions, means with their confidence cones, great circles.
* Multi-layer projects with symbols and colours, figure export.

**Statistics**

* Fisher means and related methods, combination of lines and planes.
* Structural and consistency tests: fold test, reversal test (PmagPy).
* Corrections for bedding, fold plunge and drill-core orientation.

**Paleomagnetic tools ("Pmag Utilities")**

* Conversions between directions and virtual geomagnetic poles, paleolatitudes.
* Tectonic rotations and inclination flattening relative to a reference pole, Euler rotations, export for GMT.
* Site maps (KML for Google Earth, GMT, figures), IGRF reference field.
* Direct calls to functions of the [PmagPy](https://github.com/PmagPy/PmagPy) library.

**Rock magnetism**

* Susceptibility versus temperature (K-T curves), Curie temperature.
* Hysteresis loops (AGM, VSM, VFTB).
* Low-temperature remanence measured on an MPMS (room-temperature saturation remanence cycles, ZFC and FC curves, Verwey transition of magnetite, goethite).
* Export of these measurements to the MagIC database.
