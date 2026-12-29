---
id: geology/stratigraphy-and-dating/sequence-stratigraphy
title: "Sequence stratigraphy"
summary: "Packages of sediment bounded by unconformities, systems tracts, and how sea-level change and subsidence control them."
prerequisites: [geology/stratigraphy-and-dating/stratigraphic-correlation, geology/stratigraphy-and-dating/unconformities]
tags: [stratigraphy, sea-level, sedimentary-basins, seismic-stratigraphy]
aliases: ["stratigrafia sequenziale", "sequenze deposizionali"]
references:
  - title: "Sequence stratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sequence_stratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: Sloss, Vail and Exxon, sequence boundaries, incised valleys, systems tracts and their limits, parasequences, stacking patterns, three controls, Book Cliffs, reservoirs."
  - title: "Sea level"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sea_level
    license: CC-BY-SA-4.0
    note: "Checked: relative and eustatic sea level, causes of eustatic change, land movements of millimetres per year."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine a coast where a river brings sand and mud. If the sea stays still, the river fills the shallow water and the shore advances. If the sea rises quickly, the shore retreats and mud settles where the beach used to be. If the sea falls, rivers cut into the old sea floor. Repeat this for millions of years and the margin of the continent becomes a stack of wedges, separated by erosion surfaces. **Sequence stratigraphy** reads that stack. Instead of grouping rocks by what they are made of, as [lithostratigraphy](lithostratigraphy.md) does, it groups them by the surfaces that divide them, which are treated as approximate time lines.

The method grew from the work of L. L. Sloss, who recognised six great packages, each bounded by unconformities, across the interior of North America. In the following decades his former student Peter Vail and colleagues at Exxon applied the idea to seismic reflection profiles, where such surfaces can be followed for long distances below ground.

## Accommodation: the room for sediment

**Eustatic** sea level is measured from a fixed point such as the centre of the Earth. It changes for the whole globe, when water is locked in ice or when the ocean basins change volume. **Relative** sea level is measured from a surface in the rocks, for example the floor of the basin. It rises if the sea rises or if the floor sinks. If $E(t)$ is eustatic sea level and $s$ the rate of subsidence, positive downwards, relative sea level $R$ changes at the rate

$$
\frac{\dd R}{\dd t} = \frac{\dd E}{\dd t} + s .
$$

The space between the sediment surface and the highest level to which sediment can build up, close to sea level near the coast, is called **accommodation**. A rise of $R$ creates it and deposition uses it up. When $R$ falls, space is destroyed and the exposed land is eroded. Three things therefore control the record: eustasy, [subsidence of the basin](../tectonics-and-mountain-building/sedimentary-basins.md) and sediment supply.

**When does the sea fall relative to the land?** Take a eustatic cycle $E = a\cos(2\pi t/T)$. Its fastest fall is $2\pi a/T$. Relative sea level falls, and an erosion surface can form, only if

$$
\frac{2\pi a}{T} > s .
$$

With $a = 20\unit{m}$, a total range of $40\unit{m}$, and $T = 1$ million years, the fastest fall is $126\unit{m}$ per million years. Where the basin sinks at $60\unit{m}$ per million years, relative sea level falls for $34\%$ of the cycle, by about $15\unit{m}$. Where it sinks at $150\unit{m}$ per million years, relative sea level never falls and the same global cycle leaves no exposure at all. A sea-level fall is thus not recorded equally everywhere. The large ice-age changes are another matter: $100\unit{m}$ in $100\,000$ years is $1000\unit{m}$ per million years on average, faster than most basins sink.

## Why the shoreline moves

Now add the sediment. Consider a slice of coast one metre wide. A volume $q$ of sediment arrives per year (in $\mathrm{m^2/yr}$ for each metre of width). The coastal plain, of length $L$, must be raised at the rate $r = \dd R/\dd t$ to keep up with the sea, which uses $rL$. What remains builds the shore outwards into water of depth $h$. Balancing volumes,

$$
q = rL + h\frac{\dd x}{\dd t}
\qquad\Rightarrow\qquad
\frac{\dd x}{\dd t} = \frac{q - rL}{h},
$$

where $x$ is the position of the shore, positive seawards. The units agree: $\mathrm{m^2/yr}$ over $\mathrm{m}$ is $\mathrm{m/yr}$.

