---
id: climate-science/paleoclimate/ice-cores
title: "Ice cores"
summary: "Drilling and dating ice cores, temperature from water isotopes, past greenhouse gases from trapped air, and the 800,000 year record."
prerequisites: [climate-science/paleoclimate/stable-isotopes-in-paleoclimate]
tags: [paleoclimate, ice-cores, greenhouse-gases, dating]
aliases: [carote di ghiaccio, carotaggi glaciali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ice core"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice_core"
    license: "CC-BY-SA-4.0"
    note: "Bubble close-off density, depths and ages at Summit and Dome C, dating methods, gas-ice age difference, volcanic markers, depths and ages of Vostok, Dome C, Dome F, WAIS and Allan Hills cores."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "About 180 ppm in glacial periods, 280 ppm before industrialisation, 432 ppm in 2026; present growth rates unprecedented in at least 800,000 years."
  - title: "Proxy (climate)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Proxy_(climate)"
    license: "CC-BY-SA-4.0"
    note: "Isotope-temperature slopes 0.67, 0.76 and 0.33 per mil per degree and the revision from borehole temperatures."
---

In the interior of Antarctica snow falls and hardly ever melts. Each year's layer is buried by the next, squeezed into ice, and carried slowly down. Drill a hole and pull out the ice, and you hold a stack of old snowfalls in order, with something no other archive offers: small bubbles of the actual air of the past. The water of the ice tells about temperature, the dust and acids about winds and volcanoes, the bubbles about greenhouse gases. The record from Dome C, the longest studied in full so far, reaches back 800,000 years, through many glacial cycles. The hard part is knowing how old each piece is, and it is hardest at the bottom, where the ages are most interesting.

## Getting the ice out

A deep drill is a tube with cutters at its lower end, hung on a cable; a motor turns it and the core is brought up in pieces a few metres long. The hole is filled with a fluid of density close to that of ice, otherwise the pressure of the surrounding ice would squeeze it shut. In an intermediate range of depths the ice is *brittle*: the bubbles are under great pressure and the core can shatter when brought up, so it is left to relax before it is cut.

Sites are chosen near ice divides, where horizontal flow is weak and the layers are least disturbed. Then there is a trade-off. High snowfall gives thick annual layers and fine detail but a short record: the West Antarctic (WAIS) core is 3405 m long and reaches back 62,000 years. Low snowfall gives the opposite: Dome C, about 3260 m and close to bedrock, holds 800,000 years.

## From snow to bubbles: two ages in one sample

Fresh snow compacts into porous **firn**, through which air still circulates. At a density of about $830\unit{kg/m^3}$ the pores close and the air is sealed. This happens at 77 m at Summit in Greenland, where the ice is then 230 years old, and at 95 m at Dome C, where it is 2500 years old. Trapped air is therefore *younger* than the ice around it, by an amount called the **gas age-ice age difference**. At sites with little snowfall its uncertainty can exceed 1000 years. This matters whenever one asks whether temperature or carbon dioxide changed first.

These numbers give the accumulation rate. If the mean firn density is about $600\unit{kg/m^3}$ (an assumed value), Dome C stored $95\times600=5.7\times10^4\unit{kg/m^2}$ in 2500 years. In metres of solid ice, at $917\unit{kg/m^3}$, that is $a\approx0.025\unit{m}$ per year. For Summit the same estimate gives $a\approx0.22\unit{m}$ per year, nine times more.

Air standing in the firn also separates by weight. In still air at temperature $T$, a molecule heavier by $\Delta m$ (molar mass) is enriched at depth $z$ by $\Delta m\,gz/(RT)$. For $^{15}\mathrm{N}$ against $^{14}\mathrm{N}$ in nitrogen, $\Delta m=10^{-3}\unit{kg/mol}$; with $z=95\unit{m}$ and $T=220\unit{K}$ the enrichment is $0.51$‰. Measured in bubbles, it reveals how thick the firn was and allows a small correction to other gases.

## An age-depth model

As layers sink they are stretched sideways and thinned. The simplest model, due to Nye, assumes an ice sheet of constant thickness $H$, constant accumulation $a$ (in ice equivalent), and a vertical strain rate that is the same at all depths. The downward velocity then decreases linearly from $a$ at the surface to zero at the bed:

$$
w(z)=a\left(1-\frac zH\right),
$$

with $z$ the depth. A layer sinks according to $\dd z/\dd t=w$, so its age is

$$
t(z)=\int_0^z\frac{\dd z'}{a(1-z'/H)}=\frac Ha\,\ln\frac{H}{H-z} .
$$

An annual layer at that depth has thickness $\lambda=w\times1\unit{yr}=a(1-z/H)$, in proportion to its height above the bed. Solving for depth, $H-z=He^{-at/H}$: age piles up exponentially towards the bottom.

**Worked example: Vostok.** The third Vostok core reached ice 150,000 years old at 2202 m. Take $H=3769\unit{m}$, the greatest depth drilled there. The mean accumulation needed is

