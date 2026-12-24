---
id: ecology/populations/population-density-and-dispersion
title: "Population density and dispersion"
summary: "Counting organisms with plots and with marked animals, and telling clumped, uniform and random patterns apart."
prerequisites: [ecology/populations/scope-of-ecology, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [ecology, populations, sampling, mark-recapture, spatial-patterns]
aliases: [densità e dispersione di popolazione, densità di popolazione, metodo di cattura-marcatura-ricattura]
references:
  - title: "Biology 2e, Population Demography"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66686/index.cnxml"
    license: "CC-BY-4.0"
    note: "Size and density, quadrats, mark and recapture and the effect of trap shyness, the three dispersion patterns and their usual examples."
  - title: "Mark and recapture"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mark_and_recapture"
    license: "CC-BY-SA-4.0"
    note: "Assumptions of the two-sample method, Lincoln-Petersen estimate and its small-sample bias, Chapman's estimator as the less biased choice."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How many snails live in a meadow, and are they scattered evenly over it or gathered in patches? The first question asks for a **density**, the second for a **dispersion**: the way individuals are arranged in space at a given moment. Rarely can anyone count every individual, so both answers come from samples, and a sample is useful only with a model of how it was produced. Two models suffice here: throwing plots at random over an area, and mixing marked animals among unmarked ones.

## Size, density and what a sample can say

The **population size** $N$ is the number of individuals of a species in a stated area at a stated time. The **population density** is $D = N/A$, where $A$ is the area, with units such as individuals per $\mathrm{m^2}$ or per $\mathrm{km^2}$; for plankton or soil bacteria a volume replaces the area. A density therefore depends on where the boundary is drawn. Dividing by the whole island or only by its woodland gives different numbers for the same birds, and a report should say which was done.

## Counting in plots

Organisms that stay put while they are counted, such as plants, barnacles or snails, can be sampled with **quadrats**: plots of known area $a$, placed at random. Suppose $n$ quadrats give the counts $x_1, \dots, x_n$. Their mean and sample variance are

$$
\bar x = \frac{1}{n}\sum_{i=1}^{n} x_i, \qquad s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i-\bar x)^2 .
$$

If every point of the area is equally likely to be sampled, the expected count in a quadrat is $Da$, so the density estimate is $\hat D = \bar x/a$. This holds whatever the spatial pattern. The pattern matters for the precision: the standard error of $\bar x$ is $s/\sqrt n$ (when the quadrats cover a small part of the area), and patchy organisms have a large $s$.

Random placement is the essential step. Quadrats put where the plants look abundant estimate the density of the good spots.

## Counting with marked animals

Mobile animals are handled differently. Catch $M$ animals, mark them, release them, and let them mix with the rest. Later catch $C$ animals, of which $R$ carry a mark. If marked and unmarked animals are equally likely to be in the second catch, the marked fraction of the catch estimates the marked fraction of the population:

$$
\frac{R}{C} \approx \frac{M}{N} \quad\Longrightarrow\quad \hat N = \frac{MC}{R} .
$$

This is the **Lincoln–Petersen estimate**. Because $R$ is a random count in the denominator, chance low values of $R$ push $\hat N$ up more than equally large high values push it down, and the estimate is on average too large when recaptures are few. Chapman's version removes most of this bias and remains finite when $R = 0$:

$$
\hat N_\text{C} = \frac{(M+1)(C+1)}{R+1} - 1, \qquad
\widehat{\operatorname{Var}}(\hat N_\text{C}) = \frac{(M+1)(C+1)(M-R)(C-R)}{(R+1)^2(R+2)} .
$$

The model behind both formulas has four conditions:

1. the population is closed between the two catches: no births, deaths, arrivals or departures;
2. marks are not lost or overlooked;
3. marking does not change the chance of being caught again;
4. in the second catch all individuals are equally catchable, or at least the marked ones are a fair sample of them.

## Worked example: 120 marked voles

Suppose 120 voles are marked in a grassland, and a second session catches 150, of which 36 are marked. Then $\hat N = 120 \times 150/36 = 500$, and Chapman's formula gives $121 \times 151/37 - 1 \approx 493$. Its estimated variance has a square root of about $58$, so an approximate 95% interval is $493 \pm 1.96 \times 58$, from about $379$ to $606$. Nearly three hundred captures leave an uncertainty above 20% either way, because the information is carried mainly by the 36 recaptures: for small samples from a large population the relative standard error would be roughly $1/\sqrt{R} = 0.17$. Here it is lower, $58/493 = 0.12$, because the samples are a sizeable part of the population.

If the trapping grid effectively covers $4$ hectares, the density is about $493/4 \approx 123$ voles per hectare. "Effectively" hides a difficulty: animals living just outside the grid also enter it, so the area sampled is larger than the area with traps.

Failed conditions bias the result in a direction that can be worked out. Let the true size be 500, with 120 marked, and take expected fractions:

