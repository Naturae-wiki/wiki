---
id: evolutionary-biology/history-of-life/mass-extinctions
title: "Mass extinctions"
summary: "The five great losses of diversity in the fossil record, the evidence for their causes, and the recovery that followed."
prerequisites: [evolutionary-biology/history-of-life/fossils-and-taphonomy]
tags: [mass-extinction, fossil-record, macroevolution, chicxulub, siberian-traps]
aliases: [Estinzioni di massa, Grandi estinzioni]
references:
  - title: "Biology 2e, The Biodiversity Crisis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66707/index.cnxml
    license: CC-BY-4.0
    note: "Checked: background rate, the five events with some species losses, proposed causes, the 1980 iridium hypothesis, recovery times."
  - title: "Extinction event"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Extinction_event
    license: CC-BY-SA-4.0
    note: "Checked: dates, losses of genera and species, two Devonian and two Ordovician pulses, Raup and Sepkoski 1982, the debate on how many events count."
  - title: "Cretaceous–Paleogene extinction event"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cretaceous%E2%80%93Paleogene_extinction_event
    license: CC-BY-SA-4.0
    note: "Checked: impact age, iridium enrichments, crater and impactor size, speed and energy, Deccan debate, recovery of forests, mammals and squamates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Species die out all the time, and new ones arise. For most of the last 540 million years the two processes have roughly kept pace, with diversity drifting up or down. A few times, however, a large part of the living world disappeared in an interval that is short on the geological scale. These **mass extinctions** removed common and widespread groups along with rare ones, and changed which lineages were left to diversify afterwards.

## What counts as a mass extinction

A mass extinction is a loss of a large fraction of species, in many unrelated groups and over most of the globe, in a geologically short time, at a rate far above the background. All parts of the definition matter. The end of one group, or of the fauna of one island, does not qualify.

The **background rate** is often quoted as about one extinction per million species per year. If each species has a constant probability $\mu$ per unit time of dying out, and none is replaced, the surviving fraction after a time $t$ is

$$
\frac{N(t)}{N_0} = e^{-\mu t}
$$

The background figure means $\mu \approx 1\unit{Myr^{-1}}$, hence a mean species duration of $1/\mu \approx 1\unit{Myr}$. This is an order of magnitude; estimates differ between groups.

In 1982 David Raup and Jack Sepkoski analysed the ranges of families of marine animals and found five peaks standing out from the rest. Marine animals with shells are used because their record is the most complete. Four were statistically distinct from the background; the Devonian one stood out less clearly. The five are the conventional choice from a series of extinctions of all sizes, and not a separate class of event: depending on the threshold, counts of major extinctions range from five to more than twenty.

## The five largest events

![Bars: percentage of genera lost in each of the five events, placed on a time axis with the geological periods (Cm Cambrian, O Ordovician, S Silurian, D Devonian, C Carboniferous, P Permian, T Triassic, J Jurassic, K Cretaceous, Pg Palaeogene, N Neogene and Quaternary). Dots and vertical lines: published estimates of the percentage of species lost, a range where sources differ. The end-Permian event has the largest loss of genera and the highest estimate for species.](../../../figures/evolutionary-biology/history-of-life/big-five-extinctions.svg)

- **End-Ordovician, about 445 Ma.** Two pulses. The usual explanation links the first to cooling and a large glaciation in the south, with a fall in sea level, and the second to the thaw. A more recent proposal prefers volcanism, warming and loss of oxygen. Known losses are almost entirely marine, because few organisms lived on land.
- **Late Devonian, about 372 and 359 Ma.** Two main episodes more than ten million years apart. Reefs and animals of warm shallow seas suffered most in the first; the armoured fishes called placoderms ended with the second. Loss of oxygen in the sea is widely implicated, perhaps after nutrients washed from the land fed algal blooms, but the causes remain poorly understood.
- **End-Permian, about 252 Ma.** The most severe. Estimates for marine species run from 81 % to 96 %, and about 70 % of land vertebrate species were lost. The last trilobites disappeared.
- **End-Triassic, about 201 Ma.** Associated with flood basalts erupted as the supercontinent Pangaea began to split, and with warming. Many relatives of crocodiles vanished, while dinosaurs survived and diversified.
- **End-Cretaceous, about 66 Ma.** Ammonites, mosasaurs, plesiosaurs and all dinosaurs except some birds were lost.

## Why the loss of species exceeds the loss of genera

Species are what die, but genera are easier to identify and to follow through an imperfect record. A genus disappears only when its last species does. If a genus has $k$ species and each is lost independently with probability $q$, the genus is lost with probability

$$
P(\text{genus lost}) = q^k
$$

