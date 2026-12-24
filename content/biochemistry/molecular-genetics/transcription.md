---
id: biochemistry/molecular-genetics/transcription
title: "Transcription"
summary: "The synthesis of RNA from a DNA template, promoters, elongation and termination, and the processing of eukaryotic messenger RNA."
prerequisites: [biochemistry/molecular-genetics/dna-replication]
tags: [transcription, rna-polymerase, promoter, splicing, messenger-rna]
aliases: ["Trascrizione del DNA", "Sintesi dell'RNA"]
references:
  - title: "Initial events in bacterial transcription initiation"
    author: "Emily F. Ruff, M. Thomas Record Jr., Irina Artsimovitch"
    url: https://doi.org/10.3390/biom5021035
    license: CC-BY-4.0
    note: "Abstract, read through PubMed: promoter binding, opening of 13 base pairs in the cleft, unstable and stabilised open complexes, the opening step driven by binding free energy."
  - title: "Co-Transcriptional RNA Processing in Plants: Exploring from the Perspective of Polyadenylation"
    author: "Jing Yang, Ying Cao, Ligeng Ma"
    url: https://doi.org/10.3390/ijms22073300
    license: CC-BY-4.0
    note: "Abstract, read through PubMed: capping, splicing, cleavage and polyadenylation of nascent RNA, their coupling to transcription, and alternative poly(A) sites."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cell does not build proteins directly on its DNA. It first makes working copies of single genes in RNA, a close chemical relative of DNA. Making such a copy is **transcription**, and the enzyme that does it is **RNA polymerase**. The picture to keep in mind is a small moving opening in the double helix: the enzyme separates the two strands over a short stretch, reads one of them, and lets the helix close again behind it while the new RNA chain trails out.

Transcription uses the same base-pairing logic as [DNA replication](dna-replication.md), but its purpose is different. Replication copies the whole genome once per cell division. Transcription copies selected segments, as often as the cell needs them, and the copies are temporary.

## The reaction and its direction

RNA polymerase adds one ribonucleotide at a time to the 3′ end of the growing chain. The substrates are the four ribonucleoside triphosphates (NTPs: ATP, GTP, CTP and UTP):

$$\mathrm{RNA}_n + \mathrm{NTP} \rightarrow \mathrm{RNA}_{n+1} + \mathrm{PP_i}$$

Here $n$ is the number of nucleotides already joined and $\mathrm{PP_i}$ is diphosphate (pyrophosphate). The 3′ hydroxyl group of the last nucleotide attacks the innermost phosphorus atom of the incoming triphosphate, and diphosphate leaves. Two metal ions in the active site, normally $\mathrm{Mg^{2+}}$, help by making the hydroxyl a better nucleophile and by stabilising the negative charge that builds up. The later hydrolysis of diphosphate to phosphate keeps its concentration low, which favours synthesis.

Since growth is at the 3′ end, RNA is made in the $5' \rightarrow 3'$ direction. The two strands of a duplex are antiparallel, so the template is read $3' \rightarrow 5'$.

There are three differences from DNA polymerase: the sugar is ribose instead of deoxyribose, uracil (U) takes the place of thymine (T), and RNA polymerase can start a chain from two nucleotides without a primer.

## Template strand and coding strand

For a given gene only one strand is read. It is the **template strand**. The other is the **coding strand**, because its sequence is the same as that of the RNA, with T in place of U. Which physical strand serves as template can differ from one gene to the next along the same chromosome.

**Example.** Take the coding strand

$$5'\text{-ATGGCTTCAGAT-}3'$$

The template, written in its own reading direction, is its complement:

$$3'\text{-TACCGAAGTCTA-}5'$$

Pairing each template base with its RNA partner (A with U, T with A, G with C, C with G) gives

$$5'\text{-AUGGCUUCAGAU-}3'$$

The check is immediate: replacing U by T returns the coding strand. By convention, sequences of genes are listed as the coding strand, $5' \rightarrow 3'$, so that the RNA can be read off directly.

![Above, a transcription bubble with 13 opened base pairs: the RNA, in bold, pairs with the template strand over nine bases, has the same sequence as the coding strand with U for T, and leaves the enzyme by its 5′ end. Below, a eukaryotic pre-mRNA receives a cap and a poly(A) tail and loses its introns.](../../../figures/biochemistry/molecular-genetics/transcription-bubble-and-mrna-processing.svg)

## Initiation: finding a promoter

A gene must be copied from the right place and in the right direction. The signal is the **promoter**, a DNA sequence near the start of the transcribed region. Positions are counted from the first transcribed base, called $+1$; the bases before it are negative, and there is no position zero.

In bacteria the core RNA polymerase can make RNA but does not recognise promoters by itself. It joins a **sigma factor**, which does. The main sigma factor of *Escherichia coli* recognises two short elements, centred about 10 and 35 base pairs before the start, with the consensus sequences TATAAT and TTGACA on the coding strand. A consensus is a list of the most frequent base at each position: most real promoters depart from it, and the closer ones tend to be stronger.

Initiation then goes in steps:

1. The enzyme binds the promoter while the DNA is still double-stranded. This is the **closed complex**, and its formation is reversible.
2. The DNA bends into the cleft of the enzyme and about 13 base pairs open, giving the **open complex**. With the main bacterial sigma factor this needs no ATP: the free energy of binding between protein and DNA pays for the separation of the strands.
3. The first nucleotides are joined. The enzyme often releases several short RNAs before one grows long enough for it to break its contacts with the promoter and move on.

Eukaryotic nuclei divide the work. RNA polymerase I makes most ribosomal RNA, RNA polymerase II makes messenger RNA precursors, and RNA polymerase III makes transfer RNA and other small RNAs. Polymerase II is placed on its promoter by a set of proteins called **general transcription factors**. One of them contains a protein that binds the TATA box, an element some 30 base pairs before the start of many, though not most, human genes. One general factor, unlike the bacterial sigma factor, uses ATP to help open the DNA.

## Elongation

In the moving complex, about 8 to 10 nucleotides of RNA remain paired with the template. This short hybrid, with the grip of the protein, holds the RNA in place. At the front the helix is opened, at the back it closes again, and the bubble keeps roughly constant size.

RNA polymerase must finish the chain without letting go, since a released RNA cannot be picked up again. For this reason its speed, some tens of nucleotides per second, is combined with a high **processivity**, the number of steps made before falling off.

**Example: time.** Assume a steady 40 nucleotides per second. A bacterial gene of 1500 nucleotides takes

$$t = \frac{1500}{40\unit{s^{-1}}} = 37.5\unit{s}$$

while a eukaryotic gene of 30 000 base pairs takes $750\unit{s}$, or 12.5 minutes, even if its final mRNA is also 1500 nucleotides long. Long genes are therefore slow to respond. Many polymerases can follow each other on one gene, so the time for one transcript does not limit how many are made per minute.

**Example: errors.** The enzyme can step back and cut out a wrong nucleotide, but it is less accurate than replication. Suppose the error probability per nucleotide is $p = 10^{-5}$, independent at each position. The fraction of transcripts of length $L = 1500$ without any error is

$$(1-p)^L = (1-10^{-5})^{1500} = 0.985$$

So about 1.5% of the copies carry an error. As a check, for $pL \ll 1$ the fraction with errors is close to $pL = 0.015$. This is tolerable because a faulty RNA is one copy among many and is soon degraded, whereas an error in DNA is inherited.

## Termination

Bacteria use two main mechanisms. In **intrinsic termination** the RNA itself carries the signal: a sequence rich in G and C that folds into a hairpin, followed by a run of U. The hairpin forms as the RNA leaves the enzyme and disturbs the complex, while the run of weak U–A pairs lets the RNA come off the template. In **Rho-dependent termination** a ring-shaped protein, Rho, binds the free RNA, moves along it using ATP, and releases it from the polymerase.

For most eukaryotic messenger RNAs, termination is linked to processing: the RNA is cut at a signal while the polymerase is still running, and the polymerase leaves the DNA some distance further on.

## Processing of eukaryotic messenger RNA

The first product of polymerase II is a precursor, the **pre-mRNA**. Three changes make it a mature mRNA:

- **Capping.** A 7-methylguanosine is attached to the 5′ end by an unusual 5′–5′ triphosphate link, when the RNA is only a few tens of nucleotides long. The cap protects the end from exonucleases and is later recognised in translation.
- **Splicing.** Most human genes are interrupted by **introns**, which are removed, while the **exons** are joined. The spliceosome, a machine of RNA and protein, does this in two transesterifications. First the 2′ hydroxyl of an adenosine inside the intron attacks the 5′ splice site and forms a loop with a tail, the lariat. Then the freed 3′ hydroxyl of the first exon attacks the 3′ splice site, joining the exons.
- **Cleavage and polyadenylation.** The RNA is cut downstream of a signal, commonly AAUAAA, and an enzyme adds a tail of adenosines. The tail is not encoded in the DNA. It favours stability and translation.

These steps largely take place while the RNA is still being made. They also add variety: different choices of exons (**alternative splicing**) or of the cutting site let one gene give several mRNAs.

## Common mistakes and limits

- *"The coding strand is the one that is copied."* The template strand is read; the coding strand only looks like the product.
- *"Every RNA codes for a protein."* Ribosomal and transfer RNAs are final products, and they make up most of the RNA mass of a cell.
- *"Exon means coding."* Exons also include the untranslated regions at both ends of the mRNA.
- Bacterial mRNA is usually translated while it is still being made and is seldom spliced, so the processing scheme above should not be carried over to bacteria.
- The speeds and error rates in the examples are assumed round values. Real polymerases pause, and rates vary with gene, organism and temperature.

## Connections

Transcription builds on the strand polarity and polymerase chemistry of [DNA replication](dna-replication.md) and on the structure of [nucleic acids](../biomolecules/nucleotides-and-nucleic-acids.md). The next page, *Genetic code and translation*, follows the mRNA to the ribosome. *Regulation of gene expression* asks how a cell chooses which promoters are used, a choice made largely at the initiation step described here.
