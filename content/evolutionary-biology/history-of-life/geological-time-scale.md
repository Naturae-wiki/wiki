---
id: evolutionary-biology/history-of-life/geological-time-scale
title: "Geological time scale"
summary: "How rocks are ordered and dated, the eons, eras and periods, and the depth of time in which life evolved."
prerequisites: [nuclear-physics/decays/radioactive-decay-law]
tags: [geological-time, stratigraphy, radiometric-dating, mass-extinctions, history-of-life]
aliases: [scala dei tempi geologici, tempo geologico, cronologia geologica]
references:
  - title: "Geologic time scale"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geologic_time_scale"
    license: "CC-BY-SA-4.0"
    note: "Principles of stratigraphy, rock units and time units, GSSP, rejection of the Anthropocene, and the ages 4567.3, 538.8, 251.902, 201.4 and 143.1 Ma."
  - title: "Biology 2e, Atoms, Isotopes, Ions, and Molecules: The Building Blocks"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66430/index.cnxml"
    license: "CC-BY-4.0"
    note: "Half-lives of carbon-14, potassium-40 and uranium-235 (rounded), and the limit of about 50,000 years for radiocarbon."
  - title: "Biology 2e, The Biodiversity Crisis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66707/index.cnxml"
    license: "CC-BY-4.0"
    note: "The five mass extinctions, their link with period boundaries, and the iridium layer at the end of the Cretaceous."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A layer of mudstone does not carry its date. What a geologist can see directly is order: this layer lies on that one, this fossil is found below that one. The geological time scale joins two kinds of knowledge. The first is a **relative** sequence, built from the order of rocks and fossils, which tells what came before what. The second is a set of **numerical** ages, obtained from radioactive decay, which tells how long ago. The names (Cambrian, Jurassic, Cretaceous) belong to the sequence; the numbers are measurements attached to it, and they are revised when better measurements arrive.

## Putting rocks in order

A few principles do most of the work.

- **Superposition.** In a pile of sedimentary layers that has not been overturned, each layer is younger than the one below it.
- **Original horizontality and lateral continuity.** Sediment settles in nearly flat sheets that extend sideways, so tilted or folded layers were deformed after they formed, and the two sides of a valley can be matched.
- **Cross-cutting relationships.** A fault or a vein of once-molten rock is younger than whatever it cuts.
- **Included fragments.** A pebble is older than the rock that contains it.
- **Faunal succession.** Fossil species follow one another in a consistent order from place to place, because a species arises once and, after extinction, does not return.

The last principle allows **correlation**: matching rocks in regions that are not physically connected. The best *index fossils* belonged to species that were abundant, widespread, easy to recognise and short-lived. No single place holds a complete record. Erosion and pauses in deposition leave gaps, called unconformities, and the global sequence is assembled from overlapping local ones.

## Attaching numbers

A mineral that takes in a radioactive parent isotope when it crystallises, and little or none of the daughter, works as a clock. Let $P$ be the number of parent atoms today and $D$ the number of daughter atoms produced by decay. Each decay turns one parent into one daughter, so the parent atoms at the start numbered $P_0 = P + D$. The [decay law](../../nuclear-physics/decays/radioactive-decay-law.md) gives $P = P_0 e^{-\lambda t}$, hence

$$P + D = P e^{\lambda t}, \qquad \frac{D}{P} = e^{\lambda t} - 1, \qquad t = \frac{1}{\lambda}\ln\left(1 + \frac{D}{P}\right),$$

with $\lambda = \ln 2 / t_{1/2}$. The ratio $D/P$ is dimensionless and $1/\lambda$ is a time, as required. If $D = 0$ the age is zero; if $D = P$ it is exactly one half-life.

The formula assumes that no daughter was present at the start (or that its amount can be corrected for) and that neither isotope has since entered or left the crystal. The mineral zircon meets these conditions well: it accepts uranium into its lattice and largely rejects lead. It also offers a test, because uranium has two long-lived isotopes that decay, through chains of short-lived intermediates, to two different isotopes of lead: $\mathrm{^{238}U}$ to $\mathrm{^{206}Pb}$ with a half-life of $4468\ \mathrm{Myr}$, and $\mathrm{^{235}U}$ to $\mathrm{^{207}Pb}$ with a half-life of $704\ \mathrm{Myr}$. If the two ages agree, the crystal has probably stayed closed; if they disagree, it has probably lost lead or contains older material.

Zircon grows in molten rock, so its age is that of a crystal, not of a fossil or of the sediment around it. A sand grain of zircon may be far older than the sandstone it ends up in. The most useful rocks are therefore beds of volcanic ash between fossil-bearing layers: their youngest crystals formed shortly before the eruption, and the ash settled almost at once.

## Worked example: a fossil between two ash beds

A fossil lies in shale between two ash beds. In zircons from the lower bed the ratio $\mathrm{^{206}Pb/^{238}U}$ is $0.0842$; in the upper bed it is $0.0821$. These are invented but realistic values. The decay constant is

$$\lambda_{238} = \frac{\ln 2}{4468\ \mathrm{Myr}} = 1.551\times10^{-4}\ \mathrm{Myr^{-1}},$$

so

$$t_\text{lower} = \frac{\ln 1.0842}{1.551\times10^{-4}} \approx 521.1\ \mathrm{Ma}, \qquad t_\text{upper} = \frac{\ln 1.0821}{1.551\times10^{-4}} \approx 508.6\ \mathrm{Ma}.$$

