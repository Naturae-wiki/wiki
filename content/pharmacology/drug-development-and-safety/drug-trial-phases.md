---
id: pharmacology/drug-development-and-safety/drug-trial-phases
title: "Phases of clinical drug trials"
summary: "The sequence from first-in-human phase 1 studies of safety and pharmacokinetics, through phase 2 and randomised controlled phase 3 trials of efficacy, to regulatory approval and phase 4 follow-up."
prerequisites: [pharmacology/drug-development-and-safety/drug-discovery-and-preclinical-testing, experimental-methods/statistics-for-physics/hypothesis-testing]
tags: [pharmacology, clinical-trials, trial-phases, sample-size, statistical-power, drug-safety]
aliases: [fasi della sperimentazione clinica, studi clinici di fase 1-4, sperimentazione clinica dei farmaci]
references:
  - title: "Reviewing the role of healthy volunteer studies in drug development"
    author: "J. J. Karakunnel, N. Bui, L. Palaniappan, K. T. Schmidt, K. W. Mahaffey, B. Morrison, W. D. Figg, S. Kummar"
    url: "https://doi.org/10.1186/s12967-018-1710-5"
    license: "CC-BY-4.0"
    note: "Aims of phases 1 to 4, size of phase 1, 3 + 3 rule, starting level, TGN1412 and BIA 10-2474, adverse events in 11 028 volunteer participations."
  - title: "Phases of clinical research"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Phases_of_clinical_research"
    license: "CC-BY-SA-4.0"
    note: "Usual numbers of participants, phase 0, adaptive and combined designs."
  - title: "Post-marketing withdrawal of 462 medicinal products because of adverse drug reactions: a systematic review of the world literature"
    author: "I. J. Onakpoya, C. J. Heneghan, J. K. Aronson"
    url: "https://doi.org/10.1186/s12916-016-0553-2"
    license: "CC-BY-4.0"
    note: "Basis of marketing authorisation, benefit-to-harm balance; regulatory options after approval; withdrawals between 1953 and 2013."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Nobody learns to swim by being dropped in the middle of a lake. One starts at the shallow end, with somebody watching, and goes deeper only if the last step went well. A new drug enters the human population in the same manner. A few people receive it first, under close observation. Then come a few hundred, then thousands, and finally anyone for whom it is prescribed.

These steps are the **phases** of clinical trials. Each has its own question, and the number of participants follows from the question. That link between question and number is the main subject of this page.

## Four phases, four questions

| Phase | Main question | Who takes part | Usual number |
|---|---|---|---|
| **1** | What does the body do to the drug, and how much is tolerated? | often healthy volunteers | 20 to 100 |
| **2** | Does it seem to work in people with the disease, and at which dose? | patients | 100 to 300 |
| **3** | Is it better than the comparison, and do benefits outweigh harms? | patients, in many centres | 300 to 3000 or more |
| **4** | What happens in ordinary use? | people treated after approval | open |

The numbers are habits, not rules, and sources differ. A trial for a rare disease may be far smaller. Some programmes begin with an optional **phase 0**, in which about 10 to 15 people receive amounts too small to have an effect, only to see how the body handles the substance.

## Phase 1: climbing with care

The [preclinical studies](drug-discovery-and-preclinical-testing.md) supply a starting level, chosen well below the one that caused no harm in animals. Small groups then receive increasing amounts, and concentrations in the blood are followed over time. Drugs that damage DNA, as many cancer drugs do, are normally tested in people with the disease and not in healthy volunteers.

A traditional scheme in cancer trials is the **3 + 3 rule**. Three people receive a dose level. If none has a serious, predefined toxicity, the next three go one level higher. If one has it, three more are treated at the same level, and the climb continues only if none of these is affected. With two or more affected, it stops. If $p$ is the true probability of toxicity at a level, the chance of climbing past it is

$$
P_\text{up} = (1-p)^3 + 3p(1-p)^2\,(1-p)^3 .
$$

