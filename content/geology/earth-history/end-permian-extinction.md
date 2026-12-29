---
id: geology/earth-history/end-permian-extinction
title: "End-Permian extinction"
summary: "The largest extinction in Earth history, the Siberian Traps, ocean acidification and anoxia as proposed killers."
prerequisites: [geology/earth-history/paleozoic-era, evolutionary-biology/history-of-life/mass-extinctions, geology/igneous-rocks-and-volcanism/hotspots-and-large-igneous-provinces]
tags: [mass-extinction, permian, siberian-traps, ocean-anoxia, carbon-isotopes]
aliases: ["estinzione di massa del Permiano-Triassico", "estinzione di fine Permiano", "grande moria"]
references:
  - title: "Permian–Triassic extinction event"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Permian%E2%80%93Triassic_extinction_event
    license: CC-BY-SA-4.0
    note: "Checked: Meishan dates, losses by group, warming, carbon added, isotope shift, pH change, anoxia evidence, impact claims, coal gap, recovery."
  - title: "Siberian Traps"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Siberian_Traps
    license: CC-BY-SA-4.0
    note: "Checked: area, volume, duration of about two million years, the Tungus basin with carbonates, evaporites and coal, uranium-lead dating of zircon."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

About 252 million years ago most kinds of animals in the sea disappeared, along with many on land. No crater of the right size and age is known, and most sites show no layer of asteroid debris. The suspect is slower and lies in Siberia: one of the largest outpourings of lava known, which rose through a basin full of coal, limestone and salt. The picture to keep in mind is a chain. Magma heats sediments, gas escapes, the climate warms, and the sea becomes hotter, more acidic and short of oxygen. Each link leaves its own trace in the rocks, and the task is to read those traces and weigh the links.

The definition of a [mass extinction](../../evolutionary-biology/history-of-life/mass-extinctions.md) is given there. The living world that was lost belongs to [the Paleozoic era](paleozoic-era.md).

## What was lost, and when

An often quoted set of estimates is a loss of $57\%$ of families, $62\%$ of genera, $81\%$ of marine species and $70\%$ of land vertebrate species. Older figures of 90 to $96\%$ for marine species partly included the victims of an earlier crisis, at the end of the Capitanian age, 7 to 10 million years before. The last trilobites vanished, as did the tabulate and rugose corals that had been important in Palaeozoic seas. Insects suffered their greatest known extinction.

The best dates come from Meishan in China, where volcanic ash beds are interleaved with fossil-bearing limestone. [Uranium-lead dating](../stratigraphy-and-dating/uranium-lead-dating.md) of zircon in the ash places the start of the main marine extinction at $251.941 \pm 0.037\unit{Ma}$ and its end at $251.880 \pm 0.031\unit{Ma}$. The difference is $0.061$ million years. Independent errors add in quadrature, so its uncertainty is

$$
\sqrt{0.037^2 + 0.031^2} = 0.048\ \text{million years}.
$$

The extinction interval at Meishan thus lasted $61\,000 \pm 48\,000$ years. That is long for a human observer and very short for a geologist. Whether losses on land were simultaneous is disputed: different basins suggest that they came earlier, at the same time, or later. The formal base of the Triassic, at $251.902\unit{Ma}$, is defined by the first appearance of the conodont *Hindeodus parvus* and falls inside the interval.

## The Siberian Traps

The Siberian Traps are a **large igneous province**, a region flooded by basalt in a geologically short time (see [hotspots and large igneous provinces](../igneous-rocks-and-volcanism/hotspots-and-large-igneous-provinces.md)). About $4\times10^6\unit{km^3}$ of magma was emplaced in roughly two million years, spanning the extinction. The average rate is

$$
\frac{4\times10^6\unit{km^3}}{2\times10^6\unit{yr}} = 2\unit{km^3/yr}.
$$

Activity came in pulses, so the peak rate was much higher.

Volume alone does not explain the severity. The setting probably does. The magma crossed the Tungus basin, with thick carbonates, evaporites and coal-bearing beds. Part of it did not erupt but spread between the layers as **sills**, which baked the sediments. Coal and organic matter gave off methane and carbon dioxide; carbonates gave more carbon dioxide; salts gave halogen gases that can attack ozone. In the reconstruction favoured by many authors, the change from mostly surface lava to mostly sills coincides with the start of the main extinction.

## A carbon budget from isotopes

At the boundary the carbon in limestone becomes suddenly lighter. The measure is

$$
\delta^{13}\mathrm C = \left(\frac{(^{13}\mathrm C/^{12}\mathrm C)_\text{sample}}{(^{13}\mathrm C/^{12}\mathrm C)_\text{standard}} - 1\right)\times1000
$$

in parts per thousand (‰). The drop is about $4$ to $7$‰, and is hard to fix exactly because later alteration changes many rocks. How much carbon does it require?

