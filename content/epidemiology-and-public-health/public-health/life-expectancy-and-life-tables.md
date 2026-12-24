---
id: epidemiology-and-public-health/public-health/life-expectancy-and-life-tables
title: "Life expectancy and life tables"
summary: "How life tables turn age-specific death rates into survival curves and life expectancy at each age."
prerequisites: [epidemiology-and-public-health/disease-frequency/mortality-and-case-fatality]
tags: [epidemiology, public-health, demography, life-expectancy, life-table, survival-curve, mortality]
aliases: [speranza di vita, tavole di mortalità, aspettativa di vita]
references:
  - title: "United States Life Tables, 2023"
    author: "E. Arias, J. Xu, K. Kochanek"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12926848/"
    license: "public-domain"
    note: "Natl Vital Stat Rep, abstract: period life tables from age-specific death rates; life expectancy at birth 78.4 years in 2023, 77.5 in 2022, 75.8 for males and 81.1 for females."
  - title: "Empirical estimation of life expectancy from a linked health database of adults who entered care for HIV"
    author: "D. Schanzer, T. Antoniou, J. Kwong, K. Timmerman, P. Yan"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5886421/"
    license: "CC-BY-4.0"
    note: "PLoS One 2018: meaning of period life expectancy, abridged tables with 5-year groups, Ontario values at age 20 and 55, bias from starting the open-ended age group too early."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In the United States, life expectancy at birth was 78.4 years in 2023. Nobody waited for the babies of 2023 to die in order to find out. The number was calculated from the deaths and the population of *that one year*, at all ages, by a piece of bookkeeping called a **life table**. Imagine 100 000 newborn babies who go through life under the death rates of 2023: in their first year they die at the rate of infants in 2023, at 40 at the rate of 40-year-olds in 2023, and so on until none is left. Life expectancy is the average age at which these imaginary people die.

## From death rates to probabilities of dying

The raw material is the [age-specific death rate](../disease-frequency/mortality-and-case-fatality.md) $m_x$: deaths divided by person-years lived, for people in the age group that begins at age $x$ and is $n$ years wide. A table needs something slightly different, the **probability** $q_x$ that a person who reaches age $x$ dies before age $x+n$.

Let $l_x$ people reach age $x$ and $d_x$ of them die in the interval. The survivors, $l_x - d_x$, each live all $n$ years. Those who die live, on average, a fraction $a$ of it. The person-years lived in the interval are therefore

$$
L_x = n\,(l_x - d_x) + a\,n\,d_x .
$$

The death rate is $m_x = d_x/L_x$. Divide above and below by $l_x$ and write $q_x = d_x/l_x$:

$$
m_x = \frac{q_x}{n\,(1 - q_x) + a\,n\,q_x} = \frac{q_x}{n\,[1 - (1-a)\,q_x]} .
$$

Multiplying out gives $n\,m_x - n\,m_x(1-a)\,q_x = q_x$, and solving for $q_x$,

$$
q_x = \frac{n\,m_x}{1 + n\,(1-a)\,m_x} .
$$

**Checks.** $m_x$ has dimension $[T]^{-1}$ and $n$ has dimension $[T]$, so $q_x$ is a pure number. When $n\,m_x$ is small, $q_x \approx n\,m_x$: risk is rate times time, as for any [incidence rate](../disease-frequency/incidence-rate-and-person-time.md). If deaths are spread evenly, $a = \tfrac12$. In the first year of life deaths crowd towards the beginning, so $a$ is much smaller.

## Building the table

Start with $l_0 = 100\,000$ births, the **radix**. Then, age group by age group:

1. $d_x = l_x\,q_x$, the deaths in the interval;
2. $l_{x+n} = l_x - d_x$, the survivors who enter the next one;
3. $L_x$ from the formula above, the years lived in the interval;
4. $T_x = L_x + L_{x+n} + \dots$, all the years still to be lived from age $x$ onwards, found by adding from the bottom up;
5. $e_x = T_x/l_x$, the **life expectancy at age $x$**.

The last group, say 80 and over, has no end. Everyone in it dies there, so $d = l$, and since $m = d/L$ the years lived are $L = l/m$.

A table by single years of age is called *complete*, one with wider groups *abridged*.

## Worked example

The death rates below are invented, to resemble a population with high mortality in childhood. The groups are far wider than the five years used in practice, so that every line can be checked by hand. The values of $a$ are 0.1, 0.4, 0.5, 0.55 and 0.55.

| age | $m_x$ per year | $q_x$ | $l_x$ | $d_x$ | $L_x$ | $T_x$ | $e_x$ |
|---|---|---|---|---|---|---|---|
| 0–1 | 0.200 | 0.1695 | 100 000 | 16 949 | 84 746 | 4 568 488 | 45.7 |
| 1–15 | 0.012 | 0.1526 | 83 051 | 12 675 | 1 056 243 | 4 483 742 | 54.0 |
| 15–45 | 0.007 | 0.1900 | 70 376 | 13 375 | 1 910 659 | 3 427 499 | 48.7 |
| 45–65 | 0.016 | 0.2797 | 57 001 | 15 944 | 996 527 | 1 516 840 | 26.6 |
| 65–80 | 0.060 | 0.6406 | 41 057 | 26 300 | 438 330 | 520 314 | 12.7 |
| 80+ | 0.180 | 1 | 14 757 | 14 757 | 81 984 | 81 984 | 5.6 |

