---
id: climate-science/paleoclimate/tree-rings-corals-and-speleothems
title: "Tree rings, corals and speleothems"
summary: "Annually resolved archives of the last millennia and their use in reconstructing temperature and rainfall."
prerequisites: [climate-science/paleoclimate/paleoclimate-proxies]
tags: [paleoclimate, dendroclimatology, corals, speleothems]
aliases: [anelli degli alberi, dendroclimatologia, coralli e speleotemi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Dendroclimatology"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dendroclimatology"
    license: "CC-BY-SA-4.0"
    note: "Limiting stands, confounding factors, removal of the age trend, latewood density, divergence problem, geographic limits, memory of past years."
  - title: "Dendrochronology"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dendrochronology"
    license: "CC-BY-SA-4.0"
    note: "Cross-dating, missing and multiple rings, lengths of the continuous chronologies, use in radiocarbon calibration."
  - title: "Coral"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coral"
    license: "CC-BY-SA-4.0"
    note: "Annual growth bands, oxygen isotopes and strontium/calcium in the aragonite skeleton, effect of salinity, link with El Nino, use of Porites."
  - title: "Speleothem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Speleothem"
    license: "CC-BY-SA-4.0"
    note: "Carbonate reactions, isotope and trace element proxies over about 500,000 years, closed-system condition for dating, ring width and rainfall."
  - title: "Uranium–thorium dating"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Uranium%E2%80%93thorium_dating"
    license: "CC-BY-SA-4.0"
    note: "Thorium insoluble and uranium soluble in water, half-life of thorium-230 of 75,000 years, upper limit somewhat over 500,000 years."
  - title: "Δ18O"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/%CE%9418O"
    license: "CC-BY-SA-4.0"
    note: "0.22 per mil per degree for carbonate, used in the coral example."
---

A tree in a cool climate adds one ring of wood each year, wide in a good year and narrow in a bad one. Some corals add a yearly band of skeleton, and a stalagmite grows layer upon layer from dripping water. All three are natural diaries: they write down, year by year or nearly so, how the conditions around them changed. Thermometers cover only the last century or two over much of the world, so these diaries are the main way to learn how temperature and rainfall varied over the last thousand years and more. Reading them raises two questions that run through this page: how do we know the date of each layer, and how do we turn a width or a chemical ratio into degrees or millimetres of rain?

## Tree rings

Where there is a marked growing season, the ring boundary comes from the contrast between light wood formed early in the season and dense wood formed late. Counting rings is not enough for exact dates, since a tree can skip a ring or form two in a year. **Cross-dating** solves this: trees of one region share the same sequence of wide and narrow rings, so the patterns of many samples are matched. By overlapping living trees, dead trunks and building timber, a chronology can be carried back much further than the life of one tree. Continuous chronologies reach about 8500 years for bristlecone pines in California and more than 12,000 years for oak and pine in central Europe. They also supply the most recent part of the calibration curve for [radiocarbon dating](../../geology/stratigraphy-and-dating/radiocarbon-dating.md).

A ring responds to many things: temperature, moisture, light, soil, age, competition, insects. To isolate one, samples are taken where that factor limits growth. Near the upper tree line, cold is the limit and rings follow summer temperature; near the dry lower limit they follow moisture. The density of the late wood is often a better thermometer than the width. Young trees grow wider rings, so an age trend is fitted and removed. The price is that slow climate changes, lasting longer than the life of the trees, may be removed as well.

**How many trees?** Model the standardized ring index of tree $i$ in a given year as $w_i=c+n_i$, with a common signal $c$ of variance $\sigma_c^2$ and independent noise $n_i$ of variance $\sigma_n^2$. The correlation between two trees is $\rho=\sigma_c^2/(\sigma_c^2+\sigma_n^2)$. Averaging $N$ trees leaves $c$ untouched and divides the noise variance by $N$. The fraction of variance in the mean that is signal is

$$
E=\frac{\sigma_c^2}{\sigma_c^2+\sigma_n^2/N}=\frac{N\rho}{1+(N-1)\rho},
$$

where the last step uses $\sigma_n^2/\sigma_c^2=(1-\rho)/\rho$. For $\rho=0.3$, one tree has $E=0.30$, five have $0.68$ and twenty have $0.90$. Chronologies become less reliable towards their old end because fewer trees reach that far.

## Corals

Trees say little about the tropical oceans. There, reef corals build skeletons of aragonite, a form of calcium carbonate, often with annual density bands visible in X-ray images. Drilled cores of massive colonies, commonly of the genus *Porites*, can be sampled several times per year of growth.

Two chemical signals are used most. The ratio $\delta^{18}\mathrm{O}$ falls when the water is warmer, but it also rises with the $^{18}\mathrm{O}$ content of the water, which follows salinity and thus evaporation and rain ([stable isotopes](stable-isotopes-in-paleoclimate.md)). The strontium to calcium ratio also falls with temperature and is much less affected by salinity. Measuring both allows the two effects to be separated:

$$
\Delta\delta_\text{coral}=-b\,\Delta T+\Delta\delta_\text{water}.
$$

**Example.** Suppose a warm event gives $\Delta\delta_\text{coral}=-0.50$‰ and strontium indicates $\Delta T=+1.5\,^\circ\mathrm{C}$ (illustrative numbers). With $b=0.22$‰ per degree, warming explains $-0.33$‰. The remaining $-0.17$‰ means that the water became lighter, as it does under heavier rain. Reading the whole signal as temperature would have given $0.50/0.22=2.3\,^\circ\mathrm{C}$. In the central Pacific, where [El Niño](../../oceanography/circulation/el-nino-and-la-nina.md) brings both warmth and rain, the two effects add, which makes corals there sensitive recorders of such events.

## Speleothems

**Speleothems** are mineral deposits in caves; stalagmites are the most used. Rainwater takes up carbon dioxide in the soil and dissolves limestone. In the cave air, poorer in carbon dioxide, the gas escapes and the reaction reverses:

$$
\mathrm{Ca^{2+}+2\,HCO_3^-\longrightarrow CaCO_3+H_2O+CO_2}.
$$

The calcite keeps the $\delta^{18}\mathrm{O}$ of the drip water, modified by cave temperature. In many monsoon regions the main influence is the source and amount of rain. $\delta^{13}\mathrm{C}$ reflects soil and vegetation, and layer thickness can follow rainfall. Some stalagmites have countable annual layers, but many do not.

Their strength is dating. Uranium dissolves in water and enters the calcite; thorium is practically insoluble and stays out. After deposition $^{230}\mathrm{Th}$ grows in from the decay of $^{234}\mathrm{U}$. If no thorium was present at first, nothing entered or left later, and the uranium isotopes had equal activities, the $^{230}\mathrm{Th}/^{234}\mathrm{U}$ activity ratio $R$ obeys $\dd R/\dd t=\lambda(1-R)$, with $\lambda=\ln2/T_{1/2}$. Hence

$$
R=1-e^{-\lambda t},\qquad t=\frac{T_{1/2}}{\ln 2}\,\ln\frac{1}{1-R},
$$

where $T_{1/2}=75{,}000$ years. (In real samples $^{234}\mathrm{U}$ is usually out of equilibrium, and a correction with a second measured ratio is needed.) A ratio of $0.08$ gives 9000 years and $0.60$ gives 99,000 years. The error is $\Delta t=\Delta R/[\lambda(1-R)]$: for $\Delta R=0.002$ it is about 240 years in the first case and 540 in the second, but 22,000 years at $R=0.99$, that is, near 500,000 years. This matches the practical limit of the method.

## From proxy to temperature

The usual procedure is a regression on the period of overlap with instruments. Write both quantities in units of their standard deviations over that period. If they correlate with coefficient $r$, the proxy is $w=r\,T+\sqrt{1-r^2}\,n$, with noise $n$ independent of $T$. The best linear estimate of $T$ from $w$ is $\hat T=r\,w$, so

$$
\hat T=r^2\,T+r\sqrt{1-r^2}\;n .
$$

On long averages the noise fades, but the factor $r^2$ does not. With $r=0.7$, a true long-term departure of $1.0\,^\circ\mathrm{C}$ is reconstructed as $0.49\,^\circ\mathrm{C}$. This loss of amplitude is well known, and several calibration methods try to correct it, at the cost of more noise. It is one reason why published reconstructions agree better on the timing of past variations than on their size.

![(a) Fraction of signal variance in a mean of $N$ trees, for three values of the correlation $\rho$ between trees. (b) Synthetic example with invented data: 21-year means of a known temperature series and of its reconstruction by regression from a proxy with $r=0.7$, both in units of the standard deviation of the yearly values.](../../../figures/climate-science/paleoclimate/chronology-signal-and-reconstruction.svg)

A regression must be tested on instrumental years not used in the fit. It also assumes that the relation held in the past. Tree rings give a warning here: at many northern sites, ring density or width does not follow the warming trend that thermometers show since about the 1950s. This **divergence problem** does not affect all sites, and its causes are still discussed.

## Choosing an archive, and common mistakes

Trees cover the middle and high latitudes on land and mostly record the growing season; corals cover the tropical seas; speleothems cover karst regions and reach back about half a million years with the method above. [Ice cores](ice-cores.md) fill in the polar regions. Reconstructions of the last two millennia combine them, as described in [Holocene climate](holocene-climate.md).

- **Reading one site as the globe.** Each archive is local, and often seasonal.
- **Assuming that a wide ring means warmth.** At a dry site it means moisture.
- **Forgetting the memory of the tree.** Growth after a hard year may stay low for a year or two, so successive rings are not independent.
- **Treating reconstructed curves as measurements.** They are statistical estimates, and their uncertainty grows back in time.
