---
id: organic-chemistry/functional-group-chemistry/enols-and-enolates
title: "Enols and enolates"
summary: "Keto-enol tautomerism, acidity next to a carbonyl group, and enolates as carbon nucleophiles in halogenation and alkylation."
prerequisites: [organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition, organic-chemistry/structure-of-organic-molecules/structural-isomerism]
tags: [organic-chemistry, enols, enolates, keto-enol-tautomerism, alpha-carbon, alkylation]
aliases: ["Enoli ed enolati", "Tautomeria cheto-enolica", "Alfa-alogenazione"]
references:
  - title: "Keto-Enol Tautomerism in Passerini and Ugi Adducts"
    author: "Pablo Pertejo, Andrea Sancho-Medina, Tomás Hermosilla, Beatriz González-Saiz, Javier Gómez-Ayuso, Roberto Quesada, Daniel Moreno, Israel Carreira-Barral, María García-Valverde"
    url: "https://doi.org/10.3390/molecules26040919"
    license: "CC-BY-4.0"
    note: "Keto-enol equilibrium of beta-dicarbonyl compounds and the different reactivity of enol and carbonyl forms. The other statements are not in this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The carbon of a carbonyl group is electron-poor, and nucleophiles attack it. The carbon *next* to it behaves in the opposite way: after losing a proton it becomes a nucleophile itself. The same molecule can thus supply both partners of a new carbon–carbon bond. This page explains how the second role arises and how it is used.

The atom bonded to the carbonyl carbon is called the **α carbon**, and its hydrogens are the α hydrogens. The hydrogen of an aldehyde group, on the carbonyl carbon itself, is not an α hydrogen.

## Enols: rare, but present

An **enol** has an OH group on a carbon of a C=C bond. It is a [tautomer](../structure-of-organic-molecules/structural-isomerism.md) of the carbonyl compound:

$$
\mathrm{RCO{-}CH_2R' \rightleftharpoons RC(OH){=}CHR'},\qquad K=\frac{[\text{enol}]}{[\text{keto}]}
$$

For most simple aldehydes and ketones $K$ is very small, often below $10^{-5}$ in water, because C=O together with C–H is a stronger set of bonds than C=C together with O–H. Two features raise the share of enol:

- a second carbonyl group on the same α carbon. In pentane-2,4-dione the C=C bond of the enol is conjugated with the remaining C=O, and an internal hydrogen bond closes a six-membered ring. The enol is often the major form, in a proportion that depends on the solvent;
- aromaticity: phenol is formally an enol, and its keto form would lose the aromatic ring.

Acid and base speed up the exchange without moving the equilibrium. **In acid** the carbonyl oxygen is protonated first, then a weak base removes an α proton and its bonding pair forms C=C. **In base** the α proton goes first, giving the enolate, and oxygen is protonated afterwards.

## Why the α hydrogen is acidic

Removing the α proton gives an **enolate**, with two resonance forms:

$$
\mathrm{RCO{-}\overset{-}{C}H_2 \;\longleftrightarrow\; RC(O^-){=}CH_2}
$$

The second contributes more, since oxygen is the more electronegative atom. In DMSO, propanone has $\mathrm pK_\mathrm a = 26.5$ against about $56$ for methane. For the resonance to work, the C–H bond that breaks must be roughly parallel to the $p$ orbitals of the π system, so that its pair can enter it.

In water or alcohols the usual approximate values are:

| Compound | $\mathrm pK_\mathrm a$, approximate |
|---|---|
| ester, $\mathrm{CH_3COOC_2H_5}$ | 25 |
| ketone, $\mathrm{CH_3COCH_3}$ | 19 |
| aldehyde, $\mathrm{CH_3CHO}$ | 17 |
| β-keto ester, $\mathrm{CH_3COCH_2COOC_2H_5}$ | 11 |
| β-diketone, $\mathrm{CH_3COCH_2COCH_3}$ | 9 |

An ester is less acidic than a ketone because the alkoxy oxygen already donates into C=O, and the anion loses part of this stabilisation.

**Worked example: how much enolate?** For the transfer from a carbonyl compound to ethoxide, whose conjugate acid ethanol has $\mathrm pK_\mathrm a\approx16$ in water,

$$
K = 10^{\,\mathrm pK_\mathrm a(\text{ethanol})-\mathrm pK_\mathrm a(\text{carbonyl})}.
$$

Propanone gives $K\approx10^{-3}$: with equal initial amounts the fraction converted, from $x^2/(1-x)^2=K$, is $x\approx3\%$. Pentane-2,4-dione gives $K\approx10^{7}$ and $x>99.9\%$. The small amount of propanone enolate is still enough for a reaction, because it is formed again as it is used up. To convert a ketone *completely*, one needs a far stronger base. Lithium diisopropylamide (LDA), the lithium salt of an amine with $\mathrm pK_\mathrm a\approx36$ in ether solvents, does so. Against the value of about $26$ that propanone has in DMSO, another solvent that is not acidic, the constant is roughly $10^{10}$. Its two branched groups keep it from adding to C=O.

