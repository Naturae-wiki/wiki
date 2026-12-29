---
id: ecology/communities/ecological-succession
title: "Ecological succession"
summary: "How a community changes after new land forms or a disturbance clears it, and what drives the change."
prerequisites: [ecology/communities/species-diversity]
tags: [ecology, community, succession, disturbance, soil-formation]
aliases: [successione ecologica, successione primaria e secondaria, comunità climax]
references:
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Primary and secondary succession, pioneer species, recovery of an oak and hickory forest after fire, climax as a stable end state."
  - title: "Dynamics of nitrogen and phosphorus accumulation and their stoichiometry along a chronosequence of forest primary succession in the Hailuogou Glacier retreat area, eastern Tibetan Plateau"
    author: "Danli Yang, Ji Luo, Peihao Peng, Wei Li, Wenbo Shi, Longyu Jia, Yongmei He"
    url: "https://doi.org/10.1371/journal.pone.0246433"
    license: "CC-BY-4.0"
    note: "Six sites of 15 to 125 years: dominant trees, living biomass, soil pH, nitrogen pools, deposition and accumulation rates."
  - title: "Fresh litter acts as a substantial phosphorus source of plant species appearing in primary succession on volcanic ash soil"
    author: "Sae Katayama, Takayuki Omori, Masaki Tateno"
    url: "https://doi.org/10.1038/s41598-021-91078-6"
    license: "CC-BY-4.0"
    note: "Abstract read: phosphorus from litter of the pioneer Fallopia japonica promotes growth of nitrogen-fixing alder on immature volcanic soil."
  - title: "Ecological succession"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ecological_succession"
    license: "CC-BY-SA-4.0"
    note: "Views of Clements, Gleason (1926), Tansley and Whittaker on the climax; autogenic and allogenic change; course of diversity."
  - title: "Disturbance–diversity models: what do they really predict and how are they tested?"
    author: "J. Robin Svensson, Mats Lindegarth, Per R. Jonsson, Henrik Pavia"
    url: "https://doi.org/10.1098/rspb.2011.2620"
    license: "CC-BY-3.0"
    note: "Found via PubMed. Intermediate disturbance hypothesis; cites a review of 85 articles in which 19 showed a hump for species richness."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Leave a ploughed field alone and it does not stay a field. Annual weeds come up in the first year, perennial grasses crowd them out, then shrubs appear, and where the climate allows it trees finally shade out most of what came before. This directional change in the composition of a community, after a site has been laid bare, is called **ecological succession**.

The picture to keep in mind is a queue in which early arrivals change the conditions for those behind them. Sometimes they help the next species in, sometimes they block it.

## Primary and secondary succession

What is left on the site at the start makes the main distinction.

- **Primary succession** starts on a surface without soil: fresh lava, sand, rock exposed by a retreating glacier. Seeds and spores must come from elsewhere, and the substrate usually holds almost no nitrogen, because the minerals of most rocks contain very little of it.
- **Secondary succession** starts where a **disturbance**, such as fire, storm, felling or ploughing, has removed much of the living community and left the soil. Seeds, roots, stumps and soil organisms survive in it, and the recovery starts from them.

Secondary succession is therefore usually faster. *Biology 2e* gives about 150 years for an oak and hickory forest to resemble its former state after a fire. Primary succession also has to build the soil, which can take centuries or longer.

The first species to establish are called **pioneers**. Many have small seeds or spores that travel far, grow quickly in full light and tolerate poor substrates. Lichens, mosses and some hardy flowering plants play the part on bare rock. Late species more often have large seeds, grow slowly and survive as seedlings in shade. This trade-off gives succession its usual order.

## What drives the replacement

Change can come from inside or outside the community. It is **autogenic** when the organisms themselves alter the site, by adding humus, acidifying the soil or casting shade. It is **allogenic** when an external factor does so, for example a river that deposits silt. Within autogenic succession, an early species can affect a later one in three ways.

1. **Facilitation.** The early species makes the site better for the later one. In growth experiments in Japan on immature volcanic soil, fresh litter of the pioneer knotweed *Fallopia japonica* releases phosphorus, which promotes the growth of the alders that follow it. The alders, through bacteria in their roots, in turn add nitrogen.
2. **Tolerance.** The early species makes little difference. All may arrive at the start; the late ones grow more slowly, endure low light or scarce nutrients, and are still there when the fast ones have died.
3. **Inhibition.** The early species keeps others out as long as it lives, for instance with a dense turf in which seedlings cannot root. Replacement waits until it dies or is damaged.

Several of the three can act on one site, and the same plant may facilitate by enriching the soil while it inhibits by shading. To tell them apart one removes the early species: if the late one then does worse, there was facilitation; if better, inhibition; if nothing changes, tolerance.

## A measured case: ground left by a glacier

The Hailuogou Glacier, on the eastern Tibetan Plateau, has been retreating since about 1890. Ground further from the ice has been free for longer, so a walk away from it is, approximately, a walk through time. Yang and colleagues compared sites of six ages.

| Years since ice | Main trees and shrubs | Living biomass (t/ha) | pH of organic soil | Nitrogen in organic soil (kg/ha) |
|---|---|---|---|---|
| 15 | sea buckthorn, willows, poplar | 7 | 6.9 | 4 |
| 57 | poplar, some fir | 225 | 5.6 | 2499 |
| 125 | fir | 366 | 4.4 | 4860 |

