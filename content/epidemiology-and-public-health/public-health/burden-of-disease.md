---
id: epidemiology-and-public-health/public-health/burden-of-disease
title: "Burden of disease and DALYs"
summary: "Summary measures that combine early death and time lived with disability, such as years of life lost and disability-adjusted life years."
prerequisites: [epidemiology-and-public-health/public-health/life-expectancy-and-life-tables, epidemiology-and-public-health/disease-frequency/incidence-and-prevalence]
tags: [epidemiology, public-health, burden-of-disease, daly, yll, yld, disability-weight, healthy-life-expectancy]
aliases: [carico di malattia, anni di vita corretti per disabilità, anni di vita persi]
references:
  - title: "Global incidence, prevalence, years lived with disability (YLDs), disability-adjusted life-years (DALYs), and healthy life expectancy (HALE) for 371 diseases and injuries in 204 countries and territories and 811 subnational locations, 1990–2021"
    author: "GBD 2021 Diseases and Injuries Collaborators"
    url: "https://doi.org/10.1016/S0140-6736(24)00757-8"
    license: "CC-BY-4.0"
    note: "Lancet 2024: definitions of YLL, YLD, DALY and HALE, disability weights, comorbidity correction, origin in the 1993 World Development Report, world totals and leading causes for 2021."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Which does more harm in a country, a disease that kills a hundred people in old age, an accident that kills twenty-five at twenty, or a backache that kills nobody and troubles thousands for years? Counting deaths ignores the backache and treats every death alike. Counting cases ignores how much each case matters. To compare them, one needs a common currency. The usual one is **time**: years of healthy life lost, whether taken by death or worn away by illness.

The **disability-adjusted life year** (DALY) is one such lost year. It was introduced in the World Bank's *World Development Report* of 1993 and is the main unit of the Global Burden of Disease (GBD) study, which estimates it for hundreds of diseases and injuries.

## The two parts

Draw a life as a strip, with age along it and health as its height, from 0 to 1. A long life in full health fills the rectangle. Illness lowers the height for a time, and early death cuts the end off. The missing area is the burden.

**Years of life lost** (YLL) measure the cut end. If $d_x$ people die of the cause at age $x$ during the year, and $e^*_x$ is the remaining [life expectancy](life-expectancy-and-life-tables.md) at that age in a *standard* life table,

$$
\text{YLL} = \sum_x d_x\,e^*_x .
$$

The standard represents a long life that could be achieved. It is the same for everyone, wherever they live. With the local table, a death at 40 would count for less in a country where people die young, and the measure would accept the very inequality it should reveal.

**Years lived with disability** (YLD) measure the lowered height. Each health state receives a **disability weight** $w$ between 0 (no loss of health) and 1 (a loss equivalent to death). With $C$ people in that state on average during the year,

$$
\text{YLD} = C\,w , \qquad\text{and}\qquad \text{DALY} = \text{YLL} + \text{YLD} .
$$

**Units.** $C$ people observed for one year live $C$ person-years, and $w$ is a pure number, so YLD, like YLL, is in years. "Disability" here means any short- or long-term loss of health, a cold included. In the GBD study the weights come from surveys in which members of the public compared descriptions of health states.

**Example of one life (invented).** Someone develops a condition with $w = 0.3$ at 40 and dies of it at 60, where the standard gives 28 more years. The loss is $20 \times 0.3 = 6$ years to disability and 28 to early death, 34 DALYs in all.

![Top: a life drawn as an area of health against age. Full health to 40, health 0.7 from 40 to 60 with a hatched loss of 6 years, death at 60 and a solid block of 28 lost years up to 88. Bottom: bars for three invented diseases in 100 000 people. Disease A, 100 deaths, 2000 DALYs, mostly years of life lost; disease B, 25 deaths, 1700 DALYs, almost all years of life lost; disease C, no deaths, 2400 DALYs, all from disability.](../../../figures/epidemiology-and-public-health/public-health/dalys-lifeline-and-ranking.svg)

## Prevalence or incidence?

There is a second way to count disability. Instead of the people ill *now*, follow the new cases of the year into the future. If $n$ new cases arise per year and each lasts $D$ years on average, they will accumulate

$$
\text{YLD}_{\text{inc}} = n\,D\,w .
$$

In a steady state the two agree. As many cases must end each year as begin, $C/D = n$, so $C = nD$ and $\text{YLD}_{\text{inc}} = C w$. This is the balance behind [prevalence = incidence × duration](../disease-frequency/incidence-and-prevalence.md).

Away from the steady state they part. Take $C = 12\,000$, $D = 15$ years and $w = 0.2$, so $n = 800$ and both methods give 2400. If new cases suddenly double, the incidence method jumps to 4800 at once. With durations exponentially distributed, the number of people ill after a time $t$ is $C(t) = nD\,(2 - e^{-t/D})$ with the old $n$, only 12 774 after one year, so the prevalence method gives about 2555. The first looks forward and suits the planning of prevention. The second describes the present and suits the planning of care. The GBD study now uses prevalence.

