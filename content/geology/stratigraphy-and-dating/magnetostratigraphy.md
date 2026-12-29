---
id: geology/stratigraphy-and-dating/magnetostratigraphy
title: "Magnetostratigraphy"
summary: "Using the record of geomagnetic reversals preserved in rocks to correlate and date successions against the polarity time scale."
prerequisites: [geology/stratigraphy-and-dating/stratigraphic-correlation, geophysics/solid-earth/geomagnetism]
tags: [magnetostratigraphy, palaeomagnetism, geomagnetic-reversals, dating]
aliases: ["magnetostratigrafia", "scala delle polarità geomagnetiche"]
references:
  - title: "Magnetostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magnetostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: remanence types, sampling, demagnetisation, chron names, superchron limits 120.964 and 83.650 Ma, need for an independent age, Siwalik thickness and ages."
  - title: "Geomagnetic reversal"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geomagnetic_reversal
    license: CC-BY-SA-4.0
    note: "Checked: 2020 table of chron ages, 183 reversals in 83 million years, random pattern, duration of reversals, Kiaman superchron, history."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Now and then the Earth's magnetic field turns over, so that a compass needle would point south. The change affects the whole planet at almost the same moment, and many rocks record the field direction when they form. A pile of sediment is therefore marked with stripes, normal and reversed, like the black and white bars of a barcode. **Magnetostratigraphy** reads the barcode and looks for the same pattern in a reference sequence whose ages are known.

Its strength is that the signal is global and does not depend on the environment. A [fossil](biostratigraphy-and-index-fossils.md) species may be confined to warm seas, but a reversal is recorded in deep-sea mud, in river silt and in lava alike. Its weakness is that there are just two symbols, black and white. One stripe looks much like another, so the method needs help from a second source.

## How a rock records the field

Tiny grains of magnetic minerals carry a **remanent magnetisation**, one that stays when the field changes.

- **Lava** cools through the [Curie temperature](../../electromagnetism/fields-in-matter/ferromagnetism.md) of its magnetic minerals and keeps the direction of the field at that time (*thermoremanent* magnetisation).
- **Sediment** contains fine magnetic grains that turn partly into line with the field while they settle, or shortly after in the wet mud, and are then locked in place (*depositional* remanent magnetisation). Mudstones and fine siltstones work best, because small grains are aligned more easily.

By convention the field is **normal** when it has today's sense and **reversed** when it has the opposite. For a field close to a centred dipole, the page on [geomagnetism](../../geophysics/solid-earth/geomagnetism.md) shows that the inclination $I$, positive downwards, at latitude $\lambda$ obeys $\tan I = 2\tan\lambda$. At $35^\circ$ north, $I = 54.5^\circ$. A bed formed there in a normal field should therefore show a magnetisation pointing north and $54.5^\circ$ down. One formed in a reversed field points south and $54.5^\circ$ up. The two directions are exactly opposite, so telling them apart is much easier than measuring either of them precisely.

## From outcrop to polarity column

1. **Sampling.** Oriented cores are drilled at measured heights, normally at least three per site. The orientation in space must be recorded before the core is removed.
2. **Cleaning.** The magnetisation found at first, the *natural remanent magnetisation*, is usually a mixture. A later overprint, often parallel to today's field, lies on top of the old signal. Heating in steps, or applying an alternating field that is slowly reduced to zero, removes the less stable parts. What remains with a constant direction is the **characteristic remanent magnetisation**.
3. **Tilt correction.** The direction is rotated back by the dip of the bed.
4. **Averaging.** The directions of a site are combined with statistics for directions. From the mean one computes the position of the corresponding magnetic pole. A pole near geographic north means normal polarity, one near geographic south reversed.
5. **Drawing the column.** Normal intervals are black, reversed ones white. A body of rock with a single polarity is a **magnetozone** (polarity zone).

A useful check is the **reversal test**: the mean normal and reversed directions should be opposite. If they are not, an overprint has probably not been removed.

## The polarity time scale

The reference is the **geomagnetic polarity time scale**. In the 1960s it was built by dating lavas of known polarity, mainly with the [potassium-argon method](potassium-argon-and-argon-argon-dating.md). Its extension to older times came from the magnetic stripes of the [ocean floor](../tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md), where new crust is magnetised at the ridge and carried away on both sides.

An interval of one polarity is a **chron**. Chrons are numbered backwards from today, with *n* for normal and *r* for reversed; the most recent are also named after pioneers of the subject.

| Interval | Polarity | From (Ma) | To (Ma) |
|---|---|---|---|
| Brunhes (C1n) | normal | 0.773 | 0 |
| Matuyama | mostly reversed | 2.610 | 0.773 |
| - Jaramillo | normal | 1.076 | 1.008 |
| - Olduvai (C2n) | normal | 1.934 | 1.775 |
| Gauss (C2An) | mostly normal | 3.596 | 2.610 |

