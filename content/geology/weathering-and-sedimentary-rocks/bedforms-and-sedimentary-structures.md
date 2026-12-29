---
id: geology/weathering-and-sedimentary-rocks/bedforms-and-sedimentary-structures
title: "Bedforms and sedimentary structures"
summary: "Ripples, dunes and plane beds, cross-bedding, graded beds and mud cracks, and what they record about flow and environment."
prerequisites: [geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport]
tags: [sedimentology, bedforms, cross-bedding, sedimentary-structures, palaeocurrents]
aliases: [forme di fondo, strutture sedimentarie, stratificazione incrociata]
references:
  - title: "Bedform"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bedform
    license: CC-BY-SA-4.0
    note: "Checked: sequence of bedforms with increasing flow, lower and upper regimes, parting lineation, role of grain size and depth, debate on how bedforms start."
  - title: "Sedimentary structures"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sedimentary_structures
    license: CC-BY-SA-4.0
    note: "Checked: antidunes, graded and reverse-graded beds, flute casts, mud cracks and syneresis cracks, hummocky stratification, load structures, burrows."
  - title: "Cross-bedding"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cross-bedding
    license: CC-BY-SA-4.0
    note: "Checked: origin on lee slopes, foresets near 34 degrees, tabular and trough sets, the 6 cm limit for cross-lamination, misleading directions from troughs, herringbone sets."
  - title: "Ripple marks"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ripple_marks
    license: CC-BY-SA-4.0
    note: "Checked: current, wave and wind ripples, asymmetric wave ripples, climbing ripples and high sediment supply."
  - title: "Turbidite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Turbidite
    license: CC-BY-SA-4.0
    note: "Checked: order of the Bouma sequence and why it is seldom complete."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk along a sandy stream and the bed is rarely flat. Water arranges loose grains into small ridges, larger ridges, or, when it runs very fast, a smooth streaming sheet. The shape depends on the flow, so it is a kind of current meter. If sand keeps arriving, parts of these shapes are buried and may turn to stone. A geologist who finds them can say which way a river ran hundreds of millions of years ago, whether the water was moved by waves or by a current, whether the mud dried in the sun, and even whether the rock has since been turned upside down.

## Two words: bedform and structure

A **bedform** is a shape on the surface of loose sediment made by a moving fluid. A **sedimentary structure** is a feature inside or on a layer of sediment or rock, formed at the time of deposition or soon after. Some structures, such as mud cracks and burrows, owe nothing to bedforms.

## What a stronger flow does to sand

Suppose water flows in one direction over sand and speeds up. Once the [threshold of motion](erosion-and-sediment-transport.md) is passed, the usual sequence is:

| Regime | Bed | Look | Trace in rock |
|---|---|---|---|
| lower | plane bed, little transport | flat | flat laminae |
| lower | ripples | centimetres high | small cross-laminae |
| lower | dunes | decimetres to metres high | cross-beds |
| upper | plane bed, intense transport | flat, with faint streaks | flat laminae with *parting lineation* |
| upper | antidunes | in phase with surface waves | faint low-angle laminae, seldom kept |

Not every sand passes through every stage: grain size and depth matter too, and some stages may be skipped. The lower plane bed belongs to coarse sand, while finer sand passes straight to ripples. How the first ripple starts is still debated. A small defect may trap grains and disturb the flow downstream of it, or the whole moving layer may become unstable at once.

In the lower regime the water separates from the bed behind each crest and leaves a sheltered eddy. In the upper regime the flow follows the bed closely. Antidunes appear when the water moves about as fast as its own surface waves, that is, when the [Froude number](../../structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow.md) $\mathrm{Fr} = U/\sqrt{gh}$ is near or above 1, with $U$ the mean speed and $h$ the depth. In $0.1\unit{m}$ of water this needs only $1.0\unit{m/s}$, but in $3\unit{m}$ it needs $5.4\unit{m/s}$. Antidunes therefore favour shallow, fast water.

**Ripples from waves and wind.** Under waves the water swings to and fro. The ripples tend to be symmetrical, with sharp crests, rounded troughs and long, fairly straight crest lines. Symmetry is a guide, not a proof: waves near the shore push harder one way and make asymmetric ripples. Wind builds ripples too, mainly by the impact of hopping grains, as described in [wind as a geological agent](../geomorphology/aeolian-processes.md).

## Cross-bedding: the memory of a moving slope

Grains climb the gentle upstream (**stoss**) side of a ripple or dune, collect at the crest and slide down the steep downstream (**lee**) side, which stands near the angle of repose, up to about $34°$. The form migrates downstream by adding one inclined layer, or **foreset**, after another. If the next dune does not remove everything, a package of inclined layers between two erosion surfaces survives, called a **set**. This is **cross-bedding**, or *cross-lamination* if the sets are thinner than about $6\unit{cm}$. The layers were deposited at a slope; they were not tilted later. In a normal current the foresets dip *downstream*.

**How much sand moves?** Let a triangular dune have height $H$ and wavelength $L$. Its cross-section is $HL/2$, and the whole of it passes a fixed point in the time $L/c$, where $c$ is the migration speed. The mean volume of sand (with pores) passing per unit time and width is

$$
q = \frac{HL/2}{L/c} = \frac{cH}{2}.
$$

