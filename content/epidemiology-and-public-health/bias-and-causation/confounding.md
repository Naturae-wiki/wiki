---
id: epidemiology-and-public-health/bias-and-causation/confounding
title: "Confounding"
summary: "Distortion of an exposure-outcome association by a third factor linked to both, and how restriction, matching, stratification and randomisation control it."
prerequisites: [epidemiology-and-public-health/study-designs/epidemiological-study-designs]
tags: [epidemiology, bias, confounding, stratification, randomisation, simpson-paradox]
aliases: [confondimento, fattore di confondimento, variabile confondente]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, boxes on matching and confounding: confusion of effects, restriction, matching, stratification, adjustment, residual confounding, matching in case-control studies."
  - title: "Confounding"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Confounding"
    license: "CC-BY-SA-4.0"
    note: "Traditional criteria for a confounder and their limits, example of birth order, maternal age and Down syndrome, confounding by indication, randomisation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Among newborns, Down syndrome is commoner in fourth and fifth children than in first ones. Does being born late in a family cause it? No: mothers of fifth children are on average older, and the chance of the condition rises with the mother's age. Birth order is a passenger; age is the driver. **Confounding** is this mixing of the effect we want to measure with the effect of something else. The association is real and would be found again in a larger study. It simply does not mean what it seems to mean.

## What a confounder is

We ask whether an exposure $E$ changes the risk of an outcome $D$. The ideal comparison would observe the same people both exposed and unexposed. That is impossible, so we compare the exposed with other people, the unexposed. Confounding is present when these others do not show what *would have happened* to the exposed without the exposure, because the two groups differ in other causes of the outcome.

A factor $C$ can produce confounding if

1. it is a cause of the outcome, or a marker of a cause, also among the unexposed;
2. it is associated with the exposure in the population studied;
3. it is not a consequence of the exposure, in particular not a step on the path from exposure to outcome.

The first two conditions must hold *together*. A strong risk factor spread equally between the groups does not confound. The third protects against a mistake: if salt raises blood pressure and blood pressure causes stroke, holding blood pressure fixed removes part of the very effect of salt. The three conditions are a practical guide, not a complete definition. Some variables satisfy criteria of this kind and still should not be adjusted for, as *causal diagrams* show.

## How large can the distortion be?

Take the simplest case. $C$ is present or absent. It multiplies the risk by $\gamma$, the exposure multiplies it by RR, and the two effects simply multiply. Let the baseline risk be $r$ and let $p_1$ and $p_0$ be the proportions of people with $C$ among the exposed and the unexposed. The risk of each group is the average over its members:

$$
R_1 = \text{RR}\, r\,[\,p_1\gamma + (1-p_1)\,], \qquad R_0 = r\,[\,p_0\gamma + (1-p_0)\,] .
$$

Dividing, the baseline risk cancels and the **crude** risk ratio, the one computed while ignoring $C$, is

$$
\text{RR}_\text{crude} = \text{RR} \times \frac{1 + p_1(\gamma - 1)}{1 + p_0(\gamma - 1)} .
$$

The fraction is the distortion. **Checks.** If $p_1 = p_0$ it equals 1: no association with the exposure, no confounding. If $\gamma = 1$ it equals 1: no effect on the outcome, no confounding. In the extreme case $p_1 = 1$, $p_0 = 0$ it equals $\gamma$. For $\gamma > 1$ and $p_1 > p_0$ it can exceed neither $\gamma$ nor $p_1/p_0$. So a weak risk factor cannot explain away a strong association: to produce a spurious risk ratio of 5, a confounder must itself multiply the risk at least fivefold and be at least five times as frequent among the exposed.

## Worked example: a treatment that looks harmful

The data are invented. A treatment is given to 1000 of 2000 patients. Doctors give it mostly to those who are severely ill.

| | treated: deaths / patients | untreated: deaths / patients | risk ratio |
|---|---|---|---|
| severe | 160 / 800 (0.20) | 80 / 200 (0.40) | 0.5 |
| mild | 4 / 200 (0.02) | 32 / 800 (0.04) | 0.5 |
| all | 164 / 1000 (0.164) | 112 / 1000 (0.112) | 1.46 |

