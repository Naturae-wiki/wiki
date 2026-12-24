---
id: epidemiology-and-public-health/disease-frequency/age-standardisation
title: "Age standardisation"
summary: "Direct and indirect standardisation, which remove differences in age structure when comparing rates between populations."
prerequisites: [epidemiology-and-public-health/disease-frequency/mortality-and-case-fatality]
tags: [epidemiology, public-health, standardisation, standardised-mortality-ratio, age-structure, disease-frequency]
aliases: [standardizzazione per età, tasso standardizzato, rapporto standardizzato di mortalità]
references:
  - title: "Indirect standardization: time to eliminate misleading terminology"
    author: "E. A. L. Gianicolo, M. Blettner, A. Stang"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13331817/"
    license: "CC-BY-4.0"
    note: "Eur J Epidemiol 2026: Table 1, stomach cancer in Cali and North Rhine-Westphalia, crude rates, SIR 1.91; both methods are weighted sums differing only in the source of the weights."
  - title: "Hospital Standardized Mortality Ratio: Consequences of Adjusting Hospital Mortality with Indirect Standardization"
    author: "M. E. Pouw, L. M. Peelen, H. F. Lingsma, D. Pieter, E. Steyerberg, C. J. Kalkman, K. G. M. Moons"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3621877/"
    license: "CC-BY-4.0"
    note: "PLoS One 2013: definitions of both methods, observed over expected, hospital example (ratios 136 and 61 with equal stratum rates), when the ratios may be compared, small strata."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Between 2013 and 2017, stomach cancer was diagnosed in men at a rate of 21.5 per 100 000 person-years in Cali, Colombia, and 22.9 in North Rhine-Westphalia, Germany. The disease seems equally common in both. But at *every* age from 20 upwards the rate in Cali is between 1.8 and 3.2 times as high. The crude rates hide this because the men of Cali are much younger, and stomach cancer is a disease of later life. **Age standardisation** asks what the two rates would be if both populations had the same ages. The picture to keep in mind is two shops that sell the same goods at different prices: to compare them you do not compare what their customers happened to spend, you price the *same basket* in both.

## The problem in one line

Divide the population into age groups $i$. Let $n_i$ be the person-time in group $i$, $d_i$ the number of events, and $m_i = d_i/n_i$ the age-specific rate. The crude rate is a weighted average of the age-specific rates,

$$
m = \frac{\sum_i d_i}{\sum_i n_i} = \sum_i w_i\,m_i , \qquad w_i = \frac{n_i}{\sum_j n_j} ,
$$

as shown for [mortality rates](mortality-and-case-fatality.md). Two crude rates can therefore differ for two reasons: different rates $m_i$ or different weights $w_i$. Standardisation removes the second by using one set of weights for both. It works for deaths, new cases or any other event, and for factors other than age.

## Direct standardisation

Choose a **standard population** with $N_i$ people or person-years in each age group. Apply to it the age-specific rates of each population under study:

$$
m^{\text{st}} = \frac{\sum_i N_i\,m_i}{\sum_i N_i} .
$$

The numerator is the number of events the standard population *would* have if it experienced the rates $m_i$. The result has the dimension of a rate, $[T]^{-1}$. It is fictitious: nobody ever observed it, and its only use is to be compared with another rate standardised on the same $N_i$. The ratio of two such rates is a **standardised rate ratio**.

## Worked example

These are the data for men in 2013 to 2017. Rates are per 100 000 person-years.

| age | Cali: cases | Cali: person-years | Cali: rate | NRW: cases | NRW: person-years | NRW: rate |
|---|---|---|---|---|---|---|
| 0–19 | 0 | 1 879 110 | 0.0 | 2 | 8 630 574 | 0.0 |
| 20–39 | 74 | 1 886 884 | 3.9 | 133 | 10 853 391 | 1.2 |
| 40–59 | 351 | 1 305 887 | 26.9 | 1972 | 13 425 892 | 14.7 |
| 60–79 | 585 | 523 822 | 111.7 | 5505 | 8 725 513 | 63.1 |
| 80+ | 206 | 68 998 | 298.6 | 2343 | 1 808 240 | 129.6 |
| all | 1216 | 5 664 701 | 21.5 | 9955 | 43 443 610 | 22.9 |

Take the two populations added together as the standard. The weights $N_i$ are then 10 509 684, 12 740 275, 14 731 779, 9 249 335 and 1 877 238 person-years, 49 108 311 in all. With the rates of Cali the standard population would have about

$$
0 + 500 + 3960 + 10\,330 + 5605 \approx 20\,394 \text{ cases},
$$

a standardised rate of $20\,394/49\,108\,311 = 41.5$ per 100 000. With the rates of North Rhine-Westphalia it would have about 10 590 cases, a rate of 21.6. The standardised rate ratio is $41.5/21.6 = 1.93$. Allowing for age, stomach cancer was nearly twice as common in Cali, where the crude ratio was 0.94.