Take $q = 5\unit{m^2/yr}$, $L = 40\unit{km}$ and $h = 40\unit{m}$. If $r = 0.1\unit{mm/yr}$, the plain takes $4\unit{m^2/yr}$ and the shore advances by $25\unit{m}$ per thousand years. If $r = 0.2\unit{mm/yr}$, the plain would need $8\unit{m^2/yr}$, more than arrives, and the shore retreats, at first by some $75\unit{m}$ per thousand years. The sea was rising in both cases. **Regression**, the seaward movement of the shore, does not require a falling sea, only enough sediment. When the sea falls the shore is forced to move seawards whatever the supply. This is called *forced regression*.

The balance is a sketch. It ignores compaction, waves and currents that carry sediment away, and the lateral switching of deltas.

## Sequence, surfaces and systems tracts

A **depositional sequence** is a relatively continuous, genetically related succession of beds, bounded above and below by [unconformities](unconformities.md) or by the surfaces that continue them seawards. That second part matters. Landwards, the boundary is an eroded surface with soils and valleys. In deep water, deposition never stopped, and the same surface passes into a **correlative conformity** with no gap.

Within a sequence, deposits formed during the same part of the cycle form a **systems tract**:

1. **Falling stage (FSST).** Relative sea level falls. The shore is forced seawards and downwards, while rivers cut valleys behind it.
2. **Lowstand (LST).** Relative sea level begins to rise slowly, but supply still exceeds the new space. The shore continues to advance. The tract ends at the *maximum regressive surface*.
3. **Transgressive (TST).** Accommodation grows faster than sediment can fill it. The shore moves landwards. The tract ends at the **maximum flooding surface**, often a thin, fossil-rich mud, because sand is trapped near the distant shore.
4. **Highstand (HST).** The rise slows, supply wins again, and the shore advances until the next fall.

![Computed model of one cycle, not a real basin. Top: eustatic sea level (dashed) falls and rises by 40 m in a million years; adding subsidence of 60 m per million years gives relative sea level (solid). Bottom: the sediment laid down with a constant supply of 5 square metres per year, with height measured from the sinking basin floor and exaggerated about 260 times. Thin lines are time lines. The thick solid line is the sequence boundary, the thick dashed line the maximum flooding surface. Valley erosion is not computed](../../../figures/geology/stratigraphy-and-dating/depositional-sequence-model.svg)

In the figure the four tracts come out of the two balances above and a constant supply. The shore moves out from $21$ to $62\unit{km}$ during the fall, reaches $68\unit{km}$ at the end of the lowstand, and is driven back to $-9\unit{km}$ by the flooding.

Authors do not all agree on names or limits. Some place the falling-stage deposits below the sequence boundary, as here, others above it. Older schemes have no separate falling stage. It is wise to check which scheme a paper uses.

At a smaller scale, a **parasequence** is a succession of beds bounded by flooding surfaces, typically shallowing upwards. How parasequences stack shows which side is winning: **progradational** sets step seawards (supply exceeds new space), **retrogradational** sets step landwards (space exceeds supply), and **aggradational** sets pile up vertically (the two are about equal).

## Reading it in real rocks

On **seismic profiles**, reflections tend to follow bedding surfaces, and their terminations reveal the boundaries: beds that lap onto a slope, or are cut off below an erosion surface. In **outcrops and cores**, a sequence boundary shows as an incised valley, with river sands resting abruptly on marine mud. This *basinward shift of facies* breaks the gradual order expected from [Walther's law](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md). Between the valleys the same surface may be only an old soil. A single river channel also has an eroded base, so the test is extent: a sequence boundary is regional and cuts deeper than individual channels.

The predictions are useful in the search for [oil and gas](../resources/petroleum-reservoirs-and-traps.md). Valley sands can store hydrocarbons, and the muds of the next flooding can seal them.

## Common mistakes and limits

- **"Every sequence is a global sea-level change."** Subsidence and supply act locally. While shores advanced in the Book Cliffs area of Utah, they were retreating to the north in Wyoming. A cycle is shown to be eustatic only by good dates in several independent basins, and how many ancient cycles pass this test is still debated.
- **Confusing depth of water with relative sea level.** Water can become shallower while relative sea level rises, if sediment fills it faster.
- **Taking a boundary as exactly one age.** The erosion surface forms over the whole fall, and the gap it hides grows landwards.
- **Matching wiggles without dates.** Most logs contain enough cycles to fit almost any curve.

## Connections

The page combines [stratigraphic correlation](stratigraphic-correlation.md) with the meaning of [unconformities](unconformities.md). Rapid eustatic cycles are driven by ice, whose rhythm is that of the [Quaternary](../earth-history/quaternary-period.md); slow ones, by the volume of the ocean basins, as in the high seas of the [Mesozoic](../earth-history/mesozoic-era.md). The river cutting that marks a sequence boundary is the response to a fall of [base level](../geomorphology/river-profiles-and-base-level.md).
