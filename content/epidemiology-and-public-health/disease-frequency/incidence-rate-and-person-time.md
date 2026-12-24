---
id: epidemiology-and-public-health/disease-frequency/incidence-rate-and-person-time
title: "Incidence rate and person-time"
summary: "The incidence rate as new cases divided by the total time at risk, and how it differs from cumulative incidence or risk."
prerequisites: [epidemiology-and-public-health/disease-frequency/incidence-and-prevalence]
tags: [epidemiology, public-health, incidence, incidence-rate, person-time, disease-frequency]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 3: Measures of Risk, Section 2"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html"
    license: "public-domain"
    note: "Person-time rate: definition, end points of follow-up, half-year convention, constant-risk assumption; heart disease example (16 cases, 6400 person-years, 2100 women)."
  - title: "Incidence (epidemiology)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Incidence_(epidemiology)"
    license: "CC-BY-SA-4.0"
    note: "Incidence rate as new cases over total time at risk; subjects need not be followed for the whole study; midpoint (actuarial) assumption for unknown onset."
aliases: [tasso di incidenza, persona-tempo, densità di incidenza]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
[Incidence](incidence-and-prevalence.md) counts new cases, but a count of new cases means little until it is set against how much opportunity there was for them to occur. One way is to divide by the number of people at risk at the start, which gives the **risk** or cumulative incidence. That works when everyone is followed for the same length of time. Real studies are rarely so tidy: people join late, move away, die of something else or become cases part-way through. The **incidence rate** handles this by dividing the new cases by the total amount of time that people actually spent at risk, measured in **person-time**. The picture to keep in mind is speed rather than share: the rate says how fast healthy people are turning into cases, in the way a speed says how fast distance is covered.

## Person-time

Each person in a study contributes time at risk from the moment they enter follow-up until the first of four events: they develop the condition, they die, they are lost to follow-up, or the study ends. Adding these contributions over everyone gives the **person-time** at risk, usually expressed in person-years. One person followed for 5 years without becoming a case contributes 5 person-years; so do five people followed for one year each.

Two rules follow from the definition. People who already have the condition at entry contribute nothing, because they cannot become new cases. And a person who becomes a case stops contributing at onset: the time they spend ill afterwards is not time at risk of a first onset. When follow-up is by periodic examinations and the exact date of onset or loss is unknown, a common convention is to assume it happened half-way through the interval, so such a person contributes half of that interval.

![Follow-up of eight people in a hypothetical five-year cohort. Each bar is one person's time at risk, from entry to the first of onset (filled circle), loss to follow-up (open square), death from another cause (cross) or the end of the study (vertical bar). The column on the right lists each person's contribution: 25.5 person-years in total, with 3 new cases, so the incidence rate is 3/25.5 ≈ 0.118 per person-year.](../../../figures/epidemiology-and-public-health/disease-frequency/person-time-timeline.svg)

## Definition

The **incidence rate**, also called the person-time rate or incidence density, is

$$
\text{IR} = \frac{\text{number of new cases during the period}}{\text{total person-time at risk during the period}} .
$$

The numerator is a count and the denominator has dimension of time, so the rate has dimension $[T]^{-1}$. It is usually quoted per convenient amount of person-time, for example "2.5 new cases per 1000 person-years". Unlike a risk it is not a probability and is not bounded by 1: a value of 1.5 per person-year simply means that, on average, one and a half new cases arise for every person-year of follow-up, which is possible for a fast-spreading infection measured over short periods.

The **risk** $R(t)$, also called cumulative incidence or incidence proportion, is by contrast the probability that a person at risk at the start becomes a case within a stated period $t$. It is dimensionless, lies between 0 and 1, and must always be quoted with its period.

## From rate to risk

Suppose a closed group starts with $N_0$ people at risk and everyone is exposed to the same constant rate $\lambda$, and suppose that nobody leaves for any other reason. Let $N(t)$ be the number still at risk at time $t$. In a short interval $\dd t$ the expected number of new cases is $\lambda\,N(t)\,\dd t$, and each new case leaves the group at risk:

$$
\frac{\dd N}{\dd t} = -\lambda N .
$$

This is a [first-order linear equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md) with solution $N(t) = N_0\,e^{-\lambda t}$. The fraction who have become cases by time $t$ is the risk:

$$
R(t) = 1 - e^{-\lambda t} .
$$

