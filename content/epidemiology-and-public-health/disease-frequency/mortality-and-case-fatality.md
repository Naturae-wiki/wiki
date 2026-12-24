---
id: epidemiology-and-public-health/disease-frequency/mortality-and-case-fatality
title: "Mortality rate and case fatality"
summary: "Crude and cause-specific mortality rates, and the case fatality proportion as the share of cases who die of the disease."
prerequisites: [epidemiology-and-public-health/disease-frequency/incidence-rate-and-person-time]
tags: [epidemiology, public-health, mortality, case-fatality, disease-frequency]
aliases: [tasso di mortalità, letalità, mortalità e letalità]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 3: Measures of Risk, Section 3"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section3.html"
    license: "public-domain"
    note: "Crude, cause-specific and age-specific rates, mid-interval population, US 2003 counts, case fatality as a proportion (3/555), death-to-case ratio, proportionate and infant mortality."
  - title: "Potential Biases in Estimating Absolute and Relative Case-Fatality Risks during Outbreaks"
    author: "M. Lipsitch, C. A. Donnelly, C. Fraser, I. M. Blake, A. Cori, I. Dorigatti, N. M. Ferguson, T. Garske, H. L. Mills, S. Riley, M. D. Van Kerkhove, M. A. Hernán"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4504518/"
    license: "CC-BY-4.0"
    note: "PLoS Negl Trop Dis 2015: case versus infection fatality, preferential ascertainment of severe cases, delayed reporting (3 weeks, doubling time 2 weeks, factor 2.8)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A disease can be a major cause of death in two quite different ways. It can be so common that even a small chance of dying from it adds up to many deaths, or it can be rare but kill most of the people it strikes. Two measures separate these situations. The **mortality rate** asks how fast people *in the whole population* are dying of the disease. The **case fatality** asks what share of the people *who have the disease* die of it. The numerators can be the same deaths; what changes is the denominator, and with it the question. The picture to keep in mind is a corridor with two doors: incidence is the door through which people enter the disease, case fatality the proportion of them who leave by the door marked death, and mortality the number per year coming out of that door.

## Mortality rates

A mortality rate is an [incidence rate](incidence-rate-and-person-time.md) whose event is death:

$$
m = \frac{\text{number of deaths during the period}}{\text{person-time lived by the population during the period}} .
$$

It has dimension $[T]^{-1}$ and is usually quoted per 1000 or per 100 000 person-years. Nobody records the time lived by each inhabitant of a country, so the person-time is estimated from the size of the population at the middle of the interval. If the population $N(t)$ changes linearly over a period of length $T$, this is exact, because the average of a linear function is its value at the midpoint:

$$
\int_0^T N(t)\,\dd t = \frac{N(0) + N(T)}{2}\,T = N\!\left(\frac{T}{2}\right) T .
$$

For $T = 1\unit{year}$ the denominator is simply the mid-year population.

Several rates differ only in which deaths and which people they count:

- the **crude mortality rate** counts deaths from all causes in the whole population;
- a **cause-specific rate** counts deaths from one cause, over the same denominator;
- an **age-specific rate** restricts both numerator and denominator to one age group.

In the United States in 2003 there were 2 419 921 deaths in a population of 290 809 777, a crude rate of $2\,419\,921/290\,809\,777 = 832.1$ per 100 000 per year. Accidents caused 108 256 of them, a cause-specific rate of 37.2 per 100 000. Since the denominators are equal, the cause-specific rates of all causes add up to the crude rate.

## Why crude rates are hard to compare

If a share $w_i$ of the population belongs to age group $i$, with age-specific rate $m_i$, then the crude rate is the weighted average

$$
m = \sum_i w_i\,m_i .
$$

Take two invented towns with *identical* rates at every age: 1 per 1000 per year under 65 and 50 per 1000 from 65 on. If 10 % of the first town is over 65, its crude rate is $0.9 \times 1 + 0.1 \times 50 = 5.9$ per 1000. If 30 % of the second is, its rate is $0.7 \times 1 + 0.3 \times 50 = 15.7$. The second town looks almost three times as deadly, though nobody there faces a greater risk than a person of the same age in the first. Removing this effect is the purpose of *age standardisation*.

## Case fatality

The **case fatality proportion**, often written CFR, is

$$
f = \frac{\text{deaths from the disease among the cases}}{\text{number of cases}} .
$$

Every death in the numerator belongs to someone counted in the denominator, so $0 \le f \le 1$. It is a [probability](../../probability-and-statistics/probability/probability-axioms.md), the chance that a case dies of the disease, and has no time unit. The common name "case fatality *rate*" is therefore misleading. In an outbreak of hepatitis A described by the CDC, 3 of 555 people with the disease died, so $f = 3/555 = 0.54\,\%$.

