---
id: organic-chemistry/reaction-mechanisms/radical-halogenation-of-alkanes
title: "Radical halogenation of alkanes"
summary: "The chain mechanism of chlorination and bromination, and why bromine is far more selective than chlorine."
prerequisites: [organic-chemistry/reaction-mechanisms/carbocations-carbanions-and-radicals, physical-chemistry/chemical-kinetics/chain-reactions]
tags: [organic-chemistry, radicals, alkanes, halogenation, chain-reactions, selectivity]
aliases: ["Alogenazione radicalica degli alcani", "Sostituzione radicalica", "Clorurazione e bromurazione degli alcani"]
references:
  - title: "Free-radical halogenation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Free-radical_halogenation"
    license: "CC-BY-SA-4.0"
    note: "Chain steps, order of reactivity of the halogens, relative rates of chlorination 5 : 3.8 : 1 and their dependence on solvent, inhibition by oxygen."
  - title: "Bond dissociation energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bond_dissociation_energy"
    license: "CC-BY-SA-4.0"
    note: "C-H bond dissociation enthalpies of methane, ethane, propane (secondary), 2-methylpropane (tertiary) and propene (allylic)."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of the halogen atoms, H, hydrogen halides, methane and chloromethane."
  - title: "Reactivity-selectivity principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reactivity%E2%80%93selectivity_principle"
    license: "CC-BY-SA-4.0"
    note: "Halogenation of 2-methylbutane as the textbook case, link to the Hammond postulate, many exceptions to the principle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Alkanes have no lone pairs, no π bonds and no strongly polar bonds. Acids, bases and nucleophiles leave them alone. A halogen atom, however, does not need a polar partner. With its odd electron it pulls a whole hydrogen atom out of a C–H bond, and the carbon radical that remains takes a halogen atom from the next molecule of halogen. The net result is a substitution:

$$
\mathrm{R{-}H + X_2 \rightarrow R{-}X + H{-}X}\qquad(\mathrm{X = Cl, Br}).
$$

This page follows the mechanism, and then a question of choice. Most alkanes have several kinds of hydrogen. Chlorine takes them almost as they come; bromine picks out the tertiary one with great precision. The reason lies in the energy of a single step.

## The chain

The mechanism is a [chain reaction](../../physical-chemistry/chemical-kinetics/chain-reactions.md), shown here for methane and chlorine.

**Initiation.** Light, or heat, splits a few halogen molecules:

$$
\mathrm{Cl_2 \xrightarrow{\ light\ } 2\,Cl^\bullet}.
$$

The Cl–Cl bond is the weakest in the mixture ($243\unit{kJ/mol}$, against $439\unit{kJ/mol}$ for a C–H bond of methane). Each atom keeps one electron of the pair, so the arrows would be two fishhooks.

**Propagation.** Two steps follow each other again and again:

$$
\mathrm{Cl^\bullet + CH_4 \rightarrow HCl + {}^\bullet CH_3}\qquad(1)
$$

$$
\mathrm{{}^\bullet CH_3 + Cl_2 \rightarrow CH_3Cl + Cl^\bullet}\qquad(2)
$$

Their sum is the overall equation. The chlorine atom used in (1) returns in (2), so one initiation can produce many molecules of product.

**Termination.** Two radicals meet and join: $\mathrm{2\,Cl^\bullet \rightarrow Cl_2}$, $\mathrm{Cl^\bullet + {}^\bullet CH_3 \rightarrow CH_3Cl}$ or $\mathrm{2\,{}^\bullet CH_3 \rightarrow C_2H_6}$. Radicals are so dilute that this is rare compared with (1) and (2). Traces of ethane in the products of methane are evidence for free methyl radicals. Oxygen, which captures carbon radicals, slows or stops the reaction.

Step (1) does not give a hydrogen atom and $\mathrm{CH_3Cl}$ directly. That alternative, $\mathrm{Cl^\bullet + CH_4 \rightarrow CH_3Cl + H^\bullet}$, would break a bond of $439$ and form one of about $350\unit{kJ/mol}$: it is uphill by some $90\unit{kJ/mol}$, whereas (1) costs only $7$.

## Energies of the propagation steps

The enthalpy of step (1) is the difference between the bond broken and the bond formed:

