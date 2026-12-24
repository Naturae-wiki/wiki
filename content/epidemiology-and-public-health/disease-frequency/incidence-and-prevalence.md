---
id: epidemiology-and-public-health/disease-frequency/incidence-and-prevalence
title: "Incidence and prevalence"
summary: "Incidence counts new cases over a period while prevalence counts existing cases at a time, and the two are linked through disease duration."
prerequisites: [epidemiology-and-public-health/disease-frequency/case-definition]
tags: [epidemiology, public-health, incidence, prevalence, disease-frequency]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 3: Measures of Risk, Section 2"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html"
    license: "public-domain"
    note: "Morbidity frequency measures: incidence proportion, person-time incidence rate, point and period prevalence, prevalence as a function of incidence and duration."
  - title: "Prevalence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Prevalence"
    license: "CC-BY-SA-4.0"
    note: "Point and period prevalence; prevalence approximately equal to incidence times mean duration when prevalence is low."
  - title: "Incidence (epidemiology)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Incidence_(epidemiology)"
    license: "CC-BY-SA-4.0"
    note: "Incidence proportion vs incidence rate; prevalence = incidence x duration when incidence is roughly constant."
aliases: [incidenza e prevalenza]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Once a [case definition](case-definition.md) says who counts, there are two basic ways to measure how common a condition is. **Incidence** counts the new cases that arise in a population during a period of time; it measures how fast people pass from healthy to ill. **Prevalence** counts all the cases present in a population at a given time, new or old; it measures how much of the condition there is. The two answer different questions, and they are linked through how long the condition lasts.

## Incidence: new cases over a period

Incidence counts **onsets**. Its denominator is the **population at risk**: people who could become a new case during the period, which excludes those who already have the condition at the start and, where relevant, those who cannot develop it (for example people who have had the organ in question removed, or who are immune).

The simplest form is the **incidence proportion**, also called **cumulative incidence** or **risk**:

$$
\text{incidence proportion} = \frac{\text{number of new cases during the period}}{\text{number of people at risk at the start of the period}} .
$$

Every new case comes from the population at risk, so the numerator is part of the denominator and the result lies between 0 and 1: it estimates the [probability](../../probability-and-statistics/probability/probability-axioms.md) that a person at risk develops the condition within the period. It is dimensionless, but it means nothing without the length of the period: a risk of 2 % over one year and over ten years describe very different situations. In outbreak investigations, where the period is the short span of an epidemic, it is traditionally called an **attack rate**, although it is a proportion rather than a rate.

When people are followed for different lengths of time, because they join late, move away, die of something else or are diagnosed part-way through, the count of new cases is divided instead by the total time that people spent at risk. This gives the **incidence rate** $I$, measured in new cases per **person-time** (for example per 1000 person-years), with dimension $[T]^{-1}$. It is a true rate, the speed at which healthy people become cases, and it is the quantity that appears in the relation with prevalence below. How person-time is counted, and how the rate relates to the risk, is the subject of the next page, on incidence rate and person-time.

## Prevalence: existing cases at a time

Prevalence counts **everyone who has the condition**, however long ago it began, divided by the whole population, with and without the condition:

$$
\text{point prevalence} = \frac{\text{number of people with the condition at a given time}}{\text{total population at that time}} .
$$

**Point prevalence** refers to a single moment, such as the day of a survey. **Period prevalence** counts everyone who had the condition at any time during an interval, whether it was already present at the start or began during it, and divides by the population during that interval. Prevalence is a proportion: dimensionless, between 0 and 1, and without a time unit. It is often called a "prevalence rate", but it is not a rate.

The two measures serve different purposes. Incidence is what one studies to find causes and to judge prevention, because a change in exposure acts on the rate at which new cases appear. Prevalence measures the burden a population carries at a given time, which is what matters for planning services, and it is the natural measure for conditions whose onset is gradual and hard to date, such as osteoarthritis or type 2 diabetes.

![Illness episodes in a toy population of ten people (A to J) over one year. Solid bars with an open circle are episodes that begin during the year: they are the new (incident) cases. Striped bars are episodes already under way on 1 January: they count towards prevalence but not incidence. Arrowheads mean the episode continues beyond the edge of the figure. The dashed line is a survey on 1 July; the columns on the right tally who is a new case in the year (5) and who is ill on the survey day (3).](../../../figures/epidemiology-and-public-health/disease-frequency/incidence-prevalence-timeline.svg)

