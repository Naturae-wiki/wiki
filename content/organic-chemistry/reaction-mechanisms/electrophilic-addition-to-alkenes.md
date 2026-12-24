---
id: organic-chemistry/reaction-mechanisms/electrophilic-addition-to-alkenes
title: "Electrophilic addition to alkenes"
summary: "Addition of hydrogen halides, water and halogens to the double bond, Markovnikov's rule explained by carbocation stability, and anti addition of bromine."
prerequisites: [organic-chemistry/reaction-mechanisms/carbocations-carbanions-and-radicals, organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers]
tags: [organic-chemistry, electrophilic-addition, alkenes, markovnikov-rule, bromonium-ion, stereochemistry]
aliases: ["Addizione elettrofila agli alcheni", "Regola di Markovnikov", "Ione bromonio"]
references:
  - title: "Halogen addition reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Halogen_addition_reaction"
    license: "CC-BY-SA-4.0"
    note: "Bridged bromonium ion, attack from the opposite side, anti addition (Roberts and Kimball, 1937), open cations with phenyl-type substituents."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies and Gibbs energies of formation and entropies of ethene, water, ethanol, hydrogen chloride and chloroethane as gases."
  - title: "Chemistry 2e, Hydrocarbons"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68846/index.cnxml"
    license: "CC-BY-4.0"
    note: "In an addition the pi bond is replaced by two sigma bonds and carbon goes from sp2 to sp3."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shake a little orange bromine solution with an alkane in the dark and the colour stays. Use an alkene and it disappears almost at once. The double bond has swallowed the bromine: each of its two carbons now holds one bromine atom. Reactions of this kind, in which the π bond is replaced by two new σ bonds and nothing is lost, are called **additions**.

$$
\mathrm{C{=}C + X{-}Y \rightarrow X{-}C{-}C{-}Y}
$$

The π electrons lie above and below the plane of the molecule, held less tightly than those of a σ bond. An alkene is therefore a nucleophile, and the reagents it meets here are electrophiles: hydrogen halides, acids in water, halogens. The questions of interest are *which* carbon receives which atom, and on *which face*. Both are answered by the intermediate.

## Why the reaction is downhill

For ethene and hydrogen chloride in the gas phase, enthalpies of formation at $298\unit{K}$ give

$$
\mathrm{C_2H_4 + HCl \rightarrow C_2H_5Cl},\qquad
\Delta_rH^\circ = -112.2-(52.4-92.3) = -72.3\unit{kJ/mol}.
$$

A π bond and an H–Cl bond are broken, and a C–H and a C–Cl bond are formed; the two new bonds are together stronger. The entropy is unfavourable, since two molecules become one. At moderate temperature the enthalpy prevails.

## Hydrogen halides: two steps

**Step 1 (slow).** The π pair takes the hydrogen, and the H–X pair stays with X. One carbon gains a hydrogen; the other loses its share of the π bond and becomes a [carbocation](carbocations-carbanions-and-radicals.md).

**Step 2 (fast).** The halide ion gives a pair to the cation.

For propene and hydrogen bromide:

$$
\mathrm{CH_3CH{=}CH_2 + HBr \rightarrow CH_3\overset{+}{C}HCH_3 + Br^- \rightarrow CH_3CHBrCH_3}.
$$

Step 1 breaks a π bond and creates charge, so it is uphill and determines the rate. In the simplest case $v = k[\mathrm{alkene}][\mathrm{HX}]$, although in solvents of low polarity a second molecule of HX often helps to stabilise the leaving halide, and the order in HX is higher. Rates grow from HCl to HBr to HI, in the order of acid strength.

![Top: propene and hydrogen bromide. Hydrogen on carbon 1 gives the secondary cation and then 2-bromopropane, the main product; hydrogen on carbon 2 would give the primary cation and 1-bromopropane. Bottom: bromine and but-2-ene. A bridged bromonium ion forms, bromide attacks one carbon from the face opposite to the bridge; the E alkene gives meso-2,3-dibromobutane, the Z alkene an equal mixture of the 2R,3R and 2S,3S forms.](../../../figures/organic-chemistry/reaction-mechanisms/addition-to-alkenes-regio-and-stereochemistry.svg)

## Markovnikov's rule

Propene could give 2-bromopropane or 1-bromopropane. Practically only the first is found. Vladimir Markovnikov stated the pattern in the nineteenth century: *when HX adds to an unsymmetrical alkene, hydrogen goes to the carbon that already has more hydrogens.*

The mechanism says why. If hydrogen goes to C1, the charge is on C2, a **secondary** cation. If it goes to C2, the charge is on C1, a **primary** one. Step 1 is endothermic, so by the Hammond postulate its transition state is late and has much of the character of the cation. The path to the more stable cation has the lower barrier. A better version of the rule is thus: **the electrophile adds so as to give the more stable carbocation.**

The new version works where the old one is silent or misleading. In phenylethene both forms agree: the cation is benzylic. In $\mathrm{CF_3{-}CH{=}CH_2}$ counting hydrogens would place the positive charge next to the $\mathrm{CF_3}$ group, which withdraws electrons strongly. The hydrogen goes mainly to the middle carbon instead, and the halogen ends at the end of the chain.

**How large must the difference be?** The two paths start from the same molecules, so the ratio of products is the ratio of rate constants. For a 99:1 mixture at $298\unit{K}$

$$
\Delta\Delta^\ddagger G^\circ = RT\ln 99 = 2.479\times4.595 = 11.4\unit{kJ/mol}.
$$

