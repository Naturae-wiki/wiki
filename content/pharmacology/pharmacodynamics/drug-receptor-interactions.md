---
id: pharmacology/pharmacodynamics/drug-receptor-interactions
title: "Drug-receptor interactions"
summary: "How drugs act by binding reversibly to target proteins, with affinity describing how tightly they bind and the law of mass action linking concentration to receptor occupancy."
prerequisites: [physiology/endocrine-physiology/hormone-signalling]
tags: [pharmacology, pharmacodynamics, receptors, affinity, binding-kinetics]
aliases: [interazione farmaco-recettore, legame farmaco-recettore, occupazione recettoriale]
references:
  - title: "The Target Residence Time of Antihistamines Determines Their Antagonism of the G Protein-Coupled Histamine H1 Receptor"
    author: "R. Bosma, G. Witt, L. A. I. Vaas, I. Josimovic, P. Gribbon, H. F. Vischer, S. Gul, R. Leurs"
    url: "https://doi.org/10.3389/fphar.2017.00667"
    license: "CC-BY-4.0"
    note: "Measured rate constants and affinities of antihistamines at the human H1 receptor at 25 °C; residence time."
  - title: "Adenosine Receptor Profiling Reveals an Association between the Presence of Spare Receptors and Cardiovascular Disorders"
    author: "E. Fenouillet, G. Mottola, N. Kipson, F. Paganelli, R. Guieu, J. Ruf"
    url: "https://doi.org/10.3390/ijms20235964"
    license: "CC-BY-4.0"
    note: "Occupancy theory of Clark, receptor reserve, half-maximal effects at low occupancy in guinea pig atrium."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A drug molecule has no idea where it should go. It drifts through the body, and in most places nothing happens. Only where it meets a protein into which it fits does it stay for a moment, and during that moment it may change what the protein does. Then it leaves and drifts on.

The protein is the **receptor**, a word used here for any target to which a drug binds, including enzymes and ion channels. Think of a car park in a busy town. Cars arrive and leave all the time, yet the share of occupied spaces stays steady. It depends on how many cars are about and on how long each one stays. For drugs, the first is the **concentration**, the second is linked to the **affinity**. This page turns the picture into an equation.

## What holds a drug to its receptor

Most drugs are held by several weak attractions at once: hydrogen bonds, opposite charges, contacts between greasy surfaces. Each is easily broken by the jostling of heat. Together they hold for a time between a fraction of a second and many hours. The binding is **reversible**. A smaller group of drugs forms a covalent bond that hardly ever breaks; for these the theory below does not hold.

The physical laws are those already met for hormones on the page about [hormone signalling](../../physiology/endocrine-physiology/hormone-signalling.md). A drug at a receptor is a stranger using a lock made for one of the body's own molecules.

## Deriving the occupancy equation

Let $\mathrm{L}$ be the free drug (the *ligand*), $\mathrm{R}$ the free receptor and $\mathrm{RL}$ the complex:

$$
\mathrm{R} + \mathrm{L} \rightleftharpoons \mathrm{RL} .
$$

**Step 1: the rates.** Meetings between drug and receptor are proportional to both concentrations, so complexes form at the rate $k_\text{on}[\mathrm R][\mathrm L]$. Each complex falls apart with the same chance per unit time, whatever the others do, so complexes are lost at the rate $k_\text{off}[\mathrm{RL}]$. This is the law of mass action in its kinetic form:

$$
\frac{\dd[\mathrm{RL}]}{\dd t} = k_\text{on}[\mathrm R][\mathrm L] - k_\text{off}[\mathrm{RL}] .
$$

**Step 2: equilibrium.** When gain and loss balance, the derivative is zero, and

$$
\frac{[\mathrm R][\mathrm L]}{[\mathrm{RL}]} = \frac{k_\text{off}}{k_\text{on}} \equiv K_d .
$$

The ratio $K_d$ is the **dissociation constant**. This is the [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md) of thermodynamics, written for the falling apart of the complex.

**Step 3: conservation.** Receptors are either free or occupied. With total $[\mathrm R]_T$, we have $[\mathrm R] = [\mathrm R]_T - [\mathrm{RL}]$. Insert this into step 2:

