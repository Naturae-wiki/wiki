---
id: organic-chemistry/structure-of-organic-molecules/structural-isomerism
title: "Structural isomerism"
summary: "Compounds with the same molecular formula but different connectivity, degrees of unsaturation, and tautomers."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups, general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas]
tags: [organic-chemistry, isomerism, constitutional-isomers, degree-of-unsaturation, tautomerism]
aliases: ["Isomeria strutturale", "Isomeria costituzionale", "Tautomeria"]
references:
  - title: "Chemistry 2e, Hydrocarbons"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68846/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of structural (constitutional) isomers, general formula of alkanes, table of numbers of isomers."
  - title: "Chemistry 2e, Intermolecular Forces"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68761/index.cnxml"
    license: "CC-BY-4.0"
    note: "Boiling points of the three pentanes, of ethanol and of dimethyl ether, with their explanation."
  - title: "Chemistry 2e, Integrated Rate Laws"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68791/index.cnxml"
    license: "CC-BY-4.0"
    note: "First-order rate constant of the isomerisation of cyclopropane to propene at 499 °C."
  - title: "Chemistry 2e, Valence Bond Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68744/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies used for the two estimates."
  - title: "Enol"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Enol"
    license: "CC-BY-SA-4.0"
    note: "Keto-enol equilibrium constants of acetaldehyde, acetylacetone and phenol; proton transfer needs a mediator such as the solvent."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A molecular formula is a parts list. It says how many atoms of each element a molecule contains, but not how they are joined. As with a box of bricks, the same parts can often be put together in several ways, and each way is a different compound with its own boiling point, smell and reactions. Two compounds with the same molecular formula are **isomers**. If the atoms are joined in a different order, they are **structural isomers**, also called **constitutional isomers**.

This page answers three questions. How can one tell whether two drawings are isomers or the same molecule? What does a formula alone reveal about the structure? And what happens when two isomers change into each other so easily that they cannot be kept apart?

## Same formula, different connectivity

The **connectivity** (or constitution) of a molecule is the list of which atom is bonded to which, with the order of each bond. Two molecules are structural isomers if their [molecular formulas](../../general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas.md) are equal and their connectivities differ. An equal empirical formula is not enough: ethene, $\mathrm{C_2H_4}$, and cyclohexane, $\mathrm{C_6H_{12}}$, share $\mathrm{CH_2}$ but are not isomers.

Isomers with the *same* connectivity that differ only in the arrangement of the atoms in space are *stereoisomers*, a separate subject.

Textbooks sort structural isomers into three overlapping kinds:

- **Chain isomers** have different carbon skeletons: butane and 2-methylpropane, both $\mathrm{C_4H_{10}}$.
- **Position isomers** have the same skeleton and the same group in different places: propan-1-ol and propan-2-ol, both $\mathrm{C_3H_8O}$.
- **Functional-group isomers** have different functional groups: ethanol and methoxymethane, both $\mathrm{C_2H_6O}$.

These labels are handy for listing isomers systematically, but a pair may belong to more than one kind. The definition uses connectivity only.

The number of isomers grows quickly. The alkanes $\mathrm{C}_n\mathrm{H}_{2n+2}$ have 2 structural isomers for $n=4$, 3 for $n=5$, 5 for $n=6$, 18 for $n=8$ and 75 for $n=10$.

## Telling isomers from redrawn molecules

A drawing can be bent, rotated or flipped without changing the connectivity. To compare two drawings:

1. Check that the molecular formulas agree.
2. Compare the environments: how many $\mathrm{CH_3}$, $\mathrm{CH_2}$, CH and bare carbons there are, and what the heteroatoms are bonded to. Any difference proves that they are isomers.
3. If everything agrees, name both drawings. The same systematic name (stereochemistry aside) means the same connectivity.

**Worked example: all alkanes $\mathrm{C_6H_{14}}$.** Shorten the main chain step by step and place the leftover carbons as branches.