Sea buckthorn (*Hippophae rhamnoides*) hosts nitrogen-fixing bacteria in its roots. A fast-growing poplar overtops it and the willows, and a shade-tolerant fir, *Abies fabri*, replaces the poplar.

A rough budget shows that organisms built this soil. Between years 15 and 125 the organic layer gained $4860 - 4 = 4856\unit{kg/ha}$ of nitrogen in $110$ years, or $44\unit{kg/ha}$ per year. The authors put the supply from rain and dust at about $8\unit{kg/ha}$ per year, less than a fifth of the gain. The remainder needs another source, most likely fixation by bacteria. The soil also becomes more acid under the conifers, which helps to dissolve minerals that contain phosphorus.

## A model with patches

View a landscape as many patches, each in one of four states: open ($O$), herbs ($H$), shrubs ($S$) or shade-tolerant trees ($L$, "late"). The letters also stand for the fraction of patches in each state. In every decade a patch is disturbed with probability $d$ and becomes open. If it is not disturbed, it changes with the following probabilities, invented for this example:

- open: stays open $0.2$, to herbs $0.7$, to shrubs $0.1$;
- herbs: stay $0.5$, to shrubs $0.4$, to trees $0.1$;
- shrubs: stay $0.7$, to trees $0.3$;
- trees: stay, since their own seedlings replace them.

Adding what enters each state gives the fractions one decade later:

$$
\begin{aligned}
O' &= d + (1-d)\,0.2\,O \\
H' &= (1-d)(0.7\,O + 0.5\,H) \\
S' &= (1-d)(0.1\,O + 0.4\,H + 0.7\,S) \\
L' &= (1-d)(0.1\,H + 0.3\,S + L)
\end{aligned}
$$

Take $d = 0.05$, one disturbance per patch every $1/d = 20$ decades on average, and start with all patches open. After one decade $O = 0.05 + 0.95\times0.2 = 0.24$, $H = 0.95\times0.7 = 0.665$, $S = 0.095$ and $L = 0$. Herbs peak in the first decade, shrubs in the third at $0.415$, and trees rise throughout.

The steady state follows by setting each fraction equal to its next value and solving from the top:

$$
O = \frac{0.05}{1-0.19} = 0.062, \qquad H = \frac{0.665\,O}{1-0.475} = 0.078,
$$

$$
S = \frac{0.095\,O + 0.38\,H}{1-0.665} = 0.106, \qquad L = \frac{0.095\,H + 0.285\,S}{0.05} = 0.754 .
$$

The fractions add to $1$. The landscape is constant although no single patch is: a steady mosaic, a more realistic picture than a uniform final forest.

![Patch model with invented probabilities. Left: starting from cleared ground, open patches quickly become scarce, herbs peak after one decade, shrubs after three, and trees level off near 0.75 because disturbance keeps reopening patches. Right: the effective number of vegetation types in the steady state is low when disturbance is very rare, highest near a probability of 0.26 per decade, and lower again when disturbance is so frequent that most patches are open.](../../../figures/ecology/communities/succession-patch-model.svg)

## Diversity along the way

Count herbs, shrubs and trees as three "species" and compute the [effective number](species-diversity.md) $e^{H'}$ (here $H'$ is the Shannon index) from their shares of the vegetated patches. In the model it rises from $1.46$ after one decade to $2.91$ after three, then falls to $1.88$ in the steady state. Early and late types overlap in the middle of the succession. Field studies often find the same rise, while a late decline appears in some communities and not in others.

**Checks.** With $d = 0$ the last equation has no steady state other than all trees, and the effective number is $1$. With $d$ close to $1$ the few patches with vegetation are one decade old, seven with herbs for each one with shrubs, and the number is $1.46$. Diversity is low at both ends and higher between them. This is the idea of the *intermediate disturbance hypothesis*. The hump follows here from the assumption that each type does best at a different age of the patch; in real communities the hump is found in some studies and absent in many others.

## Is there a final community?

Early in the twentieth century Frederic Clements described succession as an orderly sequence that ends in a **climax**, a stable community set by the climate of the region. Henry Gleason objected in 1926 that species respond individually and that chance matters. Arthur Tansley allowed several climaxes in one climate, depending on soil, relief or fire. Many textbooks still use the word climax for a late community that changes slowly, but most ecologists have given up the idea of one fixed end point. Climates shift, disturbances recur, and the same site may settle into different lasting states depending on which species arrive first.

## Common mistakes and limits

- **"Pioneers prepare the ground for the others."** They have been selected for their own reproduction. Facilitation is a side effect, and by it they often lose the site.
- **"Succession always ends in forest."** Dry, cold, often burnt or heavily grazed places may keep grassland, heath or tundra.
- **Reading space as time.** A series of sites of different age, a *chronosequence*, assumes that all started alike and had the same history. Repeated visits to permanent plots are the test.
- **Limits of the model.** Its probabilities are constant and ignore the neighbours, although seed supply depends on what grows nearby.

## Connections

The measures of change come from [species diversity](species-diversity.md). *Island biogeography* describes a related process, the arrival and loss of species on an island. *Life-history strategies* explain why the traits of pioneers go together, and *mutualism* covers the root partners that supply nitrogen and phosphorus. *Decomposition and nutrient cycling* follows the soil that succession builds, and *metapopulations* use the same arithmetic of patches emptied and refilled.