$$
\Delta_rH_1 = D(\mathrm{R{-}H})-D(\mathrm{H{-}X}),
$$

where $D$ is the bond dissociation enthalpy in $\mathrm{kJ/mol}$. $D(\mathrm{H{-}X})$ follows from enthalpies of formation. For HBr it is $218.0+111.9-(-36.3) = 366.2$; for HCl, HF and HI the same sum gives $431.6$, $570.7$ and $298.3$. With $D(\mathrm{CH_3{-}H}) = 439$:

| X | $\Delta_rH_1$ for methane ($\mathrm{kJ/mol}$) | Behaviour of the halogen |
|---|---|---|
| F | $-132$ | violent, hard to control |
| Cl | $+7$ | fast |
| Br | $+73$ | slow, needs strong light or heat |
| I | $+141$ | practically no reaction |

An endothermic step has an activation energy at least equal to its enthalpy. For iodine a barrier of more than $140\unit{kJ/mol}$ stops the chain.

For chlorine the overall enthalpy, from enthalpies of formation, is $-81.9-92.3+74.6 = -99.6\unit{kJ/mol}$. Step (2) therefore contributes $-99.6-7.4 = -107\unit{kJ/mol}$. Step (1) decides the rate of the chain and the position of attack, and (2) drives it forward.

## Which hydrogen? Chlorine

The weaker the C–H bond, the easier step (1). The values of $D$ are $423\unit{kJ/mol}$ for a primary C–H in ethane, $414$ for the secondary one in propane, $404$ for the tertiary one in 2-methylpropane and $372$ for the allylic one in propene. This is the order of [radical stability](carbocations-carbanions-and-radicals.md).

To compare fairly, divide by the number of hydrogens of each kind. **Relative rates per hydrogen** for chlorination near room temperature are about

$$
\text{primary : secondary : tertiary} = 1 : 3.8 : 5,
$$

with some dependence on the solvent. The amount of a product is then proportional to

$$
\text{(number of equivalent hydrogens)}\times\text{(relative rate per hydrogen)}.
$$

**Worked example: 2-methylbutane.** The hydrogens are six primary (two methyl groups on C2), one tertiary, two secondary, and three primary (C4). The products are $6\times1 = 6$, $1\times5 = 5$, $2\times3.8 = 7.6$ and $3\times1 = 3$, sum $21.6$. The predicted monochlorides are 1-chloro-2-methylbutane 28%, 2-chloro-2-methylbutane 23%, 2-chloro-3-methylbutane 35% and 1-chloro-3-methylbutane 14%. All four form in comparable amounts, and as a synthesis this is nearly useless.

## Which hydrogen? Bromine

For bromination, relative rates commonly quoted at about $400\unit{K}$ are roughly $1:80:1600$. In 2-methylpropane, with nine primary hydrogens and one tertiary, the tertiary share is

$$
\text{chlorination: } \frac{5}{9+5} = 36\%,\qquad \text{bromination: } \frac{1600}{9+1600} = 99.4\%.
$$

In propane, 2-chloropropane is $7.6/(6+7.6) = 56\%$ of the monochlorides and 2-bromopropane $160/166 = 96\%$ of the monobromides. Bromine overcomes the numerical advantage of primary hydrogens, and chlorine does not.

![Top: computed energy during hydrogen transfer to chlorine (left) and bromine (right), dashed for a primary and solid for a tertiary C-H bond. With chlorine the transition states come early and their energies differ little; with bromine they come late, close to the radicals, and differ almost as much as the products. Bottom: products of 2-methylpropane; chlorination gives 36% tertiary and 64% primary, bromination 99.4% tertiary.](../../../figures/organic-chemistry/reaction-mechanisms/hydrogen-abstraction-by-chlorine-and-bromine.svg)

## Why bromine is selective

The difference in bond strength between primary and tertiary C–H is the same for both halogens, $423-404 = 19\unit{kJ/mol}$. What changes is how much of it is felt in the *transition state*.

The simplest curve that joins reactants (energy 0, $x=0$) and products (energy $\Delta H$, $x=1$) over a hill is

$$
E(x) = 4G\,x(1-x) + \Delta H\,x ,
$$

