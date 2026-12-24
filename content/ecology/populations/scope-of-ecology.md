---
id: ecology/populations/scope-of-ecology
title: "Scope of ecology"
summary: "Organisms, populations, communities and ecosystems: the questions at each level and the ways ecologists answer them."
prerequisites: [anatomy/body-organization/levels-of-organization]
tags: [ecology, population, community, ecosystem, field-experiments]
aliases: [ecologia, livelli di organizzazione ecologica]
references:
  - title: "Biology 2e, The Scope of Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66410/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of ecology, the four levels, abiotic and biotic factors; Karner blue, wild lupine, fire and tending ants."
  - title: "Biology 2e, Ecology of Ecosystems"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66701/index.cnxml"
    license: "CC-BY-4.0"
    note: "Mesocosms and microcosms and their limits; conceptual, analytical and simulation models."
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Removal of the sea star Pisaster ochraceus: mussels increase and diversity falls."
  - title: "Ecology"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ecology"
    license: "CC-BY-SA-4.0"
    note: "Haeckel coined the word in 1866; levels from individual to biosphere."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Why does a butterfly live in one clearing and not in the next, and why are there two hundred of them this year rather than twenty? **Ecology** is the study of how organisms interact with one another and with their physical surroundings, and much of it comes down to explaining these two things: where organisms are (their **distribution**) and how many there are (their **abundance**). The word was coined by Ernst Haeckel in 1866.

The surroundings of an organism have two parts. **Abiotic** factors are the non-living ones: temperature, water, light, salinity, soil minerals. **Biotic** factors are other organisms: food, competitors, predators, parasites, partners, mates. The two are not independent, because organisms change their physical surroundings: a tree shades the ground, and roots and microbes make soil.

Ecology is a science and not a synonym for environmental protection. It can predict what a dam will probably do to a fish population; whether the dam should be built also depends on what people value.

## Four levels, four kinds of question

The [levels of organisation](../../anatomy/body-organization/levels-of-organization.md) of a body lead from molecules up to the organism. Ecology begins there and carries on upwards.

- An **organism** is studied for how its physiology, form and behaviour let it survive, grow and reproduce in given conditions.
- A **population** is the set of individuals of one species living in the same area at the same time, and able to interact and breed with one another. It has properties that no individual has: a size, a density, an age structure, a birth rate.
- A **community** is the set of populations of different species that live in the same area. Its properties are the number of species, their relative abundances, and the network of who eats, shades, infects or helps whom.
- An **ecosystem** is a community together with its abiotic environment. Here the accounts are kept in energy and matter: how much carbon is fixed each year, how fast nitrogen returns to the soil.

![Four levels of ecological study. Each row adds something to the row above: one organism; several individuals of its species; other species, shown by other shapes; then light, water and mineral nutrients, with energy passing through and matter recycled. On the right, a typical question and a typical measured quantity for each level.](../../../figures/ecology/populations/levels-of-ecology.svg)

Wider units are in use too. A *landscape* is a mosaic of ecosystems that exchange organisms and materials, and the **biosphere** is all the parts of the Earth where there is life. The levels are kinds of question more than sizes. The ecosystem in a rock pool is smaller than the area roamed by a single wolf, and a population of whales can span an ocean that contains many communities.

Boundaries are also partly a choice. A lake shore is a fairly sharp edge for a population of perch. For grasses in a continuous meadow the ecologist draws the line, and must say where, since density and migration depend on it.

## One species at every level

The Karner blue (*Lycaeides melissa samuelis*), a rare North American butterfly of open, sandy habitats, shows how the questions differ and connect.

1. **Organism.** Females lay their eggs on wild lupine (*Lupinus perennis*), the only known food plant of the caterpillars. Which plants does a female choose? At what body temperature can she fly?
2. **Population.** How many adults are there in one clearing, and is the number rising? Over one time step the count obeys an exact balance, $N_{t+1} = N_t + B - D + I - E$, where $N_t$ is the number at time $t$, and $B$, $D$, $I$ and $E$ are the births, deaths, immigrants and emigrants during the step.
3. **Community.** Ants tend the caterpillars, feeding on a sugary secretion, and tended caterpillars survive better against insect predators and spiders. Trees and shrubs shade out the lupine.
4. **Ecosystem.** The soils are poor in nitrogen, and recurrent fires remove trees and shrubs. How do fire and nutrient supply maintain the open ground?

