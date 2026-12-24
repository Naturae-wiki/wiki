---
id: pharmacology/pharmacodynamics/dose-response-relationship
title: "Dose-response curves, potency and efficacy"
summary: "How the graded response to a drug rises sigmoidally with log concentration, with the EC50 measuring potency and the maximal effect measuring efficacy, and how antagonists shift the curve."
prerequisites: [pharmacology/pharmacodynamics/agonists-and-antagonists]
tags: [pharmacology, pharmacodynamics, dose-response, potency, efficacy, schild]
aliases: [curva dose-risposta, relazione dose-risposta, relazione concentrazione-effetto]
references:
  - title: "Receptor antagonist"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Receptor_antagonist"
    license: "CC-BY-SA-4.0"
    note: "Shift of the agonist curve by competitive and non-competitive antagonists; Schild regression and its need for equilibrium."
  - title: "Adenosine Receptor Profiling Reveals an Association between the Presence of Spare Receptors and Cardiovascular Disorders"
    author: "E. Fenouillet, G. Mottola, N. Kipson, F. Paganelli, R. Guieu, J. Ruf"
    url: "https://doi.org/10.3390/ijms20235964"
    license: "CC-BY-4.0"
    note: "EC50 below the dissociation constant as the sign of a receptor reserve; dependence on agonist, receptor density and tissue."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Turn a dimmer switch slowly. For a while nothing seems to happen. Then the light grows quickly, and near the end of the turn it hardly changes any more. A tissue exposed to rising concentrations of a drug often behaves in much the same way. The graph of effect against concentration is the **dose-response curve**, and it is the basic measurement of pharmacology.

It answers two different questions. *How much drug is needed?* That is **potency**. *How large can the effect become?* That is the **maximal effect**, which reflects **efficacy**. Everyday speech mixes the two up.

## The shape of the curve

This page treats **graded** responses: an effect in one tissue or one person that can take any size, such as the force of a muscle strip. Counting how many people in a group respond is a different kind of curve, which belongs to *therapeutic index*.

Many graded responses are described by the **Hill equation**:

$$
E = E_\text{max}\,\frac{[\mathrm A]^n}{[\mathrm A]^n + EC_{50}^{\,n}} .
$$

Here $[\mathrm A]$ is the concentration of the drug and $E_\text{max}$ the largest effect that it produces. Setting $[\mathrm A] = EC_{50}$ gives $E = E_\text{max}/2$: the $EC_{50}$ is the concentration for half of *this drug's own* maximum. The exponent $n$, the **Hill coefficient**, sets the steepness. With $n = 1$ the curve has the form of the occupancy equation in [drug-receptor interactions](drug-receptor-interactions.md).

**Why S-shaped?** Let $u = \ln[\mathrm A]$ and $u_0 = \ln EC_{50}$. Divide above and below by $[\mathrm A]^n = e^{nu}$:

$$
\frac{E}{E_\text{max}} = \frac{1}{1 + e^{-n(u-u_0)}} \equiv s .
$$

This is the logistic function, a symmetrical S on a logarithmic axis. Its slope is $\dd s/\dd u = n\,s(1-s)$, which is greatest at the midpoint, where $s(1-s) = 1/4$. One factor of ten in concentration is $\ln 10 = 2.303$ units of $u$, so the slope there is

$$
\frac{n\ln 10}{4}\,E_\text{max} \approx 0.58\,n\,E_\text{max}\ \text{per decade} .
$$

Solving for $s = 0.1$ and $s = 0.9$ gives $e^{n(u-u_0)} = 1/9$ and $9$. The concentration must therefore rise by the factor $81^{1/n}$ from 10 to 90 % of the maximum: 81-fold for $n=1$, 9-fold for $n=2$, 3-fold for $n=4$.

## Potency is not efficacy

![Left: effect against concentration for three invented drugs. Drug A has an EC50 of 10 nanomoles per litre and a maximum of 100 percent, drug B an EC50 of 1000 and a maximum of 100 percent, drug C an EC50 of 10 and a maximum of 40 percent. Right: Schild plot, the logarithm of the dose ratio minus one against the logarithm of the antagonist concentration. The points for dose ratios 3, 7 and 21 lie on a line of slope 1 that crosses zero at minus 8.30.](../../../figures/pharmacology/pharmacodynamics/potency-efficacy-schild.svg)

In the left panel drugs A and C are equally potent. A and B have equal maxima, but A is a hundred times more potent. C never gives more than 40 %, whatever the concentration.

At 10 nmol/L drug C gives 20 % and drug B only $100\times10/1010 = 1\,\%$. At 10 µmol/L drug B gives 91 % and drug C still 40 %. "Which is stronger?" has no answer until one says whether potency or maximum is meant.

A less potent drug can often be given in larger amount to reach the same effect. Inhaled corticosteroids are an example: those that bind the glucocorticoid receptor less tightly are used in larger amounts. Potency matters when the amount needed becomes impractical, or when the higher concentration also reaches other targets. A low maximum cannot be made good by giving more.

## From occupancy to effect

What do $EC_{50}$ and $E_\text{max}$ have to do with binding? A simple chain gives the answer. It is known as the **operational model**.

**Step 1: binding.** The amount of occupied receptor is $[\mathrm{AR}] = [\mathrm R]_T[\mathrm A]/([\mathrm A]+K_A)$.

