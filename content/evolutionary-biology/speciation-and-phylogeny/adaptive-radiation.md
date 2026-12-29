---
id: evolutionary-biology/speciation-and-phylogeny/adaptive-radiation
title: "Adaptive radiation"
summary: "The rapid split of one lineage into many with different ways of life, with island finches, cichlid fish and other examples."
prerequisites: [evolutionary-biology/speciation-and-phylogeny/speciation]
tags: [adaptive-radiation, speciation, ecological-opportunity, diversification, cichlids]
aliases: ["Radiazione adattativa", "Radiazione evolutiva"]
references:
  - title: "Adaptive radiation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Adaptive_radiation
    license: CC-BY-SA-4.0
    note: "Four criteria; numbers and ages for Darwin's finches, silverswords and Lake Victoria cichlids; the six Anolis types."
  - title: "Biology 2e, The Biodiversity Crisis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66707/index.cnxml
    license: CC-BY-4.0
    note: "Lake Victoria: about 500 cichlid species, their diets, lake about 15,000 years old in its present form, losses after the Nile perch."
  - title: "Biology 2e, Understanding Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66518/index.cnxml
    license: CC-BY-4.0
    note: "Beaks and food in Galápagos finches; the Grants' measurements on Daphne Major."
  - title: "The coincidence of ecological opportunity with hybridization explains rapid adaptive radiation in Lake Mweru cichlid fishes"
    author: "Joana I. Meier, Rike B. Stelkens, Domino A. Joyce, et al."
    url: https://doi.org/10.1038/s41467-019-13278-z
    license: CC-BY-4.0
    note: "Lakes Mweru and Bangweulu; more than 30 African lakes with radiations; hybrid origin of the Victoria radiation."
  - title: "Competition among small individuals hinders adaptive radiation despite ecological opportunity"
    author: "Hanna ten Brink, Ole Seehausen"
    url: https://doi.org/10.1098/rspb.2021.2655
    license: CC-BY-4.0
    note: "Sources of ecological opportunity; about 50 fish lineages in Lake Victoria, of which only haplochromine cichlids radiated."
  - title: "Faster Speciation and Reduced Extinction in the Tropics Contribute to the Mammalian Latitudinal Diversity Gradient"
    author: "Jonathan Rolland, Fabien L. Condamine, Frédéric Jiguet, Hélène Morlon"
    url: https://doi.org/10.1371/journal.pbio.1001775
    license: CC-BY-4.0
    note: "Phylogeny of 5,020 mammal species covering about 170 Myr, used for the comparison rate."
  - title: "Semicircular canals in Anolis lizards: ecomorphological convergence and ecomorph affinities of fossil species"
    author: "Blake V. Dickson, Emma Sherratt, Jonathan B. Losos, Stephanie E. Pierce"
    url: https://doi.org/10.1098/rsos.170058
    license: CC-BY-4.0
    note: "Six anole types evolved independently on the four Greater Antilles, with some exceptions; where each type lives (introduction)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A few small birds reach a remote group of islands. No woodpeckers live there, no warblers, few seed eaters. Some millions of years later their descendants include birds that crack hard seeds, birds that pick insects from leaves and birds that probe cactus flowers. An **adaptive radiation** is the rapid multiplication of one lineage into many species that differ in their way of life and in the traits that serve it. Two things happen together: [speciation](speciation.md) and ecological divergence. The picture to keep is a crowd entering an empty theatre: seats fill fast at first, and more slowly as fewer remain.

## What must be shown

Many species in one place are not enough. Four criteria are commonly used:

1. **Common and recent ancestry.** The species descend from a shared ancestor, not from many separate arrivals.
2. **Correlation between traits and environment.** For example, thick beaks go with hard seeds.
3. **Usefulness of the traits.** The match in point 2 must have a function: birds with thick beaks do crack hard seeds better.
4. **Rapid speciation.** New species appeared in one or more bursts, at about the time of the ecological divergence.

The criteria separate this from its neighbours. If a lineage splits into many species that live in much the same way, for instance because a mountain range isolates many valleys, the radiation is called **non-adaptive**. If a single lineage changes its way of life without splitting, there is adaptation but no radiation.

## Ecological opportunity

The usual starting point is **ecological opportunity**: resources that no competing species is using well. It can arise in several ways.

- **Arrival** in a place with few competitors, such as an oceanic island or a new lake.
- **Extinction** of the species that used the resources before.
- **A new trait** that gives access to resources that were there but out of reach.
- **A new resource**, for example when a new kind of plant spreads.

The process can then run as follows. The first population grows until its members compete strongly for the common food. An individual that can use another, neglected food now has an advantage, because it meets fewer competitors. Selection becomes disruptive, or acts in different directions on different islands. If mating also becomes separated, by distance, habitat or choice of partner, species form. When two of them later meet, competition for the same food favours individuals that differ from the other species, so their ways of life can move further apart. Each new species uses up part of the opportunity.

## How fast? A calculation

Let $n(t)$ be the number of species at time $t$ after a single ancestor. If each lineage splits at rate $\lambda$ and dies out at rate $\mu$, both per million years, the expected number changes as

$$
\frac{\dd n}{\dd t} = (\lambda - \mu)\,n = r\,n \quad\Longrightarrow\quad n(t) = e^{rt}, \qquad r = \frac{\ln n}{t}.
$$

Here $r$ is the average **net rate**, in $\mathrm{Myr^{-1}}$, and the time to double is $\ln 2/r$.