In the toy population of the figure, two people (A and D) are already ill on 1 January, so eight are at risk at the start of the year. Five of them become new cases during the year, giving an incidence proportion of $5/8 = 62.5\,\%$ for that year. On 1 July three people are ill, so the point prevalence on that day is $3/10 = 30\,\%$. Over the whole year seven people are ill at some time (the two prevalent at the start plus the five new cases), so the period prevalence for the year is $7/10 = 70\,\%$. Person A, who recovers in February, also shows why the incidence rate is often preferred: A is at risk again for the rest of the year, which the incidence proportion, with its fixed starting denominator, ignores.

## Prevalence, incidence and duration

Prevalence can be pictured as water in a basin: incidence is the tap that fills it with new cases, and recovery and death are the drain that empties it. The level depends on both. A condition can be highly prevalent because new cases are frequent, because it lasts a long time, or both; it can be rare at any moment because onsets are few, or because it ends quickly in recovery or death.

The balance can be made exact. Consider a population of fixed size $N$, of whom $C$ have the condition. Assume that

- everyone without the condition can develop it, so $N - C$ people are at risk;
- the incidence rate $I$ among people at risk is constant in time;
- each episode lasts on average a time $D$ (ended by recovery or death), and this mean does not change;
- the population is stable: people entering and leaving it do not change the number of cases or of people at risk;
- this has gone on long enough (much longer than $D$) for $C$ to settle at a constant value, a **steady state**.

Per unit time, $I\,(N - C)$ people become cases, and on average $C/D$ cases end. In the steady state the inflow equals the outflow:

$$
I\,(N - C) = \frac{C}{D}
\quad\Longrightarrow\quad
\frac{C}{N - C} = I\,D .
$$

Writing $P = C/N$ for the prevalence, the left-hand side is the **prevalence odds**:

$$
\frac{P}{1 - P} = I\,D, \qquad P = \frac{I\,D}{1 + I\,D} .
$$

**Dimensional check.** $I$ has dimension $[T]^{-1}$ (cases per person-time) and $D$ has dimension $[T]$, so $I\,D$ is a pure number, as are $P$ and the odds $P/(1-P)$. Both $I$ and $D$ must be expressed in the same unit of time.

**Limiting cases.** When the condition is rare, $I\,D \ll 1$, the denominator $1 + I\,D$ is close to 1 and

$$
P \approx I\,D ,
$$

the familiar rule "prevalence ≈ incidence × duration". It always overestimates: since $I\,D = P/(1-P)$, its relative error is $I\,D/P - 1 = P/(1-P)$, about $1\,\%$ at $P = 0.01$ and $11\,\%$ at $P = 0.1$. As $D \to 0$, for an illness that ends almost as soon as it starts, $P \to 0$ however high the incidence. As $I\,D \to \infty$, for a condition that almost never ends, $P \to 1$, and never exceeds it, whereas the approximate form $P \approx I\,D$ would eventually give a meaningless value above 1. (If $I$ is instead defined per person-time of the whole population, ill and healthy, the inflow is $I N$ and the relation becomes exactly $P = I D$: the odds form arises because the usual incidence rate counts only time at risk.)

The relation fails when its assumptions do: during an epidemic that is still growing or waning, when incidence or survival is changing over time, when migration is linked to the condition (people with it moving towards a specialist centre, for example), or for age-specific prevalence, where ageing moves people from one age group to the next.

## Worked example

The numbers below are **illustrative**, invented to be plausible rather than taken from any real condition or population.

A long-lasting condition occurs in a stable adult population of $N = 200\,000$ with an incidence rate, among people without it, of $I = 2$ per 1000 person-years $= 0.002\unit{year^{-1}}$. Once it starts it lasts on average $D = 15\unit{years}$ until death or, rarely, remission.

- $I\,D = 0.002 \times 15 = 0.030$.
- Exact steady-state prevalence: $P = 0.030/1.030 = 0.0291$, that is $2.91\,\%$, or about $5825$ people.
- The approximation $P \approx I\,D = 3.00\,\%$ overestimates by about $3\,\%$ of its value, as expected when $P$ is near 0.03.
- Check of the balance: $N - C = 194\,175$ people at risk produce $0.002 \times 194\,175 \approx 388$ new cases a year, and $5825/15 \approx 388$ episodes end each year. Inflow and outflow agree.

Now suppose that better care lengthens survival so that the mean duration becomes $D = 25\unit{years}$, while incidence stays the same. Then $I\,D = 0.050$ and $P = 0.050/1.050 = 4.76\,\%$, about $9524$ people: prevalence rises by roughly $63\,\%$ although not one extra person falls ill each year. A rising prevalence is therefore not, on its own, evidence of a rising incidence.

Finally, the approximation fails for common, long conditions. With $I = 0.02\unit{year^{-1}}$ and $D = 20\unit{years}$, $I\,D = 0.40$; the exact prevalence is $0.40/1.40 = 28.6\,\%$, while $P \approx I\,D$ would give $40\,\%$.
