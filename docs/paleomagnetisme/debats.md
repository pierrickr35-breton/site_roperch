# Débats et commentaires

Cette rubrique rassemble des réflexions sur des questions de méthode en paléomagnétisme, sur lesquelles mon expérience m'a conduit à prendre position.

## L'importance du site en paléomagnétisme

### Qu'est-ce qu'un site ?

En paléomagnétisme, le **site** est l'unité de base. C'est un ensemble d'échantillons qui ont enregistré le même champ magnétique au même moment : une coulée de lave, un dyke, un niveau de cendres, ou quelques mètres d'une série sédimentaire. On y prélève en général de 7 à 12 carottes, orientées indépendamment les unes des autres.

La direction moyenne du site et son intervalle de confiance (α95, paramètre de précision k) sont la brique élémentaire de toute étude : c'est à partir des directions de site que l'on calcule des pôles géomagnétiques virtuels, puis un pôle paléomagnétique, une rotation tectonique ou une courbe de variation séculaire.

Prélever plusieurs échantillons par site n'est pas une habitude héritée du passé. C'est ce qui permet de **contrôler** la qualité de la mesure. Une erreur d'orientation sur le terrain (une flèche inversée, une erreur de lecture d'azimut), une aimantation induite par la foudre, une brèche volcanique dont les blocs ont des directions aléatoires, une aimantation chimique créée au laboratoire pendant les chauffages : ces erreurs n'ont rien d'aléatoire. Elles ne disparaissent pas en faisant la moyenne d'un grand nombre de sites. On ne peut les reconnaître, puis les écarter, que si l'on dispose de plusieurs échantillons du même site.

### Un échantillon par site ?

En 2022, Gerritsen, Vaes et van Hinsbergen ont proposé de modifier cette stratégie d'échantillonnage : prélever un grand nombre de sites, avec un seul échantillon par site, et renoncer aux filtres de qualité habituels, l'exclusion des données non fiables reposant alors sur le seul jugement de l'expert. Leur argument repose sur la réanalyse de quatre jeux de données publiés : laves de Turquie, de Mongolie, du graben d'Oslo et de la province volcanique d'Erebus en Antarctique.

Cette proposition m'a paru contestable et j'ai soumis en mai 2022 un commentaire à la revue *Geochemistry, Geophysics, Geosystems* (G3). Il n'a pas été accepté pour publication : en août 2022, l'éditeur l'a rejeté en s'appuyant sur la réponse des auteurs et sur un rapport de relecture. Voici les principaux arguments du commentaire.

**Les données ont été interprétées sans le regard de l'expert.** Les auteurs ont délibérément conservé des directions qu'un paléomagnéticien expérimenté écarterait immédiatement. Le résultat est un nombre élevé de sites très dispersés, absents des publications d'origine. Le cas de l'Antarctique est frappant : les directions de site publiées par Asefaw et al. (2021) sont très bien définies, alors que les mêmes données, reprises sans examen critique, donnent des cercles de confiance très larges (figure ci-dessous). L'écart vient surtout d'aimantations chimiques acquises au laboratoire pendant les expériences de paléointensité, qui n'ont pas été reconnues.

<figure markdown>
![Directions moyennes par site en Antarctique](img/debat_antarctique_sites.png)
<figcaption>Directions moyennes par site des laves de la province volcanique d'Erebus (Antarctique), en projection de Lambert. À gauche, les directions publiées par Asefaw et al. (2021). À droite, les directions recalculées à partir des données individuelles utilisées par Gerritsen et al. (2022), en conservant toutes les directions aberrantes. Symboles pleins et cercles bleus : hémisphère inférieur ; symboles vides et cercles rouges : hémisphère supérieur.</figcaption>
</figure>

**Une faible valeur de k n'a pas toujours le même sens.** Un site peut être dispersé parce qu'un seul échantillon a été mal orienté : on écarte alors cet échantillon et la direction du site reste valable. Il peut aussi l'être parce que la roche est une brèche, ou parce que l'aimantation est portée par des grains multidomaines, comme souvent dans les roches intrusives : c'est alors le site entier qu'il faut rejeter. Seuls plusieurs échantillons par site permettent de faire la différence. Des laves non altérées, bien échantillonnées et bien désaimantées donnent presque toujours des directions de site très groupées, comme en Antarctique.

