---
id: organic-chemistry/reaction-mechanisms/elimination-reactions
title: "Elimination reactions"
summary: "The E1 and E2 routes to alkenes, anti-periplanar geometry, the Zaitsev and Hofmann products, and the competition with substitution."
prerequisites: [organic-chemistry/reaction-mechanisms/sn1-reaction, organic-chemistry/structure-of-organic-molecules/conformations-of-alkanes]
tags: [organic-chemistry, elimination, e2, e1, alkenes, stereochemistry]
aliases: ["Reazioni di eliminazione", "Beta-eliminazione", "Regola di Zaitsev"]
references:
  - title: "Elimination reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Elimination_reaction"
    license: "CC-BY-SA-4.0"
    note: "E2, E1 and E1cB, anti-periplanar geometry, isotope effects (2 to 6 for E2, 1 to 1.5 for E1), effect of base, temperature and substrate on the competition with substitution."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A nucleophile that meets an alkyl halide has a choice. It can attack the carbon that holds the halogen and replace it. Or it can act as a base, pull a hydrogen from the carbon *next door*, and leave behind a double bond. The second outcome is an **elimination**: two groups, usually H and a leaving group X, are lost from neighbouring atoms and a π bond appears between them.

$$
\mathrm{H{-}C{-}C{-}X + B^- \rightarrow C{=}C + B{-}H + X^-}
$$

The carbon that carries X is called **α**, its neighbours **β**. The reaction is therefore a *β-elimination*. A substrate with no hydrogen on a β carbon, such as bromomethane, cannot react in this way.

As in substitution, the question is the order of events. In **E2** everything happens in one step. In **E1** the leaving group goes first, exactly as in the [SN1 reaction](sn1-reaction.md).

## E2: one step, two bonds broken

A base takes the β hydrogen; the pair of the C–H bond becomes the π bond; the C–X pair leaves with X. Three arrows, one transition state. Two particles take part, so

$$
v = k\,[\mathrm{RX}]\,[\mathrm{B}],
$$

with $k$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$. This is the same form as for SN2, so kinetics alone does not separate the two.

**Evidence that the C–H bond breaks in the slow step.** Replace the β hydrogens by deuterium. A C–D bond has a lower zero-point energy than a C–H bond, and more energy is needed to break it. If the bond is breaking at the transition state, the deuterated compound reacts more slowly. For E2 the ratio $k_\mathrm H/k_\mathrm D$ is commonly between 2 and 6. For E1, where this bond is intact in the slow step, it is only 1 to 1.5.

## The anti-periplanar requirement

The π bond is made of two parallel $p$ orbitals. They develop from the C–H and C–X bonds, so these two bonds should already lie in one plane while the reaction proceeds. Two arrangements satisfy this: H and X on the same side (dihedral angle $0^\circ$, *syn*) or on opposite sides ($180^\circ$, **anti-periplanar**). The second is normally much better. It is staggered, while the first is eclipsed and pays [torsional strain](../structure-of-organic-molecules/conformations-of-alkanes.md). In addition, the electron pair of C–H enters the σ* orbital of C–X from behind, as the nucleophile does in SN2.

![Top: a base removes the hydrogen anti to bromine in 2-bromobutane, the carbon-hydrogen pair becomes the double bond and bromide leaves, giving (E)-but-2-ene. Bottom: Newman projections along carbons 2 and 3. With hydrogen opposite to bromine there are two staggered conformations; the one with methyl groups anti gives (E)-but-2-ene, the one with methyl groups gauche gives (Z)-but-2-ene.](../../../figures/organic-chemistry/reaction-mechanisms/e2-anti-geometry-of-2-bromobutane.svg)

**One stereocentre: a preference.** Carbon 3 of 2-bromobutane has two hydrogens, and either can be anti to bromine. In one conformation the methyl groups are anti and the product is (E)-but-2-ene. In the other they are gauche, and the product is (Z)-but-2-ene. Estimate the ratio by supposing that the two transition states differ by the gauche energy of butane, $3.8\unit{kJ/mol}$. At $298\unit{K}$

$$
\frac{E}{Z} \approx e^{3.8/2.479} = 4.6 .
$$

This is a rough estimate, since the real crowding at the transition state is not that of butane, but it gives the right preference: mostly E.

**Two stereocentres: a certainty.** In 2-bromo-3-methylpentane carbon 3 has a single hydrogen. Only one staggered conformation has it anti to bromine, and it fixes the geometry of 3-methylpent-2-ene:

- (2R,3R) and its enantiomer (2S,3S) give the **E** alkene;
- (2R,3S) and its enantiomer (2S,3R) give the **Z** alkene.

Diastereomers give different products: E2 is *stereospecific*. To find the answer, draw the Newman projection with H and Br at $180^\circ$ and see which groups are on the same side.

**In a six-membered ring.** Rotation is blocked, and in the chair form of cyclohexane two neighbouring groups are anti-periplanar only if both point along the axis of the ring, one up and one down. Take 1-bromo-2-methylcyclohexane. In the *cis* isomer, when bromine is axial, there is an axial hydrogen on C2 as well as on C6, and elimination can give 1-methylcyclohexene. In the *trans* isomer, when bromine is axial the methyl group on C2 is axial too, and no hydrogen of C2 is in position. The base has to take one from C6, and the product of E2 is 3-methylcyclohexene.

## Which alkene? Zaitsev and Hofmann

When there are hydrogens on two different β carbons, two constitutional isomers can form. 2-Bromo-2-methylbutane gives 2-methylbut-2-ene, with three alkyl groups on the double bond, and 2-methylbut-1-ene, with two.

