---
id: epidemiology-and-public-health/study-designs/cross-sectional-studies
title: "Cross-sectional studies"
summary: "Studies that measure exposure and disease at the same moment, giving prevalence but little information on what came first."
prerequisites: [epidemiology-and-public-health/study-designs/epidemiological-study-designs]
tags: [epidemiology, public-health, study-design, cross-sectional-study, prevalence-ratio, survey, reverse-causation]
aliases: [studi trasversali, studio trasversale, studi di prevalenza]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, Box 1 and items 12d, 13: definition, analysis like a cohort or like a case-control study, time order and its exceptions, sampling strategy, non-response."
  - title: "Odds Ratio or Prevalence Ratio? An Overview of Reported Statistical Methods and Appropriateness of Interpretations in Cross-sectional Studies with Dichotomous Outcomes in Veterinary Medicine"
    author: "B. A. F. Martinez, V. B. Leotti, G. S. e Silva, L. N. Nunes, G. Machado, L. G. Corbellini"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5686058/"
    license: "CC-BY-4.0"
    note: "Front Vet Sci 2017: prevalence ratio versus odds ratio, divergence when the outcome is common, 31 of 47 articles reading odds ratios as risks."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Knock on a thousand doors on the same day and ask at each one: do you have this disease, and do you smoke? By evening you know how common the disease is, how common smoking is, and whether the two tend to occur in the same people. You do not know which came first, nor anything about those who had the disease last year and have since recovered or died. A **cross-sectional study** is a photograph of a population. It is quick and sharp, and it does not move.

## What it is

In a cross-sectional study every person in a sample is examined *once*, and exposure and disease are recorded for the same moment. "Moment" refers to the person, not the calendar: a survey may take months to complete, but nobody is followed.

Two features separate it from the other [designs](epidemiological-study-designs.md). Participants are selected neither by exposure, as they may be in a *cohort study*, nor by disease, as in a *case-control study*, but as members of a population. And what is counted is existing cases, not new ones.

- A **descriptive** survey asks how common something is: how many people have high blood pressure, how many of those know it.
- An **analytical** survey asks whether the disease is more common among people with an exposure.

## What it measures

The basic measure is the [prevalence](../disease-frequency/incidence-and-prevalence.md), the proportion of people who have the disease at that time. Write $P_1$ for the prevalence in the exposed and $P_0$ in the unexposed. They can be compared as risks are, by

$$
\text{PR} = \frac{P_1}{P_0}, \qquad \text{PD} = P_1 - P_0, \qquad \text{POR} = \frac{P_1/(1-P_1)}{P_0/(1-P_0)} ,
$$

the **prevalence ratio**, the **prevalence difference** and the **prevalence odds ratio**. All are pure numbers. The ratio has the same form as the [risk ratio](../measures-of-association/risk-ratio-and-rate-ratio.md), but it must not be read as one. It compares how many people *have* the disease, not how many *get* it.

## Worked example

The data are invented. A survey examines 2000 adults for a chronic skin condition and asks about exposure to a solvent at work.

| | condition | no condition | total | prevalence |
|---|---|---|---|---|
| exposed | 120 | 480 | 600 | 0.20 |
| unexposed | 140 | 1260 | 1400 | 0.10 |
| all | 260 | 1740 | 2000 | 0.13 |

So $\text{PR} = 0.20/0.10 = 2.0$, $\text{PD} = 10$ per 100 people, and

$$
\text{POR} = \frac{120/480}{140/1260} = \frac{0.250}{0.111} = 2.25 .
$$

The condition is twice as prevalent among the exposed. The odds ratio is larger than the prevalence ratio, as it always is when the ratio exceeds 1, and the gap widens as the condition becomes commoner. Saying "2.25 times as common" would be wrong. The mistake is widespread: in a review of veterinary surveys, 31 of the 47 articles with a prevalence above 10 % described an odds ratio in the language of risk.

## From having a disease to getting it

What can the survey say about incidence? In a steady state, with incidence rate $I$ among those at risk and mean duration $D$, the odds of prevalence are $P/(1-P) = I\,D$, as derived under [incidence and prevalence](../disease-frequency/incidence-and-prevalence.md). Apply this to each group and divide:

$$
\text{POR} = \frac{I_1 D_1}{I_0 D_0} = \text{IRR} \times \frac{D_1}{D_0} .
$$

The prevalence odds ratio equals the **rate ratio** of new disease multiplied by the **ratio of durations**. This explains both the use and the danger of a survey.

