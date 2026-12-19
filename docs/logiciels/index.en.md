# Paleomagnetism software

Three free programs (MIT licence), written in Python 3. They run on Windows, Linux and macOS, and a ready-to-use application is provided for Macs with Apple Silicon processors. They carry on the programs developed since the 1980s at the Rennes paleomagnetism laboratory, then in Fortran on the Mac (Starmac), rebuilt in Python after the Absoft compiler disappeared in 2022. They rely on [PmagPy](https://github.com/PmagPy/PmagPy) for some calculations and for exchanges with the [MagIC](https://www.earthref.org/MagIC) database.

<div class="grid cards" markdown>

-   :material-magnet: **[STARpaleomag_Py](star.md)**

    ---

    Paleomagnetic and rock-magnetic data analysis: demagnetization diagrams, component fitting, site means, paleointensity, anisotropy of remanence, MagIC import and export.

    [:material-text-box-outline: Summary](star.md) · [:material-github: GitHub](https://github.com/pierrickr35-breton/STARpaleomag_Py) · [DOI 10.5281/zenodo.24170591](https://doi.org/10.5281/zenodo.24170591)

-   :material-earth: **[StereoUtils_Py](stereo.md)**

    ---

    Stereonets and utilities: plotting and statistics of directions, virtual geomagnetic poles and poles, rotations, predicted field curves, maps.

    [:material-text-box-outline: Summary](stereo.md) · [:material-github: GitHub](https://github.com/pierrickr35-breton/StereoUtils_Py) · [DOI 10.5281/zenodo.24170593](https://doi.org/10.5281/zenodo.24170593)

-   :material-ellipse-outline: **[AMS_Py](ams.md)**

    ---

    Anisotropy of magnetic susceptibility (AMS): import of AGICO kappabridge files, stereoplots, mean tensors and statistics, selection for MagIC export.

    [:material-text-box-outline: Summary](ams.md) · [:material-github: GitHub](https://github.com/pierrickr35-breton/AMS_Py) · [DOI 10.5281/zenodo.24170595](https://doi.org/10.5281/zenodo.24170595)

</div>

## Installation

Detailed instructions are on each program's GitHub page. In short: install Python 3, get the program with `git clone` (or download the zip file), install the listed libraries with `pip`, then run `python3 app.py`. Updates are done with `git pull`.

For Windows, a step-by-step guide covers the whole installation: Python, GitHub Desktop, virtual environment, libraries, double-click launchers and updates. It is adapted from the manual prepared at LAMP (Universidad de Chile).

- [Installation guide for Windows (English, PDF)](installation/Installation_guide_Windows_EN.pdf)
- [Manual de instalación en Windows (español, PDF)](installation/Manual_instalacion_Windows_ES.pdf)
- [Manuel d'installation sous Windows (français, PDF)](installation/Manuel_installation_Windows_FR.pdf)

## Citing this software

Each program has a Zenodo DOI. The DOI given above always points to the latest version; the Zenodo page also gives the DOI of each version.
