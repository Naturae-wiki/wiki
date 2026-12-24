---
id: ecology/populations/survivorship-and-life-tables
title: "Survivorship and life tables"
summary: "Following a cohort from birth to death: survival curves, net reproductive rate and generation time."
prerequisites: [ecology/populations/exponential-population-growth]
tags: [ecology, demography, life-tables, survivorship, population-growth]
aliases: [tavole di vita, curve di sopravvivenza, tasso netto di riproduzione]
references:
  - title: "Biology 2e, Population Demography"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66686/index.cnxml"
    license: "CC-BY-4.0"
    note: "Life tables and mortality rates, the three survivorship curves with their usual examples, and the Dall sheep figures quoted (its table, after Deevey 1947)."
  - title: "Euler–Lotka equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euler%E2%80%93Lotka_equation"
    license: "CC-BY-SA-4.0"
    note: "Meaning of survival to age a and births at age a, females only, the single real root of the equation, its discrete form with factor equal to e to the r."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Exponential growth](exponential-population-growth.md) summarises a population by one number, the growth rate per individual, as if a newborn and an old adult had the same chance of dying or of giving birth. They seldom do. A **life table** opens up that average: it follows a group of individuals born at the same time, a **cohort**, and records at each age how many are still alive and how many young they produce. From those two columns come the expected length of life, the number of offspring an individual leaves, and the growth rate itself.

## The columns of a life table

Divide life into equal steps, here years, and let $x$ be the age. Most tables count females only, since the number of births usually depends on them, and count daughters as their offspring.

- $n_x$: the number of the cohort alive at exact age $x$.
- $l_x = n_x/n_0$: the **survivorship**, the fraction of newborns that reach age $x$. By definition $l_0 = 1$, and $l_x$ can never rise.
- $d_x = n_x - n_{x+1}$: the deaths between ages $x$ and $x+1$.
- $q_x = d_x/n_x$: the **mortality rate** at age $x$, the probability that an individual alive at $x$ dies before $x+1$.
- $m_x$: the **fecundity**, the mean number of daughters born to a female that is alive at age $x$.

The difference between $d_x$ and $q_x$ matters. $d_x$ is small at old ages simply because few are left to die; $q_x$ is a risk, and in the same rows it may be very high.

Here is an invented population of a small mammal that breeds once a year, at each birthday, followed from 1000 newborn females.

| $x$ (years) | $n_x$ | $l_x$ | $d_x$ | $q_x$ | $m_x$ | $l_x m_x$ | $x\,l_x m_x$ |
|---|---|---|---|---|---|---|---|
| 0 | 1000 | 1.000 | 700 | 0.70 | 0 | 0 | 0 |
| 1 | 300 | 0.300 | 120 | 0.40 | 1.50 | 0.4500 | 0.4500 |
| 2 | 180 | 0.180 | 81 | 0.45 | 3.00 | 0.5400 | 1.0800 |
| 3 | 99 | 0.099 | 54 | 0.55 | 3.75 | 0.3713 | 1.1138 |
| 4 | 45 | 0.045 | 36 | 0.80 | 3.00 | 0.1350 | 0.5400 |
| 5 | 9 | 0.009 | 9 | 1.00 | 1.50 | 0.0135 | 0.0675 |
| sum | | | 1000 | | | 1.5098 | 3.2513 |

## Life expectancy

The mean remaining life of an individual of age $x$ is the total time still to be lived by the survivors, shared among them. During the year from $x$ to $x+1$ the cohort lives about $\tfrac12(l_x + l_{x+1})$ years per newborn, if deaths are spread evenly through the year. Hence

$$
e_x = \frac{1}{l_x}\sum_{y \ge x} \frac{l_y + l_{y+1}}{2} .
$$

For the table, the terms from $y = 0$ are $0.650$, $0.240$, $0.1395$, $0.072$, $0.027$ and $0.0045$. They add up to $1.133$, so $e_0 = 1.13$ years. For a female that has reached age 1 the sum starts from the second term: $0.483/0.300 = 1.61$ years. Her expected *remaining* life is longer than a newborn's whole expected life, because she has survived the first year, in which 70% of newborns die.

The effect occurs in real animals. In a classic table for Dall sheep (*Ovis dalli*), 801 of 1000 newborns reach the first birthday; life expectancy is about 7.1 years at birth and 7.7 further years at age 1. "Life expectancy at birth" is therefore a poor guide to how old the adults are.

## Survivorship curves

A **survivorship curve** plots $l_x$ against age, normally with a logarithmic vertical axis. The reason for the logarithm lies in the meaning of the slope. In continuous time let $\mu(x)$ be the instantaneous death rate at age $x$, so that $\dd l/\dd x = -\mu(x)\,l$. Then

$$
\frac{\dd \ln l}{\dd x} = -\mu(x) ,
$$

and the steepness of the curve on a logarithmic scale *is* the risk of death at that age. Three idealised shapes serve as references:

- **Type I**: the curve stays high and then drops. The risk is low in youth and rises in old age, as in humans in wealthy countries and many other large mammals.
- **Type II**: a straight line. The risk is the same at every age, $l = e^{-\mu x}$, and life expectancy is $1/\mu$ at any age. Many adult birds come close to it.
- **Type III**: a steep fall followed by a flatter stretch. Most individuals die very young, and the few that survive face a much lower risk, as in many trees, fishes and marine invertebrates with large numbers of tiny young.