- If the exposure does not change how long the disease lasts, $D_1 = D_0$ and $\text{POR} = \text{IRR}$. This is the one respect in which the odds ratio tells more than the prevalence ratio.
- If the exposed stay ill twice as long, the same 2.25 corresponds to $\text{IRR} = 2.25/2 = 1.13$. Most of the association comes from duration.
- If they stay ill half as long, because they recover sooner or die sooner, $\text{IRR} = 4.5$. The survey has hidden half of the effect.

**Checks.** With no effect on incidence or duration, POR is 1. When the disease is rare in both groups, $1-P_1$ and $1-P_0$ are close to 1 and PR and POR agree. The formula fails outside the steady state, for example during an epidemic, or if ill people move away or change their exposure.

![Two invented groups with nine onsets each at the same moments. Among the exposed the illness lasts 18 months, among the unexposed 6 months. A vertical line marks a survey at month 30. It crosses five of the long episodes, drawn as thick bars, and only two of the short ones; all the others, drawn as thin dashed bars, ended before the survey or began after it and are missed.](../../../figures/epidemiology-and-public-health/study-designs/survey-and-duration.svg)

The figure shows the mechanism with **equal incidence**. A survey catches an episode only if its day falls between onset and end, so the chance of being caught is proportional to duration. In the drawing five exposed and two unexposed people are found ill. Averaged over many possible survey days the numbers would be 4.5 and 1.5, in the ratio $18/6 = 3$. An exposure that starts no disease at all would appear to triple it.

This is **prevalence-incidence bias**: the people found by a survey are survivors of the disease process. Rapidly fatal and rapidly cured cases are under-represented.

## What came first?

Because both facts are recorded together, their order must be inferred. Suppose people with joint pain are found to exercise less. Lack of exercise may have led to the pain, or the pain may have ended the exercise. The second possibility is **reverse causation**. In the example above, workers who developed the skin condition may have left the jobs with solvent, which would make them appear unexposed and shrink the association.

Sometimes the order is clear in spite of the design. Blood group and inherited variants precede any disease of adult life. For exposures that change, a survey can ask about the past, but then the answers depend on memory. That is a source of *information bias*.

## Whom the picture shows

The estimate applies to a population only if the sample represents it. Three points decide this.

**Sampling.** Large surveys rarely draw names at random from one list. They sample districts, then households, and often take more people from small groups in order to describe them well. The results must then be weighted back. Suppose 90 % of a population lives in towns, with a prevalence of 10 %, and 10 % in the country, with a prevalence of 20 %. A sample of 1000 people from each gives 300 cases in 2000, or 15 %. The true value is $0.9 \times 0.10 + 0.1 \times 0.20 = 11\,\%$.

**Non-response.** If the ill are too ill to answer, or the healthy cannot be bothered, prevalence is wrong whatever the size of the sample. A letter that went to a wrong address probably costs only precision, provided that the reason has nothing to do with health.

**Size.** For a simple random sample of $n$ people the standard error of a prevalence is $\sqrt{P(1-P)/n}$. In the example it is $\sqrt{0.13 \times 0.87/2000} = 0.0075$, giving a 95 % interval of roughly 11.5 to 14.5 %. For a rare disease the design is wasteful: at a prevalence of 1 in 10 000, two thousand people would usually contain no case at all.

## Common mistakes

**Calling the result a risk.** "The exposed have twice the risk" claims something about the future that was not observed. "The condition was twice as prevalent" is what was found.

**Dismissing the design.** For the questions "how many people need care?" and "is the vaccine reaching everyone?" a survey is a natural design, and causation is not the issue.

**Reading age patterns as life histories.** If 70-year-olds are shorter than 30-year-olds, people may shrink, but the generations also grew up in different conditions. A survey mixes the effect of age with that of year of birth.

**Turning repeated surveys into a cohort.** Surveys repeated every year show how a *population* changes. Since different people are asked each time, they do not show how individuals change.

**Forgetting *confounding*.** Exposed and unexposed people differ in age, income and much else here as in any observational study.

## Place in the wiki

This page develops one row of the table in the overview of [study designs](epidemiological-study-designs.md), using [prevalence](../disease-frequency/incidence-and-prevalence.md) and its relation to duration. *Cohort studies* supply the time order that is missing here, *case-control studies* the efficiency for rare diseases, and *selection bias* treats the loss of short-lived cases in more general terms. The preference for long-lasting disease returns in the *biases of screening*, which is itself a survey for hidden disease.
