---
id: biochemistry/biomolecules/nucleotides-and-nucleic-acids
title: "Nucleotides and nucleic acids"
summary: "Bases, sugars and phosphates, the double helix of DNA with its complementary base pairs, and the differences between DNA and RNA."
prerequisites: [biochemistry/biomolecules/monosaccharides, organic-chemistry/structure-of-organic-molecules/heterocyclic-compounds, general-chemistry/chemical-bonding/hydrogen-bonding]
tags: [dna, rna, nucleotides, base-pairing, double-helix]
aliases: ["nucleotidi", "acidi nucleici", "DNA e RNA"]
references:
  - title: "Chemistry 2e, Intermolecular Forces"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68761/index.cnxml"
    license: "CC-BY-4.0"
    note: "Antiparallel chains, purines and pyrimidines, complementary pairs with two (A-T) and three (G-C) hydrogen bonds and similar shape."
  - title: "Chemistry 2e, Amines and Amides"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68849/index.cnxml"
    license: "CC-BY-4.0"
    note: "Nucleotide made of base, deoxyribose and phosphate; sugar-phosphate backbone outside, bases inside the double helix."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A nucleic acid is a long chain that carries a message. The chain itself is monotonous: sugar, phosphate, sugar, phosphate. What varies is the small flat ring attached to each sugar, one of four **bases**. The order of the bases is the information, much as the order of letters is the information in a line of print.

The shape of the bases does the rest. Each one fits a particular partner through hydrogen bonds, so a strand determines the sequence of the strand that pairs with it. Storage, copying and reading of genetic information all rest on this fit.

## From base to nucleotide

A nucleotide has three parts.

1. **A nitrogenous base.** The bases are aromatic [heterocycles](../../organic-chemistry/structure-of-organic-molecules/heterocyclic-compounds.md). The **pyrimidines** have one six-membered ring: cytosine (C), thymine (T) and uracil (U). The **purines** have a six-membered ring fused to a five-membered one: adenine (A) and guanine (G). Uracil is thymine without its methyl group.
2. **A five-carbon sugar** in its five-membered ring form, one of the [monosaccharides](monosaccharides.md): D-ribose in RNA, 2-deoxy-D-ribose in DNA. Its carbons are numbered 1′ to 5′, with a prime to distinguish them from the atoms of the base.
3. **One or more phosphate groups**, usually on the oxygen of C5′.

Base and sugar alone make a **nucleoside**. The bond between them is a β-N-glycosidic bond from C1′ to a ring nitrogen, N9 of a purine or N1 of a pyrimidine. Adding phosphate gives a **nucleotide**. Adenine with ribose is adenosine, and with one, two or three phosphates it becomes AMP, ADP or ATP. In ATP the phosphates are joined to one another by phosphoanhydride bonds, P–O–P. The phosphate next to the sugar is called α, the following ones β and γ.

Forming each of these links from the free components formally releases one molecule of water. For AMP this gives

$$\mathrm{C_5H_5N_5 + C_5H_{10}O_5 + H_3PO_4 \rightarrow C_{10}H_{14}N_5O_7P + 2\,H_2O},$$

which is an atom balance, not the route by which cells make the compound. The result has a molar mass of $347.2\unit{g/mol}$.

## The chain and its direction

In a nucleic acid each phosphate bridges two sugars: it is an ester of the 3′ hydroxyl of one and of the 5′ hydroxyl of the next. This **phosphodiester** link still has one acidic hydrogen, with a $\mathrm pK_\mathrm a$ far below 7. At the pH of a cell it is lost, and the backbone carries about one negative charge per nucleotide. That is why nucleic acids dissolve in water, bind cations and positively charged proteins, and move toward the positive electrode in an electric field.

The two ends of a chain differ. One has a 5′ carbon that is not linked to another nucleotide, the other a 3′ carbon that is not. A sequence is written from 5′ to 3′ by convention, so ACG means 5′-ACG-3′, a different molecule from GCA.

## Complementary base pairs

The edges of the bases carry [hydrogen-bond](../../general-chemistry/chemical-bonding/hydrogen-bonding.md) donors (N–H) and acceptors (C=O, and ring nitrogens with a lone pair in the plane). In the pairs found in regular DNA, donors face acceptors:

- **A with T:** the amino group of A gives a hydrogen bond to a carbonyl oxygen of T, and N3–H of T gives one to N1 of A. Two bonds.
- **G with C:** the amino group of C gives one to the carbonyl oxygen of G, and N1–H and the amino group of G give one each to N3 and the carbonyl oxygen of C. Three bonds.

![Structures of the two base pairs of DNA. Above, adenine on the left faces thymine on the right and two hydrogen bonds, drawn dashed, join them. Below, guanine faces cytosine with three hydrogen bonds. In both pairs a purine with two fused rings faces a pyrimidine with one ring, and the bonds to the sugars, marked R, leave from nearly the same positions. Ring shapes and distances are schematic.](../../../figures/biochemistry/biomolecules/dna-base-pairs.svg)

