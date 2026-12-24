---
id: epidemiology-and-public-health/study-designs/randomised-controlled-trials
title: "Randomised controlled trials"
summary: "Experiments in which chance assigns participants to an intervention or a comparison, with concealment, blinding and intention-to-treat analysis."
prerequisites: [epidemiology-and-public-health/study-designs/cohort-studies]
tags: [epidemiology, study-design, randomised-trial, allocation-concealment, blinding, intention-to-treat]
aliases: [studi clinici controllati randomizzati, sperimentazione clinica randomizzata, trial clinico randomizzato]
references:
  - title: "CONSORT 2025 statement: Updated guideline for reporting randomised trials"
    author: "S. Hopewell, A.-W. Chan, G. S. Collins, A. Hróbjartsson, D. Moher, K. F. Schulz, et al."
    url: "https://doi.org/10.1371/journal.pmed.1004587"
    license: "CC-BY-4.0"
    note: "Checklist items 17 to 28: sequence, blocking and stratification, concealment mechanism, blinding, who is analysed in which group, missing data, relative and absolute effects."
  - title: "Understanding the Intention-to-treat Principle in Randomized Controlled Trials"
    author: "C. E. McCoy"
    url: "https://doi.org/10.5811/westjem.2017.8.35985"
    license: "CC-BY-4.0"
    note: "Definitions of intention-to-treat, per-protocol and as-treated analysis; better outcomes of people who adhere, even to placebo."
  - title: "Association Between Risk-of-Bias Assessments and Results of Randomized Trials in Cochrane Reviews: The ROBES Meta-Epidemiologic Study"
    author: "J. Savović, R. M. Turner, D. Mawdsley, H. E. Jones, R. Beynon, J. P. T. Higgins, J. A. C. Sterne"
    url: "https://doi.org/10.1093/aje/kwx344"
    license: "CC-BY-4.0"
    note: "2443 trials in 228 meta-analyses: ratios of odds ratios 0.92 for allocation concealment and 0.87 for blinding; limits of the assessments."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
If doctors choose who receives a treatment, the treated and the untreated differ before the treatment has done anything. One can try to list the differences and correct for them, but the list is never complete. A **randomised controlled trial** takes the choice away from everybody. Something like a coin toss decides who gets the treatment, and a coin knows nothing about age, severity or optimism. It cannot favour anyone, not even in ways nobody has thought of. Everything else in the design of a trial, from sealed envelopes to placebos to rules of analysis, exists to protect what the coin has achieved.

## Definition

In a randomised controlled trial

1. people who meet stated criteria and give informed consent are enrolled;
2. chance assigns each of them to an **intervention** or to a **comparison** (placebo, usual care or another treatment); the groups are called *arms*;
3. the arms are followed in the same way, as in a [cohort study](cohort-studies.md);
4. the outcome, chosen in advance, is compared between the arms *as they were assigned*.

The measures are those of a cohort. If $R_1$ and $R_0$ are the risks in the two arms, the trial reports the [risk ratio](../measures-of-association/risk-ratio-and-rate-ratio.md) $R_1/R_0$ and the risk difference $R_1 - R_0$. Both are needed, because a halved risk means much if the risk was 20 % and little if it was 0.02 %.

## What chance achieves, and what it does not

Suppose a proportion $p$ of the participants has some trait that affects the outcome, and $n$ people go into each arm. Whether a person has the trait has no influence on the coin, so each arm has the trait in proportion $p$ *on average*. In a single trial the proportions scatter around $p$, each with variance $p(1-p)/n$. Their difference has mean zero and, adding the two variances, standard deviation

$$
\text{SD} = \sqrt{\frac{2p(1-p)}{n}} .
$$

For $p = 0.3$ this is 0.145 with 20 people per arm and 0.020 with 1000. The probability that the arms differ by 10 percentage points or more is 60 % with 20 per arm, 33 % with 50, 3.3 % with 200 and about one in a million with 1000 (binomial calculation). Three things follow.

- **The balance covers unknown traits.** Nothing in the argument requires $p$ to be known or measured.
- **It is a balance on average.** Small trials are often visibly unbalanced by bad luck.
- **The remaining imbalance is calculable.** It is random error, and confidence intervals and tests take it into account. *Confounding* in an observational study is not, and does not shrink as $n$ grows.

A significance test of the differences between the arms at the start is therefore pointless. If the randomisation was carried out properly, any differences *are* due to chance. What matters is whether they are large and concern something important for the outcome.

**Forms of randomisation.** *Simple* randomisation is the coin. *Blocked* randomisation keeps the arms equal in number, for example two and two in every four people. *Stratified* randomisation does this separately within groups such as hospitals or grades of severity. *Minimisation* assigns each new person mainly so as to reduce the current imbalance in a few chosen traits.

## Protecting the coin before and after the toss

**Allocation concealment** acts *before* assignment. The person who enrols participants must not be able to foresee the next assignment. If they can, a frail patient may be sent away or asked to return tomorrow when the next slot is "treatment". The sequence is then still random but the arms are no longer comparable. Alternation, dates of birth and lists on a wall fail for this reason. Central allocation by telephone or computer solves the problem, and so do sequentially numbered, opaque, sealed envelopes if they are well managed. Concealment is always possible.