- Chain of six: hexane.
- Chain of five, one methyl: on carbon 2 (2-methylpentane) or on carbon 3 (3-methylpentane). Carbon 4 is carbon 2 counted from the other end, and carbon 1 or 5 would only lengthen the chain.
- Chain of four, two methyls: both on carbon 2 (2,2-dimethylbutane) or on 2 and 3 (2,3-dimethylbutane). One ethyl group on carbon 2 would create a chain of five, which is 3-methylpentane again.
- Chain of three: the middle carbon can hold only two extra groups, and the leftover carbons would lengthen the chain.

The total is five, as in the published counts.

## Degree of unsaturation: what a formula reveals

An acyclic molecule with single bonds only holds the largest possible number of hydrogens. Each ring and each π bond costs two hydrogens. The **degree of unsaturation** $U$, a pure number, counts rings plus π bonds. For a formula with $C$ carbons, $H$ hydrogens, $N$ nitrogens and $X$ halogens,

$$
U = \frac{2C + 2 + N - H - X}{2}
$$

To derive it, count bonds twice. Give carbon four bonds, nitrogen three, oxygen two, hydrogen and halogens one. Every bond has two ends, so the number of bonds, with a double bond counted as two and a triple bond as three, is

$$
B = \frac{4C + 3N + 2O + H + X}{2}
$$

The molecule has $A = C + N + O + H + X$ atoms. Connecting $A$ atoms into one piece without a ring takes exactly $A-1$ bonds, because the first bond joins two atoms and each further one adds one atom. Any bond beyond that number either closes a ring or is a π bond laid over an existing σ bond. Hence

$$
U = B - (A-1) = \frac{4C+3N+2O+H+X}{2} - C - N - O - H - X + 1
$$

The oxygen terms cancel, and collecting the rest gives $U = C + 1 + \tfrac12(N - H - X)$, the formula above. Divalent atoms such as oxygen and sulfur in ethers and thiols have no effect.

*Checks.* For an alkane, $H = 2C+2$ gives $U=0$. For benzene, $\mathrm{C_6H_6}$, $U = (14-6)/2 = 4$: one ring and three π bonds. For caffeine, $\mathrm{C_8H_{10}N_4O_2}$, $U = (16+2+4-10)/2 = 6$: two rings, two C=O and two more double bonds. A negative or half-integer $U$ means that the formula is wrong or belongs to an ion or a radical.

The rule assumes the valences listed. In a sulfone or a phosphate, drawn with S=O or P=O, those double bonds are not counted, because sulfur and phosphorus were given valences of two and three.

## Worked example: the isomers of $\mathrm{C_3H_6O}$

Here $U = (6+2-6)/2 = 1$, so each isomer has exactly one ring or one π bond. Work through the cases:

- **C=O**: on the end carbon (propanal) or the middle one (propanone).
- **C=C**, with oxygen as OH or as an ether: $\mathrm{CH_2{=}CH{-}CH_2OH}$, $\mathrm{CH_2{=}C(OH)CH_3}$, $\mathrm{CH_3CH{=}CHOH}$ and $\mathrm{CH_2{=}CH{-}OCH_3}$.
- **Ring**: three carbons and OH outside (cyclopropanol), two carbons and oxygen in a three-membered ring with a methyl group (methyloxirane), or a four-membered ring with oxygen (oxetane).

![Skeletal formulas of the nine structural isomers of C3H6O with names and families: propanone, propanal, prop-2-en-1-ol, prop-1-en-2-ol, prop-1-en-1-ol, methoxyethene, oxetane, methyloxirane and cyclopropanol. Double-headed arrows mark two pairs of tautomers: propanone with prop-1-en-2-ol, and propanal with prop-1-en-1-ol.](../../../figures/organic-chemistry/structure-of-organic-molecules/constitutional-isomers-of-c3h6o.svg)

That makes nine connectivities, a number confirmed by letting a computer build every connected graph with the right valences. Two of them also exist as pairs of stereoisomers: prop-1-en-1-ol (*cis* and *trans*) and methyloxirane (two mirror-image forms).

## Isomers are different substances