| Group | Species $n$ | Time (Myr) | $r$ ($\mathrm{Myr^{-1}}$) | Doubling time |
|---|---|---|---|---|
| Mammals | $5020$ | $170$ | $0.050$ | $14\unit{Myr}$ |
| Hawaiian silversword plants | $28$ | at most $6$ | $0.56$ or more | $1.2\unit{Myr}$ or less |
| Darwin's finches | $15$ | about $3$ | $0.90$ | $0.77\unit{Myr}$ |
| Lake Victoria cichlids | $500$ | $0.2$ | $31$ | $22\,000\unit{yr}$ |
| The same, if younger | $500$ | $0.015$ | $414$ | $1700\unit{yr}$ |

The last two rows show how much the answer depends on the date. Estimates for the age of the Victoria cichlids run from about 200 000 years down to roughly the age of the present lake, 15 000 years. In both cases the rate is far above that of the finches, themselves over ten times faster than mammals on average. Since $2^9 = 512$, five hundred species need only nine rounds of doubling.

The comparison has a bias. We picked these groups *because* they are rich in species; lineages that arrived and stayed single are missing from the table. The formula also describes an average and says nothing about how the rate changed on the way.

## Why radiations slow down

If opportunity is what drives the splitting, the rate should fall as opportunity is used up. The simplest model has room for $K$ species, and the net rate decreases in proportion to the occupied share:

$$
\frac{\dd n}{\dd t} = r_0\,n\left(1 - \frac{n}{K}\right) \quad\Longrightarrow\quad n(t) = \frac{K}{1 + (K-1)\,e^{-r_0 t}} \quad\text{for } n(0)=1 .
$$

Take $r_0 = 1.5\unit{Myr^{-1}}$ and $K = 15$ as an illustration. After $1$, $2$, $3$ and $4$ million years there are $3.6$, $8.8$, $13.0$ and $14.5$ species. The net rate per lineage is $1.4\unit{Myr^{-1}}$ with one species, $0.5$ with ten and $0.1$ with fourteen.

**Check.** When $n \ll K$ the bracket is close to $1$ and the exponential law returns. When $n \to K$, growth stops, although species may still be replaced. For $K = 1$ the formula gives $n = 1$ at all times, as it should.

![Left: number of species on a logarithmic axis against time. With a constant rate the points follow a straight dashed line that passes 15 species at 3 million years and goes on; when the rate falls as 15 niches fill, the solid curve rises faster at first and then levels off. Right: average net rates on a logarithmic axis: 0.05 per million years for mammals, 0.56 for silverswords, 0.90 for Darwin's finches, and 31 to 414 for the cichlids of Lake Victoria.](../../../figures/evolutionary-biology/speciation-and-phylogeny/radiation-growth-and-rates.svg)

On a logarithmic axis the two models look different: a straight line against a curve that flattens. Early bursts of this kind are seen in the evolutionary trees of some groups and not in others. The test is delicate, because trees built from living species lack the extinct branches.

## Three cases

**Darwin's finches.** About 15 species, which belong to the tanager family in spite of their name, descend from one ancestor from South America. Ground finches have deep beaks and eat seeds, warbler finches have thin ones and take insects, and the woodpecker finch uses sticks to reach prey. Usefulness has been measured directly. On the island of Daphne Major, Peter and Rosemary Grant followed a population of the medium ground finch and saw the average beak size shift between generations as the supply of small and large seeds changed.

**Cichlids of the African lakes.** Cichlid fishes have radiated in more than 30 African lakes. In Lake Victoria they included plankton feeders, algae scrapers, insect eaters and eaters of other cichlids' eggs. The Nile perch, a predator introduced in the twentieth century, together with fishing and polluted water, wiped out perhaps 200 species.

**Anole lizards.** On each of the large Caribbean islands of Cuba, Hispaniola, Puerto Rico and Jamaica, *Anolis* lizards evolved a similar set of types: long-legged ones near the ground on trunks, others in the crowns, short-legged ones on twigs. The types largely evolved separately on each island. Similar opportunities gave similar results, which is strong evidence that selection shaped them.

## Opportunity is not enough

About 50 lineages of bony fish settled in Lake Victoria, and one group, the haplochromine cichlids, produced hundreds of species. The others had access to the same lake.

Two lakes in south-central Africa offer a natural comparison. Lake Bangweulu was colonised by four lineages of haplochromines, had few competitors, and saw no radiation. Lake Mweru was colonised by the same lineages and by others from the Congo basin. Here the lineages hybridised, and several radiations followed, with more than 40 species in all. Crossing brought together versions of genes that had evolved apart, and so supplied variation at once instead of waiting for new mutations. The Lake Victoria radiation, too, goes back to a mixture of two lineages. This helps to explain how it could be so fast: much of the variation is older than the species. Two lakes cannot prove a rule, but they suggest that genetic variation matters as well as empty niches.

## Common mistakes and limits

- **"The birds changed their beaks in order to eat seeds."** Birds with somewhat deeper beaks left more offspring where hard seeds were the main food.
- **"Any species-rich group is an adaptive radiation."** Richness can come from great age, from low extinction or from isolation without ecological divergence.
- **"Niches are seats waiting to be filled."** The theatre is a picture. Species also create opportunities for others, as prey, hosts or competitors, so $K$ is not a fixed number.
- **"Radiations happen only on islands and in lakes."** They are easiest to see there. Some groups also diversified on continents, for example after mass extinctions.

## Connections

The mechanisms of splitting come from [speciation](speciation.md), and the barriers that keep young species apart from [reproductive isolation](reproductive-isolation.md). *Convergent evolution* takes up the repeated types of the anoles, *phylogenetic trees* and *molecular clock* explain where the ancestry and the dates come from, and *mass extinctions* describes how opportunity can open for a whole fauna.
