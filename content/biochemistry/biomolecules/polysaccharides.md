---
id: biochemistry/biomolecules/polysaccharides
title: "Disaccharides and polysaccharides"
summary: "Glycosidic bonds, reducing and non-reducing sugars, and how the type of link makes starch, glycogen and cellulose so different."
prerequisites: [biochemistry/biomolecules/monosaccharides]
tags: [biochemistry, carbohydrates, polysaccharides, glycosidic-bond, starch, cellulose]
aliases: ["Disaccaridi e polisaccaridi", "Legame glicosidico"]
references:
  - title: "The Application of Polysaccharides and Their Derivatives in Pigment, Barrier, and Functional Paper Coatings"
    author: "Qianlong Li, Shanyong Wang, Xuchen Jin, Caoxing Huang, Zhouyang Xiang"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7466176/"
    license: "CC-BY-4.0"
    note: "Beta-1,4 links and linear chain of cellulose, alpha-1,4 links and helix of starch, amylose unbranched and amylopectin branched, chitin, poor solubility of cellulose."
  - title: "Chemistry 2e, Alcohols and Ethers"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68847/index.cnxml"
    license: "CC-BY-4.0"
    note: "Classes of saccharides by number of units; glycogen and starch as energy stores, cellulose and chitin as structural materials."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Bread and cotton are made largely of the same thing: long chains of D-glucose. We digest the starch of bread, while cotton passes through us almost unchanged. Starch swells in hot water; cotton can be boiled for hours. The difference lies in one stereocentre per sugar unit, the carbon that joins each glucose to the next.

This page explains the bond between sugars, how it decides whether a sugar is still reducing, and how its geometry turns into a helix, a branched granule or a fibre.

## The glycosidic bond

A sugar ring is a cyclic hemiacetal: its [anomeric carbon](monosaccharides.md) C1 carries an OH group and the ring oxygen. In acid, the OH can leave as water and another alcohol can take its place. The product is an [acetal](../../organic-chemistry/functional-group-chemistry/acetals-and-imines.md), called a **glycoside**, and the new C–O bond is a **glycosidic bond**. The steps are those of any acetal:

1. the OH at C1 is protonated;
2. water leaves, helped by a lone pair of the ring oxygen, and an oxocarbenium ion forms;
3. the alcohol attacks C1 and loses a proton.

If the alcohol is an OH group of a second sugar, the product is a **disaccharide**. For two hexoses

$$\mathrm{2\,C_6H_{12}O_6 \rightarrow C_{12}H_{22}O_{11} + H_2O}.$$

The name of the bond gives the configuration at the anomeric carbon and the two positions joined. In an **α-1,4** link, C1 of one unit has the α configuration and is bonded through oxygen to C4 of the next. In a **β-1,4** link, C1 has the β configuration.

In water the reaction runs the other way: at equilibrium in dilute solution hydrolysis is favoured. The bond nevertheless lasts, because without acid or an enzyme the hydrolysis is extremely slow. Cells build glycosidic bonds from activated sugars, in which C1 already carries a good leaving group, and break them with enzymes.

## Reducing and non-reducing sugars

An acetal does not open in neutral or basic water. The unit whose C1 is in the bond is therefore locked: no open chain, no mutarotation. The second unit may still have a free hemiacetal. If it does, the disaccharide shows mutarotation and reduces mild oxidants such as $\mathrm{Cu^{2+}}$ in base. That free end is called the **reducing end**.

| Disaccharide | Units | Link | Reducing? |
|---|---|---|---|
| maltose | glucose + glucose | α-1,4 | yes |
| cellobiose | glucose + glucose | β-1,4 | yes |
| lactose | galactose + glucose | β-1,4 | yes |
| sucrose | glucose + fructose | α-1 of glucose to β-2 of fructose | no |

Sucrose is the exception because its oxygen joins the two *anomeric* carbons, C1 of glucose and C2 of fructose. Both rings are locked, and no hemiacetal is left.

A long chain of glucose keeps one reducing end, whatever its length. That is why starch, though built from a reducing sugar, hardly reacts in such tests: there is a single active unit among hundreds or thousands.

## From the link to the shape

![Top: maltose with an alpha-1,4 link and cellobiose with a beta-1,4 link, drawn with wedges and hashes; the only difference between the two is the direction of the bond from carbon 1 to the bridging oxygen, hashed in maltose and a wedge in cellobiose. Bottom: schematic chains, each circle a glucose unit. Amylose coils into a helix, glycogen and amylopectin fork into a tree with one reducing end, and straight cellulose chains lie side by side joined by dashed hydrogen bonds.](../../../figures/biochemistry/biomolecules/alpha-and-beta-glucose-links.svg)