Two choices must accompany the number. One is the **definition of a case**: people with symptoms, people with a positive test, or everyone infected. Using all infections gives the *infection* fatality, which is lower whenever some infections pass unnoticed. The other is how long cases are followed, which is often left unstated.

## How the two are linked

Let new cases arise at a rate $I'$ per person-year *of the whole population*, and let a fraction $f$ of them eventually die of the disease. In a population of $N$ people, $I' N$ cases start each year. If incidence and fatality have been steady for longer than the illness lasts, each year's deaths come from an equal number of cases that started a little earlier, so $f I' N$ people die per year. Dividing by $N$,

$$
m_\text{disease} = I' \times f .
$$

**Dimensional check.** $I'$ is in $\mathrm{year^{-1}}$ and $f$ is a pure number, so the product is a rate. **Limiting cases.** If no case is fatal, $f = 0$ and mortality is zero however common the disease. If every case is, $f = 1$ and mortality equals incidence.

**Example (invented).** Disease A strikes 400 people per 100 000 per year and kills 2.5 % of them. Disease B strikes 20 per 100 000 per year and kills half. Both give a mortality of 10 per 100 000 per year, by opposite routes, and the figure shows them on the same line. Mortality alone cannot tell which is which, and the remedies differ: prevention of cases matters most for A, survival of cases for B.

![Left: case fatality plotted against incidence on logarithmic scales, with dotted lines of equal mortality at 1, 10 and 100 deaths per 100 000 per year; invented diseases A (circle, 400 cases per 100 000 per year, 2.5 percent fatal) and B (square, 20 cases, 50 percent fatal) lie on the same line of 10. Right: an invented epidemic doubling every two weeks; by week 12 there are 8000 cases (solid), but only the 2000 cases that existed four weeks earlier (dashed) have had time for their deaths to be recorded.](../../../figures/epidemiology-and-public-health/disease-frequency/mortality-incidence-fatality.svg)

## Case fatality during an epidemic

While an epidemic is growing, dividing deaths so far by cases so far gives the wrong answer, because recent cases have not had time to die. Suppose cumulative cases grow as $C(t) = C_0 e^{gt}$ and each fatal case is recorded as a death a fixed delay $\tau$ after it is recorded as a case. The deaths known at time $t$ come from the cases known at $t - \tau$:

$$
D(t) = f\,C(t-\tau) = f\,C_0\,e^{g(t-\tau)} = f\,e^{-g\tau}\,C(t) .
$$

The naive estimate is thus

$$
\frac{D(t)}{C(t)} = f\,e^{-g\tau} = f\;2^{-\tau/T_2},
$$

where $T_2 = \ln 2/g$ is the doubling time. The estimate is too low by a factor of two for every doubling that fits into the delay.

**Example (invented, right panel).** The epidemic doubles every 2 weeks, the delay is 4 weeks and the true fatality is 2 %. In week 12 there are 8000 cases, but four weeks earlier there were 2000, so $0.02 \times 2000 = 40$ deaths are known. The naive estimate is $40/8000 = 0.5\,\%$, a quarter of the truth; $40/2000 = 2\,\%$ recovers it. With a delay of 3 weeks and the same doubling time the factor would be $2^{1.5} \approx 2.8$. **Checks:** with no delay ($\tau = 0$) or no growth ($g = 0$) the bias disappears; in a real epidemic delays vary, so the correction is approximate.

A second error pulls the other way. People with severe illness are more likely to be tested and reported, so the recorded cases are sicker than the full set. If in the example only half of all infections were recorded, all the fatal ones among them, the fatality among infections would be 1 %, not 2 %.

## Common mistakes

**Using "mortality" and "case fatality" as synonyms.** A disease with 50 % case fatality may be responsible for almost no deaths in a population where it is very rare.

**Dividing this year's deaths by this year's cases.** For a long illness, many of the deaths belong to earlier cases. The quotient is a **death-to-case ratio**, not a proportion, and can even exceed 1 when incidence is falling.

**Reading proportionate mortality as risk.** Accidents made up $108\,256/2\,419\,921 = 4.5\,\%$ of the deaths above. That share would rise if other causes declined, with no change in the risk of a fatal accident.

**Treating case fatality as a fixed property of a germ.** It varies with who is infected, with the care available and with how cases are found.

**Trusting the word "rate".** Infant mortality, deaths under one year of age divided by live births in the same year, is called a rate, but its denominator is a count of births, not person-time.

## Place in the wiki

Mortality is the [incidence rate](incidence-rate-and-person-time.md) of death, and the relation $m = I' f$ stands beside the link between [incidence, prevalence](incidence-and-prevalence.md) and duration. *Age standardisation* makes mortality rates comparable, *life tables* turn age-specific rates into life expectancy, and the *burden of disease* adds the age at which deaths occur.
