---
id: geology/stratigraphy-and-dating/unconformities
title: "Unconformities"
summary: "Gaps in the rock record: angular unconformities, disconformities and nonconformities, and what they say about uplift and erosion."
prerequisites: [geology/stratigraphy-and-dating/principles-of-stratigraphy]
tags: [stratigraphy, unconformity, erosion, geological-time]
aliases: ["discordanze stratigrafiche", "lacune stratigrafiche", "discordanza angolare"]
references:
  - title: "Unconformity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Unconformity
    license: CC-BY-SA-4.0
    note: "Checked: definition, hiatus, the types, short gaps in volcanic ash, Taum Sauk ages, ages of the rocks at Siccar Point."
  - title: "Hutton's Unconformity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hutton%27s_Unconformity
    license: CC-BY-SA-4.0
    note: "Checked: Arran and Jedburgh 1787, Siccar Point 1788 with Playfair and Hall, rock history from about 435 to 370 Ma, basal conglomerate, ripple marks."
  - title: "Lithostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lithostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: conformable and unconformable contacts, diastems, and the Texas disconformity with a gap of about 165 million years."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pile of sedimentary rock looks like a book with its pages in order. An **unconformity** is a place where pages are missing. It is a buried surface that separates younger rocks from older ones, formed when deposition stopped, and usually when erosion removed part of what was already there. Later the area received sediment again, and the old surface was covered. The missing time is the **hiatus**.

A gap may seem to be a lack of information. In fact it tells a story of its own: at that place, between two known dates, the ground was not collecting sediment, and often it was being lifted and worn down.

## The kinds of unconformity

Two layers are **conformable** if one followed the other without a significant break. Unconformable contacts are classified by what lies below the surface and at what angle.

- **Angular unconformity.** The older beds were tilted or folded, then eroded, and the younger beds lie across their cut edges. The two sets have different dips.
- **Nonconformity.** Sedimentary rock lies on eroded igneous rock, or on metamorphic rock that has lost its bedding. Granite and metamorphic rocks formed at depth, so they had to be brought to the surface first; a lava did not.
- **Disconformity.** The beds above and below are parallel, but the surface between them is eroded: it has channels, an ancient soil, or pebbles of the bed below.
- **Paraconformity.** The beds are parallel and there is no visible sign of erosion. Only fossils or dates reveal that time is missing.

Very short pauses between beds are called **diastems**. They are so common that a succession described as continuous is only continuous at the scale we can resolve.

![Sketches, not to scale, of the four kinds of unconformity; the thick line is the unconformity in each. Circles above the angular unconformity are pebbles of the older rock. The disconformity is cut by a filled channel. The paraconformity shows no erosion, but the fossil zones 4 to 6 are absent](../../../figures/geology/stratigraphy-and-dating/four-kinds-of-unconformity.svg)

One surface can change kind along its length. It may be angular where the older beds were folded and parallel some tens of kilometres away, where they were not. It may even disappear in the deep part of a basin, where deposition never stopped.

## How an angular unconformity forms: Siccar Point

James Hutton looked for such contacts to support his view that land is worn down, laid on the sea floor and raised again. He saw examples on Arran and near Jedburgh in 1787. In 1788, with John Playfair and James Hall, he reached the cliffs of Siccar Point in south-east Scotland, where gently sloping red sandstone rests on almost vertical beds of grey rock. The surface needs a chain of events, each of which must finish before the next can leave its mark:

1. About $435\unit{Ma}$ ago, in the Silurian, sand and mud settled in nearly flat layers on the floor of the Iapetus Ocean. Ripple marks on the beds confirmed for Hutton that they were once horizontal.
2. The sediment hardened into greywacke and mudstone.
3. The ocean closed, and the beds were folded until they stood almost upright, and were raised above the sea.
4. Erosion cut across their edges. Hard greywacke stood out as ribs, and its fragments collected in the hollows.
5. About $370\unit{Ma}$ ago, in the Late Devonian, rivers spread red sand over this surface. The fragments became a layer of pebbles at the base.
6. The whole was later tilted gently, raised and eroded again to the cliff of today.

The gap is roughly $435 - 370 = 65$ million years. Hutton had no way to measure it, but he could see that it had to be immense compared with human history.

