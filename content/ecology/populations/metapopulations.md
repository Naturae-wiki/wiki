---
id: ecology/populations/metapopulations
title: "Metapopulations"
summary: "Populations of populations: the Levins model of colonisation and extinction, and the habitat a species needs to persist."
prerequisites: [ecology/populations/logistic-population-growth]
tags: [ecology, metapopulations, population-dynamics, dispersal, extinction, habitat-loss]
aliases: [metapopolazioni, modello di Levins, popolazione di popolazioni]
references:
  - title: "Ecological and genetic basis of metapopulation persistence of the Glanville fritillary butterfly in fragmented landscapes"
    author: "Ilkka Hanski et al."
    url: "https://doi.org/10.1038/ncomms14504"
    license: "CC-BY-4.0"
    note: "Abstract, via PubMed: 4,415 meadows, 22 years, 125 networks, 74% below the extinction threshold, role of spatial configuration and habitat quality."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A butterfly that lives in dry meadows may occupy dozens of them, each with its own small population. In any one meadow the population may die out after a bad summer. The species can still survive in the region if butterflies from other meadows found new populations as fast as old ones disappear. A **metapopulation** is such a set of local populations in separate patches of habitat, linked by occasional dispersal. The question changes from "how many individuals are there?" to "how many patches are occupied?".

## The Levins model

Take a large number of equal patches, all suitable for the species. Ignore the number of individuals in each and record only whether it is occupied or empty. Let $p$ be the fraction of patches that are occupied. Two processes change it.

- **Local extinction.** Each occupied patch loses its population at a constant rate $e$ per year. The occupied fraction falls at the rate $ep$.
- **Colonisation.** Each occupied patch sends out dispersers that would found $c$ new populations per year if all the patches they reached were empty. A fraction $1-p$ is empty, so new populations appear at the rate $cp(1-p)$.

The balance is the model proposed by Richard Levins:

$$
\frac{\dd p}{\dd t} = c\,p\,(1-p) - e\,p .
$$

Colonisation needs both a source and a target. It is slow when few patches are occupied, because dispersers are few, and slow when nearly all are, because empty patches are few.

## Steady state and its stability

Set the right side to zero. Either $p = 0$, or $c(1-p) = e$, which gives

$$
p^* = 1 - \frac{e}{c} .
$$

This is positive only if $c > e$: an occupied patch in an otherwise empty landscape must found, on average, more than one new population before it dies out. Its expected lifetime is $1/e$, so the number it founds is $c/e$.

To see which state is reached, collect terms:

$$
\frac{\dd p}{\dd t} = (c-e)\,p\left(1 - \frac{p}{1-e/c}\right) .
$$

This is the [logistic equation](logistic-population-growth.md) with growth rate $r = c-e$ and carrying capacity $p^*$. If $c>e$, any starting value above zero leads to $p^*$. If $c \le e$, occupancy declines to zero.

The steady state is dynamic. The fraction stays the same while the list of occupied patches keeps changing. Even in a healthy metapopulation, $p^*$ is below 1 whenever $e>0$: some suitable habitat is empty at any moment.

## Habitat loss and the persistence threshold

Now destroy some patches at random, so that only a fraction $h$ of the original ones remains suitable. Measure $p$ as a fraction of the *original* patches. Dispersers still leave as before, but those that arrive on destroyed patches are lost. The empty suitable fraction is $h-p$, so

$$
\frac{\dd p}{\dd t} = c\,p\,(h-p) - e\,p, \qquad p^* = h - \frac{e}{c} .
$$

The metapopulation persists only if

$$
h > \frac{e}{c} .
$$

Two consequences follow. First, the species disappears *before* its habitat does: once $h$ falls to $e/c$, the remaining patches cannot sustain it, although each is as good as before. Second, the empty suitable fraction at steady state, $h-p^* = e/c$, does not depend on $h$. In this model, the amount of empty habitat in a landscape where the species persists therefore equals the minimum amount it needs.

![Left: occupied fraction at steady state against suitable patches; it is zero up to h = 0.6 and then rises parallel to the dashed line of suitable habitat, with a constant gap e/c. Right: after loss of 25% of the patches occupancy sinks from 0.30 towards 0.15; after loss of 45% it sinks slowly towards zero.](../../../figures/ecology/populations/levins-occupancy-and-habitat-loss.svg)

