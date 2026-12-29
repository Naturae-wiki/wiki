---
id: geology/stratigraphy-and-dating/principles-of-stratigraphy
title: "Principles of stratigraphy"
summary: "Steno's laws of superposition, original horizontality and lateral continuity, and cross-cutting relations and inclusions."
prerequisites: [geology/weathering-and-sedimentary-rocks/sedimentary-environments-and-facies]
tags: [stratigraphy, relative-dating, superposition, cross-cutting-relations]
aliases: ["principi della stratigrafia", "principio di sovrapposizione", "principi di Stenone"]
references:
  - title: "Stratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Stratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: the list of principles, Steno's 1669 work, William Smith's use of strata and fossils from the 1790s."
  - title: "Law of superposition"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Law_of_superposition
    license: CC-BY-SA-4.0
    note: "Checked: statement of the law, limit for overturned strata, Dissertationis prodromus (1669)."
  - title: "Principle of original horizontality"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Principle_of_original_horizontality
    license: CC-BY-SA-4.0
    note: "Checked: statement and exceptions (dune faces, draped beds, beds that pinch out)."
  - title: "Cross-cutting relationships"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cross-cutting_relationships
    license: CC-BY-SA-4.0
    note: "Checked: types of cross-cutting relation, Hutton 1795 and Lyell 1830, bracketing a layer between two dated dykes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cliff of layered rock is a record of events, but it carries no dates. What can be read from it directly is order: this layer was there before that one, this fault moved after those beds had formed. **Stratigraphy** is the study of rock layers, or **strata**, and its first task is to turn geometry into a sequence of events.

The reasoning is the same as for a pile of papers on a desk. The sheet at the bottom was probably put down first. A coffee stain that goes through five sheets came after all five. If a torn scrap of one sheet is stuck inside another, the scrap is the older. A handful of such rules, applied patiently, can order the history of a whole region before a single age has been measured.

## The principles

The first three were set out by the Danish scientist Nicolas Steno in his *Dissertationis prodromus* of 1669.

- **Superposition.** In a succession that has not been overturned, each layer is younger than the one below it. A layer needs something to settle on, so its support must already exist.
- **Original horizontality.** Sediment settles under gravity in layers that are nearly horizontal. Beds that are now steep or folded were therefore, in most cases, moved after deposition.
- **Lateral continuity.** A layer extends sideways in all directions until it thins to nothing, passes into another kind of sediment, or meets the edge of the basin. If the same succession appears on both sides of a valley, the beds were once joined and the valley was cut later.

Two more principles deal with things other than layers.

- **Cross-cutting relations.** A feature that cuts another is the younger of the two. Steno had the idea; James Hutton (1795) and Charles Lyell (1830) developed it. The cutting feature can be a [fault](../structural-geology/faults.md), an [intrusion](../igneous-rocks-and-volcanism/igneous-intrusions.md), an erosion surface, a channel or an animal's burrow.
- **Inclusions.** A fragment is older than the rock that contains it. A pebble existed before the conglomerate; a block of wall rock caught in granite existed before the granite solidified.

A sixth principle, **faunal succession**, orders rocks by their fossils. William Smith put it to use in England from the 1790s, and it is the basis of [biostratigraphy](biostratigraphy-and-index-fossils.md).

All of these give a **relative** age: older or younger, not how many years.

## Reading a section step by step

The figure shows an invented section. Five beds, a tilting, a fault, a granite, an erosion surface and a dyke make ten events.

![Sketch of an invented section, not to scale. Beds 1 to 3 dip to the right; fault F and granite G cut them; the erosion surface U truncates all of these; beds 4 and 5 lie flat on it, with pebbles of the granite at the base of bed 4; the dyke K cuts beds 1, 4 and 5 and the surface U](../../../figures/geology/stratigraphy-and-dating/ordering-geological-events.svg)