The first term is "none of three", the second "exactly one of three, then none of three". For $p = 0.1$ this gives $0.91$, for $p = 0.3$ it gives $0.49$ and for $p = 0.5$ it gives $0.17$. The rule brakes in the right direction, but six people cannot measure a risk precisely: a level that harms half of the people is still passed about once in six times. Some later designs start with one person per level, so that fewer people receive amounts too low to matter.

Serious events are uncommon in volunteers. In a pooled analysis of one company's phase 1 studies, 34 serious adverse events were recorded in 11 028 participations by 4620 volunteers (0.31 %), with no deaths; 11 of the 34 were attributed to the drug. Uncommon is not absent. In London in 2006 all six people given the antibody TGN1412 rapidly developed a severe release of cytokines and needed intensive care; all survived. In Rennes in 2016 a volunteer died in a trial of BIA 10-2474. The first case led to European guidance, revised after the second. It asks that the starting level be based on the smallest expected *biological effect* or on the pharmacologically active range, and not only on the absence of harm in animals.

## Phases 2 and 3: from promise to proof

**Phase 2** looks for a sign of benefit and for a suitable dose. It often measures something that responds quickly, such as a laboratory value or the size of a tumour.

**Phase 3** compares the drug with a placebo or with the current treatment, normally in a *randomised controlled trial*, and as far as possible with an outcome that matters to patients. The comparison is needed because people also improve without the drug.

How many people are necessary? Let the outcome, say a relapse, occur with probability $p_0$ in the control arm and $p_1$ in the drug arm, with $n$ people in each. The observed proportions have variances $p_0(1-p_0)/n$ and $p_1(1-p_1)/n$. The arms are independent, so the variances add, and the difference has the standard error

$$
\text{SE} = \sqrt{\frac{V}{n}}, \qquad V = p_0(1-p_0) + p_1(1-p_1).
$$

By the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) the observed difference is nearly normal around the true one, $\delta = p_0 - p_1$.

1. The trial counts as positive if the difference exceeds $1.96\,\text{SE}$. A useless drug passes this limit in 5 % of trials, half of them in its favour.
2. If the true difference is $\delta$, the chance of passing is the **power**, $\Phi(\delta/\text{SE} - 1.96)$, where $\Phi$ is the standard normal distribution function. The tiny chance of passing in the wrong direction is neglected.
3. For a power of 80 % the bracket must equal $0.84$, because $\Phi(0.84) = 0.80$. So $\delta = (1.96 + 0.84)\,\text{SE}$.
4. Squaring and inserting $\text{SE}^2 = V/n$ gives

$$
n = \frac{(1.96 + 0.84)^2\,V}{\delta^2} \approx \frac{7.85\,V}{\delta^2} \quad\text{per arm}.
$$

(The factor is 7.85 with unrounded limits, 7.84 with the rounded ones.)

## Worked example

A drug is expected to lower the risk of relapse from 20 % to 15 %. Then $V = 0.2 \times 0.8 + 0.15 \times 0.85 = 0.2875$ and

$$
n = \frac{7.85 \times 0.2875}{0.05^2} \approx 903 \ \text{per arm}, \quad 1806 \ \text{in all}.
$$

If it lowered the risk to 10 %, $V = 0.25$ and $n = 7.85 \times 0.25/0.10^2 = 196.3$, rounded up to 197 per arm. Halving the difference that must be detected raises the number 4.6 times: fourfold through $\delta^2$, and the rest because $V$ is larger. This is why phase 3 is large: useful effects are often modest. With 100 people per arm the power for the smaller effect is only 15 %, so a "negative" small trial says little.

Now take harm. If a reaction strikes a fraction $r$ of those treated, the chance of seeing at least one case among $n$ is $1-(1-r)^n$. The 903 people on the drug reveal a reaction of 1 in 1000 with probability 59 %, and one of 1 in 10 000 with probability 9 %.