## Worked example: 200 meadows

An invented survey finds a species in 80 of 200 similar meadows, and the total has been steady for years. Of the 80 occupied meadows, 12 are empty a year later.

**Extinction rate.** The fraction surviving one year is $68/80 = 0.85$. With a constant rate, $e^{-et} = 0.85$ at $t = 1$ year (the first $e$ is the base of natural logarithms), so the extinction rate is $-\ln 0.85 = 0.163$ per year. This neglects meadows emptied and recolonised within the year.

**Colonisation rate.** At steady state $1 - p^* = e/c = 0.6$, hence $c = 0.163/0.6 = 0.271$ per year.

**Loss of 50 meadows.** Now $h = 0.75$ and $p^* = 0.75 - 0.60 = 0.15$, or 30 occupied meadows. A loss of 25% of the habitat ends in a loss of 62.5% of the local populations. Among the 150 meadows left, only 20% are occupied, against 40% before.

**Loss of 90 meadows.** Here $h = 0.55 < 0.6$, and the species is doomed, although 110 good meadows remain.

The end does not come at once. Immediately after a random loss of 45%, occupancy is $0.55 \times 0.4 = 0.22$, or 44 meadows. The equation then gives about 14 occupied meadows after 25 years and 7 after 50, and it takes about 160 years to reach a single one. Species that still live in a landscape but can no longer persist there form its **extinction debt**. Near the threshold the approach is especially slow, because the rate $ch - e$ is close to zero.

**Check.** At the original steady state there should be as many colonisations as extinctions. The first are $cp(1-p) \times 200 = 0.271 \times 0.4 \times 0.6 \times 200 = 13.0$ per year, the second $ep \times 200 = 0.163 \times 80 = 13.0$. This is slightly more than the 12 meadows observed to be empty, as it should be, because the count after a full year misses the populations that had been lost and founded again.

## A small number of patches

The equation treats $p$ as continuous, which suits a very large number of patches. With few patches, chance can empty all of them even when $c>e$. Take $c = 0.2$ and $e = 0.1$ per year, so that $p^* = 0.5$, and compute the mean time until all patches are empty in the corresponding random process, starting with half of them occupied. It is about 130 years for 10 patches, 680 years for 20, and 20,000 years for 40. The condition $h>e/c$ is thus necessary but gives no guarantee: a regional population also needs enough patches.

## A real network: the Glanville fritillary

The butterfly *Melitaea cinxia*, the Glanville fritillary, has been studied in a large landscape with 4,415 small dry meadows, grouped into 125 networks. Hanski and colleagues compared 22 years of its distribution with a metapopulation model. According to their analysis, 74% of the networks were below the extinction threshold for long-term persistence. In the networks above it, the arrangement of the meadows and their quality predicted the size of the metapopulation better than total habitat area did.

The result supports the idea of a threshold and shows what the simplest model leaves out. Real patches differ in size and distance. Large ones usually hold larger populations, with lower extinction rates, and send out more dispersers; near ones are colonised more easily. Models of this kind give each patch its own rates.

## Limits and common mistakes

- **Calling every patchy population a metapopulation.** If individuals move between patches all the time, there is one population. If they never move, there are several isolated ones. The Levins picture needs local extinction *and* recolonisation.
- **Forgetting mainlands.** Some systems have one large population that practically never dies out and supplies the small patches. Their colonisation does not depend on $p$, so the term is $c(1-p)$, and occupancy stays above zero for any $c>0$.
- **Reading empty patches as unsuitable.** An empty patch may be good habitat awaiting colonisation. Removing it raises the risk for the whole network.
- **Taking $e$ as fixed.** Immigrants can prevent a small population from dying out, the **rescue effect**; then $e$ falls as $p$ rises.
- **Assuming independence.** A drought can strike all patches together. Such correlated extinctions shorten the persistence time.
- **Mixing two fractions.** In the formulas with $h$, $p$ refers to the original patches. The fraction of remaining patches that is occupied is $p/h$.

## Connections

The model has the mathematics of [logistic growth](logistic-population-growth.md), with patches in the place of individuals. *Island biogeography* also balances colonisation against extinction, but counts the species on one island instead of the patches held by one species. *Habitat fragmentation* takes up what happens when patches become smaller, more isolated and richer in edges, and why corridors may help.