For $H = 0.5\unit{m}$ and $c = 5\unit{m}$ per day, $q = 1.25\unit{m^2}$ per day. With 40% pores and quartz of density $2650\unit{kg/m^3}$, that is about $2000\unit{kg}$ of grains per day for each metre of river width. (The flux at the crest is twice as large, $cH$, as for [desert dunes](../geomorphology/deserts-and-dunes.md).)

**How much of a dune is preserved?** Let the bed rise at speed $v_a$ while the dunes move at $c$. The troughs climb at an angle $\zeta$ with $\tan\zeta = v_a/c$. The next trough arrives after a time $L/c$, when the bed has risen by $v_aL/c$. So the thickness of the set left behind is

$$
s = L\tan\zeta = \frac{v_a}{c}\,L .
$$

![Cross-sections of dunes 10 m long and 1 m high that migrate while the bed rises, calculated for two rates; the vertical scale is enlarged 2.4 times and the true lee slope is 30 degrees. Red lines are the paths of the troughs, which bound the sets, and thin lines are foresets. The sets are 25 cm thick on the left and 60 cm on the right](../../../figures/geology/weathering-and-sedimentary-rocks/climbing-dunes-cross-beds.svg)

With $L = 10\unit{m}$, $c = 5\unit{m}$ per day and a bed rising $2\unit{cm}$ per day, already a fast rate that would build $7\unit{m}$ in a year, $s = 4\unit{cm}$: 8% of a dune $0.5\unit{m}$ high. A set normally records only the foot of the dune, and its thickness is a *minimum* for the height. The case $v_a = 0$ gives $s = 0$: equal dunes on a bed that does not rise leave nothing. When much sand falls from suspension, ripples climb steeply and even the stoss sides can be kept. These are **climbing ripples**, a sign of rapid deposition.

Straight-crested dunes make flat-based **tabular** sets. Curved crests with scour pits in front make scoop-shaped **trough** sets.

## Graded beds: a current running out of strength

In a **graded bed** the grains become finer upwards. Coarse grains settle first. A cloud of mixed sediment $100\unit{m}$ deep in still water shows the effect. A sphere of quartz $0.25\unit{mm}$ across falls at about $3.4\unit{cm/s}$ and lands in 50 minutes. At $0.05\unit{mm}$ it needs 13 hours, and at $0.005\unit{mm}$ about 51 days.

The best-known graded beds are **turbidites**, laid down by turbidity currents, dense mixtures of water and sediment that rush down underwater slopes. As such a current slows, it leaves the *Bouma sequence*: graded coarse sand, then flat laminae, ripple cross-laminae, fine silt laminae and finally mud. This is the table of bedforms read backwards, from strong flow to weak. Complete sequences are unusual, because the next current may cut away the top, and distant sites receive only the fine part. Debris flows often do the reverse, with coarser grains upwards.

## Marks on bedding surfaces

- **Mud cracks** form when wet mud dries and shrinks into polygons. The cracks taper downwards and fill with later sediment. They show that the mud was exposed to air. *Syneresis cracks* look similar but form under water when its salinity changes.
- **Flute casts** are scoops cut in mud by a current and filled with sand. They are deep and blunt at the upstream end and fade out downstream.
- **Load casts and flames** form when sand sinks into softer wet mud, which squeezes up between the lobes.
- [Burrows](../stratigraphy-and-dating/trace-fossils.md) record animals and can erase the layering altogether.

![Four structures seen in vertical section, with the original top upwards: grains become finer upwards, crests of wave ripples point up, mud cracks taper down, and flute casts bulge down with the blunt end facing the current. Sketches, not to scale](../../../figures/geology/weathering-and-sedimentary-rocks/way-up-structures.svg)

These features give the **way up** of a bed. In folded mountains a layer may be overturned, and then every age relation read from the [order of the strata](../stratigraphy-and-dating/principles-of-stratigraphy.md) would be reversed. Cross-beds help as well: foresets commonly curve to meet the base of a set gently and are cut off sharply at the top.

## Reading an environment

One structure seldom identifies an environment; a combination may. Large sets of well-sorted sand suggest wind dunes. Trough sets above an eroded base, passing up into rippled sand and mud, suggest a river. Sets dipping in opposite directions (*herringbone*) point to tides. Low mounds and hollows without a preferred direction, **hummocky cross-stratification**, are linked to storm waves on a shallow sea floor. See [sedimentary environments and facies](sedimentary-environments-and-facies.md).

The dip directions of many foresets give the **palaeocurrent**. If the beds were tilted later, the tilt must first be removed.

## Common mistakes and limits

- **Taking cross-beds for tilted strata.** The surfaces above and below the set show the original horizontal, approximately.
- **Measuring one face.** A vertical cut gives only an apparent dip. In trough sets foresets can point almost anywhere within half a circle; the axis of the trough is what counts.
- **"Flat laminae mean slow water."** They form in the fastest flows as well. Look for parting lineation, the mark of the fast case.
- **"Dune height equals set thickness."** It is usually much larger.
- **Expecting a fixed speed for each bedform.** It changes with grain size and depth, and beds need time to adjust.

## Connections

The forces on the grains are treated in [erosion and sediment transport](erosion-and-sediment-transport.md). Burial and [diagenesis](diagenesis-and-lithification.md) turn these layers into rock, and the material itself is the subject of [clastic sedimentary rocks](clastic-sedimentary-rocks.md).