The same reasoning shows why the person-time rate is the natural estimate of $\lambda$. Adding up the expected new cases over the whole period gives $\lambda \int_0^t N(s)\,\dd s$, and the integral is exactly the person-time at risk, since it adds each person's time in the group. So

$$
\text{expected new cases} = \lambda \times \text{person-time}, \qquad \lambda \approx \frac{\text{new cases}}{\text{person-time}} ,
$$

and this holds whatever the pattern of entries and exits, as long as the rate is the same for everyone and does not change with time.

**Dimensional check.** $\lambda$ has dimension $[T]^{-1}$ and $t$ has dimension $[T]$, so $\lambda t$ is a pure number, as the argument of an exponential must be, and $R$ is dimensionless. Both must use the same time unit.

**Limiting cases.** For $\lambda t \ll 1$, the expansion $e^{-x} = 1 - x + x^2/2 - \dots$ gives $R \approx \lambda t$: for a rare event over a short period, risk is simply rate times time. The approximation always overestimates, because $1 - e^{-x} < x$ for $x > 0$, and it fails badly when $\lambda t$ is not small. As $t \to \infty$, $R \to 1$: given enough time everyone at risk becomes a case, whereas $\lambda t$ grows without limit and would eventually exceed 1.

## Worked examples

**The cohort in the figure** (hypothetical). Adding the contributions, $2 + 5 + 2.5 + 4 + 3 + 1.5 + 2.5 + 5 = 25.5$ person-years, with 3 new cases (A, D and G). The incidence rate is $3/25.5 = 0.118$ per person-year, or about 118 per 1000 person-years. Person C, lost after 2.5 years, and person F, who died of another cause after 1.5 years, are neither cases nor non-cases at the end; the rate uses exactly the time they were observed, which a simple proportion with 8 people in the denominator cannot do. If the rate were constant, the one-year risk would be $1 - e^{-0.118} = 0.111$, close to the rate times one year, $0.118$. The five-year risk would be $1 - e^{-0.588} = 0.445$, while the shortcut $\lambda t = 0.588$ overestimates it by about a third.

**A published teaching example.** The CDC's *Principles of Epidemiology* describes 2100 women followed for up to four years for new heart disease: 16 new cases in 6400 person-years of observation. The rate is $16/6400 = 0.0025$ per person-year, 2.5 per 1000 person-years. Dividing instead by the 2100 women at the start gives $16/2100 = 7.6$ per 1000 over four years, or 1.9 per 1000 per year, which the CDC notes underestimates the true rate because it treats women lost to follow-up as if they had been observed, free of disease, for the whole four years. A constant rate of 0.0025 per year implies a four-year risk of $1 - e^{-0.01} = 0.00995$, about 10 per 1000.

## When the rate misleads

The definition treats all person-time as interchangeable: 100 people followed for a year count the same as 10 people followed for ten years. That is reasonable only when the rate is roughly constant over the follow-up and across the people pooled. For many chronic conditions the rate rises with age, so long follow-up of an ageing group is not equivalent to short follow-up of many people. The usual remedy is to compute rates separately within age bands or calendar periods and compare like with like.

The conversion $R = 1 - e^{-\lambda t}$ also assumes that nobody is removed by other events. When death from other causes is common, as in studies of the very old, the risk of the condition within a period is smaller than this formula suggests, because some people die before they can become cases.

## Common mistakes

**Calling a proportion a rate.** "Attack rate" and "prevalence rate" are proportions, not rates; only a measure with time in its denominator is a true rate. Mixing them up leads to comparing numbers with different dimensions.

**Counting time that is not at risk.** Including time after onset, or the follow-up of people who already had the condition at entry, inflates the denominator and makes the rate too low.

**Reading a rate as a probability.** A rate of 0.118 per person-year does not mean an 11.8 % chance of becoming a case each year, though for small values the two are close; the exact one-year risk here is 11.1 %.

**Ignoring the unit.** "25 per 1000" means nothing without "person-years" or "person-months", and rates in different units must be converted before they are compared.

## Connections

This page refines the incidence measures introduced in [incidence and prevalence](incidence-and-prevalence.md); the incidence rate is the quantity that enters the steady-state relation with prevalence derived there. A count of new cases in a given amount of person-time is often modelled as a [Poisson variable](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $\lambda$ times the person-time. The same construction with deaths in the numerator gives the *mortality rate*, discussed with case fatality on a later page, and dividing the rate in an exposed group by the rate in an unexposed group gives the *rate ratio*, one of the basic measures of association.