**Les simulations ne testent pas la bonne question.** La dispersion due à la variation séculaire, d'un site à l'autre, est beaucoup plus grande que la dispersion à l'intérieur d'un site bien défini. Quand les sites ont des valeurs de k supérieures à 100, la direction d'un seul échantillon diffère de moins de 1° de la moyenne du site. Tirer au hasard un échantillon par site dans des données de bonne qualité ne montre donc pas qu'un seul échantillon suffit : cela montre seulement que les bons sites sont bien groupés.

**Le vrai problème est ailleurs : le suréchantillonnage d'une même direction.** Pour moyenner la variation séculaire, il faut des enregistrements indépendants du champ. Or plusieurs coulées successives peuvent s'être mises en place en quelques années (l'exemple classique est celui de Steens Mountain, en Oregon), et une même unité volcanique (une grande coulée ou une ignimbrite) peut s'étendre sur des dizaines de kilomètres. Dans les jeux de données de Turquie et de Mongolie, plusieurs sites proches échantillonnent probablement la même unité. Une direction bien définie à chaque site est justement ce qui permet de reconnaître ces cas. Avec un seul échantillon par site, on ne le peut plus.

### Sur le terrain

Le temps passé sur le terrain se répartit rarement comme les simulations le supposent. La difficulté n'est pas de prélever 7 ou 12 carottes sur un site, mais de trouver un bon site. Au cours de quarante ans de travail dans les Andes, de l'Équateur à la Terre de Feu, au Tibet, en Birmanie ou en Polynésie, j'ai rarement eu à choisir entre de nombreux affleurements favorables. Quand un bon site est trouvé, il vaut mieux bien l'échantillonner. Les simulations proposées par Sapienza et al. (2023), qui supposent que l'on peut multiplier les sites à volonté, se heurtent ici à la réalité du terrain.

Le temps gagné serait mieux employé à reconnaître les unités volcaniques sur le terrain, pour éviter de prélever plusieurs sites dans la même coulée, et à mieux contraindre la géologie structurale : les incertitudes sur les corrections de pendage sont une source importante de dispersion.

Dans les sédiments, l'objectif est différent. Un site doit couvrir une épaisseur de plusieurs mètres de la série, et non dix échantillons pris dans une même couche de 5 cm. Il s'agit alors de moyenner les nombreuses sources de dispersion propres aux roches sédimentaires. Cette façon de faire moyenne bien sûr aussi en partie la variation séculaire, mais c'est de toute façon l'objectif de toutes les études paléomagnétiques à visée tectonique.

### Depuis 2022

Sapienza et al. (2023) ont généralisé, par des simulations, l'idée qu'à effort égal il vaut mieux multiplier les sites que les échantillons par site. Les simulations supposent toutefois une dispersion aléatoire à l'intérieur des sites. Les erreurs réelles sont structurées (orientation, foudre, lithologie, corrections tectoniques, sites non indépendants) et ne se compensent pas en moyenne.

Le commentaire de 2022 détaille ces erreurs, site par site, dans les jeux de données utilisés par Gerritsen et al. (2022) :

[Télécharger le commentaire de 2022 (PDF, 3,8 Mo, en anglais)](/paleomagnetisme/articles/Roperch_2022_Comment_Gerritsen.pdf){ download }

### Les critiques de mon commentaire

Pour être complet, voici un résumé des critiques adressées à **mon commentaire** (et non à l'article de Gerritsen et al.) lors de son évaluation par G3 : la réponse de Gerritsen, Vaes et van Hinsbergen, et le rapport du relecteur chargé d'évaluer le commentaire.

* **Le regard de l'expert.** Les auteurs comme le relecteur estiment que le commentaire a mal lu l'article : Gerritsen et al. ne disent pas que l'expertise est inutile, ils concluent au contraire que l'exclusion des directions non fiables repose sur le jugement de l'expert, et non sur des filtres statistiques. Les directions erronées avaient été conservées volontairement, pour tester si ces filtres les éliminent.
* **Des exemples plutôt qu'une démonstration.** Les exemples d'erreurs détaillés dans le commentaire illustrent le travail de l'expert, mais ne montrent pas, selon eux, en quoi plusieurs échantillons par site seraient nécessaires pour obtenir un pôle paléomagnétique précis. Les auteurs maintiennent que, pour un pôle, multiplier les sites l'emporte, même lorsque des directions erronées sont incluses (figure 9 de leur article), parce que la dispersion entre sites, due à la variation séculaire, dépasse largement la dispersion à l'intérieur des sites.
* **Des recommandations non quantifiées.** Le relecteur reproche surtout l'absence de justification quantitative des chiffres avancés (au moins 7 échantillons par site, 30 à 50 sites par pôle), et un texte trop qualitatif. Il reconnaît cependant que plusieurs échantillons par site aident à repérer les erreurs humaines, comme les erreurs d'orientation, et que certaines lithologies justifient d'en prélever plusieurs. Certains points du commentaire, comme les corrections structurales, lui paraissent sans lien direct avec le nombre d'échantillons par site.
* **Les objectifs de l'étude.** Les auteurs rappellent que leurs recommandations ne visent que la détermination des pôles paléomagnétiques, et que d'autres objectifs (variation séculaire, rythme des éruptions) ou le manque de sites disponibles peuvent justifier plusieurs échantillons par site.

Avec le recul, mon commentaire s'était sans doute trop concentré sur la critique des analyses des quatre exemples choisis par Gerritsen et al. (2022). Pour moi, les erreurs relevées dans ces jeux de données montraient la nécessité de prélever plusieurs échantillons par site. Cela suffisait à invalider la principale conclusion de l'article : avec un seul échantillon par site, on perd la possibilité de reconnaître les erreurs. Le commentaire aurait dû montrer aussi, de façon quantitative, ce qu'apporte le prélèvement de plusieurs échantillons par site.

### En résumé

* Une direction de site bien définie reste la brique élémentaire du paléomagnétisme.
* Sept échantillons par site constituent probablement un minimum pour la plupart des études ; les études de variation séculaire à haute résolution et la datation archéomagnétique en demandent souvent davantage. Ce chiffre est sans doute empirique, mais il découle d'une expérience acquise au cours d'une quarantaine d'années d'échantillonnage : souvent, les sites de 4 ou 5 échantillons ne permettaient pas une bonne détermination de l'aimantation caractéristique, la composante primaire n'étant parfois bien définie que dans 2 ou 3 échantillons.
* Les échantillons aberrants doivent être identifiés et écartés, ce qui suppose plusieurs échantillons par site.
* Pour un pôle paléomagnétique précis, 30 à 50 sites suffisent probablement, à condition qu'ils soient de véritables enregistrements indépendants du champ et que les corrections tectoniques soient bien documentées.

### Pour conclure

L'échantillonnage est la phase la plus importante d'une étude paléomagnétique, et souvent la plus difficile. Une mission de terrain coûte cher. L'accès aux affleurements est parfois difficile et demande des efforts physiques importants. Les sites où la lithologie se prête bien à l'enregistrement du champ (des argilites plutôt que des grès, par exemple) sont souvent peu nombreux. Aucun traitement statistique ne rattrape ensuite un échantillonnage mal conçu.

Le risque est donc que l'article de Gerritsen et al. (2022) incite de jeunes chercheurs, encore peu expérimentés, à se contenter d'un échantillonnage limité. Il est tellement plus facile d'annoncer 70 sites avec seulement 70 échantillons !

### Références

* Asefaw H., Tauxe L., Koppers A.A.P., Staudigel H. (2021). Four-dimensional paleomagnetic dataset: Plio-Pleistocene paleodirection and paleointensity results from the Erebus Volcanic Province, Antarctica. *Journal of Geophysical Research: Solid Earth*, 126, e2020JB020834. [doi:10.1029/2020JB020834](https://doi.org/10.1029/2020JB020834)
* Gerritsen D., Vaes B., van Hinsbergen D.J.J. (2022). Influence of data filters on the position and precision of paleomagnetic poles: what is the optimal sampling strategy? *Geochemistry, Geophysics, Geosystems*, 23. [doi:10.1029/2021GC010269](https://doi.org/10.1029/2021GC010269)
* Mankinen E.A., Prévot M., Grommé C.S., Coe R.S. (1985). The Steens Mountain (Oregon) geomagnetic polarity transition. 1. Directional history, duration of episodes, and rock magnetism. *Journal of Geophysical Research*, 90, 10393-10416.
* Roperch P., Chauvin A., Lara L.E., Moreno H. (2015). Secular variation of the Earth's magnetic field and application to paleomagnetic dating of historical lava flows in Chile. *Physics of the Earth and Planetary Interiors*, 242, 65-78. [doi:10.1016/j.pepi.2015.03.005](https://doi.org/10.1016/j.pepi.2015.03.005)
* Sapienza F., Gallo L.C., Zhang Y., Vaes B., Domeier M., Swanson-Hysell N.L. (2023). Quantitative analysis of paleomagnetic sampling strategies. *Journal of Geophysical Research: Solid Earth*. [doi:10.1029/2023JB027211](https://doi.org/10.1029/2023JB027211)
