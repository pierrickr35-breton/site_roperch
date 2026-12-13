# Surproduction en été

## L'effacement de la production ou l'écrêtage consiste à ne pas injecter sur le réseau toute l'électricité produite

![](../img/surproduction-en-ete_01.jpg)

Cette figure illustre le phénomène d'effacement de la production. La courbe en vert est un exemple de courbe théorique avec le maximum de production, qui est aussi une fonction de l'ensoleillement, et la courbe en rouge correspond à la courbe de la puissance réelle injectée sur le réseau. La différence entre les deux courbes permet de visualiser le phénomène de limitation de la production ou énergie perdue car la production de l'ensemble des moyens de production était supérieure à la demande.

## Exemple de perturbation

![](../img/surproduction-en-ete_02.jpg)

Il est fréquent de voir une réduction de l’exportation d’électricité en milieu de journée. Cette baisse de la demande extérieure liée à une très forte production d'énergie solaire dans les pays voisins s'ajoute à une offre non négligeable en photovoltaïque en France. EDF est alors obligé de réduire la production de ses centrales nucléaires, mais aussi de rejeter une partie significative de la production d’électricité d’origine renouvelable, notamment photovoltaïque pour répondre rapidement à la chute de la demande extérieure. Le samedi 24 mai, on peut voir une forte chute de puissance passant de ~13000 MW à 11h30 à moins de 10000 entre 11h30 et 15h30. Vers 13h on aurait eu plus de 16000 MW sans écrétage. Alors qu'en début de nuit, les centrales nucléaires apportaient plus de 35000 MW, celle-ci a été réduite à moins de 24000 MW en milieu de journée. (voir site [RTE Eco2Mix](https://www.rte-france.com/donnees-publications/eco2mix-donnees-temps-reel/production-electricite-par-filiere#))

## Autre exemple de modulation du nucléaire en fonction du photovoltaique et des échanges avec l'Allemagne et la Belgique.

![](../img/surproduction-en-ete_03.jpg)

Dans cet autre exemple des 27 au 30 Juin, on peut voir qu'une partie de la production solaire les 28 et 29 Juin a été rejetée car la courbe de production qui aurait du être proche de celle du 30 juin. Dans les échanges avec l'Allemagne et la Belgique, on voit que la France importe de l'électricité dans la journée lors de notre maximum de production solaire.

## Visualisation de mars à septembre de l'écrêtage du photovoltaïque dû à la surproduction en été

Ces figures présentent les données de la France et de l'Allemagne limitées aux heures de 8 h à 20 h et aux mois de mars à septembre, pour 2025 puis pour 2026. En Allemagne, on observe clairement l'effet des périodes très ensoleillées sur plusieurs journées consécutives, avec un pic de production photovoltaïque généralement entre 12 h et 15 h. En France, ce n'est pas toujours le cas : le maximum de production n'apparaît pas toujours entre 12 h et 15 h, car la surproduction d'électricité oblige à déconnecter une partie, parfois significative, de la production afin de ne pas l'injecter sur le réseau.

Attention : la production solaire française dépasse maintenant 20 GW aux heures de pointe. L'échelle de couleurs de la France va donc de 0 à 25 GW (au lieu de 0 à 20 GW auparavant), la même pour les deux années ; celle de l'Allemagne va de 0 à 60 GW.

![Mars à septembre 2025](../img/solarzoom_FR_DE_2025.jpg)

![Mars à septembre 2026](../img/solarzoom_FR_DE_2026.jpg)

## Combien d'électricité est écrêtée en France ?

L'écrêtage n'est pas publié directement : il faut l'estimer à partir des données de production éCO2mix de RTE au pas de 15 minutes. Trois estimations sont faites d'avril à septembre :

- **la modulation du nucléaire** : à chaque instant, l'écart entre la production et le maximum observé sur les trois jours qui l'entourent (voir la page Modulation nucléaire) ;
- **l'écrêtage du solaire** : entre 9 h et 12 h, une production qui baisse alors qu'elle devrait augmenter est attribuée à l'écrêtage ; la courbe est alors reconstruite en prolongeant la montée, jusqu'à ce que la production réelle la rejoigne dans l'après-midi ;
- **l'écrêtage de l'éolien** : la production entre 8 h et 18 h est comparée à une droite joignant les valeurs de 8 h et de 18 h. Cette estimation est la moins fiable, car le vent varie naturellement au cours de la journée.

La figure du haut montre l'énergie non produite chaque mois, celle du bas la production de chaque filière.

![Écrêtage et production, avril à septembre 2025 et 2026](../img/ecretage_mensuel_2025_2026.png)

D'avril à septembre, la production solaire est passée de 22,1 TWh en 2025 à 27,5 TWh en 2026 (+25 %). L'écrêtage solaire estimé a augmenté de 0,50 à 0,69 TWh, mais il reste du même ordre en proportion : 2,3 % puis 2,5 % de la production. Avril 2026 se distingue (0,24 TWh écrêtés, contre 0,07 TWh en avril 2025) : la production solaire y a progressé de 28 % alors que la consommation de printemps reste modérée.

Dans le même temps, la modulation du nucléaire a diminué, de 18,5 à 14,5 TWh. Le surplus solaire de 2026 a surtout été absorbé par les exportations, plus fortes au printemps, et, en fin d'été, par un parc nucléaire moins disponible (voir la page Modulation nucléaire).

## Un exemple : avril 2025 et avril 2026

Ces figures empilent, au pas de 15 minutes, la puissance non produite par le nucléaire (rouge), le solaire (bleu) et l'éolien (vert). Les pics correspondent aux milieux de journée, surtout les week-ends.

![Avril 2025](../img/ecretage_2025-04.png)

![Avril 2026](../img/ecretage_2026-04.png)

## Et en Allemagne ?

Le site Energy-Charts (Fraunhofer ISE) publie, pour l'Allemagne, un « potentiel d'injection » du solaire, calculé à partir des projections des gestionnaires de réseau : c'est ce qui aurait pu être injecté sans limitation. La différence avec l'injection réelle donne une estimation de l'écrêtage solaire allemand.

![Écrêtage solaire en Allemagne](../img/ecretage_solaire_DE.png)

D'avril à septembre, l'Allemagne a écrêté environ 3 à 4 TWh de solaire en 2025 et 4,4 à 4,8 TWh en 2026, soit environ 7 % de son potentiel, avec des pointes instantanées jusqu'à 17 GW en mai 2026. En proportion, l'écrêtage allemand reste donc plus élevé que l'écrêtage français estimé ici (environ 2,5 %), mais les deux méthodes sont différentes et ces chiffres ne sont que des ordres de grandeur.

*Données : éCO2mix (RTE), 2025 définitives, 2026 consolidées jusqu'en août et provisoires ensuite ; Energy-Charts (Fraunhofer ISE) pour l'Allemagne.*
