---
id: biochemistry/biomolecules/monosaccharides
title: "Monosaccharides"
summary: "Simple sugars as polyhydroxy aldehydes and ketones, their stereochemical families, ring forms, anomers and mutarotation."
prerequisites: [organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers, organic-chemistry/functional-group-chemistry/acetals-and-imines]
tags: [biochemistry, carbohydrates, monosaccharides, stereochemistry, anomers, mutarotation]
aliases: ["Monosaccaridi", "Zuccheri semplici", "Anomeri e mutarotazione"]
references:
  - title: "Chemistry 2e, Alcohols and Ethers"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68847/index.cnxml"
    license: "CC-BY-4.0"
    note: "General formula of carbohydrates, meaning of monosaccharide, ribose and deoxyribose in nucleic acids. Rotations of the glucose anomers are not in this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A **monosaccharide** is a sugar that cannot be split by water into smaller sugars. It is a small carbon chain with one carbonyl group and hydroxyl groups on nearly all the remaining carbons. Two features of such a molecule explain most of its chemistry. It has several stereocentres, so one constitution stands for a whole family of different sugars. And it carries an alcohol and a carbonyl group in the same chain, so it can bite its own tail and close into a ring.

Glucose shows both. Its solution in water contains several forms of the same molecule, which turn into one another until they reach equilibrium.

## Aldoses and ketoses

The simple members have the formula $\mathrm{C}_n\mathrm{(H_2O)}_n$, with $n \geq 3$. This is the origin of the name *carbohydrate*, although the molecules contain OH and CH groups, not water. Two labels classify them:

- the carbonyl group: an **aldose** is an aldehyde, with C=O at C1; a **ketose** is a ketone, in the common sugars with C=O at C2;
- the number of carbons: triose (3), tetrose (4), pentose (5), hexose (6).

Glucose is an aldohexose and fructose a ketohexose. Both are $\mathrm{C_6H_{12}O_6}$, so they are constitutional isomers. Ribose is an aldopentose. In 2-deoxyribose, the sugar of DNA, the OH group at C2 is replaced by H, which gives $\mathrm{C_5H_{10}O_4}$: a sugar that no longer fits the simple formula.

## Stereochemical families

In an open-chain aldose with $n$ carbons, C1 is a flat carbonyl carbon and the last carbon carries two hydrogens. The $n-2$ carbons between them are stereocentres. The two ends of the chain are different, so no meso form lowers the count, and the number of stereoisomers is

$$N = 2^{\,n-2}.$$

For the aldohexoses $N = 2^4 = 16$, that is, 8 pairs of enantiomers. A 2-ketohexose has one stereocentre fewer and $2^3 = 8$ stereoisomers.

To compare them, sugars are drawn as **Fischer projections**: the chain is vertical with the carbonyl group near the top, horizontal bonds point toward the reader and vertical bonds away. The stereocentre farthest from the carbonyl group decides the family. If its OH lies on the right, the sugar is **D**; if on the left, it is **L**. The simplest reference is glyceraldehyde, with a single stereocentre: D-glyceraldehyde is the $R$ enantiomer.

In D-glucose the OH groups at C2, C3, C4 and C5 lie right, left, right, right. The descriptors are $2R,3S,4R,5R$. Sugars that differ at one stereocentre only are **epimers**, a special case of [diastereomers](../../organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers.md):

| Sugar | Relation to D-glucose | Descriptors (open chain) |
|---|---|---|
| D-mannose | epimer at C2 | $2S,3S,4R,5R$ |
| D-galactose | epimer at C4 | $2R,3S,4S,5R$ |
| L-glucose | enantiomer, all four centres inverted | $2S,3R,4S,5S$ |

Epimers have different energies, solubilities and reactions. Enzymes tell them apart easily. Most sugars in living things belong to the D family, but L sugars such as L-arabinose also occur.

## Closing the ring

An alcohol adds to an aldehyde to give a [hemiacetal](../../organic-chemistry/functional-group-chemistry/acetals-and-imines.md). In glucose the alcohol is the OH group at C5 of the same molecule:

1. the chain folds and brings the oxygen of C5 close to C1;
2. a lone pair of that oxygen attacks the carbonyl carbon, while an acid (water is enough) gives a proton to the carbonyl oxygen;
3. the attacking oxygen loses its proton, and C1 now carries an OH group and the ring oxygen.

The ring has five carbons and one oxygen and is called a **pyranose**. Attack by the OH at C4 would give a five-membered ring, a **furanose**. Glucose in water is almost all pyranose. Fructose gives a mixture of both rings, and ribose is a furanose in the nucleic acids. The closure is favourable because one molecule gives one molecule: the large loss of entropy that makes ordinary hemiacetals unstable is mostly avoided, and six-membered rings have little strain.

## Anomers

The carbonyl carbon was flat; after closure it has four different substituents. A new stereocentre appears, the **anomeric carbon**, and attack on the two faces gives two diastereomers called **anomers**. In a D-glucopyranose drawn in the usual way, with C1 on the right and the $\mathrm{CH_2OH}$ group up,

- the **α** anomer has the OH at C1 down, on the opposite side from $\mathrm{CH_2OH}$ ($1S$);
- the **β** anomer has it up, on the same side ($1R$).