- **Trap-shy animals.** If marked voles are half as likely to be caught as unmarked ones, the marked fraction of the catch falls from $0.24$ to $60/(60+380) \approx 0.136$, and the estimate rises to $120/0.136 \approx 880$.
- **Trap-happy animals.** If the bait makes them twice as likely to return, the fraction is $240/(240+380) \approx 0.387$ and the estimate falls to $310$.
- **Lost marks.** If 20% of the marks fall off, the fraction becomes $96/500 = 0.192$ and the estimate $625$.

In each case the calculation still produces a neat number and a narrow interval. The interval measures sampling error only, never a broken assumption.

## Three patterns and the Poisson yardstick

Ecologists distinguish three patterns. In a **clumped** (aggregated) pattern individuals occur in groups, because the habitat is patchy, because offspring settle near the parent, or because animals live in herds and shoals. In a **uniform** (regular) pattern neighbours are more evenly spaced than chance would make them, as among nesting penguins that defend the space around the nest. In a **random** pattern the position of one individual says nothing about the position of another.

The random case can be calculated. Let $N$ individuals fall independently and uniformly on an area $A$. Each lands in a given quadrat with probability $a/A$, so the count is binomial with parameters $N$ and $a/A$. When $N$ is large and the quadrat is a small part of the area, this becomes a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $\lambda = Na/A = Da$. A Poisson count has a variance equal to its mean, which suggests the **index of dispersion**

$$
I = \frac{s^2}{\bar x} .
$$

$I$ near $1$ is compatible with randomness; $I > 1$ indicates clumping, since many quadrats are empty and a few are crowded; $I < 1$ indicates regularity, since the counts are too similar.

![Three simulated maps of 196 individuals on 10 by 10 quadrats, with the number of quadrats holding each count below. Clumped: 42 empty quadrats and some with 8 or more, variance over mean 3.80. Random: bars roughly follow the Poisson circles, 1.09. Uniform: no empty quadrat and none above 4, 0.39. The density is the same in all three.](../../../figures/ecology/populations/dispersion-patterns-and-quadrat-counts.svg)

How far from $1$ is far enough? If the pattern is random and $\bar x$ is not very small, $(n-1)I$ follows approximately a chi-squared distribution with $n-1$ degrees of freedom, whose mean is $n-1$ and variance $2(n-1)$. Hence $I$ scatters around $1$ with a standard deviation of about $\sqrt{2/(n-1)}$.

**Example.** Forty quadrats of $0.25\unit{m^2}$ hold these numbers of snails:

| Snails in the quadrat | 0 | 1 | 2 | 3 | 4 | 5 | 7 | 9 |
|---|---|---|---|---|---|---|---|---|
| Number of quadrats | 14 | 8 | 6 | 4 | 3 | 2 | 2 | 1 |

There are 77 snails, so $\bar x = 77/40 = 1.925$ and $\hat D = 1.925/0.25 = 7.7$ snails per $\mathrm{m^2}$. The sample variance is $s^2 = 5.05$, so $I = 2.62$. By chance alone $I$ would scatter around $1$ with a standard deviation of about $\sqrt{2/39} = 0.23$; the excess is seven times that, and the snails are clumped. The Poisson law confirms it in another way: it predicts $40\,e^{-1.925} \approx 5.8$ empty quadrats, and 14 were found.

Clumping also costs precision. The standard error of $\bar x$ is $\sqrt{5.05/40} = 0.36$; a random pattern with the same mean would have given $\sqrt{1.925/40} = 0.22$.

## The pattern depends on the scale

The index belongs to a pattern *and* a quadrat size. Dividing the clumped map of the figure into $40 \times 40$ tiny quadrats instead of $10 \times 10$ lowers $I$ from $3.80$ to $1.26$. The points have not moved: a quadrat much smaller than a clump rarely holds more than one individual, and counts of 0 and 1 with a small mean look nearly Poisson for any pattern. The uniform map changes likewise from $0.39$ to $0.88$. Real organisms can even switch category: trees may be evenly spaced within a wood while the woods themselves are clumped in the landscape. Ecologists therefore repeat the analysis at several scales, or use distances between neighbours.

## Common mistakes

- **Reading a cause from a pattern.** Clumping may come from social behaviour, seed fall or patchy soil. The index does not tell them apart.
- **Calling a random pattern even.** Randomness produces gaps and small clusters, as the middle map shows; a lack of them is a sign of regularity.
- **Taking $I \approx 1$ as proof of randomness.** It is a failure to detect a departure at that quadrat size and with that many quadrats.
- **Confusing dispersion with dispersal.** Dispersion is an arrangement at one time; dispersal is the movement of individuals away from their birthplace or group.

## Connections

This page puts numbers on the population introduced in [the scope of ecology](scope-of-ecology.md). Repeated estimates of $N$ are the raw material for the models of *exponential population growth* and *logistic population growth*, where the density itself alters birth and death rates. Marked individuals followed for life give the data of *survivorship and life tables*, and spatial clumping taken to its extreme, with separate patches linked by migrants, leads to *metapopulations*.
