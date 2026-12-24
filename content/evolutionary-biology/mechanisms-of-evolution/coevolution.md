---
id: evolutionary-biology/mechanisms-of-evolution/coevolution
title: "Coevolution"
summary: "Species that shape each other's evolution, from arms races between predators and prey to pollination, and the Red Queen."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [coevolution, arms-race, red-queen, mutualism, predation, pollination]
aliases: ["coevoluzione", "corsa agli armamenti evolutiva", "ipotesi della Regina Rossa"]
references:
  - title: "Large-effect mutations generate trade-off between predatory and locomotor ability during arms race coevolution with deadly prey"
    author: "Michael T. J. Hague, Gabriela Toledo, Shana L. Geffeney, Charles T. Hanifin, Edmund D. Brodie Jr., Edmund D. Brodie III"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6121790/"
    license: "CC-BY-4.0"
    note: "Abstract read: newts, garter snakes and tetrodotoxin; two lineages with separate changes in the muscle sodium channel; slower crawling with the most resistant allele."
  - title: "Biology 2e, The Role of Seed Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66575/index.cnxml"
    license: "CC-BY-4.0"
    note: "Plant defences against herbivores; acacias and Pseudomyrmex ants; more than 80% of angiosperms pollinated by animals."
  - title: "Biology 2e, Sexual Reproduction"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66484/index.cnxml"
    license: "CC-BY-4.0"
    note: "The Red Queen image: an advantage gained by one species increases selection on the others."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For most organisms a large part of the environment is alive: predators, prey, parasites, competitors, partners. A cold climate does not respond when a mammal evolves thicker fur, but a predator may respond when its prey becomes faster. **Coevolution** is evolution in which two or more species act as agents of selection on each other, and each changes in response to changes in the other. The picture to keep in mind is a loop, where ordinary adaptation to a physical environment is closer to a one-way arrow.

## What has to be shown

[Natural selection](natural-selection.md) needs heritable variation that affects reproduction. Coevolution needs this twice, with a cross-connection:

1. species 1 varies, by inheritance, in a trait that affects its success in the encounter with species 2;
2. the same holds for species 2;
3. the evolution of each trait changes the selection acting on the other.

The third condition is the demanding one. That two species fit each other well is not proof. A bee with a long tongue may visit a deep flower that evolved with another visitor; the two then fit because they met with those traits already present. A bat that evolved sonar in response to the dark, and a moth that then evolved ears, would be a case of one-way adaptation until the moths' hearing in turn altered selection on the bats.

When the loop joins two species closely, biologists speak of *pairwise* coevolution. More often each species deals with many at once, for example a plant with dozens of herbivores and pollinators, and the reciprocal effects are spread over groups: this is *diffuse* coevolution.

## A model of an arms race

Let $x$ be the mean attacking trait of a predator (speed, resistance to a poison) and $y$ the mean defensive trait of its prey (speed, amount of poison), measured on one scale. Let the probability that an attack succeeds depend on the difference $d = x - y$:

$$
f(d) = \frac{1}{1 + e^{-d}} .
$$

Equal traits give $f = 1/2$; a predator far ahead has $f$ close to $1$. The derivative is $f(1-f)$. It is largest at $d = 0$, because a small improvement matters most when the outcome is uncertain. A predator benefits from a larger $f$ and the prey from a smaller one, but both gain by increasing their *own* trait. If each trait changes at a rate proportional to the benefit of a small increase,

$$
\frac{\dd x}{\dd t} = \alpha\, f(1-f), \qquad \frac{\dd y}{\dd t} = \beta\, f(1-f),
$$

where $t$ is counted in generations and $\alpha$ and $\beta$ combine heritable variation and the strength of selection in each species. Subtracting,

$$
\frac{\dd d}{\dd t} = (\alpha - \beta)\, f(1-f) .
$$

If $\alpha = \beta$ the difference stays constant, so $f$ never changes, although $x$ and $y$ both keep rising. If $\beta > \alpha$, the prey pulls ahead.

## Worked example

The numbers in this section and in the figure are invented to show how the model behaves; they are not measurements of any species. Start with the predator ahead, $x = 1$ and $y = 0$, so that $f = 0.731$ and $f(1-f) = 0.197$.

**Equal rates**, $\alpha = \beta = 0.10$. Both traits rise by $0.0197$ per generation. After 300 generations each has gained $5.9$ units, yet the predator succeeds in $73\%$ of its attacks, as at the start. A prey animal from generation 0 facing predators of generation 300 would meet $d = 6.9$ and a success rate of $99.9\%$. The change is large, and only a comparison across time reveals it.

