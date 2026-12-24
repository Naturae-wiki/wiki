---
id: epidemiology-and-public-health/measures-of-association/risk-ratio-and-rate-ratio
title: "Risk ratio and rate ratio"
summary: "Relative measures that compare the risk or rate of disease in an exposed group with that in an unexposed group."
prerequisites: [epidemiology-and-public-health/disease-frequency/incidence-rate-and-person-time]
tags: [epidemiology, public-health, risk-ratio, rate-ratio, relative-risk, measures-of-association]
aliases: [rischio relativo, rapporto tra rischi, rapporto tra tassi]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 3: Measures of Risk, Section 5"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section5.html"
    license: "public-domain"
    note: "Definitions and reading of risk and rate ratios; tuberculosis (28/157, 4/137) and varicella (18/152, 3/7) data; Table 3.14 on smoking and lung cancer deaths."
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, Box 1: closed cohorts give risks and rates, hence risk or rate ratios; open cohorts give rates and rate ratios."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Knowing that 18 in every 100 people in one building fell ill says little about the building until we know what happened elsewhere. Epidemiology looks for causes by comparison: how often does the disease appear in people with an exposure, and how often in people without it? The simplest comparison is a division. The **risk ratio** divides one risk by another, the **rate ratio** divides one [incidence rate](../disease-frequency/incidence-rate-and-person-time.md) by another, and both answer the question "how many times as often?". The picture to keep in mind is a scale with 1 at its centre: at 1 the two groups fare alike, above 1 the exposed do worse, below 1 they do better.

## Definitions

"Exposed" is meant broadly: it can be a chemical, a habit, a vaccine, an occupation or living in a certain place. For a group followed over the same period, a two-by-two table holds the counts:

| | became a case | did not | total |
|---|---|---|---|
| exposed | $a$ | $b$ | $a+b$ |
| unexposed | $c$ | $d$ | $c+d$ |

The risks are $R_1 = a/(a+b)$ in the exposed and $R_0 = c/(c+d)$ in the unexposed, and the **risk ratio**, also called relative risk, is

$$
\text{RR} = \frac{R_1}{R_0} = \frac{a/(a+b)}{c/(c+d)} .
$$

When follow-up differs from person to person, the denominators are person-time instead. With $a$ and $c$ new cases in $T_1$ and $T_0$ person-years, the **rate ratio** is

$$
\text{IRR} = \frac{\text{IR}_1}{\text{IR}_0} = \frac{a/T_1}{c/T_0} .
$$

**Dimensional check.** Risks are pure numbers, so RR is too. Rates have dimension $[T]^{-1}$, which cancels in the quotient, so IRR is also a pure number, provided both rates are in the same unit. The two differ in what they inherit from their parts. A risk ratio belongs to a stated period, because a risk does; a rate ratio needs no period if the rates are constant.

## Reading the number

A ratio of 1 means no association. A ratio of 3 means that the exposed have three times the risk, or a risk 200 % higher: the percentage increase is $(\text{RR}-1)\times 100$, not $\text{RR}\times 100$. A ratio of 0.28 means that the exposed have 28 % of the risk, a reduction of 72 %.

Exchanging the groups inverts the ratio: if the exposed have twice the risk of the unexposed, the unexposed have half that of the exposed. So 2 and 0.5 are associations of equal strength in opposite directions, although on an ordinary axis 2 lies further from 1. On a logarithmic axis they are equally far, since $\ln 0.5 = -\ln 2$, which is why ratios are usually plotted that way.

A risk ratio has a ceiling. Since $R_1 \le 1$, $\text{RR} \le 1/R_0$: if 40 % of the unexposed fall ill, no exposure can have a risk ratio above 2.5. A rate has no upper bound, so neither has a rate ratio.

## How the two ratios are related

Suppose both rates are constant, $\lambda_0$ in the unexposed and $\lambda_1 = \theta\lambda_0$ in the exposed, so the rate ratio is $\theta$. With no other way of leaving the group, the risk by time $t$ is $1 - e^{-\lambda t}$, as derived for the [incidence rate](../disease-frequency/incidence-rate-and-person-time.md). Writing $x = \lambda_0 t$,

$$
\text{RR}(t) = \frac{1 - e^{-\theta x}}{1 - e^{-x}} .
$$

**Short follow-up or rare disease.** Expand each exponential to second order, $1 - e^{-u} \approx u - u^2/2 = u(1 - u/2)$:

$$
\text{RR}(t) \approx \frac{\theta x\,(1 - \theta x/2)}{x\,(1 - x/2)} \approx \theta\left(1 - \frac{\theta x}{2}\right)\left(1 + \frac{x}{2}\right) \approx \theta\left[1 - \frac{(\theta - 1)\,x}{2}\right],
$$