Pentane, 2-methylbutane and 2,2-dimethylpropane boil at about $36$, $27$ and $9.5\,^\circ\mathrm{C}$. The formula and the bond types are the same, but a compact molecule touches its neighbours over a smaller area, and dispersion forces are weaker. When the functional group changes, the gap is larger: ethanol boils at $78.4\,^\circ\mathrm{C}$, methoxymethane at $-24.8\,^\circ\mathrm{C}$, because only ethanol has an O–H to donate in hydrogen bonds.

Isomers also differ in energy. Mean bond energies give an estimate. Ethanol has one C–C, five C–H, one C–O and one O–H bond; methoxymethane has six C–H and two C–O. With $347$, $413$, $358$ and $467\unit{kJ/mol}$ the totals are

$$
347 + 5(413) + 358 + 467 = 3237\unit{kJ/mol}, \qquad 6(413) + 2(358) = 3194\unit{kJ/mol}
$$

so gaseous ethanol should be more stable by roughly $43\unit{kJ/mol}$. The estimate is crude, because real bond energies vary from molecule to molecule.

A less stable isomer does not simply turn into the more stable one. Strong σ bonds must break on the way. Cyclopropane is converted to its isomer propene with a rate constant of $5.95\times10^{-4}\unit{s^{-1}}$ at $499\,^\circ\mathrm{C}$, a half-life of $\ln 2/k \approx 19$ minutes. At room temperature it can be stored.

## Tautomers: isomers in rapid equilibrium

Some structural isomers do interconvert easily. **Tautomers** differ in the position of a hydrogen atom and of a π bond, and pass into each other by moving a proton. The most important case is the keto-enol pair:

$$
\mathrm{CH_3{-}CHO} \rightleftharpoons \mathrm{CH_2{=}CH{-}OH}
$$

The proton does not jump across the molecule. It is handed over by the solvent, an acid or a base, in two steps. With an acid, the carbonyl oxygen is protonated first, then a base removes a proton from the neighbouring carbon and the electrons of that C–H bond form the C=C bond. With a base, the C–H proton leaves first and the oxygen is protonated afterwards. Without any trace of a catalyst the exchange can be very slow.

For simple aldehydes and ketones the keto form dominates. For ethanal the reported constant is $K = [\text{enol}]/[\text{keto}] = 5.8\times10^{-7}$, less than one molecule in a million. At $298\unit{K}$ this means

$$
\Delta G^\circ = -RT\ln K = -(2.479\unit{kJ/mol})\ln(5.8\times10^{-7}) \approx 36\unit{kJ/mol}
$$

Bond energies point the same way: C=O, C–C and C–H together ($745+347+413$) outweigh C=C, C–O and O–H ($614+358+467$) by $66\unit{kJ/mol}$, an overestimate but with the right sign. The balance can shift. In pentane-2,4-dione the enol has a conjugated double bond and an internal hydrogen bond, and a listed value of $K=0.27$ corresponds to 21% enol; the figure depends strongly on the solvent. In phenol the "enol" is part of an aromatic ring and wins almost completely.

## Common mistakes

- **Calling tautomers resonance structures.** Resonance structures are drawings of *one* molecule with the nuclei in the same places. Tautomers are two compounds; a hydrogen nucleus has moved, and the correct symbol is an equilibrium arrow.
- **Counting a bent drawing as a new isomer.** Rotation about a single bond changes the conformation, not the connectivity.
- **Reading $U$ as "number of double bonds".** It counts rings as well, and a triple bond counts two.
- **Assuming that a rare tautomer does not matter.** A tiny amount of enol is formed again as soon as it is used up, so reactions can run entirely through it.

## Connections

The page builds on [functional groups](organic-molecules-and-functional-groups.md) and on [empirical and molecular formulas](../../general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas.md). The degree of unsaturation is the usual first step when a structure is worked out from spectra. Tautomerism returns in *enols and enolates*, where the minor form does the chemistry. Isomers with equal connectivity are treated in *chirality and enantiomers* and *diastereomers and geometric isomers*.
