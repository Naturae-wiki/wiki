---
id: biochemistry/molecular-genetics/genetic-code-and-translation
title: "Genetic code and translation"
summary: "How triplets of bases specify amino acids, and how transfer RNA and the ribosome turn a messenger RNA into a protein."
prerequisites: [biochemistry/molecular-genetics/transcription, biochemistry/biomolecules/peptide-bond-and-primary-structure]
tags: [genetic-code, translation, ribosome, transfer-rna, codon]
aliases: ["Codice genetico", "Traduzione dell'RNA messaggero", "Sintesi proteica"]
references:
  - title: "Inosine in Biology and Disease"
    author: "Sundaramoorthy Srinivasan, Adrian Gabriel Torres, Lluís Ribas de Pouplana"
    url: https://doi.org/10.3390/genes12040600
    license: CC-BY-4.0
    note: "Read in full through PubMed: anticodon at tRNA positions 34 to 36, L-shaped fold, wobble pairing with the third codon base, and inosine 34 reading codons ending in A, C or U."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nucleic acids are written with four letters, proteins with twenty. **Translation** is the step where a cell passes from one alphabet to the other. There is no direct chemical fit between a group of bases and an amino acid that could do the job alone. The cell uses an adaptor, **transfer RNA** (tRNA), which carries an amino acid at one end and recognises bases at the other. The **ribosome** holds the message and the adaptors in register and joins the amino acids. The rule that says which bases stand for which amino acid is the **genetic code**.

## Why three bases

A word of $n$ bases can be written in $4^n$ ways. With $n=1$ there are 4 words and with $n=2$ there are 16, both fewer than the 20 amino acids to be specified. With $n=3$ there are $4^3 = 64$, which is enough. The code indeed uses triplets, called **codons**. They are read one after the other in the $5' \rightarrow 3'$ direction of the messenger RNA (mRNA), without overlaps and without separators.

Because nothing marks the borders between codons, the same sequence can be divided in three ways, the three **reading frames**. The starting point decides which one is used. Inserting or deleting one or two bases inside a gene shifts the frame and changes every codon after that point, while inserting three usually adds one amino acid and leaves the rest in frame.

## The standard code

![The standard genetic code. Rows give the first base of the codon, columns the second and the order within each box the third. In the eight shaded boxes the third base makes no difference. The start codon AUG and the three stop codons are in bold.](../../../figures/biochemistry/molecular-genetics/standard-genetic-code-table.svg)

Of the 64 codons, 61 specify amino acids and three (UAA, UAG and UGA) are **stop codons**. AUG has a double role: it codes for methionine wherever it appears in the frame, and it is also the usual start signal.

Two properties must be kept apart:

- The code is **degenerate** (redundant): most amino acids have more than one codon. Leucine, serine and arginine have six each, methionine and tryptophan only one.
- The code is **not ambiguous**: under a given set of conditions a codon normally has one meaning. Going from RNA to protein is therefore well defined, while going back from protein to RNA is not.

The redundancy is not scattered at random. Counting in the table all single-base changes that turn an amino-acid codon into another codon gives $61 \times 3 = 183$ changes at each position. Those that leave the amino acid unchanged are 8 at the first position, none at the second, and 126 at the third, which is 69%. Many copying errors in the third base are thus silent. The second base says most about the character of the side chain: all codons with U in the middle stand for nonpolar amino acids, so a change of their first base still gives a nonpolar residue.

The code is nearly the same in all known organisms, one of the strong signs of their common origin. It is not strictly universal: mitochondria and some microorganisms give a few codons a different meaning. In human mitochondria, for example, UGA stands for tryptophan.

**Example.** Translate the mRNA fragment

$$5'\text{-GGAGGUAACCAUGGCUUCAGAUUAAGC-}3'$$

The first AUG sets the frame. From there the codons are AUG, GCU, UCA, GAU, UAA, which the table reads as Met, Ala, Ser, Asp, stop. The product is Met-Ala-Ser-Asp, with methionine at the amino end. The bases before AUG and after the stop codon are **untranslated regions**. If the first G after AUG were lost, the frame would become AUG, CUU, CAG, AUU, AAG, that is Met-Leu-Gln-Ile-Lys: everything after the deletion has changed, and since the stop codon is no longer in frame, reading would continue beyond the fragment.

## Transfer RNA and its loading

A tRNA is a chain of about 75 to 90 nucleotides that folds on itself into a compact L. At one tip are the three bases of the **anticodon**, which pair with the codon in antiparallel fashion. At the other is the 3′ end, with the sequence CCA, where the amino acid is attached through an ester bond.

The loading is done by **aminoacyl-tRNA synthetases**, typically one for each amino acid. It takes two steps:

$$\text{amino acid} + \mathrm{ATP} \rightarrow \text{aminoacyl-AMP} + \mathrm{PP_i}$$