In each kind of patient the treatment halves the risk of death. In the total the treated die 46 % *more* often. A reversal of this kind is called **Simpson's paradox**, but nothing paradoxical has happened: 80 % of the treated were severely ill, against 20 % of the untreated. Because severity is the reason, or indication, for the treatment, this is **confounding by indication**. The formula agrees: severity multiplies the risk by $\gamma = 10$, so the distortion is $(1 + 0.8 \times 9)/(1 + 0.2 \times 9) = 8.2/2.8 = 2.93$, and $0.5 \times 2.93 = 1.46$.

![Left: a diagram with arrows from severity, the confounder, to treatment, the exposure, and to death, the outcome, and an arrow from treatment to death, the effect to be measured. Right: risk of death against the proportion of severe patients in a group. The solid line for untreated patients, from 0.04 to 0.40, lies above the dashed line for treated patients, from 0.02 to 0.20, everywhere. The untreated group, with 20 percent severe patients, lies at 0.112; the treated group, with 80 percent, at 0.164, so the crude comparison makes the treatment look harmful.](../../../figures/epidemiology-and-public-health/bias-and-causation/confounding-by-severity.svg)

**Repairing it.** Give both groups the same case mix. Here 1000 of the 2000 patients are severe, one half. If all had been treated, the risk would be $0.5 \times 0.20 + 0.5 \times 0.02 = 0.11$; if none, $0.5 \times 0.40 + 0.5 \times 0.04 = 0.22$. The **standardised** risk ratio is $0.11/0.22 = 0.5$.

A common alternative is the **Mantel-Haenszel** estimate, which averages over strata. With $a, b, c, d$ as in the usual two-by-two table and $n$ the total of each stratum,

$$
\text{RR}_\text{MH} = \frac{\sum a\,(c+d)/n}{\sum c\,(a+b)/n}
= \frac{160 \times 200/1000 + 4 \times 800/1000}{80 \times 800/1000 + 32 \times 200/1000} = \frac{35.2}{70.4} = 0.5 .
$$

The agreement of the two is expected here, because both strata have the same risk ratio.

## Control in the design

- **Restriction.** Study only people with one value of the confounder, for example only severe cases. It is simple and effective, but the conclusion then covers only them.
- **Matching.** For each exposed person choose an unexposed one of the same age and sex. In a cohort this balances the matched factors. In a case-control study controls are matched to *cases*, which makes them resemble the cases in exposure too. The crude odds ratio is then biased, usually towards 1, and the matching must be taken into account in the analysis.
- **Randomisation.** Let chance decide who is exposed. Then $p_1$ and $p_0$ are equal on average for *every* factor, including those nobody has measured or thought of. This is the special strength of *randomised controlled trials*. Balance is guaranteed only on average, so a small trial can be unbalanced by bad luck.

## Control in the analysis

- **Stratification** compares like with like within levels of the confounder and then combines the strata, as above.
- **Multivariable regression** does the same with a model when there are many confounders and the strata would become too thin.

Both need the confounder to be measured. If it is measured poorly, or in classes that are too broad, some of its effect remains: this is **residual confounding**. Factors not measured at all cannot be adjusted for, which is why observational studies are read with caution when the association is weak.

## Misconceptions and limits

**"A larger study removes confounding."** Size reduces random error only. With ten times as many patients the example would give the same 1.46, more precisely.

**"Test whether the groups differ significantly, and adjust only for what does."** A test measures sample size as well as imbalance. Confounders should be chosen from what is known about causes, not from *p*-values.

**"Adjust for everything available."** Adjusting for a consequence of the exposure can remove a real effect. Adjusting for a common consequence of exposure and outcome, a **collider**, can create an association where none exists.

**"If the strata differ, that is confounding."** If the risk ratio itself is truly different in different strata, the exposure acts differently in different people. That is *effect modification*, a finding to report, not an error to remove. Confounding is the difference between the crude result and a proper average of the strata.

**Judging by the change.** One often accepts a factor as a confounder if adjusting for it changes the result noticeably. With risk ratios this works fairly well; with the *odds ratio* the estimate can change without any confounding.

## Place in the wiki

This page takes up a warning given in the overview of [study designs](../study-designs/epidemiological-study-designs.md). *Selection bias* and *information bias* are the other main sources of systematic error, *causal diagrams* give the rules for choosing what to adjust for, *age standardisation* applies the averaging of this page to whole populations, and the *Bradford Hill criteria* help to judge what remains.
