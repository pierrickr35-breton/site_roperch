# Batteries

## Pourquoi des batteries ?

Le surplus d'électricité en France a un rythme très régulier : il apparaît surtout au printemps et en été, en milieu de journée quand le solaire produit le plus, et le week-end. Il disparaît le soir et la nuit. C'est exactement le cycle pour lequel les batteries sont faites : se charger vers midi, se décharger quelques heures plus tard. Leur rendement est bon (environ 85 % sur un cycle charge-décharge, contre 75 à 80 % pour une STEP et 25 à 40 % pour la chaîne électricité → hydrogène → électricité).

## Où en est-on fin 2026 ?

- **En France :** le parc de batteries raccordées au réseau atteignait environ 2,3 GW de puissance pour 3,3 GWh d'énergie stockable en septembre 2026 (Modo Energy), soit moins d'une heure et demie à pleine puissance en moyenne ; les nouveaux sites sont surtout prévus pour 2 heures. La plus grande installation, à Cernay-lès-Reims, fait 240 MW pour 480 MWh. La puissance a augmenté de 77 % en un an. Environ 14 GW de projets étaient en file d'attente de raccordement fin 2025. Ces batteries servent aujourd'hui surtout à stabiliser la fréquence du réseau, et encore peu à déplacer l'énergie de midi vers le soir.
- **En Allemagne :** environ 3,8 GW et 6,4 GWh de grandes batteries réseau en septembre 2026, auxquels s'ajoutent plus de 20 GWh de batteries domestiques associées aux panneaux solaires.
- **Les prix :** après des années de baisse, le prix des batteries de stockage stationnaire a augmenté en 2026, d'environ 23 % pour les racks de stockage (89 $/kWh) selon BloombergNEF, à cause d'une demande mondiale très forte. Les cellules LFP chinoises restent les moins chères, à 58 $/kWh en moyenne selon BloombergNEF.

## Que pourraient faire les batteries face à la modulation et à l'écrêtage ?

Les batteries font du stockage journalier : elles se chargent quand il y a trop d'électricité et se déchargent quelques heures plus tard. Pour ne rien perdre, il faudrait donc qu'elles puissent stocker toute l'électricité excédentaire du jour le plus chargé. La figure montre, jour par jour, l'électricité qui n'a pas été produite en 2025 et 2026 : modulation nucléaire et écrêtage solaire et éolien, estimés au pas de 15 minutes (voir les pages Modulation nucléaire et Surproduction en été).

![Excédent journalier et stockage](../img/batteries_journalier.png)

- **L'excédent journalier varie énormément.** Il est en moyenne d'environ 80 GWh par jour, mais avec des écarts très forts : de 35 à 50 GWh par jour en moyenne en hiver, plus de 100 GWh au printemps, et jusqu'à 452 GWh le samedi 4 octobre 2025 (tempête Amy : 17 GW d'éolien un week-end de faible consommation, nucléaire abaissé à 25 GW). La puissance excédentaire atteint 26 GW certains jours.
- **Le parc de batteries actuel est très loin du compte :** 3,3 GWh de stockage, à comparer à 80 GWh d'excédent un jour moyen et 450 GWh le jour maximum.
- **Un stockage dimensionné pour les jours extrêmes serait rarement plein.** Avec 100 GWh de stockage, il serait plein un jour sur trois et utilisé en moyenne à 63 %. Avec 200 GWh, il ne serait plein que 5 % des jours et utilisé à 39 %. Pour absorber le jour maximum (environ 450 GWh, soit plus de 130 fois le parc actuel), il ne serait jamais plein en dehors de ce jour et utilisé en moyenne à moins de 20 %.
- **Le problème est saisonnier.** Le même stockage qui déborde au printemps et en été reste en grande partie vide de novembre à février.

Ce que les batteries ne font pas : elles ne suppriment pas l'excédent, elles le déplacent dans la journée. Une batterie qui se décharge le soir n'est utile que si elle remplace quelque chose à ce moment-là : du gaz, des importations, ou une hausse de production nucléaire. Quand le nucléaire est déjà modulé jour et nuit, comme certains week-ends de printemps, il n'y a pas de place pour l'énergie restituée.

L'intérêt principal pour le nucléaire est ailleurs : en lissant l'excédent, les batteries réduisent les variations rapides de puissance des réacteurs, deux fois par jour. Ce sont justement ces variations répétées qui usent les équipements (voir la page Hydrogène et l'étude d'EDF de février 2026 sur le coût de la modulation).

## Combien coûte le stockage par batteries ?