The first line, step by step: $q_0 = 0.2/(1 + 0.9 \times 0.2) = 0.2/1.18 = 0.1695$. So 16 949 die and 83 051 survive. The survivors live 83 051 years and the dead $0.1 \times 16\,949 = 1695$, together 84 746. As a check, $16\,949/84\,746 = 0.200$, the rate we began with.

Life expectancy at birth is $4\,568\,488/100\,000 = 45.7$ years.

## Reading the result

**Few people die at the life expectancy.** In this population almost 30 % die before 15, and 41 % reach 65. The average of 45.7 lies between two crowds. It does not mean that adults were old at 45: a person who has reached 45 can expect 26.6 more years, to 71.6 on average.

**Life expectancy can rise with age.** Here $e_0 = 45.7$ but $e_1 = 54.0$. A child who survives the first year has more years ahead than a newborn, because the most dangerous year is over. And $x + e_x$, the mean age at death of those who have reached age $x$, can only rise.

![Left: number alive out of 100 births against age in two invented populations. In A, solid, the curve drops at once to 83, reaches 70 at age 15 and 41 at age 65; the shaded area beneath it equals 45.7 years per birth. In B, dashed, 87 of 100 reach 65. Right: mean age at death of those who have reached a given age. In A it climbs from 45.7 at birth to 55.0 at age 1 and 77.7 at age 65; in B only from 79.4 at birth to 84.2 at age 65, so the two lines draw close at high ages.](../../../figures/epidemiology-and-public-health/public-health/survival-curves-two-populations.svg)

Population B in the figure has low rates throughout and $e_0 = 79.4$. The gap between A and B is 33.8 years at birth but only 6.5 years in the mean age at death of those who reach 65. A large rise in $e_0$ may thus come mainly from saving children. Halving only the death rate of the first year in A adds 4.3 years to $e_0$; halving only the rate from 80 on adds 0.8.

## Area under the curve

Write $l(x)$ for the survivors at exact age $x$. The number dying between $x$ and $x + \dd x$ is $-l'(x)\,\dd x$, so the mean age at death is

$$
e_0 = \frac{1}{l(0)} \int_0^\infty x\,[-l'(x)]\,\dd x
= \frac{1}{l(0)} \left( \Big[ -x\,l(x) \Big]_0^\infty + \int_0^\infty l(x)\,\dd x \right)
= \frac{1}{l(0)} \int_0^\infty l(x)\,\dd x ,
$$

integrating by parts. The bracket vanishes at both ends, because $x = 0$ at one and nobody is left at the other. Life expectancy is the area under the survival curve. The two ways of thinking, average age at death and years lived per birth, are the same.

**Limiting case.** If the death rate had the same value $m$ at every age, $l(x) = l(0)\,e^{-mx}$ and $e_0 = 1/m$. The remaining expectancy would also be $1/m$ at any age: such people would never grow old. This is the assumption made inside the open last group, where $1/0.18 = 5.6$ years.

## Period and cohort

The table above is a **period** life table. It joins together the rates of one calendar year, and its 100 000 people never existed. If death rates fall in future, the babies of 2023 will live longer than 78.4 years on average; if they rise, shorter. A **cohort** life table follows people born in one year until all have died. It describes real lives, but is complete only after a century or so.

The difference explains sudden jumps. Life expectancy in the United States rose from 77.5 years in 2022 to 78.4 in 2023. That does not mean that babies born twelve months later were granted 0.9 extra years. Death rates were lower in 2023, and the calculation prolongs the conditions of each year for ever.

## Common mistakes and limits

**Comparing deaths instead of using a table.** The average age of the people who died this year depends on how many old people the population contains. Life expectancy does not depend on the age structure, which is why it can be compared between countries without choosing a standard population, unlike rates treated by *age standardisation*.

**Quoting $e_0$ to an adult.** In Ontario, a study of the years 2005 to 2012 found $e_{20} = 62.2$ years, an expected age at death of 82, for the general population. At any age the relevant figure is $e_x$ and not $e_0 - x$.

**Reading it as a personal forecast.** It is a mean over people whose health and circumstances differ. In the United States in 2023 it was 81.1 years for females and 75.8 for males, and other groups differ too.

**Opening the last group too early.** In the same Ontario data, for people who had entered care for HIV, replacing the detailed older ages by a single group "55 and over" raised the estimate at age 20 from 47.5 to 58.6 years. The members of that broad group were younger than those of the general population over 55, so their death rate was too low to represent old age.

**Small populations.** With few deaths the $m_x$, and all that follows from them, are uncertain, and a confidence interval is needed.

**Length is not health.** The table counts a year lived in illness as a full year.

## Place in the wiki

The life table applies the [rates](../disease-frequency/mortality-and-case-fatality.md) of the previous pages one after another. The *burden of disease* uses the remaining expectancy $e_x$ to value a death at each age, in years of life lost, and adds the time lived with disability that this page leaves out.
