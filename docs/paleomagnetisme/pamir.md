# Le Pamir : 10 millions d'années de déformation

Le Pamir forme, au nord-ouest de l'Himalaya, un arc de montagnes qui avance vers le nord dans l'Asie. À l'ouest, il plisse le bassin tadjik ; à l'est, il borde le bassin du Tarim ; au nord, il se rapproche du Tien Shan.

J'ai construit en 2020, avec GPlates, un modèle de cette déformation pour les 10 derniers millions d'années (Ma). Des lignes et des blocs, chacun avec sa propre rotation, délimitent des réseaux déformables qui couvrent le Pamir, le bassin tadjik et le Tien Shan. Dans les vidéos, l'Eurasie est fixe et une grille régulière à 10 Ma est entraînée par la déformation.

## Le raccourcissement

<video controls muted loop playsinline preload="metadata" poster="/paleomagnetisme/videos/pamir_raccourcissement.jpg" style="width:100%; max-width:800px"><source src="/paleomagnetisme/videos/pamir_raccourcissement.mp4" type="video/mp4"></video>

*Perte de surface accumulée depuis 10 Ma. Bleu clair : étirement. Tirets : position actuelle des structures du Pamir.*

Dans ce modèle, le Pamir avance de 200 à 230 km par rapport à l'Eurasie, et le Tarim de 160 km. Le Tien Shan se raccourcit d'environ 90 km à la longitude de 76°E, et le bassin tadjik d'environ 110 km à la latitude de 38°N. Au total, les zones déformées perdent 22 % de leur surface.

### Axes de la déformation

[![Déformation finie depuis 10 Ma](pamir_strain_finie.png)](pamir_strain_finie.png)

*Déformation accumulée depuis 10 Ma, sur la carte actuelle. Couleurs : variation de surface. Flèches noires : raccourcissement ; violettes : extension. La tache bleue vers 70°E, 36,5°N est un défaut du bord du réseau. Cliquer pour agrandir.*

GPlates calcule aussi la déformation (*strain*) en chaque point des réseaux. Elle se concentre sur le front nord du Pamir, près de la faille de Darvaz et au nord du Tarim. L'intérieur du Pamir se déforme peu : environ 7 % de raccourcissement, contre 20 % dans le Tien Shan et 30 % dans le bassin tadjik. Le raccourcissement est presque nord-sud dans le Tien Shan et presque est-ouest dans le bassin tadjik.

## Les rotations

<video controls muted loop playsinline preload="metadata" poster="/paleomagnetisme/videos/pamir_rotation.jpg" style="width:100%; max-width:800px"><source src="/paleomagnetisme/videos/pamir_rotation.mp4" type="video/mp4"></video>

*Rotation accumulée depuis 10 Ma. Bleu : sens antihoraire. Jaune à rouge : sens horaire.*

Les deux côtés du Pamir tournent en sens opposés. À l'ouest, les plis de l'est du bassin tadjik et le bord occidental du Pamir, de part et d'autre de la faille de Darvaz, tournent dans le sens antihoraire, de 25 à plus de 40°. À l'est, entre le Pamir et le Tarim, la rotation est horaire, de 10 à 30°. Elle est faible au centre du Pamir et dans le Tien Shan.

## Les vitesses, comparées aux mesures GPS

<video controls muted loop playsinline preload="metadata" poster="/paleomagnetisme/videos/pamir_vecteurs.jpg" style="width:100%; max-width:800px"><source src="/paleomagnetisme/videos/pamir_vecteurs.mp4" type="video/mp4"></video>

*Vitesses du modèle par rapport à l'Eurasie. Elles changent à 2 Ma, quand le modèle est ajusté au GPS.*

Le GPS mesure le mouvement actuel. Wang et al. (2024) ont réuni 547 vitesses GPS pour le Pamir et ses environs ; 462 de ces stations se trouvent dans le modèle.

[![Vitesses GPS et vitesses du modèle](pamir_gps_modele.png)](pamir_gps_modele.png)

