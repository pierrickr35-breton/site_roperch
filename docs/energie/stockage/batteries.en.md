# Batteries

## Why batteries?

The electricity surplus in France has a very regular rhythm: it appears mainly in spring and summer, in the middle of the day when solar produces the most, and at weekends. It disappears in the evening and at night. This is exactly the cycle batteries are made for: charging around noon, discharging a few hours later. Their efficiency is good (about 85% over a charge-discharge cycle, against 75 to 80% for pumped storage and 25 to 40% for the electricity → hydrogen → electricity chain).

## Where do things stand at the end of 2026?

- **In France:** the fleet of grid-connected batteries reached about 2.3 GW of power for 3.3 GWh of storable energy in September 2026 (Modo Energy), i.e. less than an hour and a half at full power on average; new sites are mostly planned for 2 hours. The largest installation, at Cernay-lès-Reims, is 240 MW for 480 MWh. Power increased by 77% in one year. About 14 GW of projects were in the grid connection queue at the end of 2025. These batteries are used today mainly to stabilize grid frequency, and still little to shift energy from noon to the evening.
- **In Germany:** about 3.8 GW and 6.4 GWh of large grid batteries in September 2026, plus more than 20 GWh of home batteries combined with solar panels.
- **Prices:** after years of decline, the price of stationary storage batteries rose in 2026, by about 23% for storage racks ($89/kWh) according to BloombergNEF, because of very strong global demand. Chinese LFP cells remain the cheapest, at $58/kWh on average according to BloombergNEF.

## What could batteries do about load-following and curtailment?

Batteries provide daily storage: they charge when there is too much electricity and discharge a few hours later. To lose nothing, they would therefore need to store all the surplus electricity of the busiest day. The figure shows, day by day, the electricity that was not produced in 2025 and 2026: nuclear load-following and solar and wind curtailment, estimated at 15-minute intervals (see the Nuclear load-following and Summer overproduction pages).

![Daily surplus and storage](../img/batteries_journalier.png)

- **The daily surplus varies enormously.** It averages about 80 GWh per day, but with very large differences: 35 to 50 GWh per day on average in winter, more than 100 GWh in spring, and up to 452 GWh on Saturday 4 October 2025 (storm Amy: 17 GW of wind on a low-consumption weekend, nuclear lowered to 25 GW). Surplus power reaches 26 GW on some days.
- **The current battery fleet is very far from enough:** 3.3 GWh of storage, compared with 80 GWh of surplus on an average day and 450 GWh on the maximum day.
- **Storage sized for extreme days would rarely be full.** With 100 GWh of storage, it would be full one day in three and used on average at 63%. With 200 GWh, it would be full only 5% of days and used at 39%. To absorb the maximum day (about 450 GWh, more than 130 times the current fleet), it would never be full except on that day and would be used on average at less than 20%.
- **The problem is seasonal.** The same storage that overflows in spring and summer remains largely empty from November to February.

What batteries do not do: they do not eliminate the surplus, they shift it within the day. A battery discharging in the evening is only useful if it replaces something at that time: gas, imports, or an increase in nuclear output. When nuclear is already following load day and night, as on some spring weekends, there is no room for the energy returned.