$$
\big([\mathrm R]_T - [\mathrm{RL}]\big)[\mathrm L] = K_d[\mathrm{RL}]
\quad\Rightarrow\quad
[\mathrm R]_T[\mathrm L] = [\mathrm{RL}]\big(K_d + [\mathrm L]\big) .
$$

**Step 4: the result.** The **occupancy** $\theta$ is the occupied share of all receptors:

$$
\theta = \frac{[\mathrm{RL}]}{[\mathrm R]_T} = \frac{[\mathrm L]}{[\mathrm L] + K_d} .
$$

The number of receptors has dropped out. A tissue with many receptors and one with few have the same *share* occupied at the same free concentration.

## Reading the equation

![Top left: share of occupied receptors against concentration in units of Kd, on a linear axis: it rises steeply, passes 50 percent at one Kd and reaches 91 percent at ten Kd. Top right: the same curve on a logarithmic axis is S-shaped; from 10 to 90 percent the concentration rises 81-fold. Bottom: two antihistamines at 10 nanomoles per litre for three hours. Triprolidine rises to about 55 percent within minutes and falls by half in 2.3 minutes after removal; levocetirizine rises slowly to 58 percent and falls by half in 87 minutes.](../../../figures/pharmacology/pharmacodynamics/receptor-occupancy.svg)

**What $K_d$ means.** Set $[\mathrm L] = K_d$, and $\theta = 1/2$. So $K_d$ is the free concentration at which half of the receptors are occupied. It is a concentration, in mol/L. A *small* $K_d$ means *high* affinity, since little drug is enough. Tables often give $\mathrm pK_d = -\log_{10} K_d$ (in mol/L), which rises with affinity.

**Limits.**

- $[\mathrm L] \ll K_d$: $\theta \approx [\mathrm L]/K_d$. Twice the concentration gives twice the occupancy.
- $[\mathrm L] \gg K_d$: $\theta \to 1$. The receptors are *saturated*, and more drug changes almost nothing here.

| $[\mathrm L]/K_d$ | 0.01 | 0.1 | 1 | 10 | 100 |
|---|---|---|---|---|---|
| $\theta$ | 1.0 % | 9.1 % | 50 % | 90.9 % | 99.0 % |

**A gentle curve.** Solve for the concentration: $[\mathrm L] = K_d\,\theta/(1-\theta)$. For 10 % we need $K_d/9$, for 90 % we need $9K_d$. The ratio is $9 \times 9 = 81$. This is why concentrations are usually plotted on a logarithmic axis.

**Selectivity.** Suppose that a drug has $K_d = 1$ nmol/L at receptor A and 100 nmol/L at receptor B (invented values). At 10 nmol/L it occupies 90.9 % of A and 9.1 % of B. At 1000 nmol/L it occupies 99.9 % of A and 90.9 % of B. The drug has not changed, nor has the ratio of its two $K_d$ values, but the difference in occupancy has all but vanished. In use, selectivity holds only within a window of concentrations.

## Worked example: same affinity, different speed

Equilibrium does not say how fast it is reached. Hold $[\mathrm L]$ constant and divide the rate equation by $[\mathrm R]_T$:

$$
\frac{\dd\theta}{\dd t} = k_\text{on}[\mathrm L]\,(1-\theta) - k_\text{off}\theta
= k_\text{on}[\mathrm L] - \big(k_\text{on}[\mathrm L] + k_\text{off}\big)\theta .
$$

The occupancy approaches its final value exponentially, with the rate constant $k_\text{obs} = k_\text{on}[\mathrm L] + k_\text{off}$. If the drug is then removed, it falls with $k_\text{off}$ alone. The mean life of a complex, $1/k_\text{off}$, is the **residence time**, and the half-life is $\ln 2/k_\text{off}$.

A study of 2017 measured two antihistamines at the human histamine H1 receptor, in a preparation of cells at 25 °C.