keeping only first powers of $x$ at the end. As $x \to 0$ the risk ratio tends to the rate ratio. The correction is small when the risks themselves are small.

**Long follow-up.** As $x \to \infty$ both exponentials vanish and $\text{RR} \to 1$. Everyone in both groups eventually becomes a case, so the risks cannot differ, even though at every moment the exposed fall ill $\theta$ times as fast.

**In between.** For $\theta > 1$ the risk ratio always lies between 1 and $\theta$. It exceeds 1 because $e^{-\theta x} < e^{-x}$. It is below $\theta$ because $f(u) = 1 - e^{-u}$ starts at $f(0) = 0$ and bends downwards, so multiplying $u$ by $\theta$ multiplies $f$ by less than $\theta$. For a protective exposure, $\theta < 1$, the order is reversed and RR lies between $\theta$ and 1. In both cases the risk ratio is nearer to 1 than the rate ratio.

![Two graphs for invented constant rates of 0.06 per person-year in the exposed and 0.02 in the unexposed. Left: the risk of having become a case rises towards 1 in both groups, faster in the exposed (solid) than in the unexposed (dashed). Right: the rate ratio stays at 3 (dotted), while the risk ratio (solid) starts near 3 and falls to 2.94 after 1 year, 2.49 after 10, 2.12 after 20 and 1.50 after 50, approaching the no-association line at 1.](../../../figures/epidemiology-and-public-health/measures-of-association/risk-ratio-over-time.svg)

The figure uses invented rates with $\theta = 3$ and $\lambda_0 = 0.02$ per year. After one year the risks are 0.0582 and 0.0198, so $\text{RR} = 2.94$, as the approximation $3(1 - 0.02) = 2.94$ predicts. After 20 years they are 0.699 and 0.330 and RR is 2.12. The exposure has not weakened; the unexposed have been catching up.

## Worked examples

**A harmful exposure.** The CDC's epidemiology course describes tuberculosis in a South Carolina prison in 1999, among inmates living with HIV, who are much more vulnerable to the disease than most people. In the East wing 28 of 157 residents developed the disease, in the West wing 4 of 137. The risks are $28/157 = 0.178$ and $4/137 = 0.0292$, so $\text{RR} = 6.1$: residents of the East wing were about six times as likely to develop tuberculosis.

**A protective one.** In an outbreak of varicella (chickenpox) in Oregon schools in 2002, 18 of 152 vaccinated children fell ill and 3 of 7 unvaccinated ones. The risks are 0.118 and 0.429, and $\text{RR} = 0.276$. The quantity $1 - \text{RR} = 0.72$ is the proportional reduction in risk, which in vaccine studies is called **vaccine effectiveness**. The estimate is fragile, because it leans on seven children: with two or four cases among them instead of three, RR would have been 0.41 or 0.21.

**Rates.** In a cohort of British doctors followed from 1951 to 1961, tabulated in the same course, deaths from lung cancer occurred at 1.30 per 1000 person-years in current smokers and 0.07 in non-smokers. The rate ratio is $1.30/0.07 \approx 18.6$. In those who had stopped smoking 20 or more years earlier it was $0.19/0.07 \approx 2.7$.

## Common mistakes and limits

**Quoting a ratio without the baseline.** Risks of 3 in 1000 against 1 in 1000, and of 30 in 100 against 10 in 100, both give $\text{RR} = 3$. The first means 2 extra cases per 1000 people, the second 200. Ratios describe the strength of an association; *attributable risk* measures describe its impact.

**Assuming that the ratio for "ill" can be inverted to get the ratio for "well".** In the prison, the chance of staying free of tuberculosis was 0.822 against 0.971, a ratio of 0.85, not $1/6.1 = 0.16$. Inverting is right for exchanging the groups, not the outcomes.

**Comparing risk ratios over different periods.** As the figure shows, a study of 5 years and one of 30 can disagree with no difference in the underlying effect.

**Using a risk ratio when people drop out.** If follow-up is unequal, the counts $a+b$ and $c+d$ no longer describe people observed for the same time, and rates are the right basis.

**Reading association as cause.** A ratio of 6 says that the groups differ, not why. The wings of a prison may also differ in the health of the people placed in them. The ratio is also an estimate from a finite sample and needs an interval around it.

## Place in the wiki

This page builds on risk and rate as defined under [incidence and prevalence](../disease-frequency/incidence-and-prevalence.md) and [incidence rate and person-time](../disease-frequency/incidence-rate-and-person-time.md). It leads to the *odds ratio*, which can be estimated when risks cannot, to *attributable risk*, and to *random error and confidence intervals in epidemiology*. Which ratio a study can deliver depends on its design, treated in the *overview of epidemiological study designs*, and whether the ratio can be trusted is the subject of the pages on bias and *confounding*.
