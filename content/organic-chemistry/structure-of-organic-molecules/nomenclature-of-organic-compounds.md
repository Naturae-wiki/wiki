---
id: organic-chemistry/structure-of-organic-molecules/nomenclature-of-organic-compounds
title: "Nomenclature of organic compounds"
summary: "The systematic rules that turn a structure into a name and back, with parent chain, locants, prefixes and suffixes."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups]
tags: [organic-chemistry, iupac-nomenclature, locants, functional-groups]
aliases: ["Nomenclatura dei composti organici", "Nomenclatura IUPAC organica"]
references:
  - title: "Chemistry 2e, Hydrocarbons"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68846/index.cnxml"
    license: "CC-BY-4.0"
    note: "Chain names, longest chain, lowest locants, alphabetical order, alkyl groups, -ene and -yne endings."
  - title: "Chemistry 2e, Alcohols and Ethers"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68847/index.cnxml"
    license: "CC-BY-4.0"
    note: "Suffix -ol, alkoxy prefixes for ethers, 2013 change of the place of the locant (propan-2-ol for 2-propanol)."
  - title: "IUPAC nomenclature of organic chemistry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/IUPAC_nomenclature_of_organic_chemistry"
    license: "CC-BY-SA-4.0"
    note: "Order of seniority of groups with suffixes and prefixes, order of numbering criteria, chain length before unsaturation, multiplying prefixes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A name is useful if two chemists who have never met can use it to draw the same molecule. Trivial names such as acetone or vanillin are short, but they must be learned one by one and say nothing about structure. The systematic nomenclature of the International Union of Pure and Applied Chemistry (IUPAC) works like a set of instructions. Pick a main skeleton, number its atoms, then say what is attached and where. Every name produced in this way can be decoded into one structure.

The picture to keep in mind is a street. The parent chain is the street, the numbers (called **locants**) are the house numbers, and the prefixes and the suffix say who lives at each address.

## The four parts of a name

A substitutive name is written as a single string with four parts in a fixed order:

$$
\text{prefixes} \;+\; \text{parent} \;+\; \text{unsaturation} \;+\; \text{suffix}
$$

- **Parent**: the main chain or ring. Unbranched chains of 1 to 10 carbons have the stems meth, eth, prop, but, pent, hex, hept, oct, non, dec. A ring takes the prefix cyclo.
- **Unsaturation**: *an* if there are only single C–C bonds in the parent, *en* for a double and *yn* for a triple bond.
- **Suffix**: the senior functional group (the *principal characteristic group*). A hydrocarbon simply ends in *e*. The *e* is dropped before a suffix that starts with a vowel: ethane, but ethanol.
- **Prefixes**: everything else, in alphabetical order.

![Skeletal formula of 4-hydroxy-6-methylheptan-2-one with the seven-carbon parent chain drawn thick and numbered from the end nearer the C=O group. Below, the name is cut into its parts: the prefixes 4-hydroxy and 6-methyl, the stem hept, the ending an, and the suffix 2-one.](../../../figures/organic-chemistry/structure-of-organic-molecules/anatomy-of-a-systematic-name.svg)

An alkyl group is a chain that has lost one hydrogen, and its name replaces *-ane* with *-yl*: methyl $\mathrm{CH_3{-}}$, ethyl $\mathrm{CH_3CH_2{-}}$. Branched groups have systematic names too: $\mathrm{(CH_3)_2CH{-}}$ is propan-2-yl, still often called isopropyl, and $\mathrm{(CH_3)_3C{-}}$ is *tert*-butyl.

## Only one group becomes the suffix

If a molecule has several functional groups, the most senior one gives the suffix and the others become prefixes. For the common groups the order, from most to least senior, is

| Class | As suffix | As prefix |
|---|---|---|
| Carboxylic acid | -oic acid | carboxy- |
| Ester | alkyl …-oate | alkoxy…oxo- or acyloxy- |
| Amide | -amide | carbamoyl- |
| Nitrile | -nitrile | cyano- |
| Aldehyde | -al | oxo- or formyl- |
| Ketone | -one | oxo- |
| Alcohol, phenol | -ol | hydroxy- |
| Amine | -amine | amino- |

Some groups are never a suffix in this system. Halogens (fluoro-, chloro-, bromo-, iodo-), alkoxy groups of ethers (methoxy-, ethoxy-) and nitro- are always prefixes. Double and triple bonds sit in the middle of the name and are compatible with any suffix: but-3-en-2-ol has both.

The order is a convention that makes the choice unique. It roughly follows the oxidation level of the carbon, with acids at the top and alcohols below ketones, but it does not say which group reacts first.

## The procedure

1. **Find the principal group.** It fixes the suffix.
2. **Choose the parent.** The parent must carry the principal group (as many copies of it as possible). Between a ring and a chain that both qualify, current recommendations prefer the ring. Among chains, take the longest. If two are equally long, take the one with more multiple bonds; if there is still a tie, the one with more substituents.
3. **Number the parent** from the end that gives the lowest locant to the first criterion that decides: first the principal group, then the multiple bonds taken together, then all the prefixes taken together, and last the prefix that comes first in the alphabet.
4. **Name and sort the prefixes.** Identical groups are collected with di-, tri-, tetra-, and each one needs its own locant. These multiplying prefixes do not count for the alphabetical order, so ethyl comes before dimethyl.
5. **Assemble.** Commas separate numbers, hyphens separate numbers from letters, and the rest is written as one word.