| | $k_\text{on}$ (L mol⁻¹ min⁻¹) | $k_\text{off}$ (min⁻¹) | $K_d = k_\text{off}/k_\text{on}$ | half-life of the complex |
|---|---|---|---|---|
| triprolidine | $36\times10^6$ | 0.30 | 8.3 nmol/L | 2.3 min |
| levocetirizine | $1.2\times10^6$ | 0.008 | 6.7 nmol/L | 87 min |

At a free concentration of 10 nmol/L, chosen for the calculation, the final occupancies are $10/(10+8.3) = 55\,\%$ and $10/(10+6.7) = 60\,\%$: nearly equal. The way there is not.

- *Triprolidine:* $k_\text{obs} = 0.36 + 0.30 = 0.66$ min⁻¹, half-way in 1.0 min.
- *Levocetirizine:* $k_\text{obs} = 0.012 + 0.008 = 0.020$ min⁻¹, half-way in 35 min.

One hour after removal, triprolidine has left practically every receptor, while levocetirizine still occupies $e^{-0.008\times60} = 62\,\%$ of those it held.

**Checks.** The unit of $k_\text{off}/k_\text{on}$ is min⁻¹ divided by L mol⁻¹ min⁻¹, that is mol/L. With $[\mathrm L] = 0$ the rate $k_\text{obs}$ becomes $k_\text{off}$, as it must. In the body the comparison is less clean: concentrations change all the time, the temperature is higher, and receptors are replaced.

## Occupancy is not effect

Two drugs can occupy the same share of a receptor with opposite results. One activates it, the other merely keeps the body's own messenger out. How strongly a bound drug activates its receptor is a separate property, *efficacy*, treated in *agonists and antagonists*.

Nor need the effect be proportional to occupancy. In guinea pig atrium, one action of adenosine through its A1 receptor was half-maximal with about 40 % of the receptors occupied, another through the *same* receptor with only about 4 %. The steps after binding can amplify, so that a small share suffices. This is called **receptor reserve**, or spare receptors. The concentration for half the effect, the $EC_{50}$, is then lower than $K_d$, and the two must not be confused.

## When the equation fails

**When the drug is used up.** The $[\mathrm L]$ in the equation is the *free* concentration. If the receptors bind a good part of the drug, the free concentration is lower than the total $[\mathrm L]_T$. Conservation of both partners then gives a quadratic equation:

$$
[\mathrm{RL}] = \frac{S - \sqrt{S^2 - 4[\mathrm R]_T[\mathrm L]_T}}{2}, \qquad S = [\mathrm R]_T + [\mathrm L]_T + K_d .
$$

Take $[\mathrm L]_T = K_d$. With few receptors, $[\mathrm R]_T = 0.1K_d$, the occupancy is 49 %, close to the expected 50 %. With $[\mathrm R]_T = K_d$ it is 38 %, and with $[\mathrm R]_T = 10K_d$ only 9 %. In blood, binding to plasma proteins has a similar consequence: it is the free drug that counts.

**Other assumptions.** The derivation supposes one kind of site, one drug molecule per receptor, sites that do not influence each other, full reversibility, and time enough to reach equilibrium.

## Misconceptions and limits

- *"High affinity means a strong effect."* It means that little drug is needed for binding. A drug that blocks a receptor can have a very high affinity and no activating effect at all.
- *"Doubling the concentration doubles the occupancy."* Only far below $K_d$. From $10K_d$ to $20K_d$ occupancy goes from 91 % to 95 %.
- *"At equilibrium nothing moves."* Molecules bind and leave without pause. Only the numbers are constant.
- *"High affinity means a long stay."* The two antihistamines disprove it: $K_d$ is a ratio of two rates.
- **Limits.** A $K_d$ measured in a test tube depends on temperature, salts and the state of the receptor. It does not translate by itself into a dose, which also depends on absorption, distribution and elimination.

## Place in the wiki

This page makes quantitative the binding introduced in [hormone signalling](../../physiology/endocrine-physiology/hormone-signalling.md) and [receptors and second messengers](../../physiology/cell-physiology/receptors-and-second-messengers.md). The proteins involved are sorted in *drug target families*. The step from binding to effect continues in *agonists and antagonists* and *the dose-response relationship*, and the changes of receptors during long exposure in *tolerance and receptor desensitisation*.