## Worked example: three diseases

The data are invented: a population of 100 000 in one year, with standard remaining life expectancies of 66 years at 20, 47 at 40 and 15 at 75.

| | deaths | YLL | people ill | $w$ | YLD | DALYs |
|---|---|---|---|---|---|---|
| A | 10 at 40, 90 at 75 | $470 + 1350 = 1820$ | 600 | 0.3 | 180 | 2000 |
| B | 25 at 20 | 1650 | 500 | 0.1 | 50 | 1700 |
| C | none | 0 | 12 000 | 0.2 | 2400 | 2400 |

By deaths the order is A, B, C. By DALYs it is C, A, B. Disease B has a quarter of the deaths of A but 91 % of its lost years, because the deaths come early.

**Checks.** If $w = 0$ or nobody is ill, only YLL remain. If $w = 1$, a year of illness counts as much as a year lost by death, which is what the scale promises. If all deaths were moved to an older age, $e^*_x$ and YLL would shrink, but not to zero: even at 90 the standard leaves some years.

**Several conditions at once.** The weights cannot simply be added, or a person with many conditions could lose more than a whole year per year. The usual rule multiplies what remains: with $w_1 = 0.2$ and $w_2 = 0.3$, health is $0.8 \times 0.7 = 0.56$ and the combined weight 0.44, not 0.5.

## What it shows

For 2021 the GBD study estimated 2.88 billion DALYs in the world (95 % uncertainty interval 2.64 to 3.15), of which 31.3 % (25.4 to 37.5) were YLD. COVID-19 was the leading single cause that year, ahead of ischaemic heart disease, neonatal disorders and stroke. Among causes of YLD, low back pain came first with 70 million, followed by depressive disorders with 56 million and headache disorders with 48 million. The interval for headache, 10 to 101 million, is a reminder of how uncertain some of these estimates are. Death registers would hardly show these three at all.

Totals follow population size and age. Between 2010 and 2019 the world's DALYs stayed level, near 2.6 billion, while the *age-standardised rate* fell by 14 %. More people, and older ones, hid an improvement.

## Healthy life expectancy

The same information can be turned round, to count health kept instead of health lost. In the life table, $L_x$ is the time lived by the cohort in an age interval. If a fraction $h_x$ of health is lost there on average, then

$$
\text{HALE}_x = \frac{1}{l_x}\sum_{y \ge x} L_y\,(1 - h_y) .
$$

This is **healthy life expectancy** by Sullivan's method. **Checks:** with all $h_y = 0$ it is the ordinary $e_x$; with a constant $h$ it is $(1-h)\,e_x$. If population A of the [life-table page](life-expectancy-and-life-tables.md), with $e_0 = 45.7$ years, lost 10 % of health at every age, its value would be 41.1.

## Choices hidden in the number

**The weights are judgements.** Different questions, or different people asked, give different weights, and the burden of non-fatal disease is proportional to them. Doubling the 0.1 of disease B adds 50 DALYs to 1700; halving the 0.2 of disease C removes half of its total.

**Discounting.** Earlier studies often counted future years for less, by 3 % a year, and gave years at some ages more weight than others. Both were controversial. At a rate $r$, $e$ future years are worth $\int_0^e e^{-rt}\,\dd t = (1 - e^{-re})/r$. At 3 %, 66 years become 28.7 and 15 become 12.1. A death at 20 then counts 2.4 times as much as one at 75, instead of 4.4 times. When comparing two studies, look first at whether they discount.

**Quality of data.** In many places causes of death are not certified and illness is not recorded. The gaps are filled by statistical models.

## Misconceptions

**"A disability weight says what a disabled person's life is worth."** It is meant to express loss of health in a state, not the value of a person, nor their wellbeing. Critics answer that the distinction is easily lost in use, and that much of the hardship lies in barriers set by society, which a single weight per condition does not capture. The concern is real: if programmes were ranked by DALYs alone, saving someone who will go on living with $w = 0.3$ would count as a gain of $0.7\,e^*$, against $e^*$ for a person in full health. Fairness has to be added from outside.

**"The largest burden deserves the most money."** Burden says how big a problem is, not how much of it can be removed, nor at what cost.

**"DALYs and QALYs are the same."** A quality-adjusted life year is a year of health *gained*, with 1 for full health. A DALY is a year *lost*, with 1 for death. One is to be raised, the other lowered, and their weights are obtained by different methods.

## Place in the wiki

YLL extend the [life table](life-expectancy-and-life-tables.md) to single causes, and YLD put a weight on [prevalence](../disease-frequency/incidence-and-prevalence.md). The result helps to choose targets for the *levels of prevention*, and the share due to a risk factor is found with the *population attributable fraction*.
