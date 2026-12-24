---
id: epidemiology-and-public-health/bias-and-causation/selection-bias
title: "Selection bias"
summary: "Systematic error that arises when the way people enter or stay in a study is related to both exposure and outcome."
prerequisites: [epidemiology-and-public-health/study-designs/epidemiological-study-designs]
tags: [epidemiology, bias, selection-bias, berkson-bias, collider, loss-to-follow-up]
aliases: [bias di selezione, distorsione da selezione, errore di selezione]
references:
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, box on bias: selection against information bias, thrombosis and oral contraceptives, response bias; losses to follow-up; internal and external validity."
  - title: "Collider bias undermines our understanding of COVID-19 disease risk and severity"
    author: "G. J. Griffith, T. T. Morris, M. J. Tudball, A. Herbert, G. Mancano, L. Pike, G. C. Sharp, J. Sterne, T. M. Palmer, G. Davey Smith, K. Tilling, L. Zuccolo, N. M. Davies, G. Hemani"
    url: "https://doi.org/10.1038/s41467-020-19478-2"
    license: "CC-BY-4.0"
    note: "Selection as a collider, Berkson's paradox, multiplicative selection leaves the odds ratio unchanged, volunteers, inverse probability weighting and its assumptions."
  - title: "Semiconductor Work, Leukemia, and Cancer Risk: A Systematic Review and Meta-Analysis"
    author: "K. Kim, H. K. Sung, K. Lee, S. K. Park"
    url: "https://doi.org/10.3390/ijerph192214733"
    license: "CC-BY-4.0"
    note: "Healthy worker effect: cancer incidence below that of the general population (0.87) but not below that of other workers (1.00)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Imagine a school that admits children who are either good at mathematics or good at sport. Walk through its corridors and you will find that the sporty children tend to be weaker at mathematics. Nothing in sport harms arithmetic. A child who is bad at both is simply not in the building. The pattern was made at the door.

**Selection bias** is an error of this kind. The people in a study differ systematically from the people the study is about, in a way that involves both the exposure and the outcome, and the association measured inside the study is not the one outside. Every measurement may be correct. The fault lies in who was measured.

## Precise statement

Take a population divided by exposure and disease, with $a$ exposed cases, $b$ exposed non-cases, $c$ unexposed cases and $d$ unexposed non-cases. Its odds ratio is $\text{OR} = ad/(bc)$. Suppose a member of each cell has a probability of entering the study and staying in the analysis:

| | cases | non-cases |
|---|---|---|
| exposed | $s_{11}$ | $s_{10}$ |
| unexposed | $s_{01}$ | $s_{00}$ |

On average the study contains $s_{11}a$, $s_{10}b$, $s_{01}c$ and $s_{00}d$ people, so

$$
\text{OR}_\text{study} = \frac{(s_{11}a)(s_{00}d)}{(s_{10}b)(s_{01}c)} = \text{OR} \times \frac{s_{11}s_{00}}{s_{10}s_{01}} .
$$

The last fraction is the **selection factor**. If it equals 1 the odds ratio is unbiased, however incomplete the study.

**When is it 1?**

- *Selection depends only on the outcome.* Then $s_{11}=s_{01}$ and $s_{10}=s_{00}$, and everything cancels. This is why a *case-control study*, which deliberately takes most cases and few non-cases, can be valid.
- *Selection depends only on the exposure.* Then $s_{11}=s_{10}$ and $s_{01}=s_{00}$, and again it cancels. A cohort may recruit extra exposed people.
- *Selection depends on both, by independent multiplication*, $s_{ij} = \alpha_i\beta_j$. The factor is $\alpha_1\beta_1\alpha_0\beta_0/(\alpha_1\beta_0\alpha_0\beta_1) = 1$.

In all other cases the odds ratio is distorted. Taking part must depend on exposure **and** outcome together, and in a way that is not a simple product.

This tidy result belongs to the odds ratio. The [risk ratio](../measures-of-association/risk-ratio-and-rate-ratio.md) is safe when selection depends on exposure alone, but selection by outcome changes the risks themselves.

## Worked example: an association made at the hospital door

The numbers are invented. In a population of 100 000 people, condition A affects 10 %, condition B affects 10 %, and they are independent. Having A leads to admission with probability $p = 0.2$, having B with probability $q = 0.3$, and anyone may be admitted for another reason with probability $r = 0.02$. The three reasons act independently, so a person stays out only if all fail:

$$
s_{11} = 1 - 0.8\times0.7\times0.98 = 0.451, \quad s_{10} = 1 - 0.8 \times 0.98 = 0.216, \quad s_{01} = 1-0.7\times0.98 = 0.314, \quad s_{00} = 0.02 .
$$

| | population | admitted |
|---|---|---|
| A and B | 1000 | 451 |
| A only | 9000 | 1944 |
| B only | 9000 | 2826 |
| neither | 81 000 | 1620 |