The order agrees with superposition, and the fossil is between $508.6$ and $521.1\ \mathrm{Ma}$ old: Cambrian. **Check with the second clock:** a crystal $521.1\ \mathrm{Myr}$ old should have $\mathrm{^{207}Pb/^{235}U} = e^{\lambda_{235} t} - 1 = 0.670$, with $\lambda_{235} = 9.846\times10^{-4}\ \mathrm{Myr^{-1}}$. A measured value clearly different from this would cast doubt on the date.

Suppose the shale is $20\ \mathrm{m}$ thick and the fossil lies $14\ \mathrm{m}$ above the lower bed. If the mud had accumulated at a constant rate, the fossil's age would be $521.1 - 0.70 \times 12.5 \approx 512.4\ \mathrm{Ma}$. This figure is only an estimate, because sedimentation is seldom steady. The bracket is what the evidence supports.

**Why not use radiocarbon?** Its half-life is about $5700$ years. After $50\,000$ years, or $8.8$ half-lives, about $0.2\%$ of the original carbon-14 is left, near the limit of what can be measured. After $66\ \mathrm{Myr}$ the expected fraction is about $10^{-3486}$: not one atom.

## The divisions and how they are defined

The largest units are eons, divided into eras, then periods, epochs and ages.

| Unit | From (Ma) | To (Ma) | Length (Myr) |
|---|---|---|---|
| Hadean eon | 4567 | 4031 | 536 |
| Archaean eon | 4031 | 2500 | 1531 |
| Proterozoic eon | 2500 | 538.8 | 1961 |
| Palaeozoic era | 538.8 | 251.9 | 287 |
| Mesozoic era | 251.9 | 66.0 | 186 |
| Cenozoic era | 66.0 | 0 | 66 |

The last three eras make up the **Phanerozoic** eon; everything earlier is informally called the Precambrian.

![Two vertical columns with the present at the top. Left: all of Earth history, 4567 to 0 Ma, where the Phanerozoic is a thin band at the top above the long Proterozoic, Archaean and Hadean; dots mark the rise of oxygen near 2400 Ma and early microbial mats near 3500 Ma. Right: the Phanerozoic enlarged 8.5 times, with its three eras, its periods and their starting ages; red arrows mark the five large mass extinctions, four of them at period boundaries.](../../../figures/evolutionary-biology/history-of-life/geological-time-scale-columns.svg)

Two vocabularies run in parallel. A *system* is a body of rock; a *period* is the time during which it formed. Cretaceous rocks belong to the Cretaceous System and were laid down during the Cretaceous Period.

For most of the Phanerozoic, a boundary is defined not by a number but by a point in a real outcrop, a **Global Boundary Stratotype Section and Point** (GSSP, or "golden spike"), usually chosen at an event that can be recognised elsewhere, such as the first appearance of a fossil species. The numerical age is then measured, with an uncertainty: the Triassic begins at $251.902 \pm 0.024\ \mathrm{Ma}$. In much of the Precambrian, where useful index fossils are scarce, most boundaries are instead agreed round numbers, such as $2500\ \mathrm{Ma}$.

Many period boundaries sit at large changes in the fossils, because those changes were what nineteenth-century geologists could see. The end of the Permian and the end of the Cretaceous are mass extinctions; the second is also marked by a clay rich in iridium, deposited after an asteroid impact. The units are therefore very unequal in length, and a boundary is not in itself a cause of anything.

## The depth of time

Of the $4567\ \mathrm{Myr}$ of Earth history, the Precambrian takes $(4567 - 538.8)/4567 = 88\%$. Compress the whole into one 365-day year. Fossil microbial mats, known from about $3.5\ \mathrm{Ga}$, appear about $280$ days before the end. The Cambrian begins $43$ days before the end, in mid-November; the dinosaurs other than birds disappear in the last week, $5.3$ days before midnight on 31 December. *Homo sapiens*, about $0.3\ \mathrm{Myr}$ old, occupies roughly the last $35$ minutes.

For most of this time life was microbial. The familiar history of animals and land plants fits almost entirely in the last seventh.

## Common mistakes and limits

- **"The rock scale is circular: fossils date rocks and rocks date fossils."** The order comes from superposition, observed in the field, and the numbers come from decay, measured in the laboratory. Each can contradict the other, and they are found to agree.
- **Treating the numbers as definitions.** Older books start the Cambrian at $542\ \mathrm{Ma}$, current charts at $538.8\ \mathrm{Ma}$. The boundary was not moved; its date was measured better.
- **Dating a sedimentary rock by its grains.** The youngest grain gives only a maximum age for the deposit.
- **Reading first appearance as origin.** The oldest known fossil is a minimum age for its group, which existed for some time before leaving a trace.
- **Confusing dates and durations.** $\mathrm{Ma}$ is a date before present; $\mathrm{Myr}$ is a length of time.
- **Assuming that every proposed unit is official.** The Anthropocene was rejected as a formal epoch in 2024, although the word remains in wide use.

## Connections

The page rests on the [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md), used here to turn a ratio of isotopes into an age. *Fossils and taphonomy* asks which organisms leave a record in the layers ordered here. The *origin of life* falls in the Hadean or early Archaean, the *Great Oxidation Event* near the start of the Proterozoic, and the *Cambrian explosion* at the start of the Phanerozoic. Molecular clocks, which estimate when lineages separated from differences between DNA sequences, usually need dated fossils for calibration and so depend on this scale.