The energies of secondary and primary cations differ by considerably more than this, so a transition state that shares only part of the difference is enough for a nearly pure product. When both ends lead to similar cations, as in pent-2-ene, mixtures form.

**Rearrangements** betray the cation. 3-Methylbut-1-ene and HCl give a secondary cation next to a tertiary C–H. Part of it is captured, giving 2-chloro-3-methylbutane; part undergoes a hydride shift and gives 2-chloro-2-methylbutane.

**Exception.** In the presence of peroxides HBr can add the other way round. The mechanism is then a radical chain: bromine adds first, forming the more stable *radical*, and hydrogen comes second. The principle, the more stable intermediate, is the same.

## Water: hydration and its reverse

Water is too weak an acid to protonate an alkene. With a strong acid as catalyst three steps take place: protonation of the double bond, capture of the cation by water, loss of a proton that restores the catalyst. The orientation follows the same rule: 2-methylpropene gives 2-methylpropan-2-ol.

The sequence is the reverse of the E1 elimination of water from an alcohol, step by step. Conditions decide the direction.

**Worked example.** For $\mathrm{C_2H_4(g) + H_2O(g) \rightleftharpoons C_2H_5OH(g)}$ at $298\unit{K}$ tables give

$$
\Delta_rH^\circ = -234.8-52.4+241.8 = -45.4\unit{kJ/mol},
$$

$$
\Delta_rS^\circ = 281.6-219.3-188.8 = -126.5\unit{J\,mol^{-1}\,K^{-1}},
$$

$$
\Delta_rG^\circ = -45.4+298.15\times0.1265 = -7.7\unit{kJ/mol},\qquad K = e^{7.7/2.479} = 22 .
$$

*Check:* the Gibbs energies of formation give $-167.9-68.4+228.6 = -7.7\unit{kJ/mol}$, the same. If $\Delta_rH^\circ$ and $\Delta_rS^\circ$ are taken as constant, $\Delta_rG^\circ$ vanishes at $45400/126.5 = 359\unit{K}$, and at $500\unit{K}$ $K\approx0.014$. Low temperature, high pressure and excess water favour the alcohol; heat and removal of water favour the alkene. The acid changes only the speed.

## Halogens: the bromonium ion and anti addition

$\mathrm{Br_2}$ has no polar bond, but near an electron-rich double bond its electrons are pushed to the far atom, and the near atom becomes electrophilic. The π pair attacks it and a bromide ion leaves. The remaining cation is not an open carbocation. The bromine just added has lone pairs, and one of them closes a three-membered ring, the **bromonium ion**, in which bromine is bonded to both carbons and every atom of the ring has an octet. The positive charge is shared by bromine and the two carbons.

The bridge covers one face. Bromide opens the ring as in an SN2 reaction, from the side opposite to the C–Br bond that breaks. The two bromine atoms end on opposite faces: the addition is **anti**.

The stereochemistry supports this picture. The starting alkenes are [diastereomers](../structure-of-organic-molecules/diastereomers-and-geometric-isomers.md), and they give different products.

- (E)-but-2-ene gives *meso*-2,3-dibromobutane, (2R,3S). Attack on either ring carbon leads to the same compound.
- (Z)-but-2-ene gives (2R,3R) with attack at one carbon and (2S,3S) at the other. The two are equally likely, and the product is racemic.

A *syn* addition would exchange the two results, and a freely rotating open cation would give both from each alkene. In cyclohexene, where the ring makes the faces easy to see, the product is *trans*-1,2-dibromocyclohexane.

**With water as solvent** the bromonium ion is opened mainly by water, which is far more abundant than bromide. The product is a **halohydrin**: propene gives 1-bromopropan-2-ol. The nucleophile goes to the more substituted carbon, because the C–Br bond there is longer and that carbon carries more of the positive charge. It is again Markovnikov orientation, with bromine as the electrophile in the place of hydrogen, and the addition remains anti.

By contrast, HX and water through an open cation are not stereospecific in general, because the flat cation can be attacked from both faces.

## Which alkenes react faster?

The alkene supplies the electrons, so donor groups accelerate and acceptors slow the reaction. The order for protonation follows the cations: 2-methylpropene (tertiary) faster than propene (secondary), and ethene, which could only give a primary cation, slowest. In a molecule with two different double bonds the more alkylated one is normally attacked first.

## Common mistakes and limits

- **Applying the rule without drawing the cation.** Draw both and compare. Also look for a possible shift.
- **Forgetting that a new stereocentre is racemic.** But-1-ene and HBr give 2-bromobutane as an equal mixture of R and S, since in an achiral medium the two faces of the cation are attacked at equal rates.
- **Drawing the bromonium ion always as symmetrical.** With substituents that stabilise a cation strongly, such as an aryl group, the bridge is weak or absent, and the anti selectivity is partly lost.
- **Confusing *anti* with *trans*.** *Anti* describes how the atoms are added, *trans* a finished compound. Anti addition to the E alkene gives the *meso* form.
- **Extending the scheme to benzene.** Its π electrons are aromatic. It needs stronger electrophiles and usually substitutes instead of adding.

## Connections

The page puts to work the stability of [carbocations and the Hammond postulate](carbocations-carbanions-and-radicals.md), and uses [diastereomers](../structure-of-organic-molecules/diastereomers-and-geometric-isomers.md) as evidence for a mechanism. *Conjugated dienes* add at two positions, *hydrogenation of alkenes and alkynes* adds hydrogen *syn* on a metal surface, and *electrophilic aromatic substitution* begins with the same attack and ends differently.