**Zaitsev's rule.** With small bases the more substituted alkene usually prevails. Alkyl groups stabilise a double bond, and the transition state already has part of its character, so it shares part of the stabilisation.

**Counting against the rule.** 2-Bromo-2-methylbutane has two $\mathrm{CH_3}$ groups (6 hydrogens) that lead to the less substituted alkene, and one $\mathrm{CH_2}$ (2 hydrogens) that leads to the other. If all hydrogens were equal, 2-methylbut-2-ene would be only $2/8 = 25\%$ of the product. If in an experiment it is, say, 70%, each $\mathrm{CH_2}$ hydrogen reacts

$$
\frac{70/2}{30/6} = 7
$$

times faster than a methyl hydrogen, an energy difference of $RT\ln7 = 4.8\unit{kJ/mol}$ at $298\unit{K}$.

**Hofmann product.** The less substituted alkene is favoured in two cases. A bulky base, such as *tert*-butoxide, reaches the exposed hydrogens of a methyl group more easily than those inside the chain. And poor, positively charged leaving groups, such as $\mathrm{N(CH_3)_3}$ leaving from a quaternary ammonium ion, delay the breaking of the C–X bond: at the transition state the β carbon has some carbanion character, and the more acidic, less substituted C–H reacts.

## E1: the cation loses a proton

$$
\mathrm{(CH_3)_3C{-}Br \rightarrow (CH_3)_3C^+ + Br^-}\ \text{(slow)},\qquad
\mathrm{(CH_3)_3C^+ + H_2O \rightarrow (CH_3)_2C{=}CH_2 + H_3O^+}\ \text{(fast)}
$$

The rate is that of ionisation, $v = k_1[\mathrm{RX}]$, the same slow step as in SN1. The solvent or any weak base takes the proton. The consequences follow from the cation.

- There is no anti-periplanar requirement toward X, which has already gone. The C–H bond only has to be parallel to the empty $p$ orbital.
- The product usually follows Zaitsev's rule.
- Rearrangements can occur before the loss of the proton.
- E1 is accompanied by SN1. Since both start from one cation, their ratio does not depend on how fast it formed, and changing the leaving group should change it little.

A third variant, **E1cB**, reverses the order: the proton leaves first and gives a carbanion, which then expels X. It needs an acidic hydrogen, for example next to a carbonyl group, and a poor leaving group.

## Substitution or elimination?

| Substrate | Weak base, good nucleophile ($\mathrm{I^-}$, $\mathrm{N_3^-}$) | Strong, small base ($\mathrm{OH^-}$, $\mathrm{C_2H_5O^-}$) | Strong, bulky base (*tert*-butoxide) | Water or alcohol alone |
|---|---|---|---|---|
| primary | SN2 | mostly SN2 | mostly E2 | very slow |
| secondary | SN2 | mostly E2 | E2 | SN1 and E1, slow |
| tertiary | SN1 and E1 | E2 | E2 | SN1 and E1 |

The table is a guide; branching at the β carbon of a primary halide, for instance, shifts it toward E2. The logic is simple. A nucleophile must reach a carbon, a base only a hydrogen on the surface of the molecule. Crowding around the α carbon therefore harms substitution far more than elimination.

**Temperature.** Heating favours elimination. The elimination above turns two particles into three, substitution two into two, and the looser transition state has the higher entropy of activation, often together with a higher enthalpy of activation.

*Worked example.* At $298\unit{K}$ let a substrate give substitution and elimination at equal rates, and let the enthalpy of activation of elimination be higher by $12\unit{kJ/mol}$ (an assumed value). The entropy terms do not depend on temperature and cancel when two temperatures are compared:

$$
\frac{(k_\mathrm E/k_\mathrm S)_{348}}{(k_\mathrm E/k_\mathrm S)_{298}} = \exp\!\left[-\frac{12000}{8.314}\left(\frac1{348.15}-\frac1{298.15}\right)\right] = 2.0 .
$$

The share of alkene rises from 50% to 67%. Both reactions become faster; elimination simply gains more.

## Checks

*Atoms and charges:* in the E1 equations four carbons, nine hydrogens and bromine appear on both sides of the first step, and the total charge is zero; in the second it is $+1$ on both sides. *Limits:* if the base concentration tends to zero, the E2 rate vanishes, while E1 stays at $k_1[\mathrm{RX}]$. A plot of the observed first-order constant against $[\mathrm B]$ is thus a straight line with slope $k$ and an intercept due to the unimolecular paths.

## Common mistakes

- **Removing the hydrogen from the α carbon.** The double bond needs one group from each of two neighbouring carbons.
- **Applying Zaitsev's rule before geometry.** In the *trans* ring compound above the more substituted alkene is not accessible by anti E2.
- **Reading the numbers as steps.** E1 has two steps, E2 one; the numbers are molecularities.
- **Taking a strong nucleophile for a strong base.** Iodide is the first and not the second.
- **Expecting a single product.** Mixtures are the normal result, and the table indicates only the main path.
- **Calling *syn* elimination impossible.** It occurs where a rigid skeleton prevents the anti arrangement, and in some reactions that go through a ring-shaped transition state on heating.

## Connections

The page applies the [conformations of alkanes](../structure-of-organic-molecules/conformations-of-alkanes.md) to reactivity, and adds the competitor missing from the [SN1](sn1-reaction.md) and [SN2](sn2-reaction.md) pages. Read backwards, the E1 mechanism is the acid-catalysed hydration described in *electrophilic addition to alkenes*. The dehydration of *alcohols and phenols* is an elimination in acid, and the last step of many *aldol reactions* follows the E1cB path.