![Left: fraction surviving on a logarithmic scale against age; type I stays near 1 and then drops, type II is a straight line, type III falls steeply and then flattens. Right: bars of daughters per newborn female at ages 1 to 5, tallest at age 2; they add up to 1.51 and a dashed line marks the generation time of 2.15 years.](../../../figures/ecology/populations/survivorship-curves-and-reproduction-schedule.svg)

Real species often combine the shapes. In the sheep table, risk is high in the first year, low from ages 1 to 5 and high again after 8. Birds in their first year usually die at a higher rate than adults, so the straight line fits the adult part of their curve better than the whole.

## Net reproductive rate

How many daughters does a newborn female leave on average? To have offspring at age $x$ she must first reach it, with probability $l_x$; she then has $m_x$ daughters. Adding over all ages gives the **net reproductive rate**

$$
R_0 = \sum_x l_x m_x .
$$

$R_0$ is the factor by which the population multiplies per *generation*, not per year. If $R_0 = 1$ each female just replaces herself. In the example $R_0 = 1.51$. A female that lived through all the ages would have $1.5 + 3 + 3.75 + 3 + 1.5 = 12.75$ daughters; early death reduces this to one and a half.

## Generation time and the growth rate

The timing of births is summarised by the **cohort generation time**, the mean age of mothers at the birth of the cohort's daughters:

$$
T = \frac{\sum_x x\,l_x m_x}{\sum_x l_x m_x} = \frac{3.2513}{1.5098} = 2.15 \text{ years}.
$$

If a population multiplies by $R_0$ in a time $T$, exponential growth requires roughly $e^{rT} = R_0$, that is

$$
r \approx \frac{\ln R_0}{T} = \frac{0.4119}{2.154} = 0.191 \text{ per year}.
$$

The exact relation comes from counting births. Let $B(t)$ be the number of daughters born in year $t$. Their mothers of age $x$ were born in year $t - x$; there were $B(t-x)$ of them, a fraction $l_x$ survives, and each has $m_x$ daughters. Summing over the ages of the mothers,

$$
B(t) = \sum_x B(t-x)\, l_x m_x .
$$

Look for steady exponential growth, $B(t) = B_0 e^{rt}$. Substituting and dividing both sides by $B_0 e^{rt}$ gives the **Euler–Lotka equation**

$$
\sum_x e^{-rx}\, l_x m_x = 1 .
$$

The left side decreases continuously as $r$ increases, from very large values to zero, so there is exactly one real solution. At $r = 0$ it equals $R_0$. Therefore $r > 0$ when $R_0 > 1$, $r = 0$ when $R_0 = 1$, and $r < 0$ when $R_0 < 1$.

For the table, trial values of the yearly factor $\lambda = e^r$ give a sum of $1.035$ at $\lambda = 1.20$ and $1.002$ at $\lambda = 1.22$; the root is $\lambda = 1.221$, or $r = 0.200$ per year. The approximation $0.191$ was about 4% too low. It fails because births are spread over several ages: daughters born early start breeding sooner and contribute more to growth than a birth at the average age would. The approximation is exact when all births occur at one age, and very good when $R_0$ is close to 1.

**Check.** Start with 1000 newborn females, apply the survival and fecundity of the table year after year, and count the births. After an irregular start the ratio of births in successive years settles at $1.221$, the root of the equation.

Timing can matter as much as numbers. A species with the same $R_0 = 1.51$ but a generation time of 10 years would grow at only about $0.412/10 = 0.041$ per year.

## Where the numbers come from

A **cohort** (or dynamic) table follows individuals from birth until the last one dies. This suits annual plants or marked animals that do not move far, and may take decades for long-lived species. A **static** table uses the ages present in a population at one moment, or the ages at death found in a collection of remains. It reads differences between age classes as deaths, which is valid only if birth and death rates have been constant and the population has been neither growing nor shrinking. In a growing population the old are few partly because fewer were born in their year, and a static table then exaggerates mortality.

## Common mistakes

- **Treating $R_0$ as a yearly rate.** The two are equal when all births occur at age one year, as in annual plants without a seed bank, or when both are 1; otherwise they generally differ.
- **Forgetting the sex convention.** If $m_x$ counts sons and daughters, a sum over females gives about twice the correct $R_0$ when the sexes are born in equal numbers.
- **Ranking species by curve type.** The types describe when death comes. High early mortality goes with high fecundity in many species, and either pattern can give $R_0 = 1$.
- **Treating the table as fixed.** $l_x$ and $m_x$ change with food, crowding and weather; the resulting $r$ is a statement about present conditions, not a forecast.

## Connections

The table refines the constant rate of [exponential population growth](exponential-population-growth.md): $r$ is now calculated from survival and fecundity. *Age-structured populations* writes the same bookkeeping as a matrix and shows why any starting mixture of ages normally settles to one growth rate. *Life-history strategies* asks why natural selection favours different schedules of $l_x$ and $m_x$, and *human population growth* uses the same quantities to explain why a population can go on growing after fertility has fallen to replacement.