The main benefit for nuclear lies elsewhere: by smoothing the surplus, batteries reduce the rapid power variations of the reactors, twice a day. It is precisely these repeated variations that wear out equipment (see the Hydrogen page and EDF's February 2026 study on the cost of load-following).

## How much does battery storage cost?

In 2026, a large grid-connected battery installation in Europe costs about €120 to 200 per kWh of capacity for 2-hour batteries, all included: batteries, inverters, grid connection, civil works and fire safety. Prices have fallen sharply: according to the BloombergNEF survey, the average price of a turnkey system dropped by 31% in 2025, to $177/kWh in Europe ($73/kWh in China), and Ember uses €111/kWh in its European calculations. The actual cost depends mainly on the grid connection and on where the equipment comes from. It is somewhat less for 4-hour batteries, and more for small installations. **1 GWh of storage therefore costs on the order of €120 to 200 million**, for a lifetime of about 15 years.

- The current French fleet (3.3 GWh) represents about €0.4 to 0.7 billion.
- 100 GWh would cost €12 to 20 billion, and 450 GWh (to absorb the maximum day) €55 to 90 billion.
- Relative to the electricity returned over 15 years, taking into account the utilization rate and 85% efficiency, the investment alone comes to about €40 to 65/MWh for 100 GWh, but €140 to 245/MWh for 450 GWh, excluding financing costs and maintenance. The larger the storage, the less it is used, and the more each stored MWh costs.

## Technologies

**Strategic comparison of storage technologies (2025-2030 horizon)**

| Technology | Industrial status (end of 2026) | Main use | Key advantages | Limits for the grid |
|---|---|---|---|---|
| **NMC** (nickel manganese cobalt) | **Global standard** | High-performance vehicles (Tesla, Renault) | Record energy density (~250 Wh/kg) | High cost, dependence on cobalt and lithium, fire risk |
| **LFP** (lithium iron phosphate) | **Fully mature** | Stationary storage and city vehicles | Maximum safety, lower cost, long lifetime | Lower density, dependence on lithium (China) |
| **Sodium-ion** (e.g. Tiamat, CATL, BYD) | **Mass production starting in China**; Tiamat's Amiens gigafactory suspended in 2026 | Stationary storage and light mobility | **No lithium or cobalt**, ultra-fast charging (< 10 min) | Heavier than NMC, still an emerging technology |
| **Solid-state** (e.g. Blue Solutions, Saft) | **Industrial pilots** (Brittany, Bordeaux); Blue Solutions in difficulty in 2026 | Future vehicles and safe storage | Absolute safety (no flammable liquid), +40% range | High manufacturing cost, mass deployment expected around 2029 at best |

The situation at the end of 2026:

- **LFP (lithium iron phosphate):** this is today the dominant technology for stationary storage and it equips a growing share of electric cars, especially in China. It is almost entirely manufactured in China.
- **Sodium-ion:** Tiamat's gigafactory project near Amiens was suspended in 2026 for lack of funding; the company continues to have its cells manufactured in Asia. Chinese manufacturers, notably CATL, are announcing the move to mass production. Since 2024, BYD has offered a sodium-ion grid storage container (MC Cube-SIB, 2.3 MWh per 20-foot container, against about 5 MWh in LFP) and is building a plant planned for 30 GWh per year around 2027. Sodium is less dense than lithium, but this matters little for stationary storage; it avoids lithium and copes better with cold.
- **Solid-state:** Blue Solutions (Bolloré group) is in difficulty. In September 2026, the group announced the end of production of Bluebus electric buses at Ergué-Gabéric (Finistère), which used its batteries, and 41 job cuts at Blue Solutions, "directly affected by the deep difficulties of the battery and automotive sectors in Europe". The company is pursuing its 4th-generation solid battery, but is looking for an investment partner to industrialize it: the gigafactory announced in the Grand Est region has no firm timetable. Saft (TotalEnergies) launched solid-state battery lines in Bordeaux in 2026.

### Will sodium-ion be cheaper than LFP?

In 2026, CATL and BYD clearly accelerated. In June, CATL unveiled its TENER Sodium storage system: over 30 MWh per installation, 15,000 cycles claimed (25 to 30 years of service) and over 92% of capacity retained at −20 °C, according to the manufacturer. First deliveries began in China, with a target of about 1 GWh by the end of 2026 and deliveries abroad from 2027. Orders are multiplying: 60 GWh over three years in China, and agreements of several GWh in Europe, still at the memorandum or project stage.

But sodium-ion is **not yet cheaper** than LFP. According to BloombergNEF's December 2026 survey, a sodium-ion cell costs on average $80/kWh in China, against $58/kWh for an LFP cell. In a Chinese tender in autumn 2026 (Renqiu, Hebei), sodium-ion systems were bid at about 1.03 yuan/Wh, almost twice the LFP price (0.53 yuan/Wh). The $20/kWh figures circulating online are targets, not observed prices.

Everything depends on the price of lithium. Sodium-ion uses abundant materials (sodium, iron, manganese); it becomes competitive when lithium is expensive. Lithium carbonate, which rose to about 200,000 yuan per tonne in spring 2026, fell back to around 85,000 yuan at the end of the year, below the break-even point for sodium (around 150,000 yuan per tonne according to analysts). The cost crossover is now expected around 2027-2029. In the long run, its claimed long life, cold tolerance and better fire safety make it the most promising technology for stationary storage, and a way to reduce dependence on lithium. But it will not lower the cost of storage in Europe for a few years.

## And European industry?

Europe wanted to create its own cell industry so as not to depend on China. At the end of 2026, the picture is difficult:

- **Northvolt (Sweden)**, the great European hope, went bankrupt in March 2025, having failed to ramp up production (many rejects, machines not working properly). The American company Lyten bought the Skellefteå plant in February 2026 and wants to restart it line by line, steering production towards stationary storage.
- **ACC** (Stellantis, Mercedes, TotalEnergies/Saft) abandoned its planned plants in Germany (Kaiserslautern) and Italy (Termoli) in February 2026. Its Billy-Berclau/Douvrin plant (Pas-de-Calais), on the other hand, is ramping up: 5 million cells produced by the end of 2026, a second block planned for 2027.
- **Verkor** inaugurated its Dunkirk plant (16 GWh) in December 2025, but Renault, a shareholder and customer, asked it in June 2026 to "correct its trajectory" in the face of delays and costs.
- **Tiamat** (sodium-ion, Amiens) and **Blue Solutions** (solid-state, Bolloré) suspended or scaled back their projects in 2026.

Meanwhile, the cheapest LFP cells come from Chinese manufacturers, often based in Europe: Renault buys its LFP cells from CATL (Hungary) and LG (Poland), and Stellantis is building an LFP plant with CATL in Zaragoza (Spain). For stationary storage, which mainly uses LFP, dependence on Asia, and above all on China, remains very strong.

---

*Data: RTE éCO2mix (2025 final, 2026 consolidated and real time). Daily surplus = daily sum of nuclear load-following (relative to the 3-day maximum) and estimated solar and wind curtailment. Sources: Modo Energy (French fleet, 2.3 GW and 3.3 GWh in September 2026; German fleet, third quarter 2026), BloombergNEF (battery prices, December 2026, including sodium-ion), CATL (TENER Sodium, June 2026), Renqiu tender (2026), installed cost estimates in Europe published by consultancies and specialist websites (2026), trade press for Tiamat, Blue Solutions, Saft, Northvolt/Lyten, ACC and Verkor.*