![Probability against the number of people receiving the drug, from 10 to 100 000 on a logarithmic axis. Two blue curves give the power to show a benefit: for a fall in risk from 20 to 10 percent it reaches 0.8 at about 200 people, for a fall from 20 to 15 percent at 903. Two red curves give the chance of seeing at least one case of a harm: one of 1 in 1000 is likely to be seen with about 3000 people, one of 1 in 10 000 only with about 30 000. Bars above show the usual size of phases 1, 2 and 3 and the much larger use after approval.](../../../figures/pharmacology/drug-development-and-safety/trial-size-power.svg)

And if *no* case is seen? The largest $r$ still compatible with that at the 95 % level satisfies $(1-r)^n = 0.05$. Since $\ln(1-r)\approx -r$ for small $r$, this gives $r \approx 3.0/n$, the **rule of three**. After 903 people without a case the risk may still be as high as 1 in 301.

**Checks.** As $\delta \to 0$, $n \to \infty$: no trial can prove a difference of zero. For $n = 0$ the chance of seeing a harm is $0$, and for $n\to\infty$ it tends to $1$. Every quantity in the formula for $n$ is a pure number, as it must be for a count.

## Approval and phase 4

The results go to a **regulator**, who authorises marketing when the evidence shows a favourable balance of benefit and harm for a stated use. This is a judgement about groups and about a purpose. A serious risk may be acceptable in a fatal disease and not in a mild one.

Approval comes at a moment when a few thousand people at most have usually been studied. **Phase 4** covers the studies that follow, in wider and more varied groups and for longer. If new harms appear, warnings can be added, use can be restricted, or the drug can be withdrawn. How such harms are found is the subject of *Pharmacovigilance*.

## How many get through

One count of programmes from 2006 to 2015 puts the chance of passing phase 1 at 63.2 %, of passing phase 2 at 30.7 %, and of going from phase 3 to approval at 49.6 %. Together,

$$
0.632 \times 0.307 \times 0.496 = 0.096,
$$

about one in ten. In these numbers phase 2 is the narrowest gate, which fits its role as the first real test of the idea in patients. Such figures depend strongly on the disease, the period and the way of counting. Wong and colleagues (2019), who quote this count, followed the programmes of 2000 to 2015 with another method. They found 66.4 %, 58.3 % and 59.0 % for the three steps, and 13.8 % from phase 1 to approval. The last figure was counted directly along whole development paths, so it is not the product of the three.

The gates also change what a positive result means. Suppose 100 drugs enter phase 3 and 30 truly work. With 80 % power, 24 of them succeed. Of the 70 useless ones, 2.5 % seem better by chance, or 1.75. About 93 % of the winners are real. If only 10 of the 100 worked, there would be 8 true and 2.25 false winners, and the share would fall to 78 %. A weak phase 2 therefore damages the meaning of phase 3.

## Common mistakes and limits

- **"Phase 1 shows whether the drug works."** Healthy volunteers do not have the disease, and the groups are too small.
- **"Not significant means no effect."** It may mean too few people.
- **"Significant means important."** With enough people a trivial difference passes the test. The size of the effect must be read too.
- **"Approved means safe."** It means that known benefits were judged to outweigh known harms.
- **"The phases are separate boxes."** Many programmes combine phases, and *adaptive* trials change arms or numbers by rules fixed in advance.
- **Limits of the calculation.** The formula assumes equal arms, a yes-or-no outcome, no drop-outs and a guess for $p_0$ and $p_1$. Real plans add people for losses.

## Place in the wiki

The page continues [Drug discovery and preclinical testing](drug-discovery-and-preclinical-testing.md) and applies *Hypothesis testing* to medicine. *Randomised controlled trials* explains randomisation, blinding and analysis. *Adverse drug reactions* describes the harms, and *Pharmacovigilance* the search for those that trials miss.