*À gauche, vitesses GPS (bleu) et vitesses du modèle pour les 2 derniers Ma (rouge). À droite, leur différence. Pour rester lisible, la carte montre 149 stations. Cliquer pour agrandir.*

Construit sans le GPS, avec une vitesse constante pendant 10 Ma, le modèle en était déjà proche : l'écart médian était de 2,4 mm/an, alors que les vitesses dépassent 20 mm/an. Le Pamir avance donc aujourd'hui à peu près à sa vitesse moyenne des 10 derniers millions d'années.

J'ai ensuite ajusté les vitesses des blocs au GPS pour les 2 derniers millions d'années, avec la plus petite correction possible. L'écart médian descend à 1,5 mm/an. Les positions à 10 Ma restent celles du modèle de 2020 : la correction est compensée entre 10 et 2 Ma et déplace les blocs de 22 km au plus. Le raccourcissement et les rotations accumulés depuis 10 Ma ne changent presque pas.

| Zone | GPS (mm/an) | Modèle, moyenne sur 10 Ma | Modèle, 2 derniers Ma |
|---|---|---|---|
| Tarim | 18 N | 17 N, 1 O | 18 N, 1 O |
| Centre du Pamir | 20 N, 5 O | 23 N, 4 O | 20 N, 5 O |
| Tien Shan, 78-80°E | 10 N, 1 E | 7 N, 1 E | 8 N, 1 E |
| Tien Shan, 72-75°E | 4 N, 1 O | 6 N | 5 N |
| Pamir occidental, à l'est de la faille de Darvaz | 14 N, 10 O | 22 N, 4 O | 16 N, 7 O |
| Est du bassin tadjik, jusqu'à la faille de Darvaz | 5 N, 10 O | 9 N, 9 O | 6 N, 10 O |

*Vitesses médianes par zone. N : vers le nord ; E : vers l'est ; O : vers l'ouest.*

Le changement le plus fort concerne la transition entre le Pamir et la bordure orientale du bassin tadjik, que marque la faille sénestre de Darvaz (Wang et al., 2024). À l'est de cette faille, le mouvement récent du Pamir occidental est plus lent vers le nord et plus rapide vers l'ouest, vers le bassin tadjik, que sa moyenne sur 10 Ma. D'une zone à l'autre, la vitesse vers le nord diminue d'environ 10 mm/an d'après le GPS, de 13 mm/an dans le modèle moyen sur 10 Ma et de 9 à 10 mm/an après l'ajustement. Cette différence comprend le glissement sur la faille et la déformation de ses abords.

## La déformation actuelle, comparée au GPS

Le GPS permet de calculer directement le taux de déformation, sans passer par le modèle. En chaque point, la vitesse et ses variations sont ajustées sur les stations voisines, selon le principe de Shen et al. (2015). La résolution est d'environ 100 km. Pour que la comparaison soit juste, le même calcul est appliqué aux vitesses du modèle, aux mêmes stations.

[![Taux de déformation GPS et modèle](pamir_strain_gps_modele.png)](pamir_strain_gps_modele.png)

*Taux de déformation actuel. En haut, GPS ; en bas, modèle pour les 2 derniers Ma. Points : stations. En blanc : zones où les stations ne suffisent pas. Cliquer pour agrandir.*

| Zone | GPS | Modèle, moyenne sur 10 Ma | Modèle, 2 derniers Ma |
|---|---|---|---|
| Front nord du Pamir | 66 / 16 | 77 / 14 | 66 / 17 |
| Abords de la faille de Darvaz | 62 / 16 | 49 / 7 | 49 / 11 |
| Bassin tadjik | 40 / 13 | 38 / 0 | 39 / 8 |
| Intérieur du Pamir | 17 / 19 | 14 / 5 | 17 / 15 |
| Tien Shan, 73-76°E | 35 / 7 | 26 / 3 | 33 / 2 |
| Tien Shan, 77-81°E | 30 / 6 | 24 / 3 | 28 / 2 |

*Raccourcissement / extension, en milliardièmes par an (médianes par zone). 10 milliardièmes par an correspondent à 1 mm/an sur 100 km.*

