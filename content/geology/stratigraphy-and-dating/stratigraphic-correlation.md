---
id: geology/stratigraphy-and-dating/stratigraphic-correlation
title: "Stratigraphic correlation"
summary: "Matching rock units between distant sections with lithology, fossils, marker beds and well logs, and the chronostratigraphic framework."
prerequisites: [geology/stratigraphy-and-dating/lithostratigraphy, geology/stratigraphy-and-dating/biostratigraphy-and-index-fossils]
tags: [stratigraphy, correlation, marker-beds, chronostratigraphy, well-logs]
aliases: ["correlazione stratigrafica", "cronostratigrafia"]
references:
  - title: "Marker horizon"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Marker_horizon
    license: CC-BY-SA-4.0
    note: "Checked: definition, ash, impact and coal beds as markers, the iridium layer and its use with fossils."
  - title: "Global Boundary Stratotype Section and Point"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Global_Boundary_Stratotype_Section_and_Point
    license: CC-BY-SA-4.0
    note: "Checked: criteria, 81 of 101 ratified, Klonk 1972, Fortune Head and Treptichnus pedum 4 m below the point, ages fixed by number in the Precambrian."
  - title: "Chronostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Chronostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: rock units and time units, use of igneous rocks to bracket ages of fossil assemblages."
  - title: "Chemostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Chemostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: aims, carbon and oxygen isotope signals, transfer of ages to sections that cannot be dated."
  - title: "Lithostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lithostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: key beds, gamma-ray, density and resistivity logs in correlation, difficulties and the effect of well spacing."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two cliffs stand a hundred kilometres apart, with valleys and fields between them. Both show limestone, then shale, then sandstone. Is the shale of the first cliff the same bed as the shale of the second? Was it laid down at the same time? These are different questions, and **stratigraphic correlation** is the work of answering them. It links separate sections into one picture, and it is the reason why a history of the Earth can be written although no single place records all of it.

The key warning comes first. Rocks can be matched by *what they are* or by *when they formed*, and the two matches need not agree.

## Same rock or same time

**Lithological correlation** joins bodies of the same rock type: the units of [lithostratigraphy](lithostratigraphy.md). **Time correlation** joins points of the same age. Suppose that a beach moves seawards for a long time. At each moment sand gathers at the shore and mud further out, so in the end a continuous sheet of sand lies on mud. But the sand is older on the landward side and younger on the seaward side. Such a unit is called **diachronous**: its boundary cuts across time.

The effect is easy to estimate. If the shore advances at $20\unit{km}$ per million years, the base of the sand in two wells $50\unit{km}$ apart differs in age by $50/20 = 2.5$ million years. A geologist who drew the base of the sand as a time line would be wrong by that much.

A good time marker must therefore form quickly, spread widely and be recognisable without doubt.

## The tools

- **Fossils.** The first and last appearances of species, described in [biostratigraphy](biostratigraphy-and-index-fossils.md), are the most widely used markers in rocks of the last 540 million years. A species needs time to spread and may avoid some environments, so its first appearance is not exactly simultaneous everywhere.
- **Marker beds.** An ash fall settles over a wide area within days or weeks, and each eruption tends to have its own chemical fingerprint. Ash turned to clay is called bentonite. The thin clay rich in iridium left by the [end-Cretaceous impact](../earth-history/end-cretaceous-impact.md) can be followed around the world. Coal seams and black shales cover shorter distances and longer times.
- **Well logs.** Most of a basin lies underground, so instruments are lowered into boreholes to record gamma rays, density, electrical resistivity and other properties against depth. Gamma-ray logs are popular because clay-rich rock usually contains more potassium, uranium and thorium than clean sand or limestone. The peaks and troughs of neighbouring wells are then matched by their shape.
- **Chemistry.** The ratios $\mathrm{{}^{13}C/{}^{12}C}$ and $\mathrm{{}^{18}O/{}^{16}O}$ in shells and limestone follow changes in the oceans. A sharp excursion can be matched between continents. This is **chemostratigraphy**.
- **Magnetism.** Reversals of the Earth's field are practically simultaneous over the globe. They have [their own page](magnetostratigraphy.md).

Each signal can mislead when used alone. Reversals all look alike, ash beds resemble one another, and log peaks repeat. An independent marker, often a fossil, tells which of the possible matches is right. For the end of the Cretaceous, the iridium is used together with the disappearance of many planktonic foraminifera and the arrival of the first species of the next stage.

## A worked example: finding a gap

