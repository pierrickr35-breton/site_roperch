# El Niño 2026 au large du Pérou et du Chili : comparaison avec 1982 et 1997

*Compte rendu, décembre 2026. Température de surface de la mer OISST v2.1 (NOAA), mensuelle, maille de 0,25°.*

## 1. La question

L'année 2026 voit se développer un El Niño marqué le long des côtes du Pérou et de l'Équateur. Les deux grands El Niño de référence sont ceux de 1982-83 et de 1997-98. Comment 2026 se compare-t-il à eux à la même saison ?

On regarde l'anomalie de température de la mer entre 10°N et 30°S, de la côte jusqu'à environ 100°W, en mai, août et novembre. La normale de référence est 1991-2020. L'indice suivi est la zone **Niño 1+2** (0-10°S, 90-80°W), la plus proche des côtes sud-américaines.

---

## 2. Les anomalies de la mer

**Anomalie moyenne dans la zone Niño 1+2 :**

| | Mai | Août | Novembre |
|---|---|---|---|
| 1982 | −0,6 °C | +0,9 °C | +2,8 °C |
| 1997 | +1,9 °C | +3,7 °C | +3,7 °C |
| 2026 | +1,9 °C | **+4,1 °C** | **+5,7 °C** |

**Anomalie la plus forte sur la carte :**

| | Mai | Août | Novembre |
|---|---|---|---|
| 1982 | +1,7 °C | +2,2 °C | +4,4 °C |
| 1997 | +4,0 °C | +5,3 °C | +5,5 °C |
| 2026 | +3,9 °C | +5,9 °C | **+8,5 °C** |

**Ce qu'on en retient :**

- **En mai, 2026 démarre comme 1997**, avec une mer déjà nettement plus chaude que la normale le long de la côte. En 1982, l'anomalie n'apparaît qu'en fin d'hiver austral.
- **À partir d'août, 2026 dépasse 1997.** En novembre, l'anomalie de la zone Niño 1+2 atteint +5,7 °C, contre +3,7 °C en 1997 et +2,8 °C en 1982.
- **L'anomalie est collée à la côte** du Pérou et de l'Équateur, ce qui est caractéristique d'un El Niño « côtier » ou « de l'est ».
- **Une oscillation naturelle de cette taille**, en quelques mois, dépasse largement le réchauffement de fond d'une décennie. C'est un ordre de grandeur utile pour situer le réchauffement climatique, qui est d'environ 0,25 °C par décennie au niveau mondial.

![Anomalie de la température de la mer en mai, août et novembre 2026, par rapport à 1991-2020](img/anomalie_sst_perou_chili_2026.png)

![Même chose pour 1997](img/anomalie_sst_perou_chili_1997.png)

![Même chose pour 1982](img/anomalie_sst_perou_chili_1982.png)

---

## 3. Limites

- On ne compare que trois mois. Les El Niño de 1982-83 et de 1997-98 ont culminé plus tard, en décembre-janvier, et celui de 1982-83 est resté fort près de la côte jusqu'au milieu de 1983. Le maximum de 2026 n'est peut-être pas encore atteint.
- La normale 1991-2020 est un peu plus chaude que celle des années 1980, ce qui réduit légèrement les anomalies de 1982 par rapport à une normale de l'époque. L'effet est faible dans cette région, où la mer s'est peu réchauffée.
- La température de la mer ne dit pas tout des effets d'El Niño. Les pluies sur la côte du Pérou, qui font les dégâts, n'ont pas été analysées ici.

## 4. Données et scripts

| Analyse | Script | Données |
|---|---|---|
| Téléchargement | `get_oisst_pacifique.py` | OISST v2.1 mensuel et normale 1991-2020 (NOAA PSL, OPeNDAP) |
| Anomalies | `anomalies.py` | Idem |
| Cartes | `carte_anom_sst.sh` | Idem |

Les scripts se trouvent dans `Climat2/NCEP/oisst_pacifique`.
