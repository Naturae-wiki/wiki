---
id: ecology/communities/latitudinal-diversity-gradient
title: "Latitudinal diversity gradient"
summary: "Why there are more species near the equator: the pattern, the main explanations and the evidence."
prerequisites: [ecology/communities/species-diversity, evolutionary-biology/speciation-and-phylogeny/speciation]
tags: [latitudinal-gradient, species-richness, biogeography, macroecology, tropics]
aliases: ["Gradiente latitudinale di diversità", "Gradiente latitudinale di biodiversità"]
references:
  - title: "Faster Speciation and Reduced Extinction in the Tropics Contribute to the Mammalian Latitudinal Diversity Gradient"
    author: "Jonathan Rolland, Fabien L. Condamine, Frédéric Jiguet, Hélène Morlon"
    url: https://doi.org/10.1371/journal.pbio.1001775
    license: CC-BY-4.0
    note: "Shares of mammal species by zone, rates of speciation, extinction and dispersal, exceptions among orders, cradle and museum, disagreeing studies."
  - title: "Latitudinal gradients in species diversity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Latitudinal_gradients_in_species_diversity
    license: CC-BY-SA-4.0
    note: "Hillebrand's meta-analysis, exceptions, hypotheses, mixed tests of interactions and mid-domain effect, marine fishes and flowering plants with faster speciation away from the equator."
  - title: "Biology 2e, The Biodiversity Crisis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66707/index.cnxml
    license: CC-BY-4.0
    note: "The pattern in most groups; age, energy, heterogeneity and stability as hypotheses; no agreed mechanism; tropical species poorly known."
  - title: "Variation in a Darwin Wasp (Hymenoptera: Ichneumonidae) Community along an Elevation Gradient in a Tropical Biodiversity Hotspot"
    author: "Vivian Flinte, Diego G. Pádua, Emily M. Durand, et al."
    url: https://doi.org/10.3390/insects14110861
    license: CC-BY-4.0
    note: "Claims of an inverse gradient in the Ichneumonidae; typical gradient in the Pimplinae once sampling effort is accounted for."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk from the Arctic to the equator and count the kinds of trees, ants, birds or frogs in each region you cross. For most groups the lists grow longer as you go. This **latitudinal diversity gradient**, the rise in the number of species from the poles towards the tropics, is one of the oldest known and most general patterns in ecology. More than a hundred explanations have been proposed, and biologists still disagree about their weight.

A useful picture is a bank account. The number of species in a region, like a balance, depends on when the account was opened, on what is paid in and on what is taken out. An explanation must say which of these differs between the tropics and the higher latitudes, and why.

## The pattern

The gradient concerns above all [richness](species-diversity.md), the number of species in a region. A comparison of nearly 600 published gradients found it on land, in the sea and in fresh water, and in both hemispheres. It was steeper for whole regions than for small local plots, and weaker in fresh water.

Mammals give an idea of the size. Of the living species, $52\%$ occur only in the tropics, $25\%$ only in temperate regions, and $23\%$ in both. For species confined to one zone the ratio is $52/25 = 2.08$.

It is a tendency, not a law. Hares, rabbits and pikas are richest in the northern temperate zone. Penguins and shorebirds are also given as exceptions, and soil bacteria seem to be most diverse at middle latitudes. The Ichneumonidae, a large family of parasitic wasps, were long quoted as another, but at equal sampling effort tropical samples of at least one subfamily are the richer ones.

## How much is geometry?

Before looking for biological causes, one should ask what would happen without any. Two effects of the shape of the Earth matter.

**Area.** The circle at latitude $\varphi$ shrinks as $\cos\varphi$, so bands of equal height in degrees have unequal areas. Between latitudes $\varphi_1$ and $\varphi_2$ the area is proportional to $\sin\varphi_2 - \sin\varphi_1$. The band from $0^\circ$ to $10^\circ$ is larger than that from $60^\circ$ to $70^\circ$ by the factor

$$
\frac{\sin 10^\circ - \sin 0^\circ}{\sin 70^\circ - \sin 60^\circ} = \frac{0.1736}{0.0737} = 2.36 .
$$

Species numbers grow only slowly with area, often about as the power $0.25$. That would make the equatorial band richer by $2.36^{0.25} = 1.24$: a real effect, but a small one. Land is also distributed very unevenly, so real comparisons use equal areas.

**The mid-domain effect.** Suppose that each species occupies a continuous range between the poles, placed at random. Measure position by $x$, from $0$ at the South Pole to $1$ at the North Pole, and let the two ends of each range be independent random points. The range covers $x$ if one end falls below and the other above. The probability is

$$
P(x) = x(1-x) + (1-x)x = 2x(1-x) .
$$

At the equator $x = 1/2$ and $P = 0.50$. At $60^\circ$, $x = 150/180 = 0.833$ and $P = 0.28$; at the poles it is zero. Richness peaks in the middle although no place is better than another, simply because large ranges cannot be centred near an edge.

The effect is a baseline, not an explanation of the whole pattern. Ranges do not fall at random, since climate limits them, and species with small ranges, which this constraint hardly affects, often show a strong gradient too. Comparisons with real data have given mixed results.