Glucose rings are rigid chairs, and in both links the oxygen at C4 is equatorial. The α bond at C1 is axial, so the chain bends at every link in the same sense. A constant bend produces a **helix**. The β bond at C1 is equatorial, on the opposite side of the ring from C4 and nearly parallel to the bond there. Each unit is turned by about $180^\circ$ relative to its neighbours, the bends cancel, and the chain runs **straight**.

The rest follows from the packing:

- **Starch** is a mixture of two polymers. *Amylose* has essentially only α-1,4 links and coils. *Amylopectin*, usually the larger part, also has α-1,6 links, where a new chain starts from the OH at C6. The coils and forks pack loosely, so hot water enters and swells the granule.
- **Glycogen**, the store of animals and fungi, has the same two links as amylopectin with more frequent branches, roughly every ten units.
- **Cellulose** has only β-1,4 links. Straight chains lie side by side and form hydrogen bonds with one another, besides stacking through their less polar faces. The result is a stiff, partly crystalline fibre that does not dissolve in water, even though each unit has three OH groups. Water would have to replace many interactions at once.
- **Chitin**, in fungi and in the shells of arthropods, has the same β-1,4 backbone with an acetylated amino group in place of the OH at C2.

An enzyme fits one geometry. Amylases cut α-1,4 links and cannot place a β-1,4 chain in their active site. Humans produce no enzyme for cellulose; ruminants and termites largely rely on microorganisms that do.

## Counting ends in a branched chain

Let a molecule contain $n$ glucose units and $b$ branch points, with no closed loops. Start from an unbranched chain: one reducing end and one non-reducing end. Attach a new chain by its C1 to a C6 of the molecule. The reducing end of the new chain is used up in the link, while its non-reducing end remains. Each branch thus adds one non-reducing end:

$$N_\text{nonred} = b + 1, \qquad N_\text{red} = 1.$$

Joining $n$ units makes $n - 1$ bonds, branched or not, and releases $n-1$ molecules of water. With $M_\text{glc} = 180.16\unit{g/mol}$ and $M_\text{w} = 18.02\unit{g/mol}$, the molar mass is

$$M = n\,M_\text{glc} - (n - 1)\,M_\text{w} = n\,(162.14\unit{g/mol}) + 18.02\unit{g/mol}.$$

Take $n = 1000$ with $b = 100$. Then $M = 1.62\times10^5\unit{g/mol}$, and the molecule has 101 non-reducing ends against 1 in a straight chain. The enzymes that release glucose from glycogen work from these ends, so branching lets many of them act together. This suits a store that must be emptied quickly.

**Check.** For $n = 2$ the formula gives $342.30\unit{g/mol}$, the molar mass of $\mathrm{C_{12}H_{22}O_{11}}$; for $n = 1$ it returns glucose.

## Example: why store a polymer

Suppose a cell keeps glucose at $0.400\unit{mol/L}$, that is $72\unit{g/L}$. If it were free, the ideal osmotic pressure at $310\unit{K}$ would be

$$\Pi = cRT = (0.400\unit{mol/L})(0.08314\unit{L\,bar/(mol\,K)})(310\unit{K}) = 10.3\unit{bar}.$$

Water would rush in, and an animal cell, which has no rigid wall, would burst. Stored as molecules of 1000 units, the same glucose has a concentration of $4.00\times10^{-4}\unit{mol/L}$ and $\Pi = 0.0103\unit{bar}$, a thousand times less, because osmotic pressure counts particles, not mass. The ideal law is only a rough guide for large molecules, but the order of magnitude is safe.

## Common mistakes and limits

- **"β links are stronger."** Both are acetals of similar stability. Cellulose resists water because of the way its chains pack.
- **"Non-reducing end" and "non-reducing sugar" are different things.** The first is the end of a chain without a free anomeric OH; the second is a molecule with no free anomeric OH at all.
- **Starch is not one molecule.** Chain length and the ratio of amylose to amylopectin vary with the plant.
- **The shapes are averages.** Amylose in solution is a flexible coil with helical stretches, not a perfect spring, and natural cellulose has disordered regions.

## Connections

The page uses the anomers of [monosaccharides](monosaccharides.md) and the chemistry of [acetals](../../organic-chemistry/functional-group-chemistry/acetals-and-imines.md). The idea that a small change in a repeating link decides the shape of a whole chain returns in *protein secondary structure*. *Glycogen metabolism* shows how cells lengthen, branch and cut the chains, and *enzyme catalysis* explains how an active site can select one geometry.
