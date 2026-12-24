---
id: epidemiology-and-public-health/public-health/population-and-high-risk-strategies
title: "Population and high-risk prevention strategies"
summary: "Rose's contrast between shifting a whole population's risk distribution and targeting high-risk people, and the prevention paradox."
prerequisites: [epidemiology-and-public-health/public-health/levels-of-prevention, epidemiology-and-public-health/measures-of-association/attributable-risk]
tags: [epidemiology, public-health, prevention, population-strategy, high-risk-strategy, prevention-paradox, risk-distribution]
aliases: [strategia di popolazione e strategia ad alto rischio, paradosso della prevenzione]
references:
  - title: "Prevention paradox"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Prevention_paradox"
    license: "CC-BY-SA-4.0"
    note: "Definition, first formal description by Geoffrey Rose in 1981, example of Down syndrome and maternal age, confusion with the preparedness paradox."
  - title: "Majority of New Onset of Dental Caries Occurred from Caries-Free Students: A Longitudinal Study in Primary School Students"
    author: "T. Kusama, H. Todoriki, K. Osaka, J. Aida"
    url: "https://doi.org/10.3390/ijerph17228476"
    license: "CC-BY-4.0"
    note: "IJERPH 2020: 1542 pupils in Okinawa followed for a year; observed shares of new caries by baseline state; Rose's axiom and the paradox stated for communities and individuals."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Suppose a town wants fewer strokes. It could find the people with the highest blood pressure and treat them. Or it could try to lower everybody's a little, for instance by getting less salt into bread. The first plan sounds better aimed: why trouble people who are hardly at risk? The epidemiologist Geoffrey Rose pointed out in the 1980s that the aim may be off. People hardly at risk are so numerous that they may supply most of the cases.

The first plan is the **high-risk strategy**: identify individuals whose risk exceeds some threshold, and intervene on them. The second is the **population strategy**: change the conditions that set the level of risk in everyone, so that the whole distribution moves. Both may belong to primary prevention, among the [levels of prevention](levels-of-prevention.md). They differ in *whom* they act on, not in *when*.

## Many at low risk against few at high risk

A real count shows the point. In Okinawa, Japan, 1542 schoolchildren were examined twice, a year apart. At the start 1138 of them (74 %) had no decayed, missing or filled permanent teeth. During the year 317 children developed new decay, and 55.8 % of these, 177 children, came from the group with sound teeth.

| at the start | children | new cases | risk in one year |
|---|---|---|---|
| no caries | 1138 | 177 | 16 % |
| caries | 404 | 140 | 35 % |

Children with earlier caries had more than twice the risk, $\text{RR} = 34.7/15.6 = 2.2$. Yet a programme reserved for the children already affected would have missed over half of the new cases. Down syndrome gives the same pattern: the chance rises with the mother's age, but where most births are to younger mothers, most of the affected babies are born to them.

## A model: where do the cases come from?

Many risk factors, such as blood pressure, have no gap between "normal" and "high". They form one hump. Let the factor $x$ be normally distributed among people with mean $m$ and standard deviation $s$, and let risk rise by a constant proportion per unit:

$$
R(x) = R_m\,e^{\beta (x - m)} ,
$$

where $R_m$ is the risk at the mean. The number of cases at level $x$ is proportional to the number of people there times their risk:

$$
e^{-(x-m)^2/2s^2}\,e^{\beta(x-m)} = e^{\beta^2 s^2/2}\;e^{-(x - m - \beta s^2)^2/2s^2} .
$$

The step is completing the square: $(x-m)^2 - 2\beta s^2 (x-m) = (x - m - \beta s^2)^2 - \beta^2 s^4$. The result says two things.

1. The cases also follow a normal curve, with the *same* width, moved to the right by $\beta s^2$ only.
2. The mean risk in the population is $\bar R = R_m\,e^{\beta^2 s^2/2}$.

If $Q(z)$ is the area of the standard normal curve to the right of $z$, the people above a cut-off $c$ are a share $Q\big((c-m)/s\big)$ of the population and contribute a share $Q\big((c-m)/s - \beta s\big)$ of the cases. One number, $\beta s$, decides how well the factor sorts future cases from everyone else.

**Checks.** With $\beta = 0$ the shares are equal: the factor tells nothing. With $\beta s$ very large, practically all cases lie above the cut-off, and targeting would be nearly perfect.

## Worked example

All the values are invented. Take 100 000 people, $m = 100$ and $s = 15$ units, and a risk of 2 % in ten years at the mean, doubling every 20 units. So $\beta = \ln 2/20 = 0.0347$ per unit, $\beta s = 0.52$ and $\beta s^2 = 7.8$ units. The mean risk is $0.02 \times e^{0.135} = 2.29\,\%$, which makes 2289 expected cases.

