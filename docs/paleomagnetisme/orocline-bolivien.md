# L'orocline bolivien : 45 millions d'années de déformation

Entre le Pérou et le Chili, la chaîne des Andes change de direction : c'est l'orocline bolivien. Le paléomagnétisme montre que cette courbure s'est accentuée au cours du temps : les roches du sud du Pérou ont tourné dans le sens antihoraire, celles du nord du Chili dans le sens horaire.

En 2008, avec César Arriagada, Constantino Mpodozis et Peter Cobbold, nous avions reconstitué la forme des Andes centrales à 15 et 45 millions d'années (Ma), en vue de dessus, en découpant la chaîne en 257 blocs et en combinant raccourcissements et rotations. J'ai repris ce travail en 2026 avec pyGPlates, un outil de reconstruction des plaques qui n'existait pas à l'époque.

## Le raccourcissement

<video controls muted loop playsinline preload="metadata" poster="/paleomagnetisme/videos/andes_raccourcissement.jpg" style="width:100%; max-width:700px"><source src="/paleomagnetisme/videos/andes_raccourcissement.mp4" type="video/mp4"></video>

*Raccourcissement accumulé depuis 45 Ma. La vue est fixe par rapport au manteau : l'Amérique du Sud avance vers l'ouest. Tirets : position actuelle des côtes. Rouge : zones de subduction.*

## Les rotations

<video controls muted loop playsinline preload="metadata" poster="/paleomagnetisme/videos/andes_rotation.jpg" style="width:100%; max-width:700px"><source src="/paleomagnetisme/videos/andes_rotation.mp4" type="video/mp4"></video>

*Rotation subie entre l'âge affiché et aujourd'hui, celle que mesure le paléomagnétisme dans des roches de cet âge. Bleu : sens antihoraire. Jaune à rouge : sens horaire. Les couleurs disparaissent donc à l'approche de l'actuel.*

## Ce que l'on voit

Depuis 45 Ma, dans ce modèle, la fosse avance beaucoup moins vers l'ouest près d'Arica, au centre de la courbure, qu'au nord et au sud. La différence avec le continent stable correspond au raccourcissement de la chaîne.

| Latitude | Avancée du continent stable | Avancée de la fosse |
|---|---|---|
| 8°S (nord du Pérou) | 715 km | 600 km |
| 19°S (Arica) | 700 km | 260 km |
| 30°S (Chili) | 665 km | 500 km |

## Limites

* Il s'agit d'une variante du modèle de 2008, qui n'a pas été publiée dans une revue. Les blocs s'y déforment, alors qu'ils étaient rigides en 2008.
* Seules les positions à 15 et 45 Ma sont calculées. Entre ces âges, le mouvement est une simple interpolation.
* Les distances du tableau dépendent du référentiel choisi : avec un autre modèle du manteau, le continent avance d'environ 1 170 km à la latitude d'Arica et la fosse de 770 km. Le retard de la fosse sur le continent, un peu plus de 400 km, change peu.
* Les Andes au nord et au sud de la zone colorée ne sont pas restaurées ; les raccords y sont approximatifs.

## Références

* Arriagada C., **Roperch P.**, Mpodozis C., Cobbold P. R. (2008). Paleogene building of the Bolivian Orocline: Tectonic restoration of the central Andes in 2‐D map view. *Tectonics*, 27. [doi:10.1029/2008tc002269](https://doi.org/10.1029/2008tc002269) · [HAL, texte intégral](https://hal.science/insu-00356242)
* Mouvements des plaques, côtes et limites de plaques : Zahirovic S. et al. (2022), *Geoscience Data Journal*, [doi:10.1002/gdj3.146](https://doi.org/10.1002/gdj3.146), données distribuées avec [GPlates](https://www.gplates.org/).

Voir aussi la [conférence sur le paléomagnétisme dans les Andes](andes-latinmag.md).