Le modèle moyen sur 10 Ma, construit sans le GPS, donne déjà la bonne direction de raccourcissement, à 7° près (écart médian). Trois différences ressortent :

* L'intérieur du Pamir s'étire aujourd'hui d'est en ouest, ou plus exactement vers l'est-nord-est. Cette extension est bien plus forte que dans le modèle moyen sur 10 Ma.
* Près de la faille de Darvaz, le raccourcissement mesuré est plus fort que dans le modèle.
* Dans le Tien Shan, le GPS place la déformation la plus forte à l'intérieur de la chaîne, vers 77-78°E. Le modèle la répartit plus régulièrement.

## Limites

* Cette reconstruction n'a pas été publiée dans une revue.
* Seules les positions à 10 Ma et aujourd'hui sont définies. Le mouvement est supposé régulier de 10 à 2 Ma, puis de 2 Ma à aujourd'hui.
* L'âge de 2 Ma est un choix, et non une donnée géologique.
* Après l'ajustement, l'accord avec le GPS n'est plus un test indépendant du modèle.
* Les couleurs donnent la rotation de chaque maille de la grille. Au centre du bassin tadjik, elle est plus faible que celle des blocs du modèle (8 à 17° au lieu de 18 à 32°), car les réseaux répartissent la déformation entre les plis.
* La bande étroite de forte rotation au nord du Pamir traduit surtout un cisaillement, et non la rotation d'un bloc.
* Le GPS mesure quelques années, souvent entre deux séismes. Près d'une faille bloquée, il diffère normalement du mouvement à long terme.
* Les réseaux déformables sont continus : le glissement sur une faille y est réparti sur la largeur des mailles.
* Le taux de déformation GPS dépend du lissage choisi. Les directions changent peu, mais les valeurs varient, par exemple de 57 à 78 sur le front nord du Pamir. Elles sont les moins sûres dans le bassin tadjik.

## Articles sur le Pamir

* Aminov J., **Roperch P.**, Dupont-Nivet G., et al. (2023). Contractional deformation between extensional dome exhumation in Central Pamir at 17–15 Ma constrained by metamorphic and paleomagnetic data from the Bartang volcanic rocks, Tajikistan. *Tectonophysics*, 868, 230080. [doi:10.1016/j.tecto.2023.230080](https://doi.org/10.1016/j.tecto.2023.230080) · [HAL, texte intégral](https://hal.science/insu-04274606)
* Li L., Najman Y., Dupont‐Nivet G., …, **Roperch P.**, et al. (2022). Mesozoic–Cenozoic multistage tectonic evolution of the Pamir: Detrital fission‐track constraints from the Tajik Basin. *Basin Research*, 35, 530-550. [doi:10.1111/bre.12721](https://doi.org/10.1111/bre.12721) · [HAL, texte intégral](https://hal.science/insu-03811623)
* Blayney T., Dupont‐Nivet G., Najman Y., …, **Roperch P.**, et al. (2019). Tectonic Evolution of the Pamir Recorded in the Western Tarim Basin (China): Sedimentologic and Magnetostratigraphic Analyses of the Aertashi Section. *Tectonics*, 38, 492-515. [doi:10.1029/2018tc005146](https://doi.org/10.1029/2018tc005146) · [HAL, texte intégral](https://hal.science/insu-01983163)

## Données GPS

* Wang D., Zhao B., Li J., Metzger S., et al. (2024). Recent Block Kinematics and Fault Slip Rates in the Pamir, Central Asia, From an Integrated GNSS Velocity Field. *Tectonics*, 43, e2024TC008475. [doi:10.1029/2024TC008475](https://doi.org/10.1029/2024TC008475) · données : [doi:10.5281/zenodo.13870599](https://doi.org/10.5281/zenodo.13870599) (CC-BY 4.0)
* Shen Z.-K., Wang M., Zeng Y., Wang F. (2015). Optimal Interpolation of Spatially Discretized Geodetic Data. *Bulletin of the Seismological Society of America*, 105, 2117-2127. [doi:10.1785/0120140247](https://doi.org/10.1785/0120140247)