![Left: against latitude, the relative area of a band, which is 1 at the equator and falls to 0 at the poles, and the share of species present if ranges are placed at random, 0.5 at the equator and 0 at the poles. Right: three lineages growing exponentially on a logarithmic axis. A grows faster than B from the same start; C grows at the same rate as B but starts 14.6 million years later. Today A has 2.08 times as many species as B, and B 2.08 times as many as C.](../../../figures/ecology/communities/latitudinal-gradient-models.svg)

## Three ways to end up with more species

Let $S$ be the number of species in a region, $\lambda$ the rate of [speciation](../../evolutionary-biology/speciation-and-phylogeny/speciation.md) and $\mu$ the rate of extinction per species, and $D$ the number arriving per unit time from elsewhere. Then

$$
\frac{\dd S}{\dd t} = (\lambda - \mu)\,S + D .
$$

Ignore $D$ for the moment and write $r = \lambda-\mu$, so that $S = S_0e^{rt}$. The proposed explanations fall into three families.

1. **Time.** The tropics have had longer. Until about 30 to 40 million years ago much more of the Earth was warm, and many groups originated in tropical climates. Ice ages later emptied large parts of the north. Many lineages also find it hard to evolve tolerance to frost, and so stay where they began.
2. **Rate.** Species form faster in the tropics, die out more slowly, or both. The tropics are then called a *cradle* (high $\lambda$), a *museum* (low $\mu$) or both.
3. **Limits.** A tropical region can hold more species at once. Growth has slowed near a ceiling, and the ceiling is higher where there is more energy, or where niches are narrower.

**Worked example.** How large must a difference be to give the mammals' ratio of $2.08$? If two regions start with equal numbers $35$ million years ago and differ in rate alone, $e^{\Delta r\,t} = 2.08$ and

$$
\Delta r = \frac{\ln 2.08}{35\unit{Myr}} = 0.021\unit{Myr^{-1}} .
$$

If instead both have the same net rate, say $r = 0.050\unit{Myr^{-1}}$, the tropics need a head start of

$$
\Delta t = \frac{\ln 2.08}{0.050\unit{Myr^{-1}}} = 14.6\unit{Myr} .
$$

Both are plausible. A present-day count of species therefore cannot tell the two apart, and other evidence is needed. **Check:** with $\Delta r = 0$ and $\Delta t = 0$ the ratio is $e^0 = 1$, no gradient.

## What could lie behind the rates and the limits

- **Energy.** Warm, wet regions produce more plant matter, which can feed more individuals. More individuals allow more species with populations large enough to persist. Yet the number of species does not follow the number of individuals closely.
- **Temperature.** Warmth may shorten generations and speed up mutation, and so evolution. Several comparisons found faster change of DNA in warmer places. Faster change of DNA does not by itself mean faster speciation.
- **Stability.** Where seasons are mild and climates changed less, narrow specialists may survive. But some very rich tropical regions have strong wet and dry seasons.
- **Interactions.** Stronger predation, parasitism and competition may keep any one species from dominating and may drive specialisation. This cannot be the first cause, because it leaves open why there are so many predators and parasites. Tests of whether interactions really are stronger in the tropics have given mixed results.

These causes do not exclude one another. Several may act together, and all of them vary with latitude, so they are hard to separate by correlation.

## What the evidence shows

A study of a nearly complete evolutionary tree of mammals, $5020$ species, estimated the rates in tropical and temperate regions. Speciation was faster and extinction slower in the tropics, making them both cradle and museum. Species also spread more often out of the tropics than into them. This flow works *against* the gradient, since it feeds the temperate zone. Most of the large groups told the same story, and in the hares and their relatives, richest in the north, the net rate was higher there too. In the carnivores the net rates did not differ clearly.

Other results disagree. Some earlier studies of mammals and birds found no link between latitude and rates, and one found speciation of recent pairs to be *faster* away from the tropics. Marine fishes and flowering plants have also been reported to form species faster at high latitudes or away from the equator, although they are richest in the tropics. If so, their gradient must come from time, extinction, movement or limits. Extinction is the weak point throughout: it is hard to infer from living species, and fossils are scarcer for some regions than others.

The fair summary is that more than one route leads to the same pattern, and different groups may have taken different ones.

## Common mistakes and limits

- **"It is warm, therefore there are more species."** Temperature is a correlate. An explanation must reach speciation, extinction, movement or coexistence.
- **"The tropics are richer in everything."** Exceptions exist, and richness says nothing about [evenness](species-diversity.md) or about the number of individuals.
- **Trusting raw counts.** Collecting has been far more thorough in Europe and North America than in most tropical countries. For many groups the tropical lists are incomplete, so the true gradient may be steeper than the recorded one. Samples should be compared at equal effort.
- **"Present climate explains present diversity, so history does not matter."** Climate and history are correlated, because places that are cold now were often covered by ice.
- **Mixing scales.** A gradient in regional lists need not be equally strong in single plots.

## Connections

The measures and the warnings on sampling come from [species diversity](species-diversity.md), and the source of new species from [speciation](../../evolutionary-biology/speciation-and-phylogeny/speciation.md). *Island biogeography* applies the same accounting to small areas, where arrival replaces speciation, and derives the slow growth of richness with area. *Primary production* measures the energy invoked above, *biomes* describe the climates, and *biodiversity loss* explains why so much is at stake in the tropics.