The answer to a question at one level often lies at another. Suppose $N_t$ falls from year to year. The balance says that deaths and emigration exceed births and immigration, but not why. A mechanism that fits the facts above runs down through the levels: fires are suppressed (ecosystem), trees close the canopy and lupine declines (community), females find fewer places to lay (organism), and $B$ falls (population). Lower levels supply the mechanism, higher levels the context that sets it going.

## Observing, experimenting, modelling

**Observation** records patterns in nature: counts, maps, long series of dates and temperatures. It works at any scale and disturbs little, but a correlation does not reveal its cause. If lupine is commoner where trees are few, shade may harm lupine, or both may respond to the soil.

**Experiments** change one factor and compare with a **control**. In the field the setting is real but variable. When the sea star *Pisaster ochraceus* was removed from rocky shores of the north-western United States, the mussels it eats increased and the number of species fell, an effect of one species on many others that watching alone would hardly have proved. A **mesocosm** encloses part of a natural system, and a **microcosm** rebuilds a small one, in a tank or a flask. Both give control and replication, at the price of leaving out species, space and time.

**Models** state assumptions exactly and draw out their consequences. They may be conceptual (boxes and arrows), analytical (equations solved on paper) or simulations. A model can explore what cannot be tried, such as a century of warming, but it is only as good as its assumptions, and it needs data to test it.

The three work best together: a pattern suggests a hypothesis, a model says what the hypothesis predicts, and an experiment tests the prediction.

## A worked example: does clearing shrubs help lupine?

The numbers here are invented to show the reasoning. Eight similar plots are chosen; four, drawn at random, are cleared of shrubs. Lupine stems are counted in each plot the year before and the year after.

| Plots | Before | After | Change |
|---|---|---|---|
| Cleared | 20, 24, 18, 22 | 41, 47, 36, 44 | 21, 23, 18, 22 |
| Control | 21, 19, 25, 23 | 27, 24, 33, 28 | 6, 5, 8, 5 |

**Step 1, the naive answer.** In the cleared plots the mean went from $21$ to $42$ stems, a gain of $21$. It is tempting to credit all of it to the clearing.

**Step 2, use the control.** The uncleared plots also gained, from a mean of $22$ to $28$, or $6$ stems: perhaps it was a wet year. The estimated effect of clearing is the difference between the changes,

$$
(42 - 21) - (28 - 22) = 21 - 6 = 15 \ \text{stems per plot.}
$$

So $6/21 \approx 29\%$ of the naive gain would have happened anyway.

**Step 3, could it be chance?** Suppose clearing did nothing. Then the eight changes would have been the same whichever plots had been drawn. Four plots out of eight can be drawn in $\binom{8}{4} = 70$ equally likely ways. Every change in a cleared plot is larger than every change in a control plot, so just one draw gives a difference as large as $+15$, and one more, its mirror image, gives $-15$. The probability of so large a difference in either direction is $2/70 \approx 0.029$. Chance is a poor explanation.

**Check: what if there had been fewer plots?** With one cleared and one control plot there are only two possible draws, and each gives a difference of the same size, so the probability is $1$ whatever the counts. Without **replication** the design cannot tell an effect from a difference between two places.

Repeated counts are no cure. Counting the same cleared plot ten times gives a better value for that plot, not ten independent plots. This mistake is called **pseudoreplication**.

## Common mistakes and limits

- **"Population" is not "species".** A species usually consists of many populations, which can grow, shrink or vanish separately.
- **"Community" is not "ecosystem".** The community is the living part alone. Nitrogen in the soil water belongs to the ecosystem.
- **A higher level is not just a sum.** Emergent properties appear here as they do in the body: one butterfly has no age structure, and a list of species does not say what happens when one is removed.
- **Results depend on scale.** Two species may avoid each other within a square metre and still occur together across a region. A result from a one-year plot need not hold for a forest over a century.
- **There is no "balance of nature" to assume.** Numbers and species change even without people, through weather, fire, disease and chance. Whether a system tends to return to an earlier state is a question to test.

## Connections

This page is the entry to the area. *Population density and dispersion* deals with how to count, and *exponential population growth* starts from the balance of births and deaths. At the community level, *ecological niche* asks what a species needs and *species diversity* how to compare whole communities. The accounts of the ecosystem open with *primary production*. Why organisms have the traits that suit them to a place is the subject of *natural selection*, which acts in the ecological settings described here.
