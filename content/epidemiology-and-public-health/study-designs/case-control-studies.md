---
id: epidemiology-and-public-health/study-designs/case-control-studies
title: "Case-control studies"
summary: "Studies that compare past exposures of people with a disease and people without it, analysed with the odds ratio."
prerequisites: [epidemiology-and-public-health/study-designs/epidemiological-study-designs, epidemiology-and-public-health/measures-of-association/odds-ratio]
tags: [epidemiology, study-design, case-control-study, odds-ratio, matching, control-selection]
aliases: [studi caso-controllo, studio caso-controllo]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007: Box 1 and Box 7 on what the odds ratio estimates, item 6 and Box 2 on control choice and matching, item 12d on discordant pairs, Box 3 on recall bias."
  - title: "Case–control study"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Case%E2%80%93control_study"
    license: "CC-BY-SA-4.0"
    note: "Controls from the population of the cases and chosen independently of exposure, up to about four controls per case, rare-disease assumption and designs that do not need it."
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 1: Introduction to Epidemiology, Section 7"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section7.html"
    license: "public-domain"
    note: "Definition; the control group estimates the expected exposure in the population; hepatitis A outbreak of 2003 traced to salsa."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
To learn what causes a rare disease one could follow a hundred thousand people for twenty years and wait. Or one could go to the hospitals, find the people who already have the disease, and ask how their past differed from that of everybody else. The second route is the **case-control study**. The cases are easy to find. The hard part is "everybody else": the study needs a small group of people who show how common the exposure is in the population the cases came from. These are the **controls**. The picture to keep in mind is a cohort that nobody followed, from which all the cases are taken but only a sample of the rest.

## Definition

A case-control study

1. enrols people with the disease, the **cases**, ideally all new cases arising in a defined population over a defined period;
2. enrols a sample of the population that produced them, the **controls**, chosen without regard to exposure;
3. establishes the earlier exposure of both in the same way, from records, interviews or stored samples;
4. compares the odds of exposure in the two groups.

With $a$ exposed and $c$ unexposed cases, and $b$ exposed and $d$ unexposed controls, the result is the [odds ratio](../measures-of-association/odds-ratio.md)

$$
\text{OR} = \frac{a/c}{b/d} = \frac{ad}{bc} .
$$

The number of cases and controls is fixed by the investigator, so $a/(a+b)$ is not a risk and the table alone cannot tell how common the disease is.

## What the controls stand for

Consider the cohort behind the study. It contains $N_1$ exposed and $N_0$ unexposed people, who are observed for a period and produce $A$ exposed and $C$ unexposed cases. The study finds the cases, so it knows $A/C$. It does not know the denominators. The controls supply their *ratio*, and that is enough, because every ratio measure can be rearranged in the same way:

$$
\text{RR} = \frac{A/N_1}{C/N_0} = \frac{A/C}{N_1/N_0}, \qquad
\text{IRR} = \frac{A/T_1}{C/T_0} = \frac{A/C}{T_1/T_0}, \qquad
\text{OR} = \frac{A/(N_1 - A)}{C/(N_0 - C)} = \frac{A/C}{(N_1-A)/(N_0-C)} .
$$

$T_1$ and $T_0$ are the person-years at risk. So the meaning of the result depends on how the controls are sampled:

- from **everybody present at the start**, whether or not they fall ill later (*case-cohort* sampling), the odds of exposure in the controls estimate $N_1/N_0$, and the study gives the risk ratio;
- from **the people still at risk while the cases occur**, in proportion to the time each spends at risk (*density* sampling), they estimate $T_1/T_0$, and the study gives the rate ratio;
- from **those still free of the disease at the end** (*cumulative* sampling), they estimate $(N_1-A)/(N_0-C)$, and the study gives the ratio of the odds of disease.

None of the three needs the disease to be rare. Rarity is needed only to say that the three numbers are nearly the same.

## Worked example 1: one cohort, three answers

The numbers are invented, and the disease is made common on purpose so that the differences show. A closed cohort has 2000 exposed and 8000 unexposed people. The disease strikes at constant rates of 0.06 and 0.02 per person-year, and nobody leaves for other reasons. After ten years the risks are $1-e^{-0.6} = 0.451$ and $1 - e^{-0.2} = 0.181$, as derived for the [incidence rate](../disease-frequency/incidence-rate-and-person-time.md).

| | exposed | unexposed | ratio |
|---|---|---|---|
| cases | 902 | 1450 | 0.622 |
| people at the start | 2000 | 8000 | 0.250 |
| person-years at risk | 15 040 | 72 508 | 0.207 |
| still well at the end | 1098 | 6550 | 0.168 |

The person-years follow from cases divided by rate, for example $902.4/0.06 = 15\,040$. Dividing the first ratio by each of the others gives

$$
\frac{0.622}{0.250} = 2.49, \qquad \frac{0.622}{0.207} = 3.00, \qquad \frac{0.622}{0.168} = 3.71
$$