If two sections share several markers, a simple plot shows more than a drawing with tie lines. Put the height of each marker in section A on one axis and its height in section B on the other. This is **graphic correlation**.

Let the accumulation rates be $a_A$ and $a_B$. During a time $\dd t$ the two sections grow by $\dd h_A = a_A\dd t$ and $\dd h_B = a_B\dd t$, so points of equal age lie on a line of slope

$$
\frac{\dd h_B}{\dd h_A} = \frac{a_B}{a_A} .
$$

A straight line means that the ratio of the rates stayed constant. A horizontal step means that A kept growing while B gained nothing.

| Marker | Height in A (m) | Height in B (m) |
|---|---|---|
| ash X | 12 | 5 |
| first appearance of a species | 30 | 14 |
| carbon isotope peak | 48 | 23 |
| ash Y | 72 | 27 |

The first three points give slopes $(14-5)/(30-12) = 0.5$ and $(23-14)/(48-30) = 0.5$: B grew half as fast as A. If that had continued, ash Y would lie at $23 + 0.5\times24 = 35\unit{m}$ in B. It lies at $27\unit{m}$. Eight metres are missing, equivalent to $16\unit{m}$ in A.

![Invented data. Left: gamma-ray curves of two sections, with four shared markers joined by dashed lines; the shaded wedge is the part of A that has no counterpart in B. Right: heights of the same markers plotted against each other. The slope of one half says that B grew half as fast; the flat step is the gap, here placed at 25 m in B by matching the shape of the logs](../../../figures/geology/stratigraphy-and-dating/correlation-of-two-sections.svg)

Now add ages. Suppose the ashes are dated at $94.20 \pm 0.05\unit{Ma}$ and $93.60 \pm 0.05\unit{Ma}$. Section A grew by $60\unit{m}$ in $0.60$ million years, or $100\unit{m}$ per million years. If that rate was steady, the gap in B lasts $16/100 = 0.16$ million years. The uncertainty of the interval between the ashes is $\sqrt{0.05^2 + 0.05^2} = 0.07$ million years, or $12\%$, and the rate inherits it.

The markers alone do not say where the gap lies in the four metres of B between the isotope peak and ash Y, nor whether it is one gap or simply slow deposition. The log, or a visible [erosion surface](unconformities.md), must decide.

## The global framework

To compare distant regions, geologists need common units. **Chronostratigraphic** units are bodies of rock formed during a stated span of time. **Geochronologic** units are the spans themselves. The two run in parallel: eonothem and eon, erathem and era, system and period, series and epoch, stage and age. So a fossil is found *in* the Upper Cretaceous Series, and the animal lived *during* the Late Cretaceous Epoch. Upper and lower are for rocks, late and early for time.

The base of a stage is fixed at a point in a real outcrop, the **Global Boundary Stratotype Section and Point** (GSSP), or "golden spike". The section should be thick, continuous, little deformed and open to researchers, with a main marker and several secondary ones. The base of the Devonian was the first to be fixed, at Klonk in what is now the Czech Republic, in 1972. As of 2025, 81 of the 101 stages that need such a point have one. For most of the Precambrian, where useful fossils are scarce, boundaries are set simply as round numbers of years.

Fixing the point, not the fossil, has a purpose. The base of the Cambrian at Fortune Head in Newfoundland was placed at the lowest known occurrence of the [trace fossil](trace-fossils.md) *Treptichnus pedum*. Later the trace was found four metres *below* the point. The definition did not move, but the marker lost part of its value, and some geologists propose a new section.

Ages in years come mostly from igneous rocks, since fossils and most sediments cannot be dated directly. An ash bed gives the age of its level. A dyke that cuts the strata gives a minimum age, and an eroded basement below them a maximum. Correlation then carries the numbers to sections with nothing datable.

## Common mistakes

- **Matching rock types and calling it time.** Similar environments make similar rocks at different times.
- **Assuming constant thickness.** Beds thin, pinch out and are cut by unconformities. Closer wells reduce the risk.
- **Reading a missing fossil as a missing time.** The species may simply not have lived there, or not have been preserved.
- **Interpolating as if deposition were steady.** An age between two ashes is an estimate. Hidden pauses make it uncertain by more than the errors of the dates.

## Connections

Correlation puts to work the [principles of stratigraphy](principles-of-stratigraphy.md) and provides the evidence behind the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md). [Sequence stratigraphy](sequence-stratigraphy.md) uses surfaces instead of beds as markers, and [geological cross-sections](../field-methods/geological-cross-sections.md) draw the result.