"Lowest locants" means comparing two sets term by term and taking the one that is lower at the first point of difference. It is not the lowest sum. For decane with three methyl groups, the sets $\{2,7,8\}$ and $\{3,4,9\}$ come from opposite directions of the same chain. The sums are 17 and 16, but $2<3$ decides, and the name is 2,7,8-trimethyldecane.

The locant stands directly before the part it refers to: propan-2-ol and pent-2-ene. Many books still use the older style, 2-propanol and 2-pentene. The meaning is the same.

## Worked example: from structure to name

Take the molecule in the figure, whose condensed formula is $\mathrm{CH_3COCH_2CH(OH)CH_2CH(CH_3)_2}$.

*Principal group.* There are a ketone and an alcohol. The ketone is senior, so the suffix is -one and OH becomes hydroxy-.

*Parent.* The longest chain containing the carbonyl carbon has seven carbons, with single bonds only: heptan-.

*Numbering.* From the left the C=O carbon is number 2; from the right it would be number 6. The left end wins. This choice has now fixed everything, and the other locants are read off: OH on carbon 4, methyl on carbon 6. Note that from the right the prefixes would get $\{2,4\}$ in place of $\{4,6\}$. That does not matter, because the principal group is considered first.

*Prefixes.* Hydroxy comes before methyl. The name is **4-hydroxy-6-methylheptan-2-one**.

*Check.* Count the carbons in the name: 7 from hept and 1 from methyl give 8, and the condensed formula also has 8. The formula is $\mathrm{C_8H_{16}O_2}$ both ways.

## Worked example: from name to structure

Decode **3-ethyl-2-methylpent-1-ene**. Work from the end of the name to the front.

- *pent*: draw five carbons and number them.
- *-1-ene*: put a double bond between carbons 1 and 2. One locant is enough, because the bond joins carbon 1 to the next one.
- *2-methyl*, *3-ethyl*: attach the groups.

The result is $\mathrm{CH_2{=}C(CH_3){-}CH(CH_2CH_3)_2}$. Its carbons number $5+1+2=8$, and filling every carbon to four bonds gives $\mathrm{C_8H_{16}}$.

Now test the name. Are there other five-carbon chains containing the double bond? Yes: from carbon 3 one can go on through either ethyl branch, but the two are identical, so the name does not change. No chain in the molecule is longer than five, and those that miss the C=C lose the tie to the one that contains it.

Decoding and renaming is the best way to catch a wrong name. The name "2-ethylbutane" can be drawn, but the drawing contains a chain of five carbons. The correct name is 3-methylpentane.

## Rings, esters, amines and ethers

- **Rings.** With one substituent no locant is needed: methylcyclohexane. With more, numbering starts at the carbon that satisfies the same criteria: 1-ethyl-3-methylcyclohexane, where both directions give $\{1,3\}$ and the alphabet decides. In cyclohexanol the carbon with OH is number 1 by definition. On benzene, 1,2-, 1,3- and 1,4- are also called *ortho*, *meta* and *para*.
- **Terminal groups.** The carbon of -oic acid, -al, -amide and -nitrile on a chain is carbon 1 and counts in the chain. $\mathrm{CH_3CN}$ is therefore ethanenitrile, with two carbons. The locant 1 is omitted.
- **Esters** have two-word names: first the group on oxygen, then the acid part. $\mathrm{CH_3COOCH_2CH_3}$ is ethyl ethanoate (ethyl acetate).
- **Amines.** Groups on nitrogen take the locant *N*: $\mathrm{CH_3CH_2NHCH_3}$ is *N*-methylethanamine.
- **Ethers.** The smaller side becomes an alkoxy prefix: $\mathrm{CH_3OCH_2CH_3}$ is methoxyethane.

Several trivial names are retained by IUPAC or by habit, among them acetic acid, acetone, toluene and phenol. A reader must know them.

## Common mistakes and limits

- **Taking the chain that is drawn straight.** The parent may turn corners on the page. Try every pair of ends.
- **Choosing the longest chain although it misses the principal group.** The suffix group comes first, length second.
- **Counting di- and tri- in the alphabet**, or giving one locant to two groups. A dimethyl compound with both groups on carbon 2 is 2,2-dimethyl.
- **Using two suffixes for two different groups.** Two *identical* senior groups are allowed, as in ethane-1,2-diol; a hydroxy ketone never ends in "-olone" as a systematic name.
- **Believing a compound has only one correct name.** Rule sets have changed over the years, for instance on whether length or unsaturation decides first between chains, and general, trivial and preferred names coexist. A good name must be unambiguous: it leads to one structure.

The names on this page describe connectivity only. Carbon 4 in the worked example has four different groups, so two mirror-image forms exist, and a complete name would add a descriptor for them. Descriptors are treated with *chirality and enantiomers* and with *diastereomers and geometric isomers*.

## Connections

The page uses the groups and skeletal formulas of [organic molecules and functional groups](organic-molecules-and-functional-groups.md). Names are the tool for *structural isomerism*, where two drawings with the same systematic name, stereochemistry aside, have the same connectivity, and for every later page on reactions, where a change of suffix (from -ol to -one, from -al to -oic acid) records which group was transformed.