**Undoing the tilt.** The younger beds were nearly flat when they formed, so their present dip was added later. To find how the older beds lay at the time of the erosion, rotate both sets until the younger is horizontal. If both dip in the same direction, the angles subtract: beds that now dip $80^\circ$ below a cover that dips $15^\circ$ stood at $65^\circ$ when they were buried. If the directions differ, the rotation is done on a [stereographic projection](../structural-geology/stereographic-projection.md).

## How much time is missing

The hiatus has two parts. One is the time during which nothing was laid down. The other is the time once recorded by rock that erosion then removed.

Suppose that sediment accumulated at a rate $a$, that erosion then acted at a rate $e$ for a time $\Delta t$, and that deposition resumed. Erosion removes a thickness $e\,\Delta t$, which had taken $e\,\Delta t/a$ to accumulate. The hiatus is

$$
H = \Delta t + \frac{e\,\Delta t}{a} = \Delta t\left(1 + \frac ea\right).
$$

If nothing is eroded, $e = 0$ and $H = \Delta t$, as it should be.

**Example.** Take $a = 50\unit{m}$ per million years and $e = 20\unit{m}$ per million years for 10 million years, from $100$ to $90\unit{Ma}$. Erosion removes $200\unit{m}$ of rock, which is a further 4 million years. The youngest bed left below the surface dates from $104\unit{Ma}$, and $H = 14$ million years. Dates taken just below and just above the contact therefore bracket the uplift, but do not give its start: here the erosion began 4 million years after the last preserved bed.

![Thickness of the pile of sediment in the worked example, against time. Deposition stops at 100 Ma, erosion (dashed) removes 200 m, and deposition resumes at 90 Ma. The bed at the 400 m level, 104 million years old, ends up directly below beds of 90 Ma. The shaded interval has no rock to represent it](../../../figures/geology/stratigraphy-and-dating/hiatus-from-accumulation-and-erosion.svg)

Real gaps range enormously. In Missouri, dolomite about 500 million years old lies on rhyolite of about 1500 million years: a billion years are missing at one surface. In Texas, Cretaceous limestone lies on parallel Permian limestone across a gap of about 165 million years. At the other extreme, tilted and cut layers of volcanic ash can be covered within hours, days or weeks. The angle and the roughness of the surface say little about the duration.

## Recognising one, and what it means

In the field the signs are beds that end against a surface, a sudden change of dip, a **basal conglomerate** with pieces of the rock below, a fossil soil, or a jump in the fossil zones. On a [geological map](../field-methods/geological-maps.md), one contact cuts across several older ones.

Two other contacts can look alike and must be excluded:

- **A fault** can also bring together beds of different dip and age. It shows crushed rock or scratches, and has no basal conglomerate or soil.
- **An intrusion** can lie below sediment. If the granite is younger, it has baked the sediment and sends veins into it. If the sediment is younger, it is not baked and may contain grains of the granite. In the first case there is no unconformity.

An unconformity shows that the surface stood where sediment could not stay. The cause may be uplift in an [orogeny](../tectonics-and-mountain-building/orogeny.md), a fall of the sea, or a change of currents on the sea floor. Folding below an angular unconformity points to deformation. A disconformity alone does not distinguish between raised land and a lower sea. For that, one compares the same level in other regions.

## Common mistakes

- **Reading the surface as an instant.** It stands for the whole hiatus, and its duration can vary along the surface, because erosion cuts deeper in some places.
- **"No rock, so nothing happened."** The missing time may include deposition, burial, folding and removal.
- **Confusing the names.** A *disconformity* has parallel beds. A *nonconformity* has crystalline rock below.
- **Assuming that parallel beds are continuous.** A paraconformity can hide millions of years.
- **Assuming that the lower beds are always the older.** This holds unless the whole pile was overturned.

## Connections

Unconformities follow from the [principles of stratigraphy](principles-of-stratigraphy.md), superposition and original horizontality above all. They are buried [landscapes](../geomorphology/landscape-evolution.md). They show why the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md) has to be pieced together from many sections by [correlation](stratigraphic-correlation.md), and they become the main boundaries in [sequence stratigraphy](sequence-stratigraphy.md).