(the divisions use unrounded ratios). They are the risk ratio, the rate ratio and the odds ratio of the risks.

![Left: graph of the percentage exposed over ten years. A red horizontal line at 38.4 percent marks the cases. A blue curve for people still free of the disease falls from 20 percent at the start to 14.4 percent at the end, because exposed people fall ill faster; a green dashed line at 17.2 percent is its average over person-time. Right: controls drawn from everyone at the start give 2.49, the risk ratio; from people at risk over time 3.00, the rate ratio; from those still well at the end 3.71, the odds ratio of the risks.](../../../figures/epidemiology-and-public-health/study-designs/control-sampling.svg)

**Check: a rare disease.** Divide both rates by 100. The risks become 0.60 % and 0.20 %, very few people are lost from the group at risk, and the three ratios become 2.99, 3.00 and 3.01.

Most published case-control studies sample open populations, such as the residents of a town, and so estimate rate ratios directly.

## Choosing controls

The test of a control group is one question: *if this person had developed the disease, would they have been a case in this study?* Controls need not be healthy, and they need not resemble the cases. They must represent the exposure of the source population.

- **Population controls**, from a register for example, represent a region directly. Many may decline to take part.
- **Hospital controls**, people with other diseases, are easy to reach, come from the same catchment area and recall their past under similar conditions. They mislead if the exposure causes, or prevents, the disease that brought them there.
- **Neighbours and friends** tend to share habits with the cases, so the difference sought may be hidden.

If controls are chosen in a way that depends on exposure, the result is distorted by *selection bias*.

**How many?** For equal odds of exposure $p/q$ in both groups, $n$ cases and $mn$ controls, the variance of $\ln \text{OR}$ is about

$$
\frac1a+\frac1c+\frac1b+\frac1d = \frac{1}{np}+\frac{1}{nq}+\frac{1}{mnp}+\frac{1}{mnq} = \frac{1}{npq}\left(1+\frac1m\right),
$$

using $1/p + 1/q = 1/(pq)$ when $p+q=1$. An unlimited supply of controls would leave $1/(npq)$. One control per case therefore gives $1/(1+1) = 50\,\%$ of the attainable information, two give 67 %, four give 80 %, and ten 91 %. This is why studies seldom go beyond about four.

## Worked example 2: matched pairs

Controls are often **matched** to cases, for example by age and sex. The analysis must then take the matching into account. With variables such as age and sex, comparing cases and controls within strata of them is enough; the most direct way is to keep the pairs. Suppose 100 pairs (invented): in 15 both members were exposed, in 43 neither, in 30 only the case, in 12 only the control.

Within a pair let $p_1$ and $p_0$ be the probabilities that the case and the control were exposed. Then

$$
\frac{P(\text{only case})}{P(\text{only control})} = \frac{p_1(1-p_0)}{p_0(1-p_1)} = \text{OR} .
$$

If the odds ratio is the same in all pairs, the ratio of the two counts estimates it, even though $p_1$ and $p_0$ vary from pair to pair: $\text{OR} = 30/12 = 2.5$. The 58 pairs that agree contribute nothing.

Breaking the pairs gives 45 of 100 cases and 27 of 100 controls exposed, and $\text{OR} = (45\times73)/(27\times55) = 2.21$. This is closer to 1, the usual direction of the error, since matching makes the controls resemble the cases in exposure as well. Matching on a *consequence* of the exposure is worse, for it hides part of the effect and no analysis can restore it.

## Strengths and weaknesses

The design needs far fewer people than a *cohort study* when the disease is rare, gives an answer without waiting for cases to appear, and can examine many exposures at once. It is the natural tool in outbreaks where the people at risk cannot be listed. In a hepatitis A outbreak in Pennsylvania in 2003, comparing the meals of ill and well customers of a restaurant pointed to one salsa.

Its weaknesses follow from looking back. Exposure is established after the disease, so cases may remember or report it differently (*recall bias*), and early disease may itself have changed the habit under study. A rare *exposure* suits it badly, because few cases or controls will have it. Like all observational studies it is open to *confounding*.

## Common mistakes

- **"Controls must be disease-free for ever."** With density sampling a control may become a case later, and is then counted in both roles.
- **"Controls should be like the cases in everything."** If they were, their exposures would be alike too. Only comparability of origin and of measurement is required.
- **"A case-control study is a cohort study run backwards."** Many cohorts are also historical. The difference is that people are selected by *outcome*.
- **"The odds ratio is always an approximation."** Under the first two sampling schemes it is a direct estimate of the risk or rate ratio.
- **Reading risks from the table.** Absolute risks need outside information, such as the incidence in the population.

## Place in the wiki

This page completes the argument of the [odds ratio](../measures-of-association/odds-ratio.md) and one branch of the [overview of designs](epidemiological-study-designs.md). *Information bias* and *selection bias* treat its two main dangers, and *outbreak investigation* uses it in the field.
