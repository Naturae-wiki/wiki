---
id: ecology/conservation/invasive-species
title: "Invasive species"
summary: "Why some introduced species spread and harm native communities, the speed of the spread, and what can be done."
prerequisites: [ecology/species-interactions/ecological-niche, ecology/populations/exponential-population-growth]
tags: [ecology, conservation, invasive-species, dispersal, reaction-diffusion]
aliases: [specie invasive, specie aliene invasive, invasioni biologiche]
references:
  - title: "Biology 2e, Threats to Biodiversity"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66709/index.cnxml"
    license: "CC-BY-4.0"
    note: "Most introductions probably fail; kudzu; brown tree snake on Guam around 1950, its extinctions and vulnerability of islands; Nile perch; Batrachochytrium."
  - title: "Scientists' warning on invasive alien species"
    author: "Petr Pyšek, Philip E. Hulme, Dan Simberloff, et al."
    url: "https://doi.org/10.1111/brv.12627"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Definition; time lags; 261 of 782 animal extinctions; predators worse than competitors; Euglandina; 251 eradications on 181 islands; control methods."
  - title: "Cane toads in Australia"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cane_toads_in_Australia"
    license: "CC-BY-SA-4.0"
    note: "1935 introduction from Hawaii, about 62,000 toadlets released by 1937; front at 40 km/yr in 1994 and 60 in 2014; longer legs at the front; quolls and monitors."
  - title: "It is lonely at the front: contrasting evolutionary trajectories in male and female invaders"
    author: "Cameron M. Hudson, Gregory P. Brown, Richard Shine"
    url: "https://doi.org/10.1098/rsos.160687"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Relative limb length of cane toads lowest 11-20 years after arrival, higher at the front; offspring reared together; spatial sorting."
  - title: "A review and meta-analysis of the enemy release hypothesis in plant–herbivorous insect systems"
    author: "Kim Meijer, Menno Schilthuizen, Leo Beukeboom, Christian Smit"
    url: "https://doi.org/10.7717/peerj.2778"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Enemy release: definition, general support in plants and insects, but results that vary between studies and measures."
  - title: "Millimeter-sized smart sensors reveal that a solar refuge protects tree snail Partula hyalina from extirpation"
    author: "Cindy S. Bick, Inhee Lee, Trevor Coote, Amanda E. Haponski, David Blaauw, Diarmaid Ó Foighil"
    url: "https://doi.org/10.1038/s42003-021-02124-y"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Rosy wolfsnail released for biological control on Pacific islands; implicated in the extinction of at least 134 snail species."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
People carry organisms across oceans and mountains that those organisms would hardly ever have crossed by themselves. Most of them die out or stay where they were put. A few multiply, spread over whole regions and change the communities they enter. Two questions follow: why those few, and how fast do they advance? The second has a surprisingly simple first answer. A population that grows exponentially and scatters at random does not spread exponentially: its edge advances at a nearly constant speed.

## Alien, established, invasive

A species is **alien** (or introduced) where it lives because humans brought it, on purpose or by accident. It is **established** when it maintains itself by reproduction without further releases. It is **invasive** when it spreads widely; many definitions, including the one used here, also require harm to the environment or to people.

These are successive filters: transport, introduction, establishment, spread. Many species fail at each. "Alien" therefore does not mean "invasive": wheat is alien in most of the countries that grow it.

## Getting established: why numbers matter

Conditions must first lie within the species' [fundamental niche](../species-interactions/ecological-niche.md). Even then a few founders can die out by bad luck. Suppose that each individual gives birth at rate $b$ and dies at rate $d$, independently, with $b > d$, and let $q$ be the probability that the line of one founder eventually dies out. The first event in its life is a death with probability $d/(b+d)$, or a birth with probability $b/(b+d)$; after a birth there are two lines, and both must fail:

$$
q = \frac{d}{b+d} + \frac{b}{b+d}\,q^2
\quad\Rightarrow\quad
b q^2 - (b+d)\,q + d = (q-1)(bq-d) = 0 .
$$

The root $q = 1$ applies when $b \le d$. For $b > d$ the answer is $q = d/b$. With $n$ independent founders, the introduction succeeds with probability

$$
P = 1 - \left(\frac{d}{b}\right)^{n} .
$$

For $b = 0.6$ and $d = 0.5$ per year, one founder succeeds with probability $0.17$, two with $0.31$, ten with $0.84$. So repeated and large introductions, called high **propagule pressure**, matter as much as the traits of the species. The formula assumes that a lone individual can reproduce; if mates are needed, small groups do worse still.

## Why some succeed so well

- **Enemies left behind.** The founders seldom bring all their predators, parasites and diseases. Mortality falls and $r$ rises. This is the *enemy release* hypothesis; it fits some invasions and not others.
- **Inexperienced natives.** Prey that evolved without a certain kind of predator may not recognise or avoid it. Island species are especially exposed.
- **Traits that already fit**, such as tolerance of many conditions, rapid reproduction, or being used to land disturbed by people.
- **Disturbance**, which frees space and resources.

No list of traits predicts invaders reliably. A useful guide in practice is whether the species has already become invasive elsewhere.

## The speed of the advance

Let $N(x,y,t)$ be the number of individuals per square kilometre. Near the edge density is low, so growth is [exponential](../populations/exponential-population-growth.md) at rate $r$. If individuals wander at random, the population spreads like a drop of ink, with a **diffusion coefficient** $D$, in $\mathrm{km^2/yr}$, defined by the mean squared distance from the start: $\langle R^2\rangle = 4Dt$ in the plane. Together,

$$
\frac{\partial N}{\partial t} = rN + D\left(\frac{\partial^2 N}{\partial x^2} + \frac{\partial^2 N}{\partial y^2}\right) .
$$

