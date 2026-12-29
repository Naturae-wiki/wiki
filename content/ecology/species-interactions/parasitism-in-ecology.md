---
id: ecology/species-interactions/parasitism-in-ecology
title: "Parasitism in ecology"
summary: "How parasites live on their hosts, regulate host populations, and complete life cycles through several species."
prerequisites: [ecology/populations/scope-of-ecology, ecology/populations/exponential-population-growth]
tags: [ecology, parasitism, host-parasite-dynamics, population-regulation, life-cycles, aggregation]
aliases: [parassitismo, interazione ospite-parassita, ecologia dei parassiti]
references:
  - title: "Parasitism"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Parasitism"
    license: "CC-BY-SA-4.0"
    note: "Definition, parasitoids and castrators, direct and indirect cycles, aggregation, Euhaplorchis in killifish, about 40% of described species (cites Dobson 2008)."
  - title: "Long-term temporal trends in gastrointestinal parasite infection in wild Soay sheep"
    author: "Adam D. Hayward et al."
    url: "https://doi.org/10.1017/S0031182022001263"
    license: "CC-BY-4.0"
    note: "31 years on St Kilda: worm eggs in lambs rise with host density; high burdens tied to lower lamb winter survival; negative binomial and k."
  - title: "Anthelmintic Treatment and the Stability of Parasite Distribution in Ruminants"
    author: "Eric R. Morgan et al."
    url: "https://doi.org/10.3390/ani13111882"
    license: "CC-BY-4.0"
    note: "Aggregation in 325 nematode populations, variance growing as the mean to the power 1.68; proposed causes; effect of immunity."
  - title: "Biology 2e, Superphylum Lophotrochozoa: Flatworms, Rotifers, and Nemerteans"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66396/index.cnxml"
    license: "CC-BY-4.0"
    note: "Fluke cycle: sexual reproduction in a vertebrate, asexual multiplication in a mollusc; tapeworm eggs, intermediate host, muscle cysts."
  - title: "The predicted impact of resource provisioning on the epidemiological responses of different parasites"
    author: "Diana Erazo, Amy B. Pedersen, Andy Fenton"
    url: "https://doi.org/10.1111/1365-2656.13751"
    license: "CC-BY-4.0"
    note: "Full text: models of microparasites count hosts by infection status; the macroparasite model follows numbers of worms and the mean burden."
  - title: "Brain-encysting trematodes (Euhaplorchis californiensis) decrease raphe serotonergic activity in California killifish (Fundulus parvipinnis)"
    author: "Siri H. Helland-Riise et al."
    url: "https://doi.org/10.1242/bio.049551"
    license: "CC-BY-4.0"
    note: "Full text: horn snails shed the larvae, cysts on the killifish brain, birds as final hosts, conspicuous behaviour and more predation by birds."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To a worm living in the gut of a sheep, the sheep is a habitat: warm, full of food, and temporary. The worm must feed without destroying its habitat too soon, and its offspring must find another sheep before the present one dies. This is the problem of every parasite. The habitat, for its part, has a population of its own, which the parasite can reduce. **Parasitism** is a close relationship in which one organism, the parasite, lives on or in another, the host, takes its nourishment from it and harms it.

## Kinds of parasites

The harm ranges from slight to fatal. A predator kills many prey in its life; a typical parasite feeds on one host at a time and often does not kill it. There are intermediate cases. The larva of a **parasitoid**, usually a wasp or a fly, develops in or on a single host, most often another insect, and in the end kills it. **Parasitic castrators** leave the host alive but stop it from reproducing.

For population ecology, the most useful division is by how the parasite multiplies.

- **Microparasites** (viruses, bacteria, many protists) multiply within the host. What matters is whether a host is infected, so one counts susceptible, infected and immune hosts.
- **Macroparasites** (most parasitic worms, ticks, lice) grow in or on the host, but their eggs or larvae generally pass outside, so the burden mostly rises by new infections. Harm depends on the *number* of parasites, so one counts parasites per host.

Parasitism is a common way of life. According to one estimate, about 40% of the described species are parasites, and almost every free-living animal hosts at least one.

## Getting from host to host

In a **direct life cycle** there is a single host species. The nematodes of sheep are an example: eggs leave with the faeces, larvae develop on the pasture, and another sheep swallows them with the grass.

In an **indirect** (or complex) cycle, development requires two or more species. The parasite reproduces sexually in the **definitive host**; in an **intermediate host** it develops, and sometimes multiplies asexually. A **vector**, such as a mosquito, carries the parasite from one host to the next.

The fluke *Euhaplorchis californiensis* of Californian salt marshes needs three hosts.

1. Adult worms live in the gut of a fish-eating bird, where they reproduce sexually. Their eggs fall with the droppings.
2. A snail takes up the eggs. Inside it the parasite multiplies asexually, as is usual in flukes, and swimming larvae leave the snail.
3. The larvae enter a killifish and form cysts on its brain. When a bird eats the fish, the cycle closes.

This last step is **trophic transmission**: the parasite moves up the food chain with its host's flesh. Infected killifish make more conspicuous movements, such as darting, and birds take them preferentially. Such changes in behaviour can be favoured by selection, because parasites that cause them are transmitted more often; but not every change in a sick animal is of this kind.

A long cycle has a cost, since each stage must find the right species. Large losses are offset by large numbers of eggs and by asexual multiplication.

![Left: life cycle of the fluke Euhaplorchis californiensis, from bird to snail to killifish and back to the bird that eats the fish. Right: host numbers in the model of this page. Without parasites (dotted) growth is exponential; with parasites the hosts settle near 122 if the parasites are clumped (solid) and swing around 67, with slowly shrinking oscillations, if they are spread more evenly (dashed).](../../../figures/ecology/species-interactions/parasite-cycle-and-host-regulation.svg)