En 2026, une grande installation de batteries raccordée au réseau en Europe coûte environ 120 à 200 € par kWh de capacité pour des batteries de 2 heures, tout compris : batteries, onduleurs, raccordement, génie civil et sécurité incendie. Les prix ont fortement baissé : selon l'enquête de BloombergNEF, le prix moyen d'un système clé en main a reculé de 31 % en 2025, à 177 $/kWh en Europe (73 $/kWh en Chine), et Ember retient 111 €/kWh pour ses calculs européens. Le coût réel dépend surtout du raccordement et de l'origine des équipements. C'est un peu moins pour des batteries de 4 heures, et plus pour les petites installations. **1 GWh de stockage coûte donc de l'ordre de 120 à 200 millions d'euros**, pour une durée de vie d'environ 15 ans.

- Le parc français actuel (3,3 GWh) représente environ 0,4 à 0,7 milliard d'euros.
- 100 GWh coûteraient de 12 à 20 milliards d'euros, et 450 GWh (pour absorber le jour maximum) de 55 à 90 milliards d'euros.
- Rapporté à l'électricité restituée sur 15 ans, en tenant compte du taux d'utilisation et d'un rendement de 85 %, le seul investissement revient à environ 40 à 65 €/MWh pour 100 GWh, mais à 140 à 245 €/MWh pour 450 GWh, sans compter les frais financiers ni l'entretien. Plus le stockage est grand, moins il est utilisé, et plus chaque MWh stocké coûte cher.

## Les technologies

**Comparatif stratégique des technologies de stockage (horizon 2025-2030)**

| Technologie | État industriel (fin 2026) | Usage principal | Avantages clés | Limites pour le réseau |
|---|---|---|---|---|
| **NMC** (nickel-manganèse-cobalt) | **Standard mondial** | Véhicules hautes performances (Tesla, Renault) | Densité énergétique record (~250 Wh/kg) | Coût élevé, dépendance au cobalt et au lithium, risque d'incendie |
| **LFP** (lithium-fer-phosphate) | **Maturité totale** | Stockage stationnaire et véhicules urbains | Sécurité maximale, coût réduit, longue durée de vie | Densité plus faible, dépendance au lithium (Chine) |
| **Sodium-ion** (ex. : Tiamat, CATL, BYD) | **Début de production en série en Chine** ; gigafactory de Tiamat à Amiens suspendue en 2026 | Stockage stationnaire et petites mobilités | **Ni lithium ni cobalt**, recharge ultra-rapide (< 10 min) | Plus lourde que le NMC, technologie encore émergente |
| **Tout-solide** (ex. : Blue Solutions, Saft) | **Pilotes industriels** (Bretagne, Bordeaux) ; Blue Solutions en difficulté en 2026 | Véhicules du futur et stockage sécurisé | Sécurité absolue (pas de liquide inflammable), autonomie +40 % | Coût de fabrication élevé, déploiement massif prévu vers 2029 au mieux |

Précisions sur la situation fin 2026 :

- **LFP (lithium-fer-phosphate) :** c'est aujourd'hui la technologie dominante pour le stockage stationnaire et elle équipe une part croissante des voitures électriques, surtout en Chine. Elle est presque entièrement fabriquée en Chine.
- **Sodium-ion :** le projet de gigafactory de Tiamat près d'Amiens a été suspendu en 2026 faute de financement ; l'entreprise continue de faire fabriquer ses cellules en Asie. Les fabricants chinois, CATL notamment, annoncent le passage à la production en série. BYD propose depuis 2024 un conteneur de stockage réseau au sodium-ion (MC Cube-SIB, 2,3 MWh par conteneur de 20 pieds, contre environ 5 MWh en LFP) et construit une usine prévue pour 30 GWh par an vers 2027. Le sodium est moins dense que le lithium, mais cela compte peu pour du stockage fixe ; il évite le lithium et supporte mieux le froid.
- **Tout-solide :** Blue Solutions (groupe Bolloré) est en difficulté. En septembre 2026, le groupe a annoncé l'arrêt de la production des bus électriques Bluebus à Ergué-Gabéric (Finistère), qui utilisaient ses batteries, et 41 suppressions de postes chez Blue Solutions, "directement impactée par les profondes difficultés des secteurs de la batterie et de l'automobile en Europe". L'entreprise poursuit sa batterie solide de 4e génération, mais cherche un partenaire investisseur pour l'industrialiser : la gigafactory annoncée dans le Grand Est n'a pas de calendrier ferme. Saft (TotalEnergies) a lancé en 2026 des lignes de batteries tout-solide à Bordeaux.