For $q = 0.75$ this gives 0.75 when $k = 1$, 0.56 when $k = 2$ and 0.24 when $k = 5$. With equal numbers of genera of these three sizes, the loss of genera is $(0.75+0.5625+0.2373)/3 = 0.52$. A species loss of 75 % is thus compatible with a genus loss near 50 %, as reported for the end-Cretaceous. This is a consistency check and not a measurement: related species share habitats and vulnerabilities, so their fates are not independent. Species percentages are inferred through models of this kind, which is one reason why published values differ.

## Evidence for causes

A proposed cause must have the right **timing**, a **worldwide reach**, and a **mechanism** that explains who died and who survived.

**An impact at the end of the Cretaceous.** In 1980 Luis and Walter Alvarez, Frank Asaro and Helen Michel reported that the clay at the boundary contains far more iridium than the rock around it, by factors of 20 to 160 at their three sites. Iridium is scarce in the crust and commoner in many meteorites. The same layer holds shocked quartz and spherules of solidified melt. The Chicxulub crater in Yucatán, about $180\unit{km}$ wide, was later identified and dated to $66.04\unit{Ma}$, and the extinction coincides with it within about $32\,000$ years. Dust, soot and sulfate aerosols would have darkened and cooled the surface for years, stopping much of photosynthesis and starving the food chains built on it.

The Deccan Traps of India were erupting over the same interval. Many researchers assign them a secondary role, but how much they contributed is still debated.

**Volcanism at the end of the Permian.** The Siberian Traps, an enormous outpouring of basalt, coincide with the extinction. The proposed chain is:

1. magma releases carbon dioxide, and heats sediments that release more;
2. the climate warms and the sea takes up $\mathrm{CO_2}$, becoming more acidic;
3. warm water holds less oxygen and mixes less, so large parts of the sea become anoxic;
4. animals face heat, which raises their oxygen demand, together with a falling supply.

The relative weight of these stresses, and of others such as hydrogen sulfide, is still discussed.

## Worked example: rate and energy

*Rate.* Suppose that 75 % of species were lost within $0.032\unit{Myr}$ at the end of the Cretaceous. From $e^{-\mu t} = 0.25$,

$$
\mu = \frac{\ln 4}{t} = \frac{1.386}{0.032\unit{Myr}} \approx 43\unit{Myr^{-1}}
$$

This is some forty times the background, and a lower bound: $32\,000$ years is the resolution of the dating, and the killing may have been much quicker. At the background rate the same interval would remove only $1-e^{-0.032} \approx 3\,\%$ of species.

*Energy.* Take an impactor of diameter $d = 12\unit{km}$, an assumed rocky density of $3000\unit{kg/m^3}$ and a speed of $15.2\unit{km/s}$. Its mass is $\rho\pi d^3/6 = 2.7\times10^{15}\unit{kg}$ and its kinetic energy

$$
E = \tfrac12 m v^2 \approx 3.1\times10^{23}\unit{J}
$$

**Check.** Because $E \propto d^3$, diameters from 10 to $15\unit{km}$ give $1.8$ to $6.1\times10^{23}\unit{J}$. The published estimate of $4.2\times10^{23}\unit{J}$ falls inside this range.

## Recovery

Diversity returns slowly, because new species must arise from the survivors. After the end-Permian event recovery began only some 4 to 6 million years later, and land vertebrates may have needed about 30 million years. After the end-Cretaceous, forests regained their earlier plant diversity in about 6 million years, and lizards and snakes in about 10. Different groups and different measures give different times.

Just above the end-Cretaceous boundary some rocks show a **fern spike**, a layer dominated by fern spores: ferns spread quickly over devastated ground, as they do today on fresh lava. Mammals, mostly small before the event, reached about $50\unit{kg}$ within some 700,000 years. The recovered world is not a copy of the old one. Survivors diversify into ways of life left vacant, and which groups survive depends partly on traits, such as a wide geographic range, that may have had little to do with success in ordinary times.

## Common mistakes and limits

- **"The survivors were superior."** They had traits, or luck, that mattered in that crisis. Mammals and dinosaurs had coexisted for well over a hundred million years.
- **"Last fossils give the date of death."** Incomplete sampling makes a sudden extinction look gradual (the Signor–Lipps effect), while a gap in deposition makes a gradual one look sudden.
- **"All dinosaurs died."** Birds are dinosaurs.
- **"Every mass extinction was caused by an impact."** Strong evidence exists for one of the five.
- **Coincidence in time is not proof.** Large eruptions have occurred without a mass extinction, so the mechanism must be argued as well.

## Connections

The bias in last appearances and the way to estimate it come from [fossils and taphonomy](fossils-and-taphonomy.md), the dates from the [geological time scale](geological-time-scale.md). The survivors' side of the story continues in *dinosaurs and the origin of birds*. In ecology, *biodiversity loss* compares present extinction rates with the background defined here. That comparison concerns rates: the documented losses of recent centuries are far below 75 % of species, but a high rate, if sustained, would lead there.
