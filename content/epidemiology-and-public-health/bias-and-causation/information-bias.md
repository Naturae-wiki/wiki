---
id: epidemiology-and-public-health/bias-and-causation/information-bias
title: "Information bias"
summary: "Systematic error from measuring exposure or outcome inaccurately, including recall bias and differential or non-differential misclassification."
prerequisites: [epidemiology-and-public-health/study-designs/epidemiological-study-designs]
tags: [epidemiology, bias, information-bias, misclassification, recall-bias, measurement-error]
aliases: [bias di informazione, distorsione da informazione, errore di classificazione]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, Box 3 and items 8 and 9: definition of information bias, detection or medical surveillance bias, recall and interviewer bias, comparable measurement, blinding."
  - title: "Bias due to differential and non-differential disease- and exposure misclassification in studies of vaccine effectiveness"
    author: "T. De Smedt, E. Merrall, D. Macina, S. Perez-Vilar, N. Andrews, K. Bollaerts"
    url: "https://doi.org/10.1371/journal.pone.0199180"
    license: "CC0-1.0"
    note: "Formulas for non-differential errors; no bias in the ratio if disease specificity is 1; differential errors bias in either direction; correction needs validation data."
  - title: "Effects of Non-Differential Exposure Misclassification on False Conclusions in Hypothesis-Generating Studies"
    author: "I. Burstyn, Y. Yang, A. R. Schnatter"
    url: "https://doi.org/10.3390/ijerph111010951"
    license: "CC-BY-4.0"
    note: "Power falls from about 90 to 36 % with sensitivity 0.5 and specificity 0.9; attenuation holds only on average, false positives do not disappear."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Ask a parent whose child was born with a malformation which medicines were taken during the pregnancy, and they may have gone over those months again and again. Ask the parent of a healthy child, and the answer may be a shrug. Both are honest. Yet if the two sets of answers are compared, medicines will seem commoner in the first group even if they were not. **Information bias** is systematic error of this kind. The right people are in the study, but what is recorded about them is wrong, and wrong in a way that shifts the result.

## Definitions

When exposure and outcome are recorded in categories, an error puts a person in the wrong one. This is **misclassification**. Its size is described as for a diagnostic test, by [sensitivity and specificity](../diagnostic-tests-and-screening/sensitivity-and-specificity.md):

- the **sensitivity** $\text{Se}$ is the proportion of truly exposed people recorded as exposed;
- the **specificity** $\text{Sp}$ is the proportion of truly unexposed people recorded as unexposed.

What matters most is whether the errors are the same in the groups being compared.

- Misclassification of exposure is **non-differential** if $\text{Se}$ and $\text{Sp}$ are the same in people with and without the disease, and **differential** if they are not.
- Misclassification of the outcome is non-differential if it is the same in exposed and unexposed people.

## From true to recorded

Let $p$ be the true proportion exposed in a group. The people recorded as exposed are the truly exposed who are recognised and the unexposed who are mistaken for them:

$$
p' = \text{Se}\,p + (1-\text{Sp})(1-p) = (1-\text{Sp}) + (\text{Se}+\text{Sp}-1)\,p .
$$

This is a straight line in $p$. Perfect recording gives $p' = p$. Otherwise the line starts at $1-\text{Sp}$ instead of 0 and has a slope $J = \text{Se}+\text{Sp}-1$ smaller than 1. If $J = 0$ the record is no better than a coin and all groups look alike.

**Same errors in both groups.** Two groups with true proportions $p_1$ and $p_0$ lie on the same line, so

$$
p_1' - p_0' = J\,(p_1-p_0) .
$$

The difference shrinks by the factor $J$. The odds ratio also moves towards 1. To see it, write the recorded odds as a function of the true odds $x = p/(1-p)$, dividing numerator and denominator of $p'/(1-p')$ by $1-p$:

$$
g(x) = \frac{\text{Se}\,x + (1-\text{Sp})}{(1-\text{Se})\,x + \text{Sp}}, \qquad
\frac{g(x)}{x} = \frac{\text{Se} + (1-\text{Sp})/x}{(1-\text{Se})\,x+\text{Sp}} .
$$

As $x$ grows, the numerator of $g(x)/x$ falls or stays the same and the denominator rises or stays the same, so $g(x)/x$ cannot increase. If $x_1 > x_0$ it follows that $g(x_1)/g(x_0) \le x_1/x_0$: the recorded odds ratio is no larger than the true one. For $J>0$ the recorded proportion rises with the true one, so the recorded odds ratio also stays above 1. The effect is weakened but not reversed.

## Worked example 1: the same errors in cases and controls

All numbers in the examples are invented. In a case-control study 50 % of cases and 25 % of controls were truly exposed, so $\text{OR} = (0.5/0.5)/(0.25/0.75) = 3$. Exposure is recorded with $\text{Se}=0.8$ and $\text{Sp}=0.9$ in both groups. Then

$$
p_1' = 0.1 + 0.7\times0.5 = 0.45, \qquad p_0' = 0.1+0.7\times 0.25 = 0.275,
$$

$$
\text{OR}' = \frac{0.45/0.55}{0.275/0.725} = 2.16 .
$$

