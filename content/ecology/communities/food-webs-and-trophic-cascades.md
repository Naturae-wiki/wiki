---
id: ecology/communities/food-webs-and-trophic-cascades
title: "Food webs and trophic cascades"
summary: "Who eats whom, keystone species, and effects that pass down a food chain."
prerequisites: [ecology/species-interactions/predator-prey-dynamics]
tags: [ecology, food-web, trophic-cascade, keystone-species, predation]
aliases: [reti trofiche, cascata trofica, specie chiave di volta]
references:
  - title: "Biology 2e, Ecology of Ecosystems"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66701/index.cnxml"
    license: "CC-BY-4.0"
    note: "Food chains, webs and trophic levels; grazing and detrital webs; opossum shrimp of Lake Ontario eating producers and primary consumers."
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of keystone species; Pisaster ochraceus, mussels and loss of diversity after its removal."
  - title: "Evidence for a trophic cascade on rocky reefs following sea star mass mortality in British Columbia"
    author: "Jessica A. Schultz, Ryan N. Cloutier, Isabelle M. Côté"
    url: "https://doi.org/10.7717/peerj.1980"
    license: "CC-BY-4.0"
    note: "Densities of sunflower stars, green urchins and kelp before and after 2013; cascade seen at half of the sites; Paine (1966) on Pisaster."
  - title: "Trophic cascade"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Trophic_cascade"
    license: "CC-BY-SA-4.0"
    note: "Hairston, Smith and Slobodkin 1960; Oksanen 1981 on odd and even chains; lakes; debate on Yellowstone; cascades weaker on land."
  - title: "Beaver Dams and Fallen Trees as Ecological Corridors Allowing Movements of Mammals across Water Barriers—A Case Study with the Application of Novel Substrate for Tracking Tunnels"
    author: "Zuzanna Wikar, Mateusz Ciechanowski"
    url: "https://doi.org/10.3390/ani13081302"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Names the Eurasian beaver as a keystone species and ecosystem engineer that builds dams."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A sea star eats sea urchins, and urchins eat kelp. The star never touches the kelp, yet where the stars disappear the kelp may disappear too, because the urchins multiply or come out of hiding. Species that never meet can matter to one another through the species between them.

This page extends the [predator–prey pair](../species-interactions/predator-prey-dynamics.md) to many species. The rule to keep in mind for a simple chain is: *the enemy of my enemy is my friend*.

## Chains, webs and trophic levels

A **food chain** is a single line of species, each eaten by the next. A **food web** is the full network, with an arrow from each food to its consumer, the direction in which matter and energy move. Webs that start from living plants or algae are called *grazing* webs; those that start from dead matter are *detrital* webs. In most ecosystems the two are linked.

The **trophic level** says how far a species is from the base. Producers have level $1$. In a web a consumer often feeds at several levels, so its level is defined as one more than the average level of its food:

$$
\ell_i = 1 + \sum_j w_{ij}\,\ell_j ,
$$

where $w_{ij}$ is the share of food $j$ in the diet of species $i$, with $\sum_j w_{ij} = 1$. An animal that feeds at more than one level is an **omnivore** in the ecologist's sense.

**Example.** Consider five members of a lake web, with invented diets. Zooplankton eat algae: $\ell = 2$. Opossum shrimp take $40\%$ algae and $60\%$ zooplankton: $\ell = 1 + 0.4\times1 + 0.6\times2 = 2.6$. Smelt take half zooplankton and half shrimp: $\ell = 1 + 0.5\times2 + 0.5\times2.6 = 3.3$. Salmon eat smelt: $\ell = 4.3$. Of the $S^2 = 25$ possible links, $L = 6$ are present, so the **connectance** $L/S^2$ is $0.24$.

![Left: a lake food web with invented diets; arrows run from food to consumer and height shows the trophic level, 1 for algae, 2 for zooplankton, 2.6 for shrimp, 3.3 for smelt and 4.3 for salmon. Right: steady states of a three-level chain as the carrying capacity K of the plants grows. Above K = 375, without predators (dashed) plants stay at 300 and herbivores increase; with predators (solid) plants increase and herbivores stay at 20.](../../../figures/ecology/communities/food-web-and-cascade.svg)

## A chain of three

To see how an effect passes down, take plants $V$, herbivores $H$ and predators $P$, all as biomass in $\mathrm{g/m^2}$, with time in years. The plants grow [logistically](../populations/logistic-population-growth.md), and each consumer eats in proportion to its food:

$$
\begin{aligned}
\dot V &= rV\left(1 - \frac{V}{K}\right) - aVH \\
\dot H &= eaVH - mH - bHP \\
\dot P &= e'bHP - m'P
\end{aligned}
$$

Here $a$ and $b$ are attack rates, $e$ and $e'$ the fractions of food turned into consumer biomass, and $m$ and $m'$ the loss rates of herbivores and predators. Look for steady states with every species present, dividing each equation by its own variable.

**Without predators** ($P=0$), the herbivore equation fixes the plants and the plant equation then gives the herbivores:

$$
V^* = \frac{m}{ea}, \qquad H^* = \frac{r}{a}\left(1 - \frac{V^*}{K}\right).
$$