## A few hosts carry most of the parasites

Macroparasites are nearly always **aggregated**: many hosts carry few, and a few carry many. If infections struck at random and equally, the counts would follow a Poisson distribution, whose variance equals its mean $m$. Real counts are closer to a **negative binomial** distribution, with variance

$$
\sigma^2 = m + \frac{m^2}{k} .
$$

The number $k$ measures evenness: small $k$ means strong clumping, and for $k \to \infty$ the Poisson case returns. With a mean of $m = 5$ worms and $k = 0.5$, the variance is $55$ instead of $5$. The formula of the distribution then gives 30% of hosts without worms, against 0.7% in the Poisson case, and the most heavily infected fifth of the hosts carries 67% of all the worms. Hosts differ in exposure and in immunity, and infective larvae are often met many at a time; all of this adds to the clumping.

## When parasites regulate their hosts

Let $H$ be the number of hosts per unit area and $m$ the mean number of parasites per host, so that there are $P = mH$ parasites. Without parasites the hosts grow [exponentially](../populations/exponential-population-growth.md) at the rate $r = b - d$. Suppose that each parasite adds $\alpha$ to the death rate of its host. The deaths caused are $\alpha P$ per unit time, so

$$
\frac{\dd H}{\dd t} = (r - \alpha m)\,H .
$$

Growth stops when the mean burden reaches $m^* = r/\alpha$. Regulation, then, requires the burden to rise with host density. It does if transmission is easier in a crowd. Let each parasite produce $\lambda$ potential infections per unit time, of which a fraction $H/(H_0+H)$ finds a host; $H_0$ is the density at which half succeed. Parasites are lost in three ways: they die (rate $\mu$), their host dies of other causes ($d$), or they kill it. In the last case a host with $i$ parasites dies at the extra rate $\alpha i$ and takes $i$ parasites with it, a loss of $\alpha i^2$. The mean of $i^2$ is $\sigma^2 + m^2 = m + m^2(k+1)/k$. Therefore

$$
\frac{\dd P}{\dd t} = P\left[\frac{\lambda H}{H_0+H} - \mu - d - \alpha - \alpha m\,\frac{k+1}{k}\right].
$$

Since $m = P/H$, its relative rate of change is that of $P$ minus that of $H$. Subtracting $r - \alpha m$ and using $r + d = b$,

$$
\frac{1}{m}\frac{\dd m}{\dd t} = \frac{\lambda H}{H_0+H} - (\mu + b + \alpha) - \frac{\alpha m}{k} .
$$

At equilibrium $m = r/\alpha$. Writing $X = \mu + b + \alpha + r/k$, the first term must equal $X$, so

$$
H^* = \frac{H_0\,X}{\lambda - X}, \qquad \text{which exists only if } \lambda > X .
$$

This is a form of the model of Roy Anderson and Robert May. Parasites can hold a host population steady if they are transmitted fast enough to overtake its growth.

## Worked example

Take invented values per year: $b = 1.2$, $d = 0.7$, $\alpha = 0.1$, $\mu = 1$, $\lambda = 6$, with $H_0 = 100$ hosts per unit area and $k = 0.5$. Then $r = 0.5$, and the hosts stop growing at $m^* = 0.5/0.1 = 5$ worms per host. Next, $X = 1 + 1.2 + 0.1 + 0.5/0.5 = 3.3$ and

$$
H^* = \frac{100 \times 3.3}{6 - 3.3} \approx 122 .
$$

**Effect of clumping.** With $k = 5$, $X = 2.4$ and $H^* \approx 67$. With $k = 0.1$, $X = 7.3 > \lambda$: regulation fails and the hosts keep growing, more slowly. Strong clumping concentrates the parasites in hosts that die and take them along. Moderate clumping, however, steadies the system. The term $-\alpha m/k$ makes parasites limit themselves and damps the oscillations; as $k \to \infty$ it vanishes, and the cycles no longer die away.

**Limiting case.** If $\alpha \to 0$, $m^*$ grows without limit: harmless parasites cannot regulate.

## A check in the wild

The model needs two facts: burdens that rise with density, and harm that rises with burden. Both have been found in the wild Soay sheep of St Kilda, Scotland. In 31 years of samples, the number of strongyle worm eggs in the faeces increased with sheep density, most clearly in lambs, and high burdens are associated with lower winter survival of lambs. This shows that the ingredients are present, not that worms alone set the numbers; food and winter weather matter too.

## Common mistakes and limits

- **"A good parasite does not harm its host."** Selection acts on transmission. If harm comes with more transmission, harmful strains can spread.
- **Taking harm to individuals as proof of regulation.** Parasites regulate only if their effect grows with host density. The loss may also be compensated, if the victims would have died anyway.
- **Judging from the average.** With clumping, most hosts carry fewer parasites than the mean, and a small sample easily misses the heavy burdens.
- **What the model omits:** immunity, effects on fertility, seasons, time spent as free larvae, and a $k$ that changes.

## Connections

The starting point is [exponential growth](../populations/exponential-population-growth.md), here slowed by an enemy and not by a lack of food. *Predator–prey dynamics* has a similar structure and similar cycles. *Coevolution* follows the reciprocal selection between hosts and parasites, *mutualism* the relationships in which both sides gain, and *food webs and trophic cascades* the links that trophic transmission uses. *Helminths* and *the Plasmodium life cycle* describe individual parasites in detail.