The reversals do not follow a cycle. At least $183$ took place in the last $83$ million years, on average one every $0.45$ million years, but the intervals range from tens of thousands of years to tens of millions. This irregularity is what makes the method work: a strictly periodic field would give a pattern that matched itself everywhere.

At the other extreme are the **superchrons**. The field stayed normal from about $121$ to $83.7\unit{Ma}$ in the Cretaceous, for some $37$ million years, and reversed for more than $50$ million years in the late Carboniferous and Permian. Rocks from such intervals offer almost no bars to read.

## Worked example: matching a section

The section in the figure is invented, but its polarity zones were computed from the real time scale. It is $95\unit{m}$ thick and sampled every $2\unit{m}$. A bed of volcanic ash at $45\unit{m}$ has been dated to $2.32 \pm 0.05\unit{Ma}$.

![Left: polarity column of an invented section sampled every 2 m; black is normal, white reversed. Right: height of each reversal plotted against its age on the polarity time scale, drawn along the bottom. The square is a dated ash bed. The slope of the line is the accumulation rate. The short normal interval near 1.2 Ma was missed by the sampling](../../../figures/geology/stratigraphy-and-dating/reversal-column-and-age-depth.svg)

**Anchoring.** The ash lies in a white zone. Over the whole error range of its age, $2.27$ to $2.37\unit{Ma}$, the field was in the reversed interval between $2.155$ and $2.610\unit{Ma}$. The black zone below the ash is thus the upper part of the Gauss, with its top at $33\unit{m}$. The other zones follow by counting up and down.

**Rates.** Plot height against age. Between the reversals at $5\unit{m}$ ($3.330\unit{Ma}$) and $61\unit{m}$ ($1.934\unit{Ma}$) the mean rate is

$$
\frac{61 - 5}{3.330 - 1.934} = \frac{56\unit{m}}{1.396\unit{Myr}} = 40\unit{m/Myr} = 0.040\unit{mm/yr}.
$$

Between $67\unit{m}$ ($1.775\unit{Ma}$) and $93\unit{m}$ ($0.773\unit{Ma}$) it is $26/1.002 = 26\unit{m/Myr}$. The accumulation slowed, a fact that no single date could have shown.

**Precision.** A reversal is located only to within half the sample spacing, $\pm1\unit{m}$. At $40\unit{m/Myr}$ this is $\pm25\,000$ years. The reversal itself is not instantaneous either. If it takes $1000$ to $10\,000$ years, it occupies $4$ to $40\unit{cm}$ of this sediment.

**A missing bar.** The time scale has a short normal interval, Cobb Mountain, from $1.221$ to $1.189\unit{Ma}$. At $26\unit{m/Myr}$ its $32\,000$ years make a zone only $0.8\unit{m}$ thick. Samples $2\unit{m}$ apart had about a $42\%$ chance of hitting it, and here they missed. Before calling this a gap in the rock, one would go back and sample more closely.

## Common mistakes and limits

- **Matching by appearance alone.** The thickness of a zone depends on both its duration and the accumulation rate. If the rate changes, or if some strata are missing, several matches may look equally good. At least one independent age, from an ash bed or from fossils, is needed.
- **Overlooking gaps.** An [unconformity](unconformities.md) can remove a whole pair of bars, and the column then looks complete but is wrong. Unlikely jumps in the calculated rate are a warning.
- **Trusting an uncleaned sample.** An overprint from the present field makes reversed rocks look normal.
- **Calling every swing of the field a reversal.** Short *excursions* start from one polarity and return to it.
- **Thinking that the method is independent.** The ages come from radiometric dating and, for the younger part, from astronomical cycles in sediments. Magnetostratigraphy transfers them to new places.
- **Going too far back.** No ocean floor still in place is older than about $180\unit{Ma}$. For earlier times the scale must be pieced together from sections on land and is less certain.

## Where it is used

The method is valuable in thick successions of river and lake deposits, where marine fossils are absent and ash beds are rare. The Siwalik sediments at the foot of the Himalaya are a well-known case: about $6000\unit{m}$ deposited between about $20$ and $0.5\unit{Ma}$, a mean of $0.31\unit{mm}$ a year. In deep-sea cores it links fossil zones to numerical ages. A reversal close to $2.6\unit{Ma}$, the base of the Matuyama, helps geologists to recognise the start of the [Quaternary](../earth-history/quaternary-period.md) far from its reference section. Together with fossils and marker beds it completes the tools of [stratigraphic correlation](stratigraphic-correlation.md).
