---
id: epidemiology-and-public-health/measures-of-association/attributable-risk
title: "Attributable risk"
summary: "Absolute measures such as the risk difference, the attributable fraction, the population attributable fraction and the number needed to treat."
prerequisites: [epidemiology-and-public-health/measures-of-association/risk-ratio-and-rate-ratio]
tags: [epidemiology, public-health, attributable-risk, risk-difference, population-attributable-fraction, number-needed-to-treat, measures-of-association]
aliases: [rischio attribuibile, differenza tra rischi, frazione attribuibile]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, item 16c: relative and absolute measures; British doctors' death rates (lung cancer 249 and 17, coronary heart disease 1001 and 619 per 100 000 per year); causal assumption."
  - title: "Recommendation on unbiased estimation of population attributable fraction calculated in 'prevalence and risk factors of active pulmonary tuberculosis among elderly people in China'"
    author: "A. Khosravi, M. A. Mansournia"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6699105/"
    license: "CC-BY-4.0"
    note: "Infect Dis Poverty 2019: definition of PAF, Levin and Miettinen formulas; Levin is valid only without confounding, Miettinen takes the adjusted ratio; causal reading."
  - title: "Number needed to treat (NNT) in clinical literature: an appraisal"
    author: "D. Mendes, C. Alves, F. Batel-Marques"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5455127/"
    license: "CC-BY-4.0"
    note: "BMC Med 2017: NNT as reciprocal of the risk difference, dependence on baseline risk, comparator and time horizon; formula from RR; relative effects more stable than absolute ones."
  - title: "The Number Needed to Treat: 25 Years of Trials and Tribulations in Clinical Research"
    author: "S. Suissa"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4524406/"
    license: "CC-BY-3.0"
    note: "Rambam Maimonides Med J 2015: cumulative incidence at a stated time; errors from extrapolating to other periods; negative limits when the interval includes no effect."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Among British doctors followed for fifty years, those who smoked died of lung cancer about fifteen times as often as those who did not, and of coronary heart disease only 1.6 times as often. Which disease did smoking cause more deaths from? The ratios suggest lung cancer. The answer is heart disease, because it is so much more common to begin with. A [ratio](risk-ratio-and-rate-ratio.md) measures how strongly an exposure acts. To know how many people it affects we must *subtract*. The picture to keep in mind is a layer of extra cases lying on top of a background that would be there anyway.

## Risk difference and attributable fraction

Let $R_1$ be the risk of a disease in the exposed and $R_0$ the risk in the unexposed, over the same stated period. The **risk difference**, also called **attributable risk** or excess risk, is

$$
\text{RD} = R_1 - R_0 .
$$

It keeps the character of a risk: a pure number that belongs to a period, between $-1$ and 1, with 0 meaning no association. With [incidence rates](../disease-frequency/incidence-rate-and-person-time.md) the same subtraction gives a **rate difference**, in cases per person-time.

The **attributable fraction among the exposed** asks what share of the exposed people's risk is excess:

$$
\text{AF}_e = \frac{R_1 - R_0}{R_1} = 1 - \frac{1}{\text{RR}} = \frac{\text{RR}-1}{\text{RR}} ,
$$

where $\text{RR} = R_1/R_0$. Unlike the difference, it depends only on the ratio.

For the British doctors the death rates per 100 000 per year were:

| | smokers | non-smokers | rate ratio | rate difference | $\text{AF}_e$ |
|---|---|---|---|---|---|
| lung cancer | 249 | 17 | 14.6 | 232 | 0.93 |
| coronary heart disease | 1001 | 619 | 1.62 | 382 | 0.38 |

If the associations are causal, 93 % of lung cancer deaths among the smokers were excess deaths, and only 38 % of coronary deaths. Yet in every 100 000 person-years there were 382 excess coronary deaths against 232 from lung cancer. Both statements are true. They answer different questions.

## From the exposed to the whole population

A dangerous exposure that is rare does little harm to a population. Let a proportion $p$ of the population be exposed. The risk in the whole population is the weighted average

$$
R_p = p\,R_1 + (1-p)\,R_0 = R_0 + p\,(R_1 - R_0) .
$$

The part above the background is the **population attributable risk**, $\text{PAR} = R_p - R_0 = p \times \text{RD}$. Dividing by the total gives the **population attributable fraction**,

$$
\text{PAF} = \frac{R_p - R_0}{R_p} = \frac{p\,(R_1 - R_0)}{R_0 + p\,(R_1 - R_0)} = \frac{p\,(\text{RR}-1)}{1 + p\,(\text{RR}-1)} ,
$$

where the last step divides above and below by $R_0$. This is **Levin's formula**, which also appears on the page about the [determinants of health](../public-health/determinants-of-health.md).

There is a second route, which starts from the cases. Let $p_c$ be the proportion of *cases* who were exposed. The exposed produce $pR_1$ of the total risk $R_p$, so $p_c = pR_1/R_p$, and

$$
\text{PAF} = \frac{p\,(R_1 - R_0)}{R_p} = \frac{p R_1}{R_p} \times \frac{R_1 - R_0}{R_1} = p_c \times \text{AF}_e .
$$

In words: only exposed cases can be excess cases, and of those the fraction $\text{AF}_e$ is. This is known as **Miettinen's formula**.

## Worked example

The numbers are invented. In a population of 10 000, one quarter is exposed. Over ten years the risk is 8 % in the exposed and 2 % in the unexposed.