![Top: an enolate drawn as a carbanion and as an alkoxide with a carbon-carbon double bond; the pair moves from oxygen through the double bond, and the terminal carbon attacks the methyl group of an alkyl halide, which loses the halide ion. Bottom: 2-methylcyclohexanone gives the kinetic enolate, with the double bond to the CH2 side, with a bulky base in the cold, and the thermodynamic enolate, with the double bond to the methyl-bearing carbon, with a weaker base in warm conditions.](../../../figures/organic-chemistry/functional-group-chemistry/enolate-formation-and-two-regioisomers.svg)

## Two different α positions

An unsymmetrical ketone can lose a proton on either side. In 2-methylcyclohexanone:

- the **kinetic enolate** comes from the less hindered $\mathrm{CH_2}$ side, where the proton is reached faster. It predominates with a strong bulky base in slight excess, at low temperature, when proton transfer is not reversible;
- the **thermodynamic enolate** has the more substituted, more stable C=C bond. It predominates when the enolates can equilibrate: weaker base, some free ketone present, higher temperature, longer time.

This is the familiar contrast between rate and equilibrium, controlled here by the choice of base.

## Halogenation

Propanone reacts with bromine at the α carbon:

$$
\mathrm{CH_3COCH_3 + Br_2 \rightarrow CH_3COCH_2Br + HBr}
$$

**In acid** the enol attacks the halogen. Making the enol is slow and its attack on the halogen is fast, so over a wide range

$$
v = k[\text{ketone}][\mathrm{H_3O^+}],
$$

with no dependence on the halogen concentration. Bromine and iodine then react at the *same* rate. This is strong evidence for a common intermediate formed before the halogen takes part. The reaction can be stopped after one halogen, since bromine withdraws electrons and makes the carbonyl oxygen harder to protonate.

**In base** the enolate attacks. Each halogen makes the remaining α hydrogens *more* acidic, so the following steps are faster and all are replaced. In a methyl ketone the $\mathrm{CX_3}$ group formed is then able to leave: hydroxide adds to C=O, $\mathrm{CX_3^-}$ departs and takes a proton. The products are a carboxylate and a trihalomethane. With iodine, the yellow solid that appears is a classical test for methyl ketones.

## Alkylation

An enolate displaces halide from an alkyl halide in an SN2 reaction:

$$
\mathrm{RC(O^-){=}CH_2 + R'X \rightarrow RCO{-}CH_2R' + X^-}
$$

The limits are those of SN2. Methyl, primary, allylic and benzylic halides work; tertiary halides undergo elimination instead. The enolate has two nucleophilic atoms. Oxygen carries more of the charge, but carbon has the larger share of the highest occupied orbital, and attack through carbon gives the stronger C=O bond. With alkyl halides and a lithium enolate, attack at carbon normally prevails. Silyl chlorides and other strongly electrophilic, "hard" reagents favour oxygen.

A complication is multiple alkylation: the product still has α hydrogens and may exchange a proton with the enolate not yet consumed. Forming the enolate completely before adding the halide reduces the problem. β-Keto esters and malonic esters avoid it in another way. They need only an alkoxide, react at the carbon between the two groups, and after hydrolysis of the ester lose $\mathrm{CO_2}$ on heating. The $\mathrm{COOH}$ group in β position to a C=O leaves through a six-membered cyclic transition state, giving an enol that turns into the ketone.

## A check with isotopes

If a ketone is dissolved in $\mathrm{D_2O}$ with a trace of base, its α hydrogens are gradually replaced by deuterium and the others are not. For butan-2-one, $\mathrm{CH_3COCH_2CH_3}$, five of the eight hydrogens exchange, raising the molar mass by about $5\times1.006=5.03\unit{g/mol}$. In the same way, a ketone whose only stereocentre is an α carbon with a hydrogen loses its optical activity: the enolate is flat there, and in an achiral medium the proton returns to both faces equally.

## Common mistakes and limits

- **Removing a β hydrogen.** Only the pair on the α carbon can enter the π system of a simple ketone.
- **Calling enol and enolate resonance forms.** The enol is a neutral isomer of the ketone. The two drawings of the *enolate* are resonance forms of one ion.
- **Using hydroxide to make an enolate quantitatively** from a simple ketone. It gives a small equilibrium amount.
- **Comparing $\mathrm pK_\mathrm a$ values from different solvents.** The order of ethanol and propanone is reversed between water and DMSO.
- **Trusting "carbon attack" always.** Counter-ion, solvent and electrophile can shift the result towards oxygen; enolates in solution are often aggregates.

## Connections

The [polar carbonyl group](carbonyl-group-and-nucleophilic-addition.md) explains both the electrophilic carbon and the acidity beside it, and [tautomerism](../structure-of-organic-molecules/structural-isomerism.md) links the two forms. When the electrophile is another carbonyl compound, the enolate gives the *aldol reaction*; with an ester or a conjugated carbonyl compound, the *Claisen condensation* and the *Michael addition*.
