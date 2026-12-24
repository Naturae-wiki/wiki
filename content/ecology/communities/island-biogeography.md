---
id: ecology/communities/island-biogeography
title: "Island biogeography"
summary: "The number of species on an island as a balance of immigration and extinction, and the species–area relation."
prerequisites: [ecology/communities/species-diversity]
tags: [ecology, community, biogeography, islands, species-area-relation]
aliases: [biogeografia insulare, teoria dell'equilibrio insulare, relazione specie-area]
references:
  - title: "Biology 2e, Preserving Biodiversity"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66710/index.cnxml"
    license: "CC-BY-4.0"
    note: "MacArthur and Wilson 1967; effects of distance and area on immigration and extinction; reserves seen as islands."
  - title: "Biology 2e, The Biodiversity Crisis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66707/index.cnxml"
    license: "CC-BY-4.0"
    note: "Species-area relation; 90% habitat loss linked to 50% of species; fewer extinctions observed than predicted, possible delay."
  - title: "Insular biogeography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Insular_biogeography"
    license: "CC-BY-SA-4.0"
    note: "Mangrove islands in the Florida Keys: fumigation, recovery within a year, faster when near; rescue and target effects; SLOSS debate."
  - title: "Area, isolation and climate explain the diversity of mammals on islands worldwide"
    author: "Elisa Barreto, Thiago F. Rangel, Loïc Pellissier, Catherine H. Graham"
    url: "https://doi.org/10.1098/rspb.2021.1879"
    license: "CC-BY-4.0"
    note: "5592 islands: mammal richness rises with area and falls with isolation; area effect stronger when isolated; endemism; past land bridges."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Large islands usually have more species than small ones, and islands close to a continent more than remote ones. One could look for a reason in each island's own history: which species happened to arrive, and what the soil is like. In 1967 Robert MacArthur and Edward O. Wilson proposed something more general. The number of species on an island is like the level of water in a leaking bath with the tap open. New species keep arriving, resident species keep dying out, and the level settles where the two flows are equal. The number then stays roughly steady, although the species themselves go on changing.

## Two opposing rates

Consider an island and a **source pool** of $P$ species on the mainland that could live there. Let $S$ be the number of species present at time $t$, that is, the [richness](species-diversity.md) of the island.

The **immigration rate** $I$ is the number of species *new to the island* that establish themselves per year. It falls as $S$ rises, because more and more of the arrivals belong to species already there, and it is zero when $S = P$. The **extinction rate** $E$ is the number of species that disappear from the island per year. It rises with $S$, because there are more species to lose. "Extinction" here is local: the species usually survives elsewhere.

The simplest version treats all species alike and as independent. Each absent species has a probability $c$ per year of colonising, and each species present has a probability $e$ per year of dying out. There are $P-S$ absent species and $S$ present, so on average

$$
I = c\,(P - S), \qquad E = e\,S, \qquad \frac{\dd S}{\dd t} = c\,(P-S) - e\,S .
$$

Both $c$ and $e$ are measured in $\mathrm{yr^{-1}}$ and $I$ and $E$ in species per year.

## The equilibrium and its turnover

Setting $\dd S/\dd t = 0$ gives $cP = (c+e)S$, and so the equilibrium number of species

$$
S^* = \frac{c}{c+e}\,P .
$$

It is stable. Below $S^*$ immigration exceeds extinction and $S$ grows; above it the reverse holds. To see how fast, write $x = S - S^*$. Substituting, the constant terms cancel and $\dd x/\dd t = -(c+e)\,x$, so an island that starts empty fills as

$$
S(t) = S^*\left(1 - e^{-(c+e)t}\right),
$$

where the $e$ carrying the exponent is the base of natural logarithms.

At equilibrium the flows are equal but not zero. The **turnover** is the number of species replaced per year,

$$
T^* = e\,S^* = \frac{c\,e}{c+e}\,P .
$$

This is the distinctive claim of the theory. An island could keep a constant richness simply because nothing happens on it; the theory says that species are being exchanged all the time.

## Why distance and area matter

- **Distance acts mainly on immigration.** Fewer individuals cross a wide stretch of sea, so $c$ is smaller and $S^*$ is lower.
- **Area acts mainly on extinction.** A small island holds small populations, which chance, a storm or a bad year can wipe out more easily. So $e$ is larger and $S^*$ is lower.

These are first approximations. A large island is also a larger target for whatever drifts or flies past, which raises $c$ (the **target effect**). On a near island, newcomers of a species already present can prop up a failing population, which lowers $e$ (the **rescue effect**).

![Left: immigration rates (solid) for a near and a far island and extinction rates (dashed) for a small and a large one, with 200 species in the source pool. Dots mark the four equilibria; the dotted vertical joins two islands with the same 67 species but different turnover, small and near above, large and far below. Right: equilibrium number of species against area on logarithmic axes when the extinction probability falls as a power of area; the curves for a near (solid) and a far (dashed) island are almost straight at first and flatten towards the source pool.](../../../figures/ecology/communities/island-equilibrium-and-area.svg)

## A worked example with four islands

Take invented values: $P = 200$; $c = 0.03\unit{yr^{-1}}$ for a near island and $0.01$ for a far one; $e = 0.02\unit{yr^{-1}}$ for a large island and $0.06$ for a small one. For the near, large island

$$
S^* = \frac{0.03}{0.03+0.02}\times 200 = 120, \qquad T^* = 0.02 \times 120 = 2.4\ \text{species per year}.
$$

The time needed to go from empty to 90% of $S^*$ follows from $e^{-(c+e)t} = 0.1$, or $t_{90} = \ln 10/(c+e) = 2.303/0.05 = 46\unit{yr}$. In the same way:

| Island | $S^*$ | $T^*$ (species/yr) | $t_{90}$ (yr) |
|---|---|---|---|
| Near, large | $120$ | $2.4$ | $46$ |
| Near, small | $67$ | $4.0$ | $26$ |
| Far, large | $67$ | $1.3$ | $77$ |
| Far, small | $29$ | $1.7$ | $33$ |

The two islands in the middle have equal richness for opposite reasons. A single survey could not distinguish them. Repeated surveys could, since the small, near one exchanges its species three times as fast.

## The species–area relation

Across islands of one archipelago, the number of species is often well described by a power of the area $A$:

$$
S = k A^{z}, \qquad \log S = \log k + z \log A .
$$

On logarithmic axes this is a straight line of slope $z$. For sets of islands, $z$ is often found between about $0.2$ and $0.35$. The constant $k$ is the number of species at unit area, and depends on the group studied, the region and the unit of area.

Suppose that two islands of $100$ and $1000\unit{km^2}$ have $40$ and $72$ species of birds. Then

$$
z = \frac{\log_{10}(72/40)}{\log_{10}(1000/100)} = 0.255 ,
$$

so ten times the area gives $1.8$ times the species, not ten times. For an island of $5000\unit{km^2}$ the relation predicts $72 \times 5^{0.255} \approx 109$ species.

**The equilibrium model can produce such a curve.** Let the extinction probability fall with area as $e = e_1 A^{-x}$, where $A$ is measured in units of a chosen reference area and $e_1$ is the value of $e$ at that area. Then

$$
S^* = \frac{P}{1 + (e_1/c)\,A^{-x}} .
$$

On an island where extinction is much more likely than colonisation, the $1$ can be neglected and $S^* \approx (c/e_1)\,P\,A^{x}$: a power law with $z = x$. On a very large island $S^* \to P$ and the curve is flat, as it must be, because the island cannot receive more species than the source has. In between, the local slope on logarithmic axes is $x(1 - S^*/P)$. At a given area a remote island has a smaller $S^*$, and hence a steeper slope.

The equilibrium of flows is not the sole explanation. Larger islands also tend to contain more habitats, and part of the relation may come from that. The power law fits data that several mechanisms can produce, so a good fit does not prove the theory.

## Checking the theory

**An experiment.** Daniel Simberloff and Wilson fumigated several tiny mangrove islands in the Florida Keys, killing their insects and other arthropods, and followed the recolonisation. Within about a year the numbers of species had returned to near their earlier levels, sooner on islands nearer the source. A return to the former number is what a balance predicts.

**A world survey.** A study of mammals on 5592 islands found that richness rises with area and falls with isolation, and that area matters more on isolated islands, as the slope above suggests. It also found departures. Mammals that cannot fly still carry the mark of the last glacial maximum, when the sea was about $120\unit{m}$ lower and many islands were joined to continents. Such islands began with too many species for their size, not empty.

## Common mistakes and limits

- **Equilibrium is not a fixed list.** The number is steady on average; the names change.
- **The number also fluctuates.** Colonisation and extinction are chance events, so $S$ wanders around $S^*$.
- **Species are not identical or independent.** Good dispersers arrive first, a predator needs its prey, and competitors may exclude one another. With unequal species the lines for $I$ and $E$ become curves that sag below the straight ones, $I$ falling steeply at first and $E$ rising steeply at the end, but they still cross.
- **Speciation is left out.** On large, remote islands new species arise in place, and richness there owes much to them. Isolation lowers richness but tends to raise the share of species found nowhere else.
- **Reading the relation backwards.** If 90% of a habitat is destroyed, $S = kA^z$ with $z = 0.30$ leaves $0.1^{0.30} \approx 0.50$ of the species. Observed extinctions are often fewer. Losses may be delayed, and the calculation itself may overestimate them.
- **A reserve is not quite an island.** The farmland around a wood is not the sea: some species cross it or live in it. Whether one large reserve or several small ones of the same total area protect more species has been debated for decades, and the theory by itself does not settle it.

## Connections

The quantity explained here is the simplest measure in [species diversity](species-diversity.md), richness; the theory says nothing about evenness. The same pair of processes, colonisation and local extinction, applied to patches occupied by *one* species gives the theory of *metapopulations*, with a similar equation. *Habitat fragmentation* uses both to ask what happens when continuous habitat is cut into pieces, and adds the effects of edges and corridors. The causes behind $e$ are the subject of *extinction of small populations*, and *speciation* supplies the species that immigration does not.