![Stomach cancer in men in Cali, circles, and North Rhine-Westphalia, squares. Left: on a logarithmic scale the rate rises steeply with age in both and is higher in Cali at every age from 20. Middle: Cali has 33 percent of its person-years under 20 and about 10 percent from 60 on, North Rhine-Westphalia 20 and 24 percent. Right: the crude rates almost coincide, 21.5 and 22.9; weighted by the ages of Cali they are 21.5 and 11.2, by those of North Rhine-Westphalia 44.1 and 22.9, by both together 41.5 and 21.6.](../../../figures/epidemiology-and-public-health/disease-frequency/standardised-stomach-cancer.svg)

**The choice of standard matters.** With North Rhine-Westphalia as standard the rate for Cali is 44.1; with Cali as its own standard it is 21.5, the crude rate again. The ratio is steadier, 1.93 and 1.91. But if each of the five age groups is given the same weight, it becomes 2.11, because more weight then falls on the oldest, where the ratio is 2.30. A standardised rate quoted without its standard is meaningless.

## Indirect standardisation

Sometimes only the total number of events is known in the population under study, or its age groups contain so few events that the $m_i$ are unreliable. Then the roles are exchanged. Take the *rates* $M_i$ of a reference population and apply them to the ages of the study population. This gives the number of events to be **expected** if it had the reference rates:

$$
E = \sum_i n_i\,M_i , \qquad \text{SMR} = \frac{O}{E} ,
$$

where $O = \sum_i d_i$ is the number observed. The quotient is the **standardised mortality ratio**, or standardised incidence ratio (SIR) when new cases are counted. It is a pure number, often multiplied by 100.

For Cali, with the rates of North Rhine-Westphalia as reference,

$$
E = 0.4 + 23.1 + 191.8 + 330.5 + 89.4 \approx 635 , \qquad \text{SIR} = \frac{1216}{635} = 1.91 .
$$

There were 91 % more cases than the German rates would have produced.

## The two methods are one

Since $d_i = n_i m_i$, the ratio can be rewritten as

$$
\text{SMR} = \frac{\sum_i n_i\,m_i}{\sum_i n_i\,M_i} = \frac{\sum_i n_i\,m_i / \sum_i n_i}{\sum_i n_i\,M_i / \sum_i n_i} .
$$

The right-hand side is a ratio of two *directly* standardised rates, with the study population itself as the standard. That is why 1.91 is also the ratio $21.5/11.2$ in the row "weights: Cali" of the figure. The only real difference lies in where the weights come from.

This has a consequence. The SMR of population A uses the ages of A, and that of population B the ages of B. **Two SMRs have different standards and need not be comparable.** A published hospital example, with invented figures, shows how far this can go. Two hospitals treat 5000 people each. In both, 3 % of urgent and 4 % of non-urgent patients die. The reference rates are 6 % and 2 %. Hospital A admits 1000 urgent and 4000 non-urgent patients, hospital B the reverse:

$$
\text{SMR}_A = \frac{30 + 160}{60 + 80} = 1.36 , \qquad \text{SMR}_B = \frac{120 + 40}{240 + 20} = 0.62 .
$$

Identical care, yet one looks far worse than the other.

**When is the comparison safe?** If the study rates are a constant multiple of the reference rates, $m_i = \theta M_i$ in every group, then $\theta$ can be taken out of the sum and

$$
\text{SMR} = \frac{\theta \sum_i n_i M_i}{\sum_i n_i M_i} = \theta
$$

whatever the $n_i$. The same cancellation happens with any direct standard. So with a constant ratio every method gives the same answer, and if two populations have identical age structures the weights are the same anyway. The trouble in the hospitals was that the ratio to the reference was one half in one group and two in the other.

**Checks.** If the study population has exactly the reference rates, $\theta = 1$ and $O = E$. If there is a single age group, both methods return the crude ratio.

## Choosing between them

| | direct | indirect |
|---|---|---|
| needs from the study population | events by age | total events, and people by age |
| borrows | an age structure | a set of rates |
| result | a rate, compared with others on the same standard | a ratio to the reference |
| several populations | comparable with one another | each comparable with the reference |
| weak point | unstable if some age groups have few events | pairs of SMRs may mislead |

## Common mistakes

**Treating the standardised rate as the real one.** The crude rate says how many people actually fall ill, which is what planning a hospital requires. The standardised rate serves comparison only.

**Letting one number replace the table.** If one population has higher rates in the young and lower rates in the old, a single summary conceals it, and the ratio may fall on either side of 1 depending on the standard. Look at the age-specific rates first.

**Believing that everything has been adjusted.** Standardising for age leaves differences in smoking, diet, sex or diagnosis untouched. Broad age groups also leave some effect of age inside each group.

**Comparing published rates with different standards.** Changing the standard changed the rate for Cali from 21.5 to 44.1 without a single extra case.

## Place in the wiki

The page completes the remark on crude rates made under [mortality and case fatality](mortality-and-case-fatality.md), and rests on the [incidence rate](incidence-rate-and-person-time.md). The same averaging over strata controls *confounding*, of which age is the commonest example. *Life tables* offer another summary of age-specific death rates that does not depend on the ages of the population.