The figure shows a second reason for the choice of partners. Each pair joins one purine and one pyrimidine, so the distance between the two sugars is almost equal for A·T, T·A, G·C and C·G. Any of the four fits the same regular helix, and the sequence is therefore free. Two purines would need more room, and two pyrimidines would leave a gap.

The pattern depends on the hydrogens being where the figure puts them. The bases can exist in other tautomers, in which a hydrogen has moved from nitrogen to oxygen or between nitrogens. These are rare in water, but a rare form can pair with a wrong partner.

## The double helix

In the common form of DNA, called B, two strands wind around a common axis as a right-handed helix. They are **antiparallel**: one runs 5′ to 3′ upward, the other downward. The charged backbones are outside, in contact with water. The base pairs are inside, stacked like coins and nearly perpendicular to the axis.

Typical dimensions are a rise of $0.34\unit{nm}$ per pair, about 10.5 pairs per turn and a diameter near $2\unit{nm}$. The two backbones are not diametrically opposite, so the surface has a wide **major groove** and a narrow **minor groove**, where the edges of the bases remain exposed. Proteins can recognise a sequence there without opening the helix.

What holds the helix together? Hydrogen bonds are part of the answer, but separated bases would form them with water too, so the net gain from pairing is modest. Much of the stability comes from **stacking**: dispersion and electrostatic attraction between neighbouring flat rings, helped by the removal of their faces from water. Against it work the repulsion of the charged phosphates and the loss of conformational freedom. Heating, or removing salt that screens the phosphates, separates the strands. This **denaturation** breaks no covalent bond, and on slow cooling complementary strands can find each other again. DNA rich in G·C melts at a higher temperature, because of its third hydrogen bond and its more favourable stacking.

## Worked example: a small circular DNA

Take a double-stranded DNA of $5000$ base pairs in which $42\%$ of the bases are G or C.

**Composition.** Every G on either strand faces a C, and every A a T. Over both strands, the numbers therefore satisfy $n_\mathrm G = n_\mathrm C$ and $n_\mathrm A = n_\mathrm T$. There are $0.42 \times 5000 = 2100$ G·C pairs and $2900$ A·T pairs. So $n_\mathrm G = n_\mathrm C = 2100$ and $n_\mathrm A = n_\mathrm T = 2900$; the sum is $10\,000$ bases, as it must be.

**Hydrogen bonds.** $3 \times 2100 + 2 \times 2900 = 12\,100$.

**Length.** $5000 \times 0.34\unit{nm} = 1700\unit{nm} = 1.7\unit{\mu m}$ along the axis, with $5000/10.5 \approx 476$ turns. The molecule is about $850$ times longer than it is wide.

**Charge.** One charge per phosphate gives about $-10\,000\,e$, before counting the cations that surround it.

As a check on the rule itself, note that it fails for a single strand. The strand AAGA has three A and no T. Base pairing guarantees equal amounts of A and T, and of G and C, only when the whole molecule is double-stranded.

## How RNA differs

| | DNA | RNA |
|---|---|---|
| Sugar | 2-deoxyribose | ribose, with OH on C2′ |
| Bases | A, G, C, T | A, G, C, U |
| Usual form in cells | double strand | single strand, folded on itself |
| In dilute base | strands separate, backbone survives | backbone is cut |

The extra hydroxyl group matters most. In base, the oxygen of C2′ loses its proton and attacks the phosphorus next to it. The bond to the 5′ oxygen of the following nucleotide breaks, and a cyclic 2′,3′-phosphate remains. DNA has no nucleophile in that position, so its backbone resists hydrolysis much better, a useful property in an archive.

A single strand of RNA folds where two of its segments are complementary, with pairs A·U, G·C and often G·U. It can thus take compact shapes, and some RNAs are catalysts. Paired regions of RNA prefer a wider, shorter helix called A. The rule "DNA double, RNA single" has exceptions in both directions: some viruses have single-stranded DNA or double-stranded RNA.

Thymine has a use of its own. Cytosine slowly loses its amino group by hydrolysis and becomes uracil. In DNA, where uracil does not belong, repair enzymes can recognise the damage. If DNA used uracil normally, they could not tell it from the original.

## Common mistakes

- **Confusing nucleoside and nucleotide.** The nucleotide has the phosphate.
- **Forgetting the direction.** The complement of 5′-AACG-3′ is 3′-TTGC-5′, written 5′-CGTT-3′.
- **Crediting hydrogen bonds with all the stability.** They ensure selectivity, while stacking supplies much of the attraction.
- **Treating the helix as rigid and uniform.** The dimensions above are averages; they change with sequence, water content and bound proteins.

## Connections

The base pairs apply [hydrogen bonding](../../general-chemistry/chemical-bonding/hydrogen-bonding.md) to [aromatic heterocycles](../../organic-chemistry/structure-of-organic-molecules/heterocyclic-compounds.md), on a scaffold of [sugars](monosaccharides.md). The phosphoanhydride bonds of ATP are the subject of *ATP and coupled reactions*. That each strand specifies the other is the starting point of *DNA replication*, while *transcription* copies the sequence into RNA.