**Prey faster**, $\alpha = 0.10$, $\beta = 0.16$. The equation for $d$ can be integrated exactly. Since $1/[f(1-f)] = 2 + 2\cosh d$,

$$
2d + 2\sinh d = 2d_0 + 2\sinh d_0 + (\alpha - \beta)\,t .
$$

With $d_0 = 1$ and $t = 300$ the right-hand side is $4.35 - 18 = -13.65$, whose solution is $d = -2.23$. The success rate has fallen to $10\%$.

**With costs.** Return to equal rates. Defences and weapons use resources. Subtract a term $k x$ and $k y$ from the two rates, with $k = 0.005$ per generation. Now the traits level off. At equilibrium $kx = \alpha f(1-f)$ and $ky = \beta f(1-f)$, so for $\alpha = \beta = 0.10$ they meet at $x = y = 0.10 \times 0.25/0.005 = 5$. The race halts at a stalemate where a further increase costs as much as it yields.

![Model with illustrative parameters. Left: attack trait of the predator and defence of the prey over 300 generations; without costs the two lines climb in parallel, with costs they bend, approach each other and head for a plateau at 5. Right: share of successful attacks; it stays at 0.73 when both species evolve at equal rates without costs, drifts towards one half with costs, and falls when the prey evolves faster.](../../../figures/evolutionary-biology/mechanisms-of-evolution/arms-race-traits-and-success.svg)

## A real arms race: newts and garter snakes

Newts of the genus *Taricha*, in western North America, carry tetrodotoxin, a poison that blocks the sodium channels nerves and muscles need to fire. The common garter snake (*Thamnophis sirtalis*) eats them. In some populations the snakes have changes in the pore of a muscle sodium channel that hinder the binding of the toxin. Hague and colleagues report that lineages in California and in the Pacific Northwest acquired such changes independently.

The cost in the model is visible here too. Snakes with two copies of the Californian allele that gives a very large resistance crawled more slowly than snakes with the ancestral channel, and the channel itself was less excitable. Whether slower crawling lowers fitness in nature was not measured, but such a cost could help to explain why resistance varies so much from place to place. The loop also need not be equally strong everywhere: some populations are "hotspots" of reciprocal selection, others hardly interact. This view is called the *geographic mosaic* of coevolution.

## Mutualism: partners rather than enemies

In a **mutualism** both species gain from the encounter. More than $80\%$ of flowering plants depend on animals for pollination, and the animals usually obtain nectar or pollen. In some Mexican acacias, ants of the genus *Pseudomyrmex* live in hollow thorns and feed on secretions of the leaves; they attack animals that try to eat the plant.

Mutualism is not generosity. Each partner is selected for its own reproduction, so conflict remains inside the cooperation. A plant whose flower is slightly deeper than the visitor's tongue is long receives a better contact with the pollen-bearing body; an insect with a slightly longer tongue empties the flower more easily. The interests differ, and depth and length can escalate as in an arms race. Cheats occur as well: some insects bite through the base of flowers and take nectar without pollinating, and some flowers advertise food they do not contain.

## The Red Queen

In Lewis Carroll's *Through the Looking-Glass* the Red Queen tells Alice that it takes all the running she can do to stay in the same place. The equal-rates case above is this sentence in numbers: constant evolution, constant success. The name covers more than one idea:

- **escalation**, in which traits increase on both sides;
- **cycling**, typical of hosts and parasites. If a parasite infects the most common host genotype best, that genotype loses its advantage, a rare one increases, and the parasite population follows. Nothing escalates; frequencies chase one another. This gives an advantage to rare types, and is one hypothesis for the *evolution of sex*;
- **constant extinction risk**, the original use in palaeontology: a lineage does not become safer with age, because its living environment keeps changing.

## Common mistakes and limits

- **"Coevolution means living together."** Long coexistence is compatible with no reciprocal selection at all.
- **"The species cooperate to stay balanced."** No process looks after the balance. A prey species that falls behind may be driven to extinction, and a predator may switch to another prey.
- **"Matching trees prove coevolution."** Parasites and hosts can split into new species together simply because they are isolated together.
- **Limits of the model.** It has fixed $\alpha$ and $\beta$, one trait per species and no population sizes. In reality variation can run out, and numbers of predators and prey change along with the traits.

## Connections

Coevolution is [natural selection](natural-selection.md) with an environment that answers back. The costs that halt a race are the trade-offs discussed in *fitness and adaptation*. Rare-type advantage is a form of frequency dependence, treated in *modes of selection*, and *evolutionary game theory* studies the same feedback between strategies within one species.