where $x$ measures the progress of the transfer and $G$, in $\mathrm{kJ/mol}$, is the barrier when $\Delta H=0$. The top is where $\dd E/\dd x = 4G(1-2x)+\Delta H = 0$, that is

$$
x^\ddagger = \frac12+\frac{\Delta H}{8G},\qquad
E_\text{a} = E(x^\ddagger) = G\left(1+\frac{\Delta H}{4G}\right)^2,
$$

valid while $|\Delta H|<4G$. Differentiating the barrier gives a neat result:

$$
\frac{\dd E_\text{a}}{\dd\Delta H} = \frac12\left(1+\frac{\Delta H}{4G}\right) = x^\ddagger .
$$

**The fraction of the energy difference felt in the transition state equals the position of the transition state.** This is the [Hammond postulate](carbocations-carbanions-and-radicals.md) with numbers. If the top comes early, the C–H bond is hardly broken, and the stability of the radical hardly matters. If it comes late, the transition state is almost the radical.

Take $G = 15\unit{kJ/mol}$ for both halogens, an illustrative value:

| Step | $\Delta H$ | $x^\ddagger$ | $E_\text{a}$ |
|---|---|---|---|
| Cl, primary | $-8.6$ | $0.43$ | $11.0$ |
| Cl, tertiary | $-27.6$ | $0.27$ | $4.4$ |
| Br, primary | $+56.8$ | $0.97$ | $56.8$ |
| Br, tertiary | $+37.8$ | $0.82$ | $39.9$ |

The barriers differ by $6.6\unit{kJ/mol}$ for chlorine and by $17.0$ for bromine. The rate ratios $e^{\Delta E_\text{a}/RT}$ are about $15$ at $298\unit{K}$ and $165$ at $400\unit{K}$.

**Comparison with experiment.** The model finds the contrast, but not the exact figures. The observed ratio of $5$ corresponds to $RT\ln5 = 4.0\unit{kJ/mol}$, about a fifth of the bond difference. The $1600$ corresponds to $24.5\unit{kJ/mol}$, *more* than $19$. A model with only bond enthalpies cannot give that much. Bond strengths have errors of some $\mathrm{kJ/mol}$, and the pre-exponential factors of the two attacks are not equal.

## Consequences for synthesis

- **Bromination** is a good way to put a functional group on an alkane with one tertiary hydrogen. The bromide can then undergo substitution or elimination.
- **Chlorination** is useful when all hydrogens are equivalent, as in cyclohexane or 2,2-dimethylpropane.
- **Excess alkane** limits further substitution. The product also has C–H bonds, and with much halogen methane is converted in part to $\mathrm{CH_2Cl_2}$, $\mathrm{CHCl_3}$ and $\mathrm{CCl_4}$.
- **Allylic and benzylic positions** react first with bromine atoms. For propene $\Delta_rH_1 = 372-366 = +6\unit{kJ/mol}$ only. The concentration of $\mathrm{Br_2}$ must be kept low, so that addition to the double bond does not compete.
- **Stereochemistry.** A carbon radical is planar or inverts very quickly. When an achiral alkane gives a new stereocentre, as butane does in 2-bromobutane, the product is racemic.

## Common mistakes and limits

- **Forgetting the number of hydrogens.** The rate per hydrogen and the amount of product are different things.
- **Believing that bromine is selective because it is "stronger".** It is *less* reactive, and its transition state comes later.
- **Turning the example into a law.** "Less reactive means more selective" works inside families like this one, but many series do not follow it.
- **Writing ions.** There is no $\mathrm{Cl^-}$ and no carbocation, and the carbon skeleton normally does not rearrange as it may in a cation.
- **Taking the ratios as constants.** They tend toward 1 as the temperature rises, and depend on the solvent.

## Connections

The page combines the kinetics of [chain reactions](../../physical-chemistry/chemical-kinetics/chain-reactions.md) with the stability of [radicals](carbocations-carbanions-and-radicals.md). The bromides obtained are starting materials for the *SN2* and *SN1* reactions and for *elimination reactions*. *Chain-growth polymerisation* uses the same scheme of initiation, propagation and termination, with an alkene in the place of the halogen, and *stratospheric ozone* has chlorine atoms as chain carriers.