**Step 2: transduction.** The machinery behind the receptor also saturates. Let $E_m$ be the most that the tissue can do and $K_E$ the amount of $\mathrm{AR}$ that gives half of it:

$$
E = E_m\,\frac{[\mathrm{AR}]}{[\mathrm{AR}] + K_E} .
$$

**Step 3: combine.** Insert step 1, multiply above and below by $([\mathrm A]+K_A)/K_E$, and write $\tau = [\mathrm R]_T/K_E$:

$$
E = E_m\,\frac{\tau[\mathrm A]}{K_A + (1+\tau)[\mathrm A]} .
$$

**Step 4: read off.** Dividing above and below by $1+\tau$ gives a curve with $n=1$ and

$$
E_\text{max} = E_m\,\frac{\tau}{1+\tau}, \qquad EC_{50} = \frac{K_A}{1+\tau} .
$$

The number $\tau$ contains both the drug (a good activator has a small $K_E$) and the tissue (many receptors, strong amplification).

| $\tau$ | $E_\text{max}/E_m$ | $EC_{50}/K_A$ |
|---|---|---|
| 0.5 | 33 % | 0.67 |
| 1 | 50 % | 0.50 |
| 9.9 | 91 % | 0.092 |
| 99 | 99 % | 0.010 |

**Limits.** For $\tau\ll1$, $EC_{50}\to K_A$ and the maximum is small and proportional to $\tau$: effect follows occupancy. For $\tau\gg1$ the maximum is nearly that of the tissue and $EC_{50}$ lies far below $K_A$, the sign of a receptor reserve.

The table also explains irreversible block. Take away 90 % of the receptors of a tissue with $\tau = 99$, and $\tau$ becomes 9.9. The maximum falls just from 99 to 91 %, while the $EC_{50}$ rises 9.2-fold. In a tissue with $\tau = 1$, losing half of the receptors already lowers the maximum from 50 to 33 %.

## How a competitive antagonist shifts the curve

A [competitive antagonist](agonists-and-antagonists.md) at concentration $[\mathrm B]$ multiplies $K_A$ by $1 + [\mathrm B]/K_B$ and leaves the rest alone. In step 4 the $EC_{50}$ is multiplied by the same factor and $E_\text{max}$ does not change, for any $\tau$. The dose ratio is therefore

$$
r = \frac{EC_{50}\ \text{with B}}{EC_{50}\ \text{without B}} = 1 + \frac{[\mathrm B]}{K_B} ,
$$

independent of the receptor reserve and of the agonist used, as long as it acts at the same receptor. Subtract 1 and take logarithms:

$$
\log_{10}(r-1) = \log_{10}[\mathrm B] - \log_{10}K_B .
$$

Plotted against $\log_{10}[\mathrm B]$ this is a straight line of slope 1, the **Schild plot**. It crosses zero where $r=2$, at $[\mathrm B] = K_B$. The value $-\log_{10}[\mathrm B]$ at that point is called $\mathrm pA_2$. If the slope is 1, it equals $-\log_{10}K_B$. In this way the affinity of an antagonist is found from effects alone, without measuring any binding.

## Worked example

An agonist alone has $EC_{50} = 50$ nmol/L. Its curve is repeated with three concentrations of an antagonist (invented data).

| $[\mathrm B]$ | $EC_{50}$ | $r$ | $\log_{10}(r-1)$ | $\log_{10}[\mathrm B]$ |
|---|---|---|---|---|
| 10 nmol/L | 150 nmol/L | 3 | 0.301 | −8.000 |
| 30 nmol/L | 350 nmol/L | 7 | 0.778 | −7.523 |
| 100 nmol/L | 1050 nmol/L | 21 | 1.301 | −7.000 |

The slope between the outer points is $(1.301-0.301)/1.000 = 1.00$. Each row gives the same constant, for example $K_B = 10/(3-1) = 5$ nmol/L, so $\mathrm pA_2 = -\log_{10}(5\times10^{-9}) = 8.30$.

**Check.** The middle row, not used for the slope, gives $30/6 = 5$ nmol/L too. Real data scatter, and their agreement is a matter of statistics.

A slope clearly different from 1, or a maximum that falls, warns that something else is going on: no equilibrium, removal of a drug by the tissue, more than one receptor, or a block that is not competitive.

## Misconceptions and limits

- *"The more potent drug is the better drug."* Potency says how much is needed. It says nothing by itself about the size of the effect or about safety.
- *"$EC_{50}$ measures affinity."* The two agree only when effect is proportional to occupancy. The same drug can have different $EC_{50}$ values in two tissues.
- *"The Hill coefficient counts binding sites."* It describes steepness. Amplification after binding can change it as well.
- **Dose or concentration?** At the receptor, concentration counts. A curve against *dose* also contains absorption, distribution and elimination, and its midpoint is called $ED_{50}$.
- **Not all curves are S-shaped.** Some effects rise and fall again as the concentration grows, for instance when a second target joins in. The equation should not be extended beyond the measured range.

## Place in the wiki

The curve joins the binding of [drug-receptor interactions](drug-receptor-interactions.md) to the action of [agonists and antagonists](agonists-and-antagonists.md). Comparing the curve for benefit with the curve for harm leads to *therapeutic index*. How the curve moves when a drug is present for a long time is told in *tolerance and receptor desensitisation*.