![Top: alpha-D-glucopyranose on the left and beta-D-glucopyranose on the right, drawn with the ring in the page, wedges toward the reader and hashes away; carbon 1 is marked. They differ only in the direction of the OH on carbon 1 and are connected through the open chain, drawn in the centre as a Fischer projection. Bottom: computed specific rotation against dimensionless time. The solid curve starts at plus 112.2 for pure alpha, the dashed one at plus 18.7 for pure beta, and both reach plus 52.7.](../../../figures/biochemistry/biomolecules/glucose-anomers-and-mutarotation.svg)

The real ring is a chair. In β-D-glucopyranose all five bulky groups (four OH and the $\mathrm{CH_2OH}$) can be equatorial at once; no other D-aldohexose can do this. In the α anomer the OH at C1 is axial. Crowding therefore favours β. An axial electronegative group next to the ring oxygen, however, gains some stability from interactions with that oxygen (the *anomeric effect*), so the preference is smaller than crowding alone suggests.

## Mutarotation

The ring closure is reversible. If pure α-D-glucose is dissolved in water, some rings open, the C1–C2 bond turns, and the chain closes on the other face. The optical rotation of the solution drifts until the anomers are at equilibrium. This drift is **mutarotation**. It happens through the open chain, although this form is present only in traces.

Let $a$ and $b$ be the concentrations of the α and β anomers, with total $c_0 = a + b$, and $k_f$ and $k_r$ the first-order constants (in $\mathrm{s^{-1}}$) for α → β and β → α. Neglecting the open form,

$$\frac{\dd a}{\dd t} = -k_f a + k_r (c_0 - a) = -(k_f + k_r)\,a + k_r c_0 .$$

The rate is zero at $a_\text{eq} = k_r c_0/(k_f + k_r)$. Substituting $k_r c_0 = (k_f+k_r)\,a_\text{eq}$,

$$\frac{\dd (a - a_\text{eq})}{\dd t} = -(k_f + k_r)(a - a_\text{eq})
\quad\Rightarrow\quad a - a_\text{eq} = (a_0 - a_\text{eq})\,e^{-(k_f + k_r)t}.$$

The specific rotation $[\alpha]$ is a linear function of $a$, because each anomer contributes in proportion to its fraction. It obeys the same law:

$$[\alpha]\,(t) = [\alpha]_\text{eq} + \left([\alpha]_0 - [\alpha]_\text{eq}\right)e^{-(k_f + k_r)t}.$$

Both curves of the figure have the same rate constant, $k_f + k_r$, from whichever side they start. Acids, bases and the enzyme mutarotase increase the rate but leave the final value unchanged.

## Example: composition from the rotation

The values usually tabulated for water near room temperature (sodium light) are $+112.2^\circ$ for the α anomer, $+18.7^\circ$ for β, and $+52.7^\circ$ at equilibrium. If $x$ is the fraction of α,

$$112.2\,x + 18.7\,(1 - x) = 52.7
\quad\Rightarrow\quad x = \frac{52.7 - 18.7}{112.2 - 18.7} = 0.364 .$$

The solution holds about 36% α and 64% β. The equilibrium constant for α → β is

$$K = \frac{1 - x}{x} = \frac{0.636}{0.364} = 1.75,$$

and at $298\unit{K}$

$$\Delta G^\circ = -RT\ln K = -(8.314\unit{J/(mol\,K)})(298\unit{K})\ln 1.75 = -1.4\unit{kJ/mol}.$$

This is below $RT = 2.5\unit{kJ/mol}$, which is why both anomers are abundant.

**Check.** If the anomers had equal energies, $x$ would be 0.5 and the final rotation the mean, $+65.5^\circ$. The measured value is lower, on the side of β, as the chair argument predicts.

## Reducing sugars

The trace of open chain has a free aldehyde group, which mild oxidants such as $\mathrm{Cu^{2+}}$ in basic solution convert to a carboxylate. As it is consumed, the equilibrium supplies more, until all the sugar has reacted. Sugars that behave in this way are called **reducing sugars**. Fructose is also one, although it is a ketose: in base it isomerises to aldoses.

## Common mistakes and limits

- **D does not mean dextrorotatory.** D and L describe a drawing; the sign of rotation is measured. D-fructose is a D sugar and rotates light to the left.
- **D does not mean $R$ at every centre.** D-glucose has $3S$.
- **Anomers are not enantiomers.** They are mirror images at C1 only, hence diastereomers, and their rotations are not opposite.
- **Mutarotation is not racemisation.** The final rotation is not zero, and no L sugar is formed.
- **A two-state model.** The derivation ignores the open chain and the furanoses. It works for glucose; for fructose more forms are abundant and one exponential may not be enough.

## Connections

The page joins the count of [stereoisomers](../../organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers.md) with the chemistry of [hemiacetals](../../organic-chemistry/functional-group-chemistry/acetals-and-imines.md). When the OH at the anomeric carbon is replaced by an OR group, the hemiacetal becomes an acetal and the anomer is locked: this is the glycosidic bond of *disaccharides and polysaccharides*, where the choice between α and β separates starch from cellulose. Ribose and deoxyribose return in *nucleotides and nucleic acids*, and *glycolysis* follows the fate of glucose in the cell.
