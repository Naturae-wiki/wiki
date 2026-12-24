---
id: epidemiology-and-public-health/public-health/public-health-surveillance
title: "Public health surveillance"
summary: "The continuous collection, analysis and reporting of health data, through notification, sentinel and syndromic systems, to detect and track disease."
prerequisites: [epidemiology-and-public-health/disease-frequency/incidence-and-prevalence]
tags: [epidemiology, public-health, surveillance, notifiable-diseases, outbreak-detection]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 5: Public Health Surveillance"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson5/section1.html"
    license: "public-domain"
    note: "Sections 1, 2, 4, 5: five activities, history (Langmuir 1963, WHA 1968), notification, passive vs active, sentinel, registries, surveys, analysis by time, artefacts."
  - title: "Nationally Notifiable Infectious Diseases, United States: Weekly Tables, Figure I (2019, week 15)"
    author: "Centers for Disease Control and Prevention"
    url: "https://wonder.cdc.gov/nndss/static/2019/15/2019-15-figure1.html"
    license: "public-domain"
    note: "Historical limits: current 4-week total over mean of 15 4-week totals from the past 5 years; limit at mean plus two standard deviations."
  - title: "Syndromic surveillance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Syndromic_surveillance"
    license: "CC-BY-SA-4.0"
    note: "WHO wording of the definition; data sources (absenteeism, emergency calls, drug sales, internet searches); Google Flu Trends errors."
  - title: "Sentinel surveillance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sentinel_surveillance"
    license: "CC-BY-SA-4.0"
    note: "Voluntary network of selected sites; rapid and economical; less suited to rare diseases or outbreaks away from the sites."
aliases: [sorveglianza sanitaria, sorveglianza epidemiologica, sistemi di sorveglianza]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A health department cannot act on an outbreak it has not noticed, and it cannot judge whether a vaccination programme is working without knowing how many cases occurred before and after. **Public health surveillance** is the machinery that supplies that knowledge: a standing system that keeps counting cases of selected conditions, turns the counts into measures such as [incidence](../disease-frequency/incidence-and-prevalence.md), compares them with what is usually seen, and sends the result to the people who can do something about it. The picture to keep in mind is a thermometer left permanently in a population, read at regular intervals, with someone responsible for raising the alarm when the reading departs from normal.

## Definition and the surveillance cycle

The World Health Organization describes public health surveillance as the continuous, systematic collection, analysis and interpretation of health-related data, used to plan, implement and evaluate public health practice. Each adjective matters. *Continuous* separates surveillance from a one-off survey: the value lies in the time series. *Systematic* means that the same [case definition](../disease-frequency/case-definition.md) and the same reporting rules are applied week after week, so that a change in the numbers reflects a change in disease rather than a change in counting.

The CDC textbook breaks the work into five activities, which form a loop:

1. identify, define and measure the health problem, starting with a case definition;
2. collect and compile the data, together with information on factors that influence the problem where possible;
3. analyse and interpret the data;
4. pass the data and their interpretation to those responsible for control;
5. monitor and periodically evaluate the usefulness and quality of the system itself.

Control measures (vaccination, closing a contaminated food source, treating contacts) are *not* part of surveillance; they are what surveillance is for. The phrase often used for this division is "information for action". Historically the word meant watching individual people exposed to cholera, plague or yellow fever so that they could be quarantined. In a 1963 paper the American epidemiologist Alexander Langmuir recast it as the watching of *diseases* in whole populations, and the 21st World Health Assembly adopted that population sense in 1968. Since the 1980s the same methods have been applied to chronic diseases, injuries, risk factors and environmental exposures.

## How the data are collected

Different conditions call for different collection systems, and most countries run several side by side.

**Notification.** For a list of *notifiable* conditions, clinicians and laboratories are required by law or regulation to report each case to a local or regional health authority, which passes the counts upwards. This is **passive** surveillance: the health authority waits for reports to arrive. It is cheap and covers the whole population, but it depends on busy clinicians remembering to report, so many cases go unreported. In **active** surveillance the health authority contacts clinicians, hospitals and laboratories regularly to ask for cases. It finds more of them but costs more, so it is usually limited to a few diseases for a limited time, for instance during an outbreak.

**Sentinel surveillance.** Instead of asking everyone to report a little, a health authority recruits a fixed set of clinics, practices or laboratories that agree to report every case of selected conditions, often with specimens for testing. Influenza-like illness is the classic example. Sentinel sites are not a random sample of the population, so the counts cannot be turned directly into a national incidence, but because the same sites report in the same way every week, the *trend* is reliable. Sentinel systems are less suited to rare diseases or to outbreaks that happen far from the participating sites.

**Syndromic surveillance.** Here the data are not diagnoses but earlier signals: complaints recorded at emergency departments, calls to emergency or advice lines, sales of over-the-counter remedies, school absenteeism, internet searches. The aim is speed: to notice an outbreak before laboratory confirmation is available. The price is specificity: a rise in purchases of cough medicine has many causes, and models built on such signals can go badly wrong, as the large errors of Google Flu Trends showed.

Surveillance also draws on data collected for other purposes: death certificates, disease registries (for cancer, birth defects or immunisation), and repeated population surveys that measure behaviours and, in some cases, biological markers.

## Analysis: comparing with the expected