In the population $\text{OR} = (1000 \times 81\,000)/(9000 \times 9000) = 1$. Among admitted people $\text{OR} = (451 \times 1620)/(1944 \times 2826) = 0.13$. A study confined to the hospital would find B in 19 % of people with A and in 64 % of people without A, and might conclude that A protects against B.

![Left: condition A and condition B each have an arrow to admission, and admission has an arrow to the people studied; no arrow joins A and B. Right: in the whole population 10 per cent have condition B both with and without A, odds ratio 1.00; among admitted people 18.8 per cent of those with A have B, against 63.6 per cent of those without A, odds ratio 0.13.](../../../figures/epidemiology-and-public-health/bias-and-causation/berkson-bias.svg)

This is **Berkson's bias**. The reason is that a person in hospital without A must be there for something else, and that is often B.

**It always goes this way in the model.** The sign of the bias is that of $s_{11}s_{00} - s_{10}s_{01}$. With $r' = 1-r$,

$$
\begin{aligned}
s_{11}s_{00} - s_{10}s_{01} &= \{1-(1-p)(1-q)r'\}\,\{1-r'\} - \{1-(1-p)r'\}\,\{1-(1-q)r'\} \\
&= -r'\,[\,1 - (1-p) - (1-q) + (1-p)(1-q)\,] = -(1-r)\,pq .
\end{aligned}
$$

The terms in $r'^2$ cancel between the two products, and the bracket factorises to $pq$. The result is negative whenever both conditions can cause admission and $r<1$.

**Checks.** With the numbers above, $0.4512\times0.02 - 0.216\times0.314 = -0.0588$ and $-0.98\times0.2\times0.3 = -0.0588$. If A does not lead to admission, $p=0$ and the bias vanishes. Other patterns of selection can create a positive association instead.

## Where it happens

**At recruitment.** Volunteers for large health studies are on average better educated, more health-conscious and less often smokers than the population. In case-control studies the usual problem is the **controls**, who should represent the exposure of the population that produced the cases. Suppose there is no true association, 90 % of cases take part whatever their exposure, but only 60 % of exposed controls do, against 80 % of the unexposed. The selection factor is $(0.9\times0.8)/(0.6\times0.9) = 1.33$: an odds ratio of 1.33 out of nothing.

**At diagnosis.** Suppose a doctor recognises deep vein thrombosis in a woman with leg complaints who takes oral contraceptives, but misses it in a woman with the same complaints who does not. Exposed cases then reach the study more often than unexposed ones. Choosing cases and controls who were referred in the same way counters this.

**During follow-up.** People may leave because of what is happening to them. Take risks of 0.20 in the exposed and 0.10 in the unexposed, and suppose that 60 % of exposed cases remain but 90 % of everybody else. The exposed risk observed is $0.12/(0.12+0.72) = 0.143$, and the risk ratio falls from 2 to 1.43.

**Through the comparison group.** Workers compared with the general population look healthy partly because people who are ill are less likely to be employed. This *healthy worker effect* is discussed under *cohort studies*. Some authors class it as confounding.

**During analysis.** Restricting the data to those tested, or to records without gaps, is selection too.

## Preventing and repairing it

Prevention belongs to the design: define the source population first, take cases and controls from it by rules that ignore exposure, and trace those who leave. Reporting how many people dropped out at each stage, and why, lets readers judge the rest.

Repair afterwards needs outside information. If the four probabilities were known, each participant could be counted $1/s_{ij}$ times. In the example, $451.2/0.4512 = 1000$ and $1944/0.216 = 9000$, and the population table returns. This is **inverse probability weighting**. In practice the probabilities must be estimated, and a wrong model gives wrong weights. Nor can it work if some kind of person had no chance of entering.

Without such information one can ask **how strong the selection would have to be**. To explain away an odds ratio of 3 the factor must be 3. With all other probabilities equal, exposed non-cases would have to be included a third as often as everybody else. Sometimes that is hard to believe, and sometimes it is not.

## Common mistakes and limits

- **"The sample is not representative, so the study is biased."** Not necessarily. Selection by exposure alone leaves the internal comparison intact. Whether the result applies to other people, its *external* validity, is a separate question.
- **"A high response rate makes it safe."** Low response creates the opportunity for bias, and high response limits its size. What counts is whether taking part differs between the four cells.
- **"A larger study will fix it."** The factor does not contain the number of people. More data give a more precise wrong answer.
- **"It is a kind of confounding."** In confounding a common *cause* of exposure and outcome mixes its effect with theirs. Here the people are chosen on a common *consequence*. Adjusting for a confounder removes bias, whereas restricting to a common consequence creates it.

## Place in the wiki

This page builds on the [overview of study designs](../study-designs/epidemiological-study-designs.md). *Information bias* covers errors in what is recorded about people who are rightly included, *confounding* the mixing of causes, and *causal diagrams* gives the common consequence its name, a **collider**, and the rules for handling it.
