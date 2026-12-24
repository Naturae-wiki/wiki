---
id: organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers
title: "Diastereomers and geometric isomers"
summary: "Stereoisomers that are not mirror images, meso compounds, E and Z alkenes, and why diastereomers can be separated."
prerequisites: [organic-chemistry/structure-of-organic-molecules/chirality-and-enantiomers]
tags: [organic-chemistry, stereochemistry, diastereomers, meso-compounds, geometric-isomers, alkenes]
aliases: ["Diastereoisomeri", "Isomeria geometrica", "Composti meso"]
references:
  - title: "Tartaric acid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tartaric_acid"
    license: "CC-BY-SA-4.0"
    note: "Descriptors, melting points, solubilities and acid constants of the stereoisomers and of the racemic acid; Pasteur's separation of sodium ammonium tartrate."
  - title: "Chemistry 2e, Hydrocarbons"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68846/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rigid double bond, cis and trans but-2-ene, different physical properties of geometric isomers."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies of C-C (345 kJ/mol) and C=C (611 kJ/mol)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shake a stranger's right hand with your right hand, then with your left. The two handshakes are not mirror images of each other: one is comfortable and the other is awkward. The combinations right-right and left-left, on the other hand, are mirror images and feel equally good. Molecules with two handed parts behave in the same way. Right-right and left-left forms are [enantiomers](chirality-and-enantiomers.md), with equal properties. Right-right and right-left forms are different compounds, with different shapes, melting points and energies. Stereoisomers of this second kind are called **diastereomers**.

## Definition

**Stereoisomers** have the same connectivity and a different arrangement in space. For any two different stereoisomers there are two possibilities:

- they are mirror images of each other: **enantiomers**;
- they are not mirror images of each other: **diastereomers**.

The definition is negative, and therefore broad. It covers molecules with several stereocentres and also alkenes whose substituents lie on the same or on opposite sides of a double bond. It says nothing about chirality: a diastereomer may be chiral or achiral. The word describes a relationship between two compounds, like "cousin", and not a property of one.

In enantiomers every distance between two atoms in one molecule is found again in the other. In diastereomers at least some distances between atoms that are not bonded together differ. Attractions and repulsions inside the molecule are then different, and so is the packing in a crystal. This is why physical properties differ.

## Counting: two stereocentres

Each stereocentre can be R or S. With $n$ stereocentres there are at most $2^n$ stereoisomers.

Take 2-bromo-3-chlorobutane, $\mathrm{CH_3CHBrCHClCH_3}$. Carbons 2 and 3 are both stereocentres, so $2^2 = 4$ combinations exist: (R,R), (S,S), (R,S) and (S,R). Reflection reverses the handedness of every stereocentre, and therefore changes each R into S and each S into R. The enantiomer of (R,R) is (S,S), and that of (R,S) is (S,R). All other pairs, such as (R,R) with (R,S), are diastereomers. This gives a simple test: **if all descriptors are reversed the two are enantiomers; if only some are, diastereomers**. Each descriptor must refer to the same atom in both names, and the two halves of the molecule must differ (see the next section).

Diastereomers that differ at just one of several stereocentres are called **epimers**, a term used mostly for sugars.

## Meso compounds

The number $2^n$ is a maximum. It is not reached when the molecule has two equivalent halves. Tartaric acid (2,3-dihydroxybutanedioic acid), $\mathrm{HO_2C{-}CHOH{-}CHOH{-}CO_2H}$, has two stereocentres with the same four groups: OH, $\mathrm{CO_2H}$, the other half of the molecule, and H. The (2R,3S) form read from the other end is (2S,3R). They are the same compound, so only three stereoisomers remain.

![Top: tartaric acid with the chain vertical. The 2R,3R and 2S,3S forms are enantiomers, with equal melting points and solubilities; the 2R,3S form has a mirror plane between carbons 2 and 3, is achiral, and is a diastereomer of the other two, with different properties. Bottom: 2-chlorobut-2-ene; in the Z form the higher-priority groups, chlorine and methyl, are on the same side of the double bond, in the E form on opposite sides.](../../../figures/organic-chemistry/structure-of-organic-molecules/stereoisomers-of-tartaric-acid-and-e-z-alkenes.svg)

The third form is a **meso compound**: a molecule that contains stereocentres and is nevertheless achiral. In the conformation drawn in the figure a mirror plane crosses the bond between carbons 2 and 3 and exchanges the two halves, one R and one S. The rotation produced by one half is cancelled by the other, and the compound is optically inactive.

The drawn conformation is eclipsed and is not the one the molecule prefers. This does not matter. The molecule rotates freely about the central bond, and one reachable conformation with a mirror plane is enough to make the compound achiral. No conformation of the (R,R) form has such a plane.

Do not confuse a meso compound with a racemic mixture. Both give zero rotation, but the first is a single substance whose molecules are all alike, and the second is a mixture that can be separated into two active parts. The data show it clearly:

| Form of tartaric acid | Melting point ($^\circ\mathrm C$) | Density ($\mathrm{g/cm^3}$) | Solubility in water ($\mathrm{kg/L}$) |
|---|---|---|---|
| (2R,3R), rotates (+) | 169–172 | 1.737 | 1.33 |
| (2S,3S), rotates (−) | 169–172 | 1.737 | 1.33 |
| (2R,3S), meso | 165–166 | 1.886 | 1.25 |
| racemic | 206 | 1.79 | 0.21 |