Raw counts become information only by comparison. Counts are first divided by the population that produced them, so that areas and years of different size can be compared as rates. They are then laid out by time, place and person: weekly or monthly series, maps by district, tables by age group. The central question for an infectious disease is whether the current count is higher than expected for this place and this time of year.

One simple method, used for years in the weekly notifiable-disease figures of the CDC, is the method of **historical limits**. Take the total for the current four-week period, $X$, and compare it with the totals of the comparable period, the period before and the period after, in each of the previous five years: $k = 15$ baseline totals $x_1, \dots, x_{15}$. With their mean $\bar x$ and sample standard deviation $s$,

$$
R = \frac{X}{\bar x}, \qquad \text{flag if } X > \bar x + 2s .
$$

The ratio $R$ says how far above or below normal the current period is; the limit $\bar x + 2s$ allows for the ordinary scatter of counts from year to year. Using neighbouring periods as well as the matching one gives a baseline that already includes the seasonal pattern, without needing a seasonal model.

## Worked example: an unusual four-week total

Suppose the baseline totals of a reportable enteric infection in a region of $850\,000$ people are

18, 22, 25, 20, 17, 24, 21, 19, 23, 26, 20, 18, 22, 24, 21

and the current four-week period has $X = 31$ reported cases. Then $\bar x = 320/15 \approx 21.3$ and $s \approx 2.72$, so the historical limit is $21.3 + 2 \times 2.72 \approx 26.8$. The ratio is $R = 31/21.3 \approx 1.45$: 45 % more cases than usual, and above the limit, so the period is flagged. As a rate, the current period is $31/850\,000 \times 10^5 \approx 3.6$ cases per $100\,000$ population, against a usual $2.5$.

A flag is a prompt to look, not a diagnosis of an outbreak. The next step is to check for **artefacts**: a change in the case definition, a new laboratory test, a reporting backlog cleared in one batch, duplicate reports, or a media story that sends more people to be tested. The CDC textbook gives the 1993 expansion of the US surveillance definition of AIDS as a case where reported numbers jumped because the definition changed. Public health practice nonetheless treats an apparent increase as real until shown otherwise.

**Checks.** $R$ is a ratio of two counts over periods of the same length, so it is dimensionless, and the limit $\bar x + 2s$ is in the same unit as $X$, cases per four weeks, so the comparison is between like quantities. If the baseline were perfectly steady, with every $x_i$ equal, then $s = 0$ and any single extra case would be flagged: the limit is only as sensible as the scatter in the baseline. For counts of independent random events the [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) gives a standard deviation of about $\sqrt{\bar x} \approx 4.6$; the observed $s \approx 2.7$ is smaller, a reminder that the baseline here is invented for illustration and that real baselines must come from real data.

## What surveillance misses

A surveillance count is usually a lower bound on the true burden (duplicates and false-positive reports, the artefacts above, are the exception). An infection is counted only if the person has symptoms, seeks care, is tested, the test is positive and the result is reported. A 2014 comparison of methods by C. L. Gibbons and colleagues in *BMC Public Health* calls cases lost before reaching care **under-ascertainment**, cases lost after reaching care **underreporting**, and the combined effect **underestimation**. If $f_1, f_2, \dots$ are the fractions that pass each step, the true number is the reported number multiplied by $1/(f_1 f_2 \cdots)$.

![Surveillance pyramid: of an estimated 3,367 infections, 90 % are symptomatic, 60 % of those seek care and 55 % of those are reported, leaving 1,000 reported cases; the true number is the reported count times about 3.37](../../../figures/epidemiology-and-public-health/public-health/surveillance-pyramid.svg)

The figure uses the illustrative fractions of that paper's worked example. With 1,000 reported cases, 55 % of care-seeking cases reported, 60 % of symptomatic people seeking care and 90 % of infections symptomatic, there were about $1000/0.55 \approx 1818$ care-seeking cases, $1818/0.60 \approx 3030$ symptomatic cases and $3030/0.90 \approx 3367$ infections, an overall multiplier of about $3.4$. Real multipliers vary enormously between diseases and countries, which is why comparing raw counts across countries is misleading.

## Common mistakes

- **Reading a count as an incidence.** Notifications measure reported cases, not new cases in the population; they become an incidence estimate only after correction for underestimation, and a sentinel count is not an incidence at all.
- **Reading a trend through a definition change.** A jump or a fall at the moment a definition, test or reporting rule changed may be entirely artificial.
- **Equating surveillance with research.** Surveillance describes and alerts; it rarely establishes causes, which needs an analytic study with a comparison group.
- **Ignoring the system's own quality.** Surveillance systems are judged on timeliness, representativeness and on how well they find true cases and exclude false ones, ideas made precise on the page *Sensitivity and specificity*. A system nobody evaluates drifts.

## Connections

Surveillance applies the tools of the disease-frequency pages to a continuous stream of data: it counts cases under a [case definition](../disease-frequency/case-definition.md), divides them by a population to obtain [incidence and prevalence](../disease-frequency/incidence-and-prevalence.md), and supplies the descriptive epidemiology by person, place and time described in [the scope of epidemiology](../disease-frequency/scope-of-epidemiology.md). Its flags start outbreak investigations, and its long series are the data on which the effect of vaccination and other control programmes is later judged.