Let the ocean and atmosphere hold a mass $M_0$ of carbon with value $\delta_0$, and add quickly a mass $M$ with value $\delta_\text{in}$. The heavy isotope is conserved, so to very good accuracy

$$
M_0\delta_0 + M\delta_\text{in} = (M_0 + M)\delta_f
\quad\Rightarrow\quad
M = M_0\,\frac{\delta_0 - \delta_f}{\delta_f - \delta_\text{in}} .
$$

Take $M_0 = 38\,000\unit{Gt}$, about the pre-industrial value today, and $\delta_0 = +2$‰. Both are assumptions for the Permian. For a drop of $4$‰, $\delta_f = -2$‰:

- magmatic $\mathrm{CO_2}$, $\delta_\text{in} \approx -6$‰: $M = 38\,000\times4/4 = 38\,000\unit{Gt}$;
- coal and other organic matter, about $-25$‰: $M = 38\,000\times4/23 = 6600\unit{Gt}$;
- methane from hydrates, about $-60$‰: $M = 38\,000\times4/58 = 2600\unit{Gt}$.

![Carbon that must be added to an ocean and atmosphere holding 38 000 Gt to lower their carbon-isotope value by 4 (solid) or 7 (dashed) parts per thousand, against the isotopic value of the added carbon. Vertical axis logarithmic. Shaded: published estimates of 3900 to 12 000 Gt. Dotted lines mark typical sources.](../../../figures/geology/earth-history/carbon-isotope-budget.svg)

Published estimates are $3900$ to $12\,000\unit{Gt}$. Magmatic carbon dioxide alone would need at least three times the largest of these, while the baking of organic-rich sediment falls in the range. A mixture of sources is likely, and the isotopes alone cannot separate it. Seabed methane was once the favourite explanation. Recent work gives it a smaller part than gas released by heat in Siberia.

**Check.** If $\delta_\text{in}$ approaches $\delta_f$, $M \to \infty$: carbon that is no lighter than the final mixture can never produce the drop. The model also ignores carbon removed by burial and weathering during the event. A slow release would need more carbon for the same drop.

## How the animals died

**Heat.** Oxygen isotopes in conodonts, tiny tooth-like fossils, indicate that low-latitude surface water in South China warmed by about $8\unit{^\circ C}$. One reconstruction has carbon dioxide rising from about $400$ to $2500$ parts per million; others give quite different levels.

**Lack of oxygen.** Warm water dissolves less oxygen, while cold-blooded animals need more of it as they warm. Nutrients washed from the land feed plankton, whose decay uses up oxygen at depth. Widespread **anoxia** is recorded by finely laminated sediment that no burrowing animal has disturbed, by tiny pyrite spheres and by uranium isotopes. Molecules from green sulfur bacteria, which need both light and hydrogen sulfide, show that in places toxic sulfidic water (**euxinia**) reached the sunlit layer.

**Acidification.** Dissolved carbon dioxide forms carbonic acid and lowers the concentration of carbonate ions (see [the carbonate system](../../environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification.md)). Calculations allow a [pH](../../general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water.md) fall of up to $0.7$, a factor $10^{0.7} = 5$ in hydrogen ion concentration. Extent and intensity are contested, and some sections kept forming carbonate.

The pattern of victims is a clue. Heavily calcified animals with weak circulation and gas exchange, such as corals and many brachiopods, lost most of their genera. Related animals without hard skeletons, and active animals with good gills, lost far fewer. That fits a physiological crisis of carbon dioxide and oxygen. These stresses acted together, and their relative weight is not settled.

On land, drying, wildfire, acid rain and damage to the ozone layer have all been proposed. Malformed plant spores support increased ultraviolet radiation.

## Recovery

Reefs, forests and food webs were slow to return. No coal is known from the Early Triassic, the **coal gap**. The usual estimate for the sea is several million years, to the Middle Triassic, yet a few rich faunas are known only about one million years after the crisis. Ammonoids recovered within two million years, sea-floor communities much later. Further volcanic pulses and returning anoxia probably prolonged the delay.

## Common mistakes and limits

- **"An asteroid did it."** Claims exist, but most reported evidence has been challenged and iridium is not anomalous at many sites. The idea is now largely rejected.
- **"The lava killed them."** Flows covered part of Siberia. The global effect came through gases.
- **Reading simultaneity as proof.** Several large eruptions had no comparable extinction, so the mechanism must be shown.
- **Confusing ‰ with %.** Isotope shifts of this size are parts per thousand.
- **Equating it with today.** The processes are similar, but the total carbon, the starting climate and the geography differ.

## Connections

The crisis closes the Palaeozoic and opens [the Mesozoic era](mesozoic-era.md). The [end-Cretaceous extinction](end-cretaceous-impact.md) offers a contrast, a sudden trigger with a layer of debris. The isotope method is developed in [stable isotopes in paleoclimate](../../climate-science/paleoclimate/stable-isotopes-in-paleoclimate.md).