Set the high-risk cut-off at 120, where the risk is twice that at the mean. Above it are $Q(1.33) = 9.1\,\%$ of the people, but $Q(1.33 - 0.52) = 20.8\,\%$ of the cases. Their average risk is 5.2 %, against 2.0 % for the others. And still 79 % of the cases arise below the line.

![Top: two bell curves of equal width over a risk factor from 50 to 155 units. The solid curve of people peaks at 100, the dashed curve of cases at about 108. Above a cut-off at 120 lie 9 percent of the people and 21 percent of the cases, the hatched area. Bottom: bars of cases avoided among 2289 expected in ten years: high-risk strategy, 20 units lower above 120, 238 cases or 10 percent, one for every 38 people; population strategy, 5 units lower for all, 364 cases or 16 percent, one for every 275 people.](../../../figures/epidemiology-and-public-health/public-health/two-prevention-strategies.svg)

**High-risk strategy.** Everyone above 120 is found and treated, and each one's level falls by 20 units, which halves the risk. The share of cases avoided is half of 20.8 %, that is 10.4 %, or 238 cases.

**Population strategy.** Everyone's level falls by a mere $\delta = 5$ units. Every risk is multiplied by $e^{-\beta\delta} = 2^{-5/20} = 0.841$, so 15.9 % of cases are avoided, or 364.

The small shift for all does more than the large drop for a few. The break-even shift solves $1 - e^{-\beta\delta} = 0.104$ and is 3.2 units. Below that, the high-risk strategy wins.

The two plans are not rivals by nature. The shift also reduces the share of people above 120, from 9.1 % to $Q(1.67) = 4.8\,\%$: a change of a third of a standard deviation nearly halves the number labelled high-risk. Doing both, with treatment for those still above 120, avoids 21.2 % of the cases, which is less than $10.4 + 15.9 = 26.3\,\%$, since no case can be avoided twice.

## The prevention paradox

Now look from the side of one participant, using the [number needed to treat](../measures-of-association/attributable-risk.md). The high-risk strategy treats 9121 people and avoids 238 cases, one for every 38. The population strategy involves 100 000 people for 364 cases, one for every 275. The programme that does more for the community offers less to each member. This is the **prevention paradox**: a measure that brings a large benefit to the population may bring little to each person taking part. The name is also given to the fact behind it, that most cases can come from people at low or moderate risk.

It is not a contradiction. The total benefit is the number of people times the mean benefit, and a large first factor makes up for a small second one.

## What each strategy is good at

| | high-risk | population |
|---|---|---|
| benefit to each participant | larger | small |
| motivation of person and doctor | strong: a visible reason to act | weak |
| needs | finding people, repeatedly | changing norms, products, laws |
| effect on the causes of risk | leaves them in place, so new people cross the line | acts on them |
| tolerable harm | some, if the benefit is larger | hardly any |

The last row follows from the numbers. In the example a harm that strikes 1 person in 500 would cause 18 cases against 238 avoided in the first strategy, but 200 against 364 in the second. A measure meant for everyone must be very safe, and the proof of safety must be correspondingly good.

There is also a question of justice. A high-risk programme may label and stigmatise. A population programme may reach the better-off first: K. Frohlich and L. Potvin have argued that it can widen inequalities, and proposed attention to *vulnerable populations*, groups whose shared circumstances raise many risks together. Measures that work without personal effort, through what is sold or how streets are built, are often thought less prone to this than advice.

## Limits and misconceptions

**"Rose showed that the population strategy is always better."** No. It depends on $\beta s$, on the size of the achievable shift and on safety. In the model with $\beta s = 2$ the same 9 % of people would contribute 75 % of the cases. When risk is so concentrated, as with a rare inherited condition, targeting is the sensible plan.

**A constant proportional rise is an assumption.** If very low values are harmful too, moving the whole curve down hurts those at the lower end.

**The factor must be a cause.** Shifting a mere marker of risk changes nothing. The model also assumes that lowering the level gives at once the risk of someone who always had the lower level, which is optimistic.

**A cut-off is a decision, not a fact of nature.** Where risk rises smoothly, moving the line redefines who is "at high risk" without altering anybody's risk.

**Not to be confused** with the complaint that a precaution was needless because the disaster never came. That is the *preparedness paradox*.

## Place in the wiki

The page joins the [levels of prevention](levels-of-prevention.md) to the arithmetic of [attributable risk](../measures-of-association/attributable-risk.md). Many targets of a population strategy are the [determinants of health](determinants-of-health.md), while the search for people at high risk meets the problems described under *screening programmes*.
