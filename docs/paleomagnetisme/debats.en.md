# Debates and comments

This section gathers thoughts on methodological questions in paleomagnetism on which my experience has led me to take a position.

## The importance of the site in paleomagnetism

### What is a site?

In paleomagnetism, the **site** is the basic unit. It is a set of samples that recorded the same magnetic field at the same time: a lava flow, a dyke, an ash layer, or a few metres of a sedimentary section. Typically 7 to 12 cores are drilled, each oriented independently.

The site-mean direction and its confidence limit (α95, precision parameter k) are the building block of every study: virtual geomagnetic poles are computed from site directions, then a paleomagnetic pole, a tectonic rotation or a secular variation curve.

Taking several samples per site is not a habit inherited from the past. It is what makes it possible to **check** the quality of the measurement. An orientation error in the field (an inverted arrow, a misread azimuth), a lightning-induced magnetization, a volcanic breccia whose blocks have random directions, a chemical magnetization created in the laboratory during heating: these errors are not random. They do not disappear when many sites are averaged. They can only be recognized, and then discarded, when several samples from the same site are available.

### One sample per site?

In 2022, Gerritsen, Vaes and van Hinsbergen proposed changing this sampling strategy: collect many sites with a single sample each, and give up the usual quality filters and the expert's eye on the data. Their argument relies on a reanalysis of four published datasets: lavas from Turkey, Mongolia, the Oslo Graben and the Erebus Volcanic Province in Antarctica.

I found this proposal questionable and wrote a comment in 2022, which remained unpublished. Here are its main arguments.

**The data were interpreted without an expert's eye.** The authors deliberately kept directions that an experienced paleomagnetist would immediately discard. The result is a large number of highly scattered sites that do not appear in the original publications. The Antarctic case is striking: the site directions published by Asefaw et al. (2021) are very well defined, whereas the same data, used without critical examination, give very large confidence circles (figure below). The difference is mainly due to chemical magnetizations acquired in the laboratory during paleointensity experiments, which were not recognized.

<figure markdown>
![Site-mean directions in Antarctica](img/debat_antarctique_sites.png)
<figcaption>Site-mean directions of lavas from the Erebus Volcanic Province (Antarctica), equal-area projection. Left: directions published by Asefaw et al. (2021). Right: directions recomputed from the individual data used by Gerritsen et al. (2022), keeping all outlying directions. Filled symbols and blue circles: lower hemisphere; open symbols and red circles: upper hemisphere.</figcaption>
</figure>

**A low k value does not always mean the same thing.** A site may be scattered because a single sample was misoriented: that sample is discarded and the site direction remains valid. It may also be scattered because the rock is a breccia, or because the magnetization is carried by multidomain grains, as is often the case in intrusive rocks: then the whole site must be rejected. Only several samples per site make it possible to tell the difference. Unaltered lavas that are well sampled and well demagnetized almost always give tightly grouped site directions, as in Antarctica.

**The simulations do not test the right question.** The scatter due to secular variation, from one site to another, is much larger than the scatter within a well-defined site. When sites have k values above 100, the direction of a single sample differs by less than 1° from the site mean. Randomly drawing one sample per site from good-quality data therefore does not show that one sample is enough: it only shows that good sites are well grouped.

**The real problem lies elsewhere: oversampling the same direction.** Averaging secular variation requires independent records of the field. Yet several successive flows may have been emplaced within a few years (the classic example is Steens Mountain, Oregon), and a single volcanic unit (a large flow or an ignimbrite) may extend over tens of kilometres. In the Turkey and Mongolia datasets, several nearby sites probably sample the same unit. A well-defined direction at each site is precisely what allows such cases to be recognized. With a single sample per site, this is no longer possible.

### In the field

Field time is rarely spent the way simulations assume. The difficulty is not drilling 7 or 12 cores at a site, but finding a good site. In forty years of work in the Andes, from Ecuador to Tierra del Fuego, in Tibet, Myanmar or French Polynesia, I have seldom had to choose among many favourable outcrops. When a good site is found, it is better to sample it well. The simulations proposed by Sapienza et al. (2023), which assume that sites can be multiplied at will, run up against the reality of fieldwork.

Time saved would be better spent recognizing volcanic units in the field, to avoid drilling several sites in the same flow, and improving the structural geology: uncertainties in bedding corrections are a major source of scatter.

In sediments the goal is different. A site should span several metres of the section, not ten samples taken from the same 5 cm layer. The aim is then to average out the many sources of scatter specific to sedimentary rocks. This approach of course also partly averages out secular variation, but that is in any case the goal of every paleomagnetic study aimed at tectonics.

### Since 2022

Sapienza et al. (2023) used simulations to generalize the idea that, for the same effort, it is better to multiply sites than samples per site. These simulations, however, assume random scatter within sites. Real errors are structured (orientation, lightning, lithology, tectonic corrections, non-independent sites) and do not cancel out on average.

The 2022 comment describes these errors, site by site, in the datasets used by Gerritsen et al. (2022):

[Download the 2022 comment (PDF, 1.8 MB)](/paleomagnetisme/articles/Roperch_2022_Comment_Gerritsen.pdf){ download }

### In summary

* A well-defined site direction remains the building block of paleomagnetism.
* Seven samples per site are probably a minimum for most studies; high-resolution secular variation studies and archaeomagnetic dating often require more.
* Outlying samples must be identified and discarded, which requires several samples per site.
* For an accurate paleomagnetic pole, 30 to 50 sites are probably enough, provided they are truly independent records of the field and the tectonic corrections are well documented.

### References

* Asefaw H., Tauxe L., Koppers A.A.P., Staudigel H. (2021). Four-dimensional paleomagnetic dataset: Plio-Pleistocene paleodirection and paleointensity results from the Erebus Volcanic Province, Antarctica. *Journal of Geophysical Research: Solid Earth*, 126, e2020JB020834. [doi:10.1029/2020JB020834](https://doi.org/10.1029/2020JB020834)
* Gerritsen D., Vaes B., van Hinsbergen D.J.J. (2022). Influence of data filters on the position and precision of paleomagnetic poles: what is the optimal sampling strategy? *Geochemistry, Geophysics, Geosystems*, 23. [doi:10.1029/2021GC010269](https://doi.org/10.1029/2021GC010269)
* Mankinen E.A., Prévot M., Grommé C.S., Coe R.S. (1985). The Steens Mountain (Oregon) geomagnetic polarity transition. 1. Directional history, duration of episodes, and rock magnetism. *Journal of Geophysical Research*, 90, 10393-10416.
* Roperch P., Chauvin A., Lara L.E., Moreno H. (2015). Secular variation of the Earth's magnetic field and application to paleomagnetic dating of historical lava flows in Chile. *Physics of the Earth and Planetary Interiors*, 242, 65-78. [doi:10.1016/j.pepi.2015.03.005](https://doi.org/10.1016/j.pepi.2015.03.005)
* Sapienza F., Gallo L.C., Zhang Y., Vaes B., Domeier M., Swanson-Hysell N.L. (2023). Quantitative analysis of paleomagnetic sampling strategies. *Journal of Geophysical Research: Solid Earth*. [doi:10.1029/2023JB027211](https://doi.org/10.1029/2023JB027211)
