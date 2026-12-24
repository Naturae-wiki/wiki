---
id: epidemiology-and-public-health/bias-and-causation/effect-modification
title: "Effect modification"
summary: "When the strength of an association differs across levels of a third factor, and how this differs from confounding."
prerequisites: [epidemiology-and-public-health/bias-and-causation/confounding]
tags: [epidemiology, effect-modification, interaction, stratification, additive-scale, subgroup-analysis]
aliases: [modificazione d'effetto, modificatore di effetto, interazione]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, items 12b, 16, 17 and Box 8: additive and multiplicative scales, factor V Leiden and oral contraceptives (3.7, 6.9, 34.7), RERI, errors in comparing P-values between subgroups."
  - title: "CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials"
    author: "S. Hopewell, A.-W. Chan, G. S. Collins, A. Hróbjartsson, D. Moher, K. F. Schulz, et al."
    url: "https://doi.org/10.1136/bmj-2024-081124"
    license: "CC-BY-4.0"
    note: "Item 26: the risk difference depends on the baseline risk and carries over to other populations less well than the relative risk; both should be reported."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
"Does it work?" often has the answer "it depends on for whom". An exposure may be harmful to people with a certain gene and nearly harmless to others, or a treatment may help one group greatly and another hardly at all. When the size of an effect changes with a third factor, there is **effect modification**, also called **interaction**. It is not an error. Confounding is a distortion that one wants to remove, while effect modification is a property of the world that one wants to describe. There is a catch, however: whether the effect "changes" depends on whether effects are measured by dividing or by subtracting.

## Definition

Let $R_{ij}$ be the risk of the outcome, where $i=1$ means exposed and $j=1$ means that the third factor $Z$ is present. In each stratum of $Z$ the effect of the exposure can be expressed as a ratio or as a difference:

$$
\text{RR}_j = \frac{R_{1j}}{R_{0j}}, \qquad \text{RD}_j = R_{1j}-R_{0j} .
$$

$Z$ is an **effect modifier on the multiplicative scale** if $\text{RR}_1 \ne \text{RR}_0$, and **on the additive scale** if $\text{RD}_1 \ne \text{RD}_0$. The definition presupposes that confounding has been dealt with within the strata, so that these measures describe effects. The words "effect-measure modification", used by many authors, are a reminder that the statement concerns a measure.

## Why the scale decides

Fix three of the risks: $R_{00}$ with neither factor, $R_{10}$ with the exposure only, $R_{01}$ with $Z$ only. What must $R_{11}$ be if the effect is the same in both strata?

- Equal ratios require $R_{11}/R_{01} = R_{10}/R_{00}$, so $R_{11}^\text{mult} = R_{10}R_{01}/R_{00}$.
- Equal differences require $R_{11}-R_{01} = R_{10}-R_{00}$, so $R_{11}^\text{add} = R_{10}+R_{01}-R_{00}$.

Subtract the second from the first and bring everything over $R_{00}$:

$$
R_{11}^\text{mult}-R_{11}^\text{add} = \frac{R_{10}R_{01} - R_{10}R_{00} - R_{01}R_{00} + R_{00}^2}{R_{00}} = \frac{(R_{10}-R_{00})(R_{01}-R_{00})}{R_{00}} .
$$

This is zero only if one of the factors has no effect on its own. **If both the exposure and $Z$ change the risk, the ratio and the difference cannot both be constant.** There is then always effect modification on at least one scale. The statement "there is no interaction" is incomplete until the scale is named.

## Worked example 1: the same ratio, different benefit

The numbers are invented. A treatment halves the risk of an event in two kinds of people.

| | untreated | treated | RR | RD | treated per event prevented |
|---|---|---|---|---|---|
| low-risk people | 0.02 | 0.01 | 0.5 | −0.01 | 100 |
| high-risk people | 0.20 | 0.10 | 0.5 | −0.10 | 10 |

There is no modification of the ratio and a tenfold modification of the difference. Of 1000 people treated, 10 events are prevented in the first group and 100 in the second.

![The same four risks on two scales. Left, ordinary scale: the untreated line rises from 0.02 in low-risk to 0.20 in high-risk people, the treated line from 0.01 to 0.10; the gap between the lines grows from 0.01 to 0.10. Right, logarithmic scale: the two lines are parallel, because the treatment halves the risk in both groups.](../../../figures/epidemiology-and-public-health/bias-and-causation/additive-and-multiplicative-scale.svg)

On a graph, effect modification means lines that are not parallel, and taking logarithms can make them parallel. Which scale is preferable depends on the question. For deciding where a treatment or a preventive measure would do most good, differences count, because they translate into numbers of people. Ratios, on the other hand, often vary less from one population to another, which makes them convenient for summarising studies. The usual advice is to report the separate risks, from which readers can calculate both.

**Check.** The formula gives $R_{11}^\text{mult}-R_{11}^\text{add} = (0.01-0.02)(0.20-0.02)/0.02 = -0.09$. Indeed constant ratios predict 0.10 for treated high-risk people, and constant differences $0.01+0.20-0.02 = 0.19$.

## Worked example 2: two causes of thrombosis

A case-control study examined venous thrombosis in women, in relation to oral contraceptives and to **factor V Leiden**, an inherited variant of a clotting factor. Relative to women with neither, the odds ratios were 3.7 for oral contraceptives alone, 6.9 for the variant alone, and 34.7 for both. Because the disease is rare, they can be read as relative risks.

- **Multiplicative expectation:** $3.7 \times 6.9 = 25.5$. The observed value is $34.7/25.5 = 1.4$ times as large.
- **Additive expectation:** dividing $R_{11}^\text{add}$ by $R_{00}$ gives $3.7+6.9-1 = 9.6$. The observed value exceeds it by $34.7-9.6 = 25.1$.

The second quantity is the **relative excess risk due to interaction**,

$$
\text{RERI} = \text{RR}_{11}-\text{RR}_{10}-\text{RR}_{01}+1 ,
$$

and it is zero when effects simply add. Suppose, as an illustration, a baseline of 1 thrombosis per 10 000 women a year. The figures are then 1, 3.7, 6.9 and 34.7 per 10 000. Oral contraceptives go with 2.7 additional cases per 10 000 in women without the variant and with $34.7-6.9 = 27.8$ in women with it. The departure from multiplication is modest, and these figures alone do not show whether it exceeds chance; the departure from addition is large. RERI can be calculated from ratios alone, so it is available even in case-control studies, which give no risks.

These numbers show how risks combine. They do not settle what any person should do, since that also depends on how small the absolute risks are and on the alternatives.

## Not the same as confounding

Confounding and effect modification are answers to two different questions about the same stratified table.

| | strata agree with each other | strata differ |
|---|---|---|
| **crude result is a proper average of the strata** | neither | effect modification |
| **crude result is not** | [confounding](confounding.md) | both |

For an example of the upper right cell (invented), take two strata, each with 1000 exposed and 1000 unexposed people. In stratum A there are 40 and 10 cases, so $\text{RR}=4$. In stratum B there are 20 and 20, so $\text{RR}=1$. Taken together, $\text{RR} = (60/2000)/(30/2000) = 2$. Exposure is equally common in both strata, so nothing is confounded, and 2 is the correct *average* effect in this population. It is nevertheless true of nobody in particular. In a population with 80 % of its people in A the average would be

$$
\frac{0.8\times0.04+0.2\times0.02}{0.8\times0.01+0.2\times0.02} = \frac{0.036}{0.012} = 3 .
$$

So studies in different populations can disagree without any of them being wrong.

The practical order is: stratify, compare the strata with each other, and only if they are similar combine them into one adjusted estimate. If they differ in an important way, report them separately. An average, if one is needed, must say to which population it refers.

## Is the difference between strata real?

Strata always differ somewhat by chance. The right test compares the two estimates *directly*. For independent strata the variances of the logarithms add. In the example above the standard error of $\ln\text{RR}$ is

$$
\sqrt{\tfrac1{40}-\tfrac1{1000}+\tfrac1{10}-\tfrac1{1000}} = 0.351 \ \text{(A)}, \qquad \sqrt{\tfrac1{20}-\tfrac1{1000}+\tfrac1{20}-\tfrac1{1000}} = 0.313 \ \text{(B)},
$$

so $\ln(4/1) = 1.386$ has standard error $\sqrt{0.351^2+0.313^2} = 0.470$. The ratio of the two risk ratios is 4, with a 95 % interval from $e^{1.386-1.96\times0.470} = 1.6$ to $e^{1.386+1.96\times0.470} = 10$. Chance alone is an unlikely explanation.

Contrast this with a frequent mistake. In men $\text{RR} = 0.70$ (95 % interval 0.52 to 0.95) and in women 0.75 (0.50 to 1.13), again invented. It is tempting to write that the treatment "works in men but not in women", because only one interval excludes 1. The ratio of the two is 0.93, with an interval from 0.56 to 1.55. There is no evidence of a difference at all. The women were probably just fewer.

## Common mistakes and limits

- **Adjusting effect modification away.** A single adjusted number hides the finding.
- **"Interaction proves a biological mechanism."** Neither scale corresponds to a particular mechanism. Departure from additivity is of practical interest, but how two causes act together must be studied in other ways.
- **Hunting in subgroups.** With twenty subgroups and no real difference, one "significant" result is expected at the 5 % level. Subgroups planned in advance, few in number and with a reason carry more weight.
- **Expecting to detect it easily.** The comparison of two strata has a larger standard error than the effect in either, as the 0.470 above shows, so studies big enough for the main effect are often too small for its variation.
- **Odds ratios for common outcomes.** An odds ratio can vary across strata where the risk ratio does not, and the reverse. This is the scale problem again.

A modifier need not be a cause of the outcome in its own right, and the same factor can be a confounder and a modifier at once.

## Place in the wiki

This page completes the use of strata begun under [confounding](confounding.md). *Attributable risk* develops the additive scale, *random error and confidence intervals in epidemiology* the standard errors used here, and *systematic reviews and meta-analysis* meets the same question as differences between studies.