### Le sodium-ion sera-t-il moins cher que le LFP ?

En 2026, CATL et BYD ont nettement accéléré. CATL a présenté en juin son système de stockage TENER Sodium : plus de 30 MWh par installation, 15 000 cycles annoncés (25 à 30 ans de service) et plus de 92 % de la capacité conservée à −20 °C, selon le fabricant. Les premières livraisons ont commencé en Chine, avec un objectif d'environ 1 GWh fin 2026 et des livraisons à l'étranger à partir de 2027. Les commandes se multiplient : 60 GWh sur trois ans en Chine, et des accords de plusieurs GWh en Europe, encore à l'état de protocoles ou de projets.

Mais le sodium-ion n'est **pas encore moins cher** que le LFP. Selon l'enquête de BloombergNEF de décembre 2026, une cellule sodium-ion coûte en moyenne 80 $/kWh en Chine, contre 58 $/kWh pour une cellule LFP. Dans un appel d'offres chinois de l'automne 2026 (Renqiu, Hebei), les systèmes sodium-ion ont été proposés à environ 1,03 yuan/Wh, presque le double du LFP (0,53 yuan/Wh). Les chiffres de 20 $/kWh qui circulent sur internet sont des objectifs, pas des prix constatés.

Tout dépend du prix du lithium. Le sodium-ion utilise des matériaux abondants (sodium, fer, manganèse) ; il devient compétitif quand le lithium est cher. Or le carbonate de lithium, monté vers 200 000 yuans par tonne au printemps 2026, est retombé autour de 85 000 yuans à la fin de l'année, en dessous du seuil de rentabilité du sodium (de l'ordre de 150 000 yuans par tonne selon les analystes). Le croisement des coûts est maintenant attendu vers 2027-2029. À terme, sa longue durée de vie annoncée, sa tenue au froid et sa meilleure sécurité incendie en font la technologie la plus prometteuse pour le stockage fixe, et un moyen de réduire la dépendance au lithium. Mais il ne fera pas baisser le coût du stockage en Europe avant quelques années.

## Et l'industrie européenne ?

L'Europe a voulu créer sa propre industrie de cellules pour ne pas dépendre de la Chine. Fin 2026, le bilan est difficile :

- **Northvolt (Suède)**, le grand espoir européen, a fait faillite en mars 2025, faute de réussir sa montée en cadence (beaucoup de rebuts, machines pas au point). L'américain Lyten a racheté l'usine de Skellefteå en février 2026 et veut la redémarrer ligne par ligne, en orientant la production vers le stockage stationnaire.
- **ACC** (Stellantis, Mercedes, TotalEnergies/Saft) a abandonné en février 2026 ses usines prévues en Allemagne (Kaiserslautern) et en Italie (Termoli). Son usine de Billy-Berclau/Douvrin (Pas-de-Calais) monte en revanche en cadence : 5 millions de cellules produites fin 2026, deuxième bloc prévu en 2027.
- **Verkor** a inauguré son usine de Dunkerque (16 GWh) en décembre 2025, mais Renault, actionnaire et client, lui a demandé en juin 2026 de « redresser sa trajectoire » face aux retards et aux coûts.
- **Tiamat** (sodium-ion, Amiens) et **Blue Solutions** (tout-solide, Bolloré) ont suspendu ou réduit leurs projets en 2026.

Pendant ce temps, les cellules LFP les moins chères viennent de fabricants chinois, souvent installés en Europe : Renault achète ses cellules LFP à CATL (Hongrie) et LG (Pologne), et Stellantis construit avec CATL une usine LFP à Saragosse (Espagne). Pour le stockage stationnaire, qui utilise surtout du LFP, la dépendance à l'Asie, et surtout à la Chine, reste très forte.

---

*Données : RTE eCO2mix (2025 définitives, 2026 consolidées et temps réel). Excédent journalier = somme sur la journée de la modulation nucléaire (par rapport au maximum sur 3 jours) et de l'écrêtage solaire et éolien estimés . Sources : Modo Energy (parc français, 2,3 GW et 3,3 GWh en septembre 2026 ; parc allemand, troisième trimestre 2026), BloombergNEF (prix des batteries, décembre 2026, dont sodium-ion), CATL (TENER Sodium, juin 2026), appel d'offres de Renqiu (2026), estimations de coûts installés en Europe publiées par des bureaux d'études et sites spécialisés (2026), presse spécialisée pour Tiamat, Blue Solutions, Saft, Northvolt/Lyten, ACC et Verkor.*
