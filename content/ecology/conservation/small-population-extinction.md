---
id: ecology/conservation/small-population-extinction
title: "Extinction of small populations"
summary: "Chance in births and deaths, bad years and loss of genetic variation, and how population viability is estimated."
prerequisites: [evolutionary-biology/population-genetics/genetic-drift, evolutionary-biology/population-genetics/inbreeding, ecology/populations/logistic-population-growth]
tags: [ecology, conservation, extinction, stochasticity, population-viability-analysis, inbreeding-depression]
aliases: [estinzione delle piccole popolazioni, minima popolazione vitale, vortice di estinzione]
references:
  - title: "A Guide for Developing Demo-Genetic Models to Simulate Genetic Rescue"
    author: "Julian E. Beaman et al."
    url: "https://doi.org/10.1111/eva.70092"
    license: "CC-BY-4.0"
    note: "Demographic stochasticity, realised genetic load, purging, extinction vortex, genetic rescue; simulations with and without the feedback (0.24, 0.48)."
  - title: "Population viability analysis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Population_viability_analysis"
    license: "CC-BY-SA-4.0"
    note: "Definition, Shaffer's grizzly bear model, comparison of forecasts with 21 studied populations, data needs, use for ranking options, Catalina fox."
  - title: "Biology 2e, Population Genetics"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66524/index.cnxml"
    license: "CC-BY-4.0"
    note: "Stronger drift in small populations, loss of variation, inbreeding depression from rare harmful alleles."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A population of ten thousand birds and one of ten may live in equally good habitat, with the same average number of chicks and the same average lifespan. The [logistic equation](../populations/logistic-population-growth.md) says that both will grow towards the carrying capacity. Yet the ten can vanish in a few seasons because three nests fail and most of the chicks are male, while the ten thousand hardly notice such accidents. The causes that made a species rare, such as hunting or habitat loss, are often not those that finish it. Once numbers are low, chance becomes a cause of extinction in its own right.

## Chance in births and deaths

Birth and death rates are averages. An individual does not leave 1.1 offspring; it leaves none, one or several. The random variation in population growth that comes from individual fates is **demographic stochasticity**.

Take the simplest case: individuals that are independent and reproduce alone, each giving birth at rate $b$ and dying at rate $d$, both per year, with $b > d$ and no limit to growth. Let $q$ be the probability that all the descendants of one individual, itself included, eventually die out. The next event in its life is a death with probability $d/(b+d)$, or a birth with probability $b/(b+d)$. After a birth there are two individuals, whose lines must both die out, which has probability $q^2$. Hence

$$
q = \frac{d}{b+d} + \frac{b}{b+d}\,q^2
\;\Longrightarrow\; b q^2 - (b+d) q + d = 0
\;\Longrightarrow\; (q-1)(bq-d) = 0 .
$$

For $b > d$ the probability is the smaller root, $q = d/b$. (The root $1$ is the correct one when $b \le d$: extinction is then certain.) With $N_0$ founders, all the lines must be lost:

$$
P_\text{ext} = \left(\frac{d}{b}\right)^{N_0} .
$$

With $b = 0.5$ and $d = 0.4\unit{yr^{-1}}$ the population grows on average, and yet $P_\text{ext}$ is $0.80$ for one founder, $0.33$ for five, $0.11$ for ten and $0.012$ for twenty. The risk falls exponentially with number: a little growth in numbers gives much protection against this kind of chance. In species with two sexes the risk is higher, because a run of births of one sex can also end reproduction.

## Bad years

A drought, a hard winter or an epidemic affects many individuals together. This is **environmental stochasticity**, and here numbers help much less, because the fates of the individuals are no longer independent.

Let each individual leave on average $\lambda$ descendants (itself included, if it survives) after one year, with $\lambda$ varying from year to year. If the individual numbers follow a Poisson distribution, the variance of next year's population $N'$, given $N$, is