A record that is right for 80 to 90 % of people has removed a good part of a strong association.

**Repairing it.** If $\text{Se}$ and $\text{Sp}$ are known, the line can be read backwards:

$$
p = \frac{p' - (1-\text{Sp})}{\text{Se}+\text{Sp}-1}, \qquad \frac{0.45-0.1}{0.7} = 0.5, \quad \frac{0.275-0.1}{0.7} = 0.25 ,
$$

and the odds ratio of 3 returns. In practice the two values come from a **validation study**, in which a sample is measured with a better method, and their own uncertainty enters the result.

## Worked example 2: cases who remember better

Now let exposure be unrelated to the disease: 25 % in both groups. Specificity is 0.95 throughout, but cases report a true exposure with $\text{Se}=0.95$ and controls with $\text{Se} = 0.75$. The recorded proportions are $0.95\times0.25+0.05\times0.75 = 0.275$ and $0.75\times0.25 + 0.05\times0.75 = 0.225$, and

$$
\text{OR}' = \frac{0.275/0.725}{0.225/0.775} = 1.31 .
$$

An association has appeared out of nothing. The two groups no longer lie on one line, and the vertical gap between the lines is read as an effect.

![Two graphs of the recorded against the true proportion exposed, with a dashed diagonal for a perfect record. Left, the same errors in both groups: one line, flatter than the diagonal; controls at 0.25 are recorded as 0.275 and cases at 0.50 as 0.450, and the odds ratio falls from 3.00 to 2.16. Right, cases remember better: two lines, the one for cases above that for controls; at the same true proportion of 0.25 cases are recorded as 0.275 and controls as 0.225, and the odds ratio rises from 1.00 to 1.31.](../../../figures/epidemiology-and-public-health/bias-and-causation/misclassification-of-exposure.svg)

This is **recall bias**. Differential errors can push the result in either direction, so without knowing the errors one cannot say which side the truth lies on.

## When the outcome is misclassified

The same line applies to risks. In a cohort with true risks of 2 % and 1 % the [risk ratio](../measures-of-association/risk-ratio-and-rate-ratio.md) is 2. Suppose the disease is recorded with $\text{Se}=0.8$ and $\text{Sp}=0.98$ in both groups. The recorded risks are

$$
0.8\times0.02+0.02\times0.98 = 0.0356, \qquad 0.8\times 0.01+0.02\times0.99 = 0.0278,
$$

and their ratio is 1.28. A specificity of 98 % sounds excellent, yet more than half of the recorded cases are false, because healthy people are so many.

If instead $\text{Sp}=1$, the constant term vanishes and $R' = \text{Se}\,R$ in each group. The risk ratio is then *exactly* right for any sensitivity: missing half the cases, at random, changes the risks but not their ratio. The risk difference is still halved. For a rare disease it is therefore often better to use a strict definition that misses cases than a loose one that admits false ones.

## Where the errors come from

- **Recall bias**: cases remember or report the past more, or less, completely than controls.
- **Interviewer bias**: someone who knows who is a case, or which answer is hoped for, probes harder.
- **Detection or surveillance bias**: one group is examined more often. A medicine that causes stomach discomfort leads to more gastroscopies, and so to more ulcers *found*, even if it causes none.
- **Instruments and laboratories**: samples of cases and controls analysed at different times or by different staff.

Prevention is worth more than repair. Useful measures are records written before the outcome occurred, the same questions and tests for everybody, observers who are blinded to the other variable, and controls whose situation makes their recall comparable.

## Common mistakes and limits

**"Non-differential error always weakens the association, so the truth must be even stronger."** The result above is about averages, two categories, and errors in exposure and outcome that are independent of each other. Each condition matters.

*A single study is not an average.* Chance can carry its result in any direction, and poor measurement leaves room for that. In one calculation, for 1500 cases and 1500 controls and a true odds ratio of 1.3, recording with $\text{Se}=0.5$ and $\text{Sp}=0.9$ cut the probability of detecting the association from about 90 % to 36 %. With fewer true findings, false ones make up a larger share of the "significant" results.

*With three categories the middle one can move away from 1.* Suppose controls are 60 unexposed, 20 with low and 20 with high exposure, and cases 60, 20 and 80, so that the odds ratios against no exposure are 1 for low and 4 for high. If 20 % of the highly exposed are recorded as low in both groups, the low group becomes 36 cases and 24 controls, with an odds ratio of $(36/60)/(24/60) = 1.5$. A harmless low exposure now seems harmful, and a threshold looks like a gradual dose-response.

**"A larger study will average the errors out."** $\text{Se}$ and $\text{Sp}$ do not depend on the size of the study. The estimate becomes a more precise version of the wrong value.

**"Only exposure and outcome matter."** If a confounder is misclassified, adjusting for it usually removes only part of the *confounding*.

**"Information bias and selection bias are the same thing."** *Selection bias* concerns who is in the table, information bias in which cell they are put.

## Place in the wiki

This page belongs with the weaknesses listed in the [overview of study designs](../study-designs/epidemiological-study-designs.md). Recall is a particular concern in *case-control studies*, blinding is developed under *randomised controlled trials*, and false positives in rare conditions return under *predictive values*.