1. Beds 1, 2 and 3 were laid down in that order (superposition).
2. They were nearly horizontal at first, and now they dip. So a tilting, T, came after bed 3.
3. The fault F displaces the contacts between beds 1, 2 and 3. It is younger than bed 3.
4. The granite G cuts beds 1, 2 and 3. It too is younger than bed 3.
5. The surface U cuts the tilted beds, the fault and the granite. Erosion came after all of them. A buried surface like this, which marks missing time, is an [unconformity](unconformities.md).
6. Bed 4 lies on U and contains pebbles of the granite. It is younger than both. Bed 5 follows.
7. The dyke K cuts bed 1, the surface U and beds 4 and 5. It is the youngest event.

**How much has been learned?** Ten events can be put in $10! = 3\,628\,800$ [orders](../../discrete-mathematics/combinatorics/permutations-and-combinations.md). The relations above fix the sequence

$$
1 < 2 < 3 < \{T,\ F,\ G\} < U < 4 < 5 < K ,
$$

where $<$ means "older than". Only the order of T, F and G is open, because in this section none of them affects another in a visible way. That leaves $3! = 6$ possible histories. An honest account keeps all six. One new outcrop could settle part of the question, for instance a place where the granite cuts across the fault without being displaced.

## Which way is up?

Superposition needs beds that are the right way up. In strongly [folded](../structural-geology/folds.md) regions a whole succession can be upside down, with the oldest bed on top. The test is to look for structures inside the beds that have a top and a bottom:

- mud cracks are open at the top and narrow downwards;
- in a graded bed the coarsest grains are usually at the base;
- [cross-bedding](../weathering-and-sedimentary-rocks/bedforms-and-sedimentary-structures.md) often curves gently into the base of its set and is cut off sharply at the top;
- roots branch downwards, and channels cut down into the older bed.

If several such **way-up indicators** agree, the direction of younging is known, whatever the present dip.

Contacts of igneous rocks need the same care. A sheet of basalt between two shales may be a lava flow or a sill. A flow bakes only the shale below it, since the upper shale did not yet exist, and pieces of the flow may be found in the sediment above. A sill bakes the shale on both sides, and is younger than both.

## Bracketing an age

Relative order becomes more powerful when a few numerical ages are available. Sedimentary beds are hard to date directly, but intrusions often can be [dated](radiometric-dating-principles.md).

**Example (invented values).** A shale $40\unit{m}$ thick lies on an erosion surface that truncates dyke A, dated to $96 \pm 2\unit{Ma}$. Dyke B, dated to $71 \pm 1\unit{Ma}$, cuts through the shale. Dyke A is older than the surface and the surface is older than the shale. Dyke B is younger than the shale. So

$$
96\unit{Ma} > t_\text{shale} > 71\unit{Ma}.
$$

The bracket is $25$ million years wide, and the shale may have formed in any part of it. The same numbers limit how slowly it can have built up. All $40\unit{m}$ fit into at most $25$ million years, so the mean rate was at least $40/25 = 1.6\unit{m}$ per million years, or $1.6\unit{\mu m}$ a year. If both errors are pushed outwards, the bracket is $98$ to $70\unit{Ma}$ and the minimum rate is $40/28 = 1.4\unit{m}$ per million years. The true rate could be much higher. The bracket gives a bound, not an estimate.

## Common mistakes and limits

- **Taking "horizontal" literally.** The sloping face of a dune, the front of a delta and mud draped over a rough sea floor are all inclined from the start. Regional bedding is what counts, not the laminae inside one bed.
- **Expecting a layer to go on for ever.** Beds thin out and change into other [facies](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md). A sheet of beach sand can be younger at one end than at the other, as explained in [lithostratigraphy](lithostratigraphy.md).
- **Reading time from thickness.** A metre of sand can settle in one storm, and a metre of deep-sea clay can take a very long time. A sharp bedding plane may hide more time than the beds on either side.
- **Using superposition where it does not apply.** It says nothing about sills, granites or caves filled with sediment, which are younger than the rock above them. A thrust fault can also carry old beds over young ones.
- **Reversing the inclusion rule.** Granite pebbles in a sandstone show that the granite is older. Pieces of sandstone in a granite show the opposite.

These rules rest on simple physics (gravity, and the fact that a thing must exist before it can be cut), so they apply equally to lava flows and to the layers of other rocky planets. They support [geological maps](../field-methods/geological-maps.md) and [cross-sections](../field-methods/geological-cross-sections.md), and together with fossils and radioactive clocks they built the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md).