Without growth, $N_0$ individuals released at a point form a widening Gaussian, $N_0\,e^{-R^2/4Dt}/(4\pi Dt)$. Growth multiplies this by $e^{rt}$: differentiating the product in time gives the diffusion term plus $rN$, as required. Hence

$$
N(R,t) = \frac{N_0}{4\pi D t}\;e^{\,rt - R^2/4Dt} .
$$

Suppose that the species is noticed where its density exceeds $N_c$. Setting $N = N_c$ and taking logarithms gives the radius of the occupied area:

$$
R^2 = 4rD\,t^2 - 4Dt\,\ln\frac{4\pi D t\,N_c}{N_0} .
$$

As $t$ grows, the first term, proportional to $t^2$, dominates the second, proportional to $t \ln t$. Therefore

$$
R \approx c\,t, \qquad c = 2\sqrt{rD} .
$$

Units: $\sqrt{\mathrm{yr^{-1}}\cdot\mathrm{km^2/yr}} = \mathrm{km/yr}$. The speed depends on neither the number released nor the threshold. If $r \to 0$ or $D \to 0$ there is no steady advance: both growth and movement are needed. The occupied *area* grows as $\pi c^2t^2$, so the square root of the area plotted against time should be a straight line, which is the usual test.

## Worked example

Release $N_0 = 20$ animals with $r = 0.5\unit{yr^{-1}}$ and $D = 10\unit{km^2/yr}$, and let $N_c = 0.1\unit{km^{-2}}$. Then $c = 2\sqrt{5} = 4.5\unit{km/yr}$. The full formula gives $R = 36\unit{km}$ after 10 years, $77$ after 20, and $120$ after 30. Between years 20 and 30 the edge moves at $4.3\unit{km/yr}$, already close to $c$.

**Does crowding change this?** In reality growth stops at some density $K$. Solving the equation numerically with logistic growth and $K = 5\unit{km^{-2}}$ gives an edge at about $118\unit{km}$ after 30 years, moving at $4.2\unit{km/yr}$ over the last ten. The centre fills up, but the advance is driven by the few individuals at the thin outer edge, where crowding is absent.

![Left: density against distance from the point of release after 10, 20, 30 and 40 years, computed with logistic growth; once the centre has filled to 5 animals per square kilometre, the front keeps its shape and moves outwards by similar steps. Right: radius of the occupied area from the exact formula (solid), which runs nearly parallel to the line R = ct (dashed) but behind it.](../../../figures/ecology/conservation/invasion-front-and-radius.svg)

## When the model fails: the cane toad

The cane toad (*Rhinella marina*) was brought from Hawaii to Queensland in 1935, and some $62\,000$ young toads had been released by 1937. Its western front was reported to advance by about $40\unit{km}$ per year in 1994 and about $60$ in 2014. The speed was not constant. As $c \propto \sqrt{D}$, going $1.5$ times faster at the same $r$ needs $1.5^2 = 2.25$ times the $D$. Toads at the front do have longer legs for their size than those that settled some 10 to 20 years earlier, and offspring raised together in the same conditions showed similar regional differences, which suggests a genetic basis. A likely reason is that the fastest movers arrive first and breed with one another, generation after generation, so dispersal evolves at the front.

Two other departures are common. If a few individuals travel very far, by truck, ship or storm, new centres arise ahead of the front and the spread can accelerate. And many invaders seem to do nothing for years before they expand. Part of this **lag** is the model's own: a small population is below the threshold of notice.

## What invaders do to native communities

- **Predation** has the worst record. The brown tree snake (*Boiga irregularis*), brought to Guam around 1950, wiped out several of the island's birds and reptiles. The rosy wolfsnail, introduced to Pacific islands, is blamed for the loss of more than a hundred snail species.
- **Disease**, such as the chytrid fungus that kills amphibians.
- **Competition** for light, food or space; it more often reduces native species than eliminates them.
- **Changes to the ecosystem**, such as altered fires, nutrients or water flow, which affect many species at once.
- **Poisoning of predators**: northern quolls and monitor lizards decline after eating cane toads.

Alien species are named as one of the causes in $261$ of $782$ documented animal extinctions, a third. Usually other causes acted too.

## What can be done

The growth of area explains why early action counts: at constant speed an invasion found after 20 years covers $16$ times the area it had after 5. The options, in order of increasing difficulty:

1. **Prevention**: inspection, quarantine and rules on trade.
2. **Early detection and rapid response**, while the population is small.
3. **Eradication.** Every individual must be reachable, removal must exceed reproduction at every density, and new arrivals must be stopped. It works best on islands: $251$ eradications of mammals on $181$ islands improved the prospects of $236$ native species.
4. **Long-term control**, by trapping, chemicals, or **biological control** with an enemy from the native range. A poorly chosen enemy can become an invader itself, as the rosy wolfsnail and the cane toad did.

## Common mistakes and limits

- **"An invader fills an empty niche."** It brings its own requirements, and often takes resources already in use.
- **"The climate of its home shows where it can live."** The home range is a realised niche; without its enemies a species may occupy more.
- **"Spreading natives are the same thing."** Species that follow the climate into a neighbouring region arrive by their own movement and usually meet familiar species.
- **Harm is not universal.** Many aliens have small or unmeasured effects, and effects differ between places.

## Connections

The model joins [exponential growth](../populations/exponential-population-growth.md) to random movement, and the [ecological niche](../species-interactions/ecological-niche.md) says where it can work. *Interspecific competition* and *predator–prey dynamics* describe what happens after contact. *Extinction of small populations* develops the calculation for founders, and *biodiversity loss* compares invasions with the other causes.