**With predators**, the predator equation fixes the herbivores, the plant equation gives the plants, and the herbivore equation gives the predators:

$$
H^* = \frac{m'}{e'b}, \qquad V^* = K\left(1 - \frac{aH^*}{r}\right), \qquad P^* = \frac{eaV^* - m}{b}.
$$

The top species controls the one below it, and control then alternates down the chain.

**Numbers** (invented). Let $r = 1\unit{year^{-1}}$, $K = 1000\unit{g/m^2}$, $a = 0.01$ and $b = 0.05\unit{m^2/(g\,year)}$, $e = e' = 0.1$, $m = 0.3$ and $m' = 0.1\unit{year^{-1}}$. Without predators $V^* = 0.3/0.001 = 300$ and $H^* = 100\times0.7 = 70$. With them $H^* = 0.1/0.005 = 20$, $V^* = 1000\times0.8 = 800$ and $P^* = (0.8-0.3)/0.05 = 10$, all in $\mathrm{g/m^2}$.

Remove the predators, and herbivores go from $20$ to $70$ while plants fall from $800$ to $300$. An indirect effect that passes down at least two links in this way, reversing sign at each, is a **trophic cascade**. Numerical integration shows that the new state is reached after an overshoot: herbivores peak at $90$ after about $5.6$ years, and plants reach a low of $226$ after $8.5$ years.

## Top-down and bottom-up

Now enrich the site, raising $K$ to $1500$. Without predators, plants stay at $300$ and all the gain goes to herbivores, which rise to $80$. With predators, herbivores stay at $20$ while plants rise to $1200$ and predators to $18$. Resources (**bottom-up** control) and consumers (**top-down** control) thus act together, and the length of the chain decides which levels respond.

Hairston, Smith and Slobodkin argued in 1960 that land is green because predators hold herbivores in check. Lauri Oksanen generalised the argument in 1981: plants do well in chains with an odd number of levels and are held down in chains with an even number.

**Check.** Predators need $eaV^* > m$, that is $V^* > 300$, hence $K > 300/0.8 = 375$. At exactly this $K$ the two solutions coincide: $V^* = 300$ and $H^* = 100(1 - 300/375) = 20$ in both. For $K < 300$ even the herbivores cannot persist, and $V^* = K$. Poor sites support short chains in this model.

## A cascade observed

In 2013 a wasting disease killed most sunflower stars (*Pycnopodia helianthoides*) in Howe Sound, British Columbia. Schultz and colleagues had data from the same 20 reefs before and after.

| | Before (2009–2010) | After (2014) |
|---|---|---|
| Sunflower stars per $\mathrm{m^2}$ | $0.42$ | $0.06$ |
| Green urchins per $\mathrm{m^2}$ | $1.2$ | $5.1$ |
| Kelp cover | $4\%$ | below $1\%$ |

Predators fell, herbivores rose about fourfold and algae declined: the signs of a cascade. But the full pattern appeared at only about half the sites. Urchin counts also began to rise as the stars declined, too soon for births to explain it. The urchins may have left hiding places that the stars had made dangerous. Predators act by *frightening* prey as well as by eating them, a route the equations above omit.

## Keystone species

A **keystone species** has an effect on its community that is large in proportion to its abundance. The term came from Robert Paine's experiments, published in 1966, with the sea star *Pisaster ochraceus* on Pacific shores. Where it was removed, the mussels it eats spread over the rock and crowded out other species that live attached to it. The count concerns those species: many small animals live among the mussels, and including them can reverse the result.

The mechanism differs from the cascade above. Mussels are the stronger competitors for space. A predator that eats mainly the strongest competitor frees room for the weaker ones, and so maintains diversity among the competitors. If it preferred the weak competitors, it would do the opposite.

In the chain model, predators are $10$ of $830\unit{g/m^2}$, or $1.2\%$ of the biomass, yet without them plant biomass drops by $62.5\%$. A dominant tree also has a large effect, but it makes up much of the biomass; such species are called *foundation* species. Keystones need not be predators: beavers, which flood valleys with their dams, are often given as an example.

## Common mistakes and limits

- **"Remove a predator and a cascade follows."** Omnivores, alternative prey, well-defended plants and other predators can absorb the effect. On average cascades have been found weaker on land than in water.
- **"Wolves changed the rivers of Yellowstone."** Wolves returned in 1995–1996, and willows recovered in some places. How much is due to wolves is disputed, since hunters, bears, cougars, bison and the loss of beaver dams act as well.
- **"The arrow points at the victim."** It points from the food to the eater.
- **"Keystone means important or common."** Impact *relative to abundance* is meant, and it may hold in one place and not in another.
- **Limits of the model.** It has one species per level and linear feeding. With a saturating functional response the steady states can give way to cycles.

## Connections

The equations add one link to [predator–prey dynamics](../species-interactions/predator-prey-dynamics.md). *Energy flow in ecosystems* explains why chains are short, and *interspecific competition* explains the exclusion that a keystone predator prevents. *Eutrophication* is bottom-up enrichment in lakes, where adding or removing fish can shift the algae. *Invasive species* include predators that start cascades in communities new to them.