$$
\operatorname{Var}(N') = \bar\lambda\,N + \sigma_e^2 N^2 ,
$$

where $\bar\lambda$ is the mean of $\lambda$ and $\sigma_e^2$ its variance between years. The first term adds up independent accidents; the second comes from years that move everyone together. Dividing by $N^2$ gives the relative variance, $\bar\lambda/N + \sigma_e^2$. The first part fades as $N$ grows, the second does not.

Suppose that good years with $\lambda = 1.4$ and bad years with $\lambda = 0.8$ are equally likely. Then $\bar\lambda = 1.1$ and $\sigma_e^2 = 0.09$, and the two parts are equal at $N = 1.1/0.09 \approx 12$. In a population of a thousand the demographic part is $0.0011$, negligible beside $0.09$.

Variation also lowers growth itself. Over many years the factors multiply, so the long-run rate is the geometric mean, $\sqrt{1.4 \times 0.8} = 1.058$, and not $1.1$. Rare **catastrophes**, such as a fire that kills most of the population, are an extreme of the same kind.

## Loss of genetic variation

A small population also changes genetically. By [genetic drift](../../evolutionary-biology/population-genetics/genetic-drift.md) it loses heterozygosity by a fraction $1/2N_e$ per generation, where $N_e$ is the effective size, often much smaller than the head count. Mates are increasingly related, and the average [inbreeding](../../evolutionary-biology/population-genetics/inbreeding.md) coefficient rises as

$$
F_t = 1 - \left(1 - \frac{1}{2N_e}\right)^t .
$$

Two harms follow. Partly recessive harmful alleles appear in homozygotes, which reduces survival and fertility (inbreeding depression). Mildly harmful alleles can also drift to fixation, since selection is weak against drift when $N_e$ is small. In the longer term, the loss of variation leaves less for selection to act on if conditions change.

**Example.** With $N_e = 25$, after ten generations $F = 1 - 0.98^{10} = 0.18$. Suppose that survival to adulthood falls as $e^{-2F}$; it is then multiplied by $0.69$. In a population where each year 60% of the adults survive and $0.458$ recruits per adult are added, $\lambda$ falls from $1.058$ to $0.60 + 0.69 \times 0.458 = 0.92$. A population that was growing now declines.

## The extinction vortex

These processes reinforce one another. Fewer individuals mean more drift and inbreeding and larger random swings; lower survival and fertility then reduce the numbers further. This feedback is called the **extinction vortex**. An Allee effect, such as the difficulty of finding a mate, adds to it.

Computer simulations can switch the parts on and off. In one published set, model populations were cut from 2000 to 500. With demographic chance and genetics acting together, the probability of extinction within 1500 years was higher by $0.24$ than with demographic chance alone, and by $0.48$ than with genetics alone. The numbers belong to that model; the lesson is that treating the causes separately can underestimate the risk.

## Estimating viability

**Population viability analysis** (PVA) estimates the probability that a population will be extinct within a given time. An early and influential example was Mark Shaffer's model of the grizzly bears of Yellowstone. The steps are to estimate survival, fertility and their variation from field data, simulate the population many times or solve the model exactly, and count the outcomes. The **minimum viable population** is the smallest size whose risk stays below a chosen level, for example 5% in 100 years. The level and the horizon are choices, not facts of nature.

A small PVA is shown in the figure. Each year $N'$ is drawn from a Poisson distribution with mean $\lambda N$ and cut at a ceiling $K$, the largest number the habitat holds. The population starts at $K$. In one version $\lambda$ is always $1.058$; in the other it is $1.4$ or $0.8$ with equal chances, so both have the same long-run growth.

![Left: probability of extinction within 100 years against the ceiling K, on a logarithmic scale. With chance in births and deaths only (dashed) it falls below the dotted 5% line at K = 48; with good and bad years as well (solid) it does so only at K = 248. Right: the extinction vortex, in which small numbers lead to inbreeding, drift and random losses, these to lower survival, and this to smaller numbers.](../../../figures/ecology/conservation/extinction-risk-and-vortex.svg)

The risk goes below 5% at $K = 48$ in the first version and at $K = 248$ in the second. Bad years multiply the space needed by five, although the long-run growth rate is the same. If inbreeding lowered both values of $\lambda$ by 5%, the risk at $K = 250$ would go from 5% to 34%. With the original values, but only 10 individuals released into habitat with room for 250, it is 43%.

**Check.** Numbers should average out independent accidents but not shared ones. In the first version, doubling $K$ from 50 to 100 divides the risk by about 220. In the second, doubling it from 500 to 1000 divides it only by 3.5, from 1.5% to 0.44%.

## Common mistakes and limits

- **"Positive growth means safety."** The populations in the figure grow on average when they are below the ceiling, and yet many of the small ones die out.
- **A single magic number.** The minimum viable population depends on the species, the variability of its environment, the horizon and the accepted risk.
- **Reading a PVA as a prophecy.** A comparison with the real fate of 21 well-studied populations found the forecasts of growth accurate when the data were sound, but good data are rare and new threats are not in the model. Ranking options is usually safer than trusting an absolute figure.
- **"Small populations are doomed."** Some persist for long periods, and selection can remove strongly harmful alleles exposed by inbreeding, a process called **purging**.
- **Treating chance and forgetting the cause.** If hunting or habitat loss keeps $\lambda$ below 1, the population will decline whatever its size.

## Connections

The remedies follow from the causes: more and better habitat raises $K$ and $\lambda$, several separate populations spread the risk of bad years, and a few immigrants can reduce inbreeding, which is called **genetic rescue**. These local extinctions supply the rate $e$ of *metapopulations* and *island biogeography*, and *habitat fragmentation* explains how one large population becomes many small ones. The genetics builds on [drift](../../evolutionary-biology/population-genetics/genetic-drift.md) and [inbreeding](../../evolutionary-biology/population-genetics/inbreeding.md), and the ceiling is a crude form of the carrying capacity in [logistic growth](../populations/logistic-population-growth.md).