**Blinding** acts *after* assignment. Participants, staff, outcome assessors or data analysts are kept unaware of who receives what. Knowledge of the treatment can change reported symptoms, additional care, drop-out and the judgement of the outcome. Blinding is not always possible, as when surgery is compared with exercise, although the assessor can often still be blinded. It is expected to matter less for an outcome such as death from any cause. "Double blind" has been used for many different combinations of blinded people, so a report should say who was blinded.

**Does it matter in practice?** The ROBES study compared, within 228 meta-analyses, trials judged to be at low risk of bias with the others, 2443 trials in all. Odds ratios were coded so that values below 1 mean benefit. Where concealment was inadequate or unclear they were on average lower by a factor of 0.92 (95 % credible interval 0.86 to 0.98), and where blinding was, by 0.87 (0.80 to 0.93). The first association weakened once the other flaws were taken into account (0.96, interval 0.88 to 1.03), the second hardly changed. Contrary to expectation, the bias was not clearly smaller for deaths than for subjective outcomes. The exaggeration is modest on average, but many real treatment effects are modest too.

## Intention to treat

After randomisation some people never start the treatment, or stop. It is tempting to compare those who actually took it with the controls. The following invented trial shows what happens.

Each arm has 1000 people. In each, 800 are the kind who take a drug given to them, and their risk of the outcome without it is 0.10. The other 200 do not take it, and being more ill or less supported they have a risk of 0.30. In the control arm nobody can tell the two kinds apart. The control arm has $80 + 60 = 140$ events.

**Suppose the drug does nothing.** The drug arm also has $80+60 = 140$ events. Three analyses are possible:

- **Intention to treat**: everyone counts in the arm assigned. $\text{RR} = (140/1000)/(140/1000) = 1.00$, which is correct.
- **Per protocol**: those who did not take the drug are dropped. $\text{RR} = (80/800)/(140/1000) = 0.71$.
- **As treated**: they are moved to the untreated. $\text{RR} = (80/800)/(200/1200) = 0.60$.

A useless drug appears to prevent 29 or 40 % of the events. The comparison has become one between adherent people and a mixture. This is not far-fetched: in placebo-controlled trials, people who took their placebo faithfully have done better than those who did not.

**Suppose the drug cuts the risk of those who take it by 30 %**, from 0.10 to 0.07. The drug arm has $56 + 60 = 116$ events. Intention to treat gives $116/140 = 0.83$, per protocol 0.50 and as treated 0.42.

![Top: bars for the two arms, each with 800 people who take or would take the drug and have a risk of 0.10 without it, and 200 who do not and have a risk of 0.30. Bottom: risk ratios of three analyses. If the drug does nothing, intention to treat gives 1.00, the true value, while per protocol gives 0.71 and as treated 0.60. If the drug cuts the risk of those who take it by 30 percent, intention to treat gives 0.83, per protocol 0.50 and as treated 0.42; the true effect in takers, 0.70, lies between.](../../../figures/epidemiology-and-public-health/study-designs/intention-to-treat.svg)

Intention to treat answers an exact question: what is the effect of *assigning* the treatment, given how people behave? It is diluted, and the dilution can be calculated. People who do not take the drug have the same events in both arms, so only the fraction $\pi$ who take it contribute:

$$
R_1 - R_0 = \pi\,(r_1 - r_0),
$$

where $r_1$ and $r_0$ are the risks of the takers with and without the drug. Here $R_1 - R_0 = 0.116 - 0.140 = -0.024$, and dividing by $\pi = 0.8$ gives $-0.030 = 0.07-0.10$. The true effect in takers is recovered without ever comparing takers with non-takers. This holds if assignment acts only through taking the drug and nobody in the control arm obtains it.

**Checks.** If everyone takes the drug, $\pi = 1$ and the three analyses coincide. If nobody does, $\pi=0$ and the difference is zero, as it must be. In absolute terms the drug arm has 24 fewer events per 1000 people assigned, or one fewer for every 42.

**Missing outcomes** are a separate problem. Intention to treat needs the outcome of everyone randomised. If many are lost, or more in one arm, the balance is damaged just as by exclusions, and filling the gaps by calculation rests on assumptions.

## Limits and common mistakes

- **Trials are not always possible or ethical.** Nobody may be assigned to a harmful exposure, and randomising is justified only while it is truly uncertain which arm is better.
- **Rare and late effects escape.** A trial of 2000 people followed for two years says little about a harm of 1 in 10 000 or one that takes twenty years.
- **"Randomised means representative."** Randomisation makes the arms comparable with *each other*. Whether participants resemble other patients depends on who was enrolled.
- **"Random selection and random assignment are the same."** The first chooses who is studied, the second who is treated.
- **"Concealment is another word for blinding."** One protects the assignment, the other what follows it.
- **"Intention to treat is always the cautious choice."** It pulls the result towards no difference. That is cautious when one hopes to show superiority, but not when a trial aims to show that two treatments are equivalent.
- **Searching for results.** With many outcomes and subgroups some will differ by chance, so registering the protocol in advance is essential.

## Place in the wiki

This page adds chance to the structure of the [cohort study](cohort-studies.md) and gives the strongest answer to the problem of *confounding* described in the [overview of designs](epidemiological-study-designs.md). *Systematic reviews and meta-analysis* combine many trials, and *attributable risk* defines the number needed to treat.
