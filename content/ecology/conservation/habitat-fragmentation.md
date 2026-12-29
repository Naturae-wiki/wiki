---
id: ecology/conservation/habitat-fragmentation
title: "Habitat fragmentation"
summary: "What happens when habitat is cut into pieces: smaller areas, edges, isolation and corridors."
prerequisites: [ecology/communities/island-biogeography, ecology/populations/metapopulations]
tags: [ecology, conservation, habitat-fragmentation, edge-effects, connectivity, corridors]
aliases: [frammentazione dell'habitat, effetto margine, corridoi ecologici]
references:
  - title: "Biology 2e, Preserving Biodiversity"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66710/index.cnxml"
    license: "CC-BY-4.0"
    note: "Reserves as islands, core habitat and edges, compact shapes, buffer zones, corridors between reserves, home range and reserve size."
  - title: "Degradation in carbon stocks near tropical forest edges"
    author: "Rebecca Chaplin-Kramer et al."
    url: "https://doi.org/10.1038/ncomms10158"
    license: "CC-BY-4.0"
    note: "Abstract, via PubMed: biomass within 500 m of the edge 25% lower on average than in the interior; 10% reductions extend to 1.5 km."
  - title: "Habitat fragmentation and its lasting impact on Earth's ecosystems"
    author: "Nick M. Haddad et al."
    url: "https://doi.org/10.1126/sciadv.1500052"
    license: "CC-BY-4.0"
    note: "Abstract, via PubMed: 70% of remaining forest within 1 km of an edge; experiments show biodiversity 13 to 75% lower; effects grow with time."
  - title: "Habitat fragmentation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Habitat_fragmentation"
    license: "CC-BY-SA-4.0"
    note: "Fragmentation per se as configuration at constant habitat amount; review with 381 significant effects, 76% positive (cites Fahrig 2017)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Seen from the air, a landscape cleared for farming often keeps a good deal of its forest, but in pieces: a wood on a hill, a strip along a river, a few hectares between fields. The hectares still standing are not equivalent to the same hectares in one block. Each piece holds small populations, much of it lies close to an edge, and animals and seeds must cross open ground to reach the next one. **Habitat fragmentation** is the division of continuous habitat into separate patches, and this page takes its effects one at a time.

## Loss and fragmentation are two things

When part of a forest is cleared, two quantities change. The **amount** of habitat falls, and its **configuration** changes: the number, size, shape and spacing of the patches. A road can divide a forest while removing very little of it.

In practice the two usually occur together, and many studies report their joint effect. The term **fragmentation per se** is used for the change in configuration at a constant amount of habitat. The distinction matters because the remedies differ. If the amount is what counts, any hectare saved is worth about the same; if configuration counts, its position does too.

Four changes follow when habitat is lost and divided:

1. less habitat in total;
2. smaller patches, with smaller populations;
3. more edge for each hectare;
4. greater distances between patches.

## Smaller patches lose species

A patch surrounded by fields resembles an island. According to the theory of [island biogeography](../communities/island-biogeography.md), a smaller area raises the extinction rate and leaves fewer species at equilibrium, approximately as $S = kA^z$, where $S$ is the number of species and $A$ the area. With $z = 0.25$, a fragment that keeps half of the area keeps $0.5^{0.25} = 0.84$ of the species, and one that keeps a tenth keeps $0.56$.

Species with large home ranges are likely to go early, because a small patch cannot feed even a few of them. The loss takes time. Just after isolation a fragment holds more species than it can support, and the excess, its extinction debt, disappears over years, decades or longer.

## Edges

Near the boundary of a forest there is more light and wind, the air is drier, and the temperature varies more than inside. Species of open land, some predators and weeds enter from outside. These **edge effects** fade with distance from the boundary. Let $d$ be the depth beyond which they can be neglected. The habitat deeper than $d$ is the **core**.

For a square patch of side $L > 2d$, a strip of width $d$ is removed on each side, so the core is a square of side $L - 2d$ and

$$
\text{core fraction} = \frac{(L-2d)^2}{L^2} = \left(1-\frac{2d}{L}\right)^2 .
$$

If $L \le 2d$ there is no core at all. **Limits:** for $L \gg d$ the edge fraction, $1-(1-2d/L)^2$, tends to $4d/L$. This is the perimeter $4L$ times the depth $d$, divided by the area $L^2$, as expected for a thin strip.

The depth depends on what is measured. Changes in light may be confined to a narrow belt, while a hunter or a fire can go much deeper. For a species that thrives at borders, the edge is the habitat.

## Worked example: one block or sixteen pieces

Take $400\unit{ha}$ of forest and an edge depth $d = 100\unit{m}$.

**One square block.** Since $400\unit{ha} = 4\unit{km^2}$, the side is $L = 2000\unit{m}$. The core fraction is $(1-0.1)^2 = 0.81$, so the core covers $324\unit{ha}$.

**Sixteen squares of $25\unit{ha}$.** Now $L = 500\unit{m}$ and the core fraction is $(1-0.4)^2 = 0.36$. Each square has $9\unit{ha}$ of core, for a total of $144\unit{ha}$.

The forest area is unchanged, yet more than half of the core has gone, and the total length of edge has risen from $8$ to $32\unit{km}$. The remaining core is also in separate parcels of $9\unit{ha}$. A species that needs $50\unit{ha}$ of undisturbed forest per territory could have several in the block and none in the pieces.

![Left: 400 ha of forest as one block and as 16 fragments; the dark core, deeper than 100 m, shrinks from 324 to 144 ha although the forest area is the same. Right: core fraction of a square fragment against its area, on a logarithmic scale, for edge depths of 50 m (solid), 100 m (dashed) and 200 m (dotted). Each curve is zero up to a minimum area. The two dots are the fragments of 25 ha and the block of 400 ha.](../../../figures/ecology/conservation/core-area-of-fragments.svg)

**A measured edge.** Satellite data from the tropics indicate that forest within $500\unit{m}$ of an edge holds on average 25% less biomass than the interior. Apply this to a square forest of side $4\unit{km}$. The fraction deeper than $500\unit{m}$ is $(1-0.25)^2 = 0.5625$, so $43.75\%$ lies in the edge zone, and the whole forest has $0.4375 \times 25\% \approx 11\%$ less biomass than its area suggests. A square of $1\unit{km}$ lies entirely in the zone, and the deficit is the full 25%. The estimate is conservative, since the same study found smaller reductions reaching farther in. About 70% of the world's remaining forest is reported to lie within $1\unit{km}$ of an edge.

## Isolation and the matrix

What lies between the patches is called the **matrix**. In the language of [metapopulations](../populations/metapopulations.md), it controls the colonisation rate $c$. A species persists in a network of patches only if recolonisation keeps up with local extinction. Fragmentation can act on both sides of the balance: smaller patches raise the extinction rate $e$, and greater distances lower $c$. The ratio $e/c$ rises, and with it the fraction of suitable patches the species needs.

A simple description of distance is an exponential: a fraction $e^{-x/\ell}$ of the dispersers gets as far as $x$, where $\ell$ is the mean distance travelled. With $\ell = 1\unit{km}$, 61% can reach a patch at $0.5\unit{km}$ but only 14% one at $2\unit{km}$. The length $\ell$ depends on the animal and on the matrix. A field may be a barrier for a forest beetle and no obstacle to a pigeon.

Isolation also reduces the exchange of genes. Small populations then lose variation and become inbred, which can lower survival and fertility.

## Corridors and the design of reserves

A **corridor** is a strip of habitat that connects patches, such as the trees along a river. It can let individuals recolonise empty patches, support declining populations and carry genes. Small patches used as **stepping stones** may do the same for species that can cross short gaps.

A corridor does not restore core area, because being narrow it is mostly edge. It works for the species that use it, and it can also carry fire, disease or invaders. Other measures act on the other effects: compact shapes reduce the edge, and a **buffer zone** of partly protected land softens it.

**Is one large reserve better than several small ones of the same total area?** Textbooks often answer yes, because of the core area. The species–area relation alone leaves the question open. With $z = 0.25$, suppose that one reserve holds 60 species. Each of four reserves of a quarter of the area holds $60 \times 0.25^{0.25} \approx 42$. If the four lists are identical, the total is 42 and the large reserve wins. If they differ by enough, because the places differ, the total exceeds 60. The answer depends on the overlap, and on whether the species found in the small ones can persist there.

## What the evidence shows

Long-running experiments, in which patches of different size and isolation are created on purpose, are reported to find biodiversity lower by 13 to 75% in fragmented habitat. A review by Lenore Fahrig instead looked at landscapes with the *amount* of habitat accounted for. Of 381 significant effects of fragmentation per se, 76% were positive.

The two results are not necessarily in conflict. The first compares patches, and a small isolated patch usually has fewer species than an equal area of continuous habitat. The second compares whole landscapes, in which many small patches may sample more kinds of places and favour species that like edges. How to weigh them is still debated.

## Common mistakes and limits

- **Attributing to configuration what is due to loss.** A fair comparison keeps the amount of habitat equal.
- **Counting species without asking which.** The number can stay constant while interior specialists are replaced by common species of open land.
- **Using one edge depth for everything.** The value of $d$ belongs to a process or a species, not to a forest.
- **Treating small patches as worthless.** They can hold species found nowhere else nearby, or link larger ones.
- **Taking the island analogy literally.** Unlike the sea, the matrix can be partly habitable, and it can be managed.

## Connections

This page applies [island biogeography](../communities/island-biogeography.md) and [metapopulations](../populations/metapopulations.md) to habitat divided by human activity. What happens inside a patch when numbers become very low is the subject of *extinction of small populations*, and the genetic side is treated in *gene flow and population structure*. Habitat loss is among the main causes discussed in *biodiversity loss*, and *climate change and species* adds a further reason to care about connections: a species whose suitable climate moves must be able to follow it.