$$
a=\frac{3769}{150\,000}\ln\frac{3769}{1567}\approx0.022\unit{m/yr}.
$$

The model then predicts, at 3310 m, an age of $(3769/0.0221)\ln(3769/459)\approx3.6\times10^5$ years. The accepted age is 420,000 years. For so crude a model, a discrepancy of 15% is good. The model ignores that snowfall changed with the climate, that ice near the bed deforms differently, and that the ice at Vostok flowed there from farther up the ice sheet.

**Where it fails.** For Dome C with $a=0.025\unit{m/yr}$ the model puts 800,000-year-old ice only $3260\,e^{-6.1}\approx7\unit{m}$ above the rock, in layers of about $0.05\unit{mm}$ per year. Real ice deforms mainly by shear near its bed, and its vertical thinning slows down there. Ice of a given age then lies higher above the rock, in thicker layers, than in the Nye model. Where the base melts, on the other hand, the oldest ice is lost. Better models let the strain rate decrease towards the base, include melting, and let $a$ vary with the climate.

![(a) Age against depth in the Nye model for an ice sheet 3260 m thick, with accumulation 0.025 and 0.22 m of ice per year; these are model curves, not core data. (b) Thickness of an annual layer in the same model, on a logarithmic scale.](../../../figures/climate-science/paleoclimate/nye-age-depth.svg)

## Dating in practice

Flow models are tied to independent evidence:

- **Annual layers**, counted from seasonal cycles in visible texture, dust, isotopes and electrical conductivity, where they are thick enough.
- **Volcanic horizons.** Acid from Tambora (1815) is found in both Greenland and Antarctica; Laki (1783) in Greenland alone.
- **Global gases.** Methane mixes through the atmosphere in a short time compared with glacial changes, so its rapid jumps link cores from the two hemispheres.
- **Orbital signals.** The ratio of oxygen to nitrogen in the bubbles follows local summer sunlight, whose history is computed from [Milankovitch cycles](milankovitch-cycles.md).
- **Radioactive isotopes**, such as beryllium-10, whose production varies with the Sun and the Earth's magnetic field, or argon and krypton isotopes.

These constraints are combined statistically, and the resulting chronology has an uncertainty that grows with age.

## Temperature and greenhouse gases

**Temperature** comes from $\delta^{18}\mathrm{O}$ or $\delta\mathrm{D}$ of the ice, as explained in [stable isotopes in paleoclimate](stable-isotopes-in-paleoclimate.md). It is the temperature where snow formed over that site, not a global mean, and its scale depends on the calibration slope. For central Greenland, temperatures preserved in the borehole roughly doubled the size of the glacial-interglacial change first inferred.

**Gases** are extracted by crushing, melting or subliming the ice in a vacuum. This is a direct measurement of old air, though smoothed: bubbles close over a range of depths, so one sample averages over years to centuries depending on the site. In Greenland, reactions of impurities can add $\mathrm{CO_2}$ to the ice, and Antarctic cores are preferred for that gas. The overlap with modern air sampling provides a check.

What the record shows is well established. Carbon dioxide was near 180 ppm in glacial periods and near 280 ppm in the last 10,000 years before industrialisation; it was 432 ppm in 2026, outside the natural range of the cores. Over 800,000 years, carbon dioxide and Antarctic temperature went up and down together. Taking a forcing of $3.71\unit{W/m^2}$ per doubling, the rise from 180 to 280 ppm corresponds to

$$
3.71\,\log_2\frac{280}{180}\approx2.4\unit{W/m^2},
$$

a substantial part of the warming at the end of an ice age. Correlation alone does not settle cause: orbital changes set the pace, while carbon dioxide and ice sheets responded and amplified the change. The sequence is discussed in [glacial-interglacial cycles](glacial-interglacial-cycles.md).

A core drilled down to the bed at Little Dome C, completed in January 2025, extends the continuous sequence to about 1.2 million years according to its [preliminary dating](https://www.ku.dk/nbi/en/about-the-department/news/historic-drilling-campaign-reaches-more-than-12-million-year-old-ice-1). Isolated blocks of much older ice exist as well. In the Allan Hills, where old ice lies near the surface, samples collected in 2016 include ice 2.7 million years old, and older ice has been reported since. Such samples give snapshots, not a continuous sequence.

## Common mistakes

- **Reading depth as a time axis.** Half the depth is far from half the age: at Dome C the model puts the upper 2000 m within the last 124,000 years.
- **Plotting gas and isotope data on the same depth-age scale.** The gas needs its own, younger chronology.
- **Comparing a smoothed record with yearly data.** A short spike could be damped in a low-accumulation core, although a rise as large and lasting as the present one would leave a clear mark.
- **Taking one core for the world.** Temperature is local; long-lived gases are nearly global. [Marine sediment cores](marine-sediment-cores.md) supply the global ice volume.