$$\text{aminoacyl-AMP} + \mathrm{tRNA} \rightarrow \text{aminoacyl-tRNA} + \mathrm{AMP}$$

These reactions have two functions. They activate the carboxyl group, because the ester in aminoacyl-tRNA is much more reactive toward an amine than a free carboxylate is. And they are the place where the code is actually applied: the ribosome checks the pairing between codon and anticodon but does not examine the amino acid itself in the same way. A tRNA loaded with the wrong amino acid will generally insert it. For this reason many synthetases have a second site that hydrolyses wrong products.

A cell needs fewer than 61 kinds of tRNA. Pairing at the first two codon bases follows the Watson–Crick rules, but at the third the geometry is looser. This is called **wobble**. A G in the first position of the anticodon (position 34 of the tRNA) can pair with C or U. The modified base of inosine, made from adenosine by removal of its amino group, can pair with A, C or U, so that one tRNA serves three codons.

## The ribosome

The ribosome consists of two subunits of RNA and protein, called 30S and 50S in bacteria and 40S and 60S in the eukaryotic cytoplasm. (S is a sedimentation coefficient. It depends on shape as well as mass, so the values do not add up: the bacterial ribosome is 70S.) The small subunit binds the mRNA and checks the pairing. The large one forms the peptide bond. Three sites span both: **A** for the incoming aminoacyl-tRNA, **P** for the tRNA that holds the growing peptide, and **E** for the exit of the empty tRNA.

**Initiation** puts the start codon in the P site. In bacteria, a purine-rich stretch a few bases before AUG pairs with the RNA of the small subunit; the first amino acid is formylmethionine. In eukaryotes, the small subunit usually binds near the 5′ cap and moves along the mRNA until it meets a suitable AUG, commonly the first.

**Elongation** repeats a cycle of three steps:

1. *Decoding.* An aminoacyl-tRNA enters the A site in a complex with a protein factor and GTP (in bacteria the factor is EF-Tu). A correct match triggers hydrolysis of GTP and release of the factor. A wrong one tends to dissociate, with a second chance to be rejected after the hydrolysis.
2. *Peptide transfer.* The amino group in the A site attacks the ester carbonyl in the P site. The whole peptide moves onto the tRNA in the A site and becomes one residue longer. The catalytic centre is made of RNA: the ribosome is a **ribozyme**.
3. *Translocation.* A second factor (EF-G in bacteria), with another GTP, moves the tRNAs from A to P and from P to E and advances the mRNA by one codon.

The chain therefore grows from its amino end to its carboxyl end. **Termination** occurs when a stop codon reaches the A site. No normal tRNA reads it. A protein **release factor** binds instead and lets water attack the ester, which frees the protein.

## Cost, speed and accuracy in numbers

Loading one tRNA converts ATP to AMP and, after hydrolysis of diphosphate, uses two high-energy phosphate bonds. Decoding and translocation use one GTP each. The total is about 4 per residue. A protein of 300 residues needs

$$300 \times 4 = 1200$$

high-energy bonds, before counting initiation, termination and the synthesis of the mRNA. Protein synthesis is one of the largest expenses of a growing cell.

If a ribosome adds 15 amino acids per second, a value of the order seen in fast-growing bacteria, the protein takes $300/15 = 20\unit{s}$. Several ribosomes usually travel along one mRNA at once, forming a **polysome**, so many copies are made in parallel.

For accuracy, assume an error probability $p = 10^{-4}$ for each residue. The fraction of chains with no error is

$$(1 - 10^{-4})^{300} = 0.970$$

Check: for small $p$ the fraction with errors should be close to $300 \times 10^{-4} = 0.03$, as found. With $p = 10^{-2}$, about what differences in base pairing alone could be expected to give, the result would be $0.99^{300} = 0.05$. Long proteins would hardly ever be correct, which shows why cells spend GTP on checking.

## Common mistakes and limits

- *Reading the anticodon in the wrong direction.* Codon 5′-GCU-3′ pairs with an anticodon that is 3′-CGA-5′, which written in the standard direction is 5′-AGC-3′.
- *"Every AUG is a start."* AUG codons inside the frame are read as methionine. Position and surrounding sequence select the start.
- *"Silent changes have no effect."* The amino acid is unchanged, but the speed of translation, or the splicing and folding of the RNA, may differ.
- *"The finished protein starts with methionine."* The first residue is often removed later.
- The table uses RNA letters. In a DNA coding strand, read T for U.
- The rates and error probabilities above are round values; both depend on organism, temperature and codon.

## Connections

This page completes the path from gene to protein begun in [transcription](transcription.md). The product is the chain described in [peptide bond and primary structure](../biomolecules/peptide-bond-and-primary-structure.md), and its folding is the subject of *Protein tertiary and quaternary structure*. How often a message is made and read is taken up in *Regulation of gene expression*.