- Cases: $2500 \times 0.08 = 200$ exposed and $7500 \times 0.02 = 150$ unexposed, 350 in all, so $R_p = 3.5\,\%$.
- $\text{RR} = 4$, $\text{RD} = 6$ per 100 people over ten years, $\text{AF}_e = 0.75$.
- $\text{PAR} = 3.5\,\% - 2\,\% = 1.5\,\%$, which is $0.25 \times 6\,\%$.
- $\text{PAF} = 1.5/3.5 = 0.43$.

Count to confirm. With no exposure, everyone would have a risk of 2 %, giving 200 cases. The excess is 150 out of 350, or 0.43. Miettinen's formula agrees: $p_c = 200/350 = 0.571$ and $0.571 \times 0.75 = 0.43$.

![Left: a population drawn as an area, with number of people across and risk upwards. A band of 200 background cases at a risk of 2 percent runs under everyone; a hatched block of 150 excess cases stands on the 2500 exposed people only, whose risk is 8 percent; a dashed line marks the risk of the whole population, 3.5 percent. Right: number needed to treat against baseline risk on logarithmic axes. For a risk ratio of 0.75 the falling solid line passes through 400 at a baseline risk of 1 percent, 40 at 10 percent and 10 at 40 percent; the dashed line for a risk ratio of 0.5 lies below it.](../../../figures/epidemiology-and-public-health/measures-of-association/excess-cases-and-nnt.svg)

**Checks.** If $\text{RR} = 1$ or $p = 0$, PAF is zero. If everyone is exposed, $p = 1$, Levin's formula gives $(\text{RR}-1)/\text{RR}$, the same as $\text{AF}_e$, as it should.

## Number needed to treat

When a treatment lowers the risk from $R_0$ to $R_1$, the difference is written the other way round so that it is positive: the **absolute risk reduction** is $\text{ARR} = R_0 - R_1$. If $n$ people are treated instead of being left untreated, the expected number of events falls by $n \times \text{ARR}$. The $n$ that makes this equal to one is the **number needed to treat**:

$$
\text{NNT} = \frac{1}{\text{ARR}} = \frac{1}{R_0 - R_1} = \frac{1}{R_0\,(1 - \text{RR})} .
$$

For a harmful effect, $1/(R_1 - R_0)$ is the **number needed to harm**. In the example above, one extra case arises for every $1/0.06 \approx 17$ people exposed over ten years.

The last form shows why a single treatment has no single NNT. Suppose, as an invented case, that a treatment gives $\text{RR} = 0.75$ in everybody. "One quarter fewer events" holds for all, but with a baseline risk of 40 % the NNT is $1/(0.40 \times 0.25) = 10$; at 10 % it is 40, and at 1 % it is 400. **Limiting cases:** as $\text{RR} \to 1$ or $R_0 \to 0$ the NNT grows without limit; its smallest possible value is 1, when all the untreated and none of the treated have the event.

An NNT therefore needs three companions: the comparator, the outcome with its baseline risk, and the **time**. Risks grow with follow-up, so an NNT of 40 over five years is a different statement from 40 over one year, and it cannot be converted safely by multiplication, because the effect may change with time. When follow-up varies between people, the risks at a fixed time must first be estimated by methods that allow for it.

## Causation and confounding

Every measure on this page is a subtraction and can be computed for any association. The *words* "attributable", "excess" and "prevented" claim more: that the exposure causes the difference. If umbrella sales are associated with road accidents, a fraction can be calculated, but banning umbrellas prevents nothing.

*Confounding* must therefore be removed, and here the two formulas for PAF part company. Take two equal strata of 1000 people, invented, in both of which the exposure doubles the risk. In the first, 800 are exposed and the risks are 0.40 and 0.20; in the second, 200 are exposed and the risks are 0.04 and 0.02. There are $360 + 24 = 384$ cases, and without the exposure there would be $200 + 20 = 220$, so the true PAF is $164/384 = 0.43$.

- Miettinen's formula with the adjusted $\text{RR} = 2$ and $p_c = 328/384 = 0.854$ gives $0.854 \times 0.5 = 0.43$. Correct.
- Levin's formula with the same adjusted RR and $p = 0.5$ gives $0.5/1.5 = 0.33$. Wrong.
- Levin's formula with the crude RR, 5.86, gives 0.71. Worse.

Levin's derivation assumed that the unexposed show what the exposed would have experienced. Once that fails, putting in an adjusted ratio does not repair it.

## Common mistakes

**Adding fractions from different causes.** The PAFs of several exposures can add up to more than 100 %. If a case needs two factors together, removing either would have prevented it, and it is counted under both.

**Reading $\text{AF}_e$ as a verdict on one person.** It is a proportion of a group's cases. Nothing in the data marks which cases are the excess ones.

**Reading NNT as "one is cured and the others gain nothing".** It is a ratio of expected numbers. A treatment that delays events for many people can have the same NNT as one that prevents them entirely for a few.

**An NNT for an effect that may be zero.** If the confidence interval for ARR runs from $-0.01$ to 0.05, the corresponding NNT values do not run from $-100$ to 20 through zero. They run from 20 upwards to infinity, and from there to one *harmed* per 100. It is clearer to report the interval of the ARR.

**Expecting absolute measures to travel.** Ratios are often fairly similar in different populations. Differences, fractions of the population and NNTs change with the background risk and with how common the exposure is.

## Place in the wiki

This page completes the pair begun with the [risk ratio and rate ratio](risk-ratio-and-rate-ratio.md): one for the strength of an effect, one for its size. *Confounding* and the *Bradford Hill criteria* deal with the causal assumption, *random error and confidence intervals* with precision, and *population and high-risk prevention strategies* uses these measures to decide where prevention would achieve most.