The first two rows are identical, as they must be for enantiomers. The meso form has its own values. Its first acid exponent, $\mathrm pK_\mathrm a = 3.22$, also differs from the $2.89$ of the active forms. The racemic solid is different again, because its crystals are built from both enantiomers in a regular arrangement, which packs differently from either one alone. In solution, where the molecules are far apart, the racemic mixture behaves like its components.

## Geometric isomers: E and Z

Two groups joined by a single bond rotate almost freely. Around a C=C bond they do not. The π bond comes from the sideways overlap of two parallel $p$ orbitals, and a twist by $90^\circ$ destroys that overlap. The cost can be estimated from mean bond energies, $611\unit{kJ/mol}$ for C=C and $345\unit{kJ/mol}$ for C–C: about $611-345 = 266\unit{kJ/mol}$. For comparison, the average thermal energy $RT$ at $298\unit{K}$ is $2.5\unit{kJ/mol}$. At room temperature the two arrangements do not interconvert unless light or a catalyst opens another path, and they can be kept in separate bottles.

But-2-ene, $\mathrm{CH_3CH{=}CHCH_3}$, exists as *cis* (methyl groups on the same side) and *trans* (on opposite sides). These **geometric isomers** are not mirror images, so they are diastereomers, although both are achiral. The *cis* form is usually the less stable for simple alkenes, because its two groups are crowded together.

Two forms exist only if *each* carbon of the double bond holds two different groups. But-1-ene, with two hydrogens on carbon 1, has no geometric isomers: exchanging them changes nothing.

*Cis* and *trans* are ambiguous when there are three or four different substituents. The general descriptors use the priority rules of the R and S system:

1. on each carbon of the double bond, find which of the two groups has the higher priority;
2. if the two winners are on the same side, the alkene is **Z** (German *zusammen*, together); if on opposite sides, **E** (*entgegen*, opposite).

**Worked example.** In 2-chlorobut-2-ene, carbon 2 holds Cl and $\mathrm{CH_3}$, and Cl wins because $17>6$. Carbon 3 holds $\mathrm{CH_3}$ and H, and $\mathrm{CH_3}$ wins. In the form on the left of the figure the winners are on the same side: it is (Z)-2-chlorobut-2-ene. Now look at the carbon chain: its two methyl ends lie on *opposite* sides, and someone following the chain would say *trans*. Z does not always coincide with *cis*, and this is the reason for having a separate system.

A ring also blocks rotation. In 1,2-dimethylcyclopropane the methyl groups are on the same face (*cis*) or on opposite faces (*trans*). The *cis* form has a mirror plane and is meso; the *trans* form is a pair of enantiomers.

## Why diastereomers can be separated

Enantiomers have the same solubility, boiling point and adsorption on an achiral solid, so ordinary crystallisation, distillation and chromatography cannot separate them. Diastereomers do not have this limit. **Resolution** exploits the difference, turning the first problem into the second:

1. A racemic acid, (R)-A and (S)-A, is mixed with *one* enantiomer of a chiral base, say (R)-B.
2. Two salts form: (R)-A·(R)-B and (S)-A·(R)-B. Only one descriptor differs, so they are diastereomers, with different solubilities.
3. The less soluble salt crystallises first and is filtered off.
4. A strong achiral acid sets the organic acid free from each part, and the base can be used again.

**Worked example.** Suppose that $10.0\unit{g}$ of a racemic acid gives two salts, and that after filtration the crystals contain $4.0\unit{g}$ of (R)-acid and $0.4\unit{g}$ of (S)-acid. The recovered acid has an enantiomeric excess of $(4.0-0.4)/4.4 = 0.82$, or 82%. As the starting material contained $5.0\unit{g}$ of the R form, $4.0/5.0 = 80\%$ of it was recovered. Repeating the crystallisation raises the purity and lowers the yield. Without a further trick that converts the unwanted form, the yield of one enantiomer from a racemic mixture cannot exceed 50% of the total.

Louis Pasteur separated enantiomers by hand in the late 1840s, by a different route. Crystals of sodium ammonium tartrate happened to form in two mirror-image shapes, each containing one enantiomer, and he sorted them. This works only for the minority of substances whose enantiomers crystallise apart.

## Checks

Apply the count to three cases. With $n=1$, $2^1=2$: a single pair of enantiomers and no diastereomers, as for 2-bromobutane. With two different stereocentres the four forms make two pairs of enantiomers and four pairs of diastereomers, six pairs in all, equal to the $\binom42 = 6$ ways of choosing two from four. For tartaric acid the three forms make three pairs, one of enantiomers and two of diastereomers.

## Common mistakes and limits

- **Applying $2^n$ without looking for symmetry.** Equivalent halves reduce the number.
- **Treating conformations as isomers.** Forms that interconvert by rotation about single bonds at room temperature are not separate compounds.
- **Believing diastereomers must be chiral.** The two but-2-enes and meso-tartaric acid are achiral.
- **Reversing only one descriptor to draw "the enantiomer".** All stereocentres must be reversed. Double bonds are not: the mirror image of an E alkene is E.
- **Taking the double bond as unbreakable.** Light, heat or radicals can convert E into Z. The rigidity is a matter of energy, not of principle.

## Connections

The page extends [chirality and enantiomers](chirality-and-enantiomers.md) to more than one stereocentre. The addition of halogens in *electrophilic addition to alkenes* gives a definite diastereomer, which reveals the mechanism, and so does the *Diels-Alder reaction*. The *Wittig reaction* must control E and Z, *asymmetric synthesis* works through diastereomeric transition states of different energy, and the *monosaccharides* are a large family of diastereomers.
