---
id: genetics/genes-and-genomes/non-coding-rna
title: "Non-coding RNA"
summary: "RNA molecules that work without being translated, from ribosomal RNA to the microRNAs that silence messengers."
prerequisites: [genetics/genes-and-genomes/gene-structure, biochemistry/molecular-genetics/genetic-code-and-translation]
tags: [genetics, non-coding-rna, microrna, rna-interference, ribosomal-rna]
aliases: [RNA non codificante, microRNA, interferenza a RNA]
references:
  - title: "Overview of MicroRNA Biogenesis, Mechanisms of Actions, and Circulation"
    author: "Jacob O'Brien, Heyam Hayder, Yara Zayed, Chun Peng"
    url: "https://doi.org/10.3389/fendo.2018.00402"
    license: "CC-BY-4.0"
    note: "Full text through PubMed: lin-4 in 1993, Drosha, Dicer, Argonaute, seed at nucleotides 2 to 8, slicing against decay, loss of the poly(A) tail, exceptions."
  - title: "Non-coding RNA"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Non-coding_RNA"
    license: "CC-BY-SA-4.0"
    note: "Classes and their functions, alanine tRNA structure in 1965, Xist, debate on how many transcripts are functional."
  - title: "Transcript-Targeted Therapy Based on RNA Interference and Antisense Oligonucleotides: Current Applications and Novel Molecular Targets"
    author: "Vincenza Barresi, Camillo Musmeci, Alessandro Rinaldi, Daniele Filippo Condorelli"
    url: "https://doi.org/10.3390/ijms23168875"
    license: "CC-BY-4.0"
    note: "Double-stranded RNA identified as the trigger of interference by Fire and Mello in 1998; small interfering RNAs of 21 to 22 nucleotides in mammalian cells."
  - title: "Biology 2e, Eukaryotic Transcription"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66499/index.cnxml"
    license: "CC-BY-4.0"
    note: "RNA polymerases I, II and III and their products; tandem copies of the ribosomal RNA genes."
  - title: "LncRNAOmics: A Comprehensive Review of Long Non-Coding RNAs in Plants"
    author: "Chinmay Saha, Saibal Saha, Nitai P. Bhattacharyya"
    url: "https://doi.org/10.3390/genes16070765"
    license: "CC-BY-4.0"
    note: "Full text through PubMed: limit of 200 nucleotides for long non-coding RNAs, short peptides encoded by some of them, RNAs with both activities."
  - title: "Antiviral RNAi in Insects and Mammals: Parallels and Differences"
    author: "Susan Schuster, Pascal Miesen, Ronald P. van Rij"
    url: "https://doi.org/10.3390/v11050448"
    license: "CC-BY-4.0"
    note: "RNA interference as an antiviral defence in plants and invertebrates; double-stranded RNA from viral replication as its trigger."
  - title: "The Role of Incoherent MicroRNA-Mediated Feedforward Loops in Noise Buffering"
    author: "Matteo Osella, Carla Bosia, Davide Corá, Michele Caselle"
    url: "https://doi.org/10.1371/journal.pcbi.1001101"
    license: "CC-BY-4.0"
    note: "Used only for the statement that the lowering of a target by a microRNA is often modest."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For most genes met so far, RNA is a messenger: it matters for the protein it encodes. But RNA is also a molecule with a body of its own. A single strand can fold back and pair with itself, so it can take a definite shape, bind proteins and even catalyse reactions. And with a short free stretch it can recognise another nucleic acid by base pairing. A **non-coding RNA** (ncRNA) is an RNA that does its work in one of these ways, without being translated.

The picture to keep in mind is an address label attached to a tool. In many ncRNAs a few bases say *where* to act, by pairing with a target, and a bound protein says *what* to do there: cut, modify, copy or silence.

## A gene without a reading frame

The gene of an ncRNA has a promoter and a transcribed region, and sometimes [introns](gene-structure.md), like any other. What it lacks is a coding sequence that is translated into a working protein. Two consequences follow.

First, such genes are harder to find in a genome. There is no long run of codons without a stop to look for, so one relies on detecting the RNA, on its folded shape or on its conservation between species.

Second, a mutation in them has different effects. There are no codons, so *silent* or *nonsense* have no meaning. What counts is whether the change disturbs a fold, a catalytic centre or the pairing with a target.

In eukaryotic nuclei the work is divided. RNA polymerase I makes the precursor of the large ribosomal RNAs. RNA polymerase III makes transfer RNAs, the 5S ribosomal RNA and some other small RNAs. RNA polymerase II, the enzyme of the messengers, also makes most microRNA precursors and most long non-coding RNAs.

## The main families

| Family | What it does |
|---|---|
| Ribosomal RNA (rRNA) | forms the core of the ribosome and catalyses the peptide bond |
| Transfer RNA (tRNA) | carries amino acids and reads codons |
| Small nuclear RNA (snRNA) | recognises introns and helps to remove them, in the spliceosome |
| Small nucleolar RNA (snoRNA) | guides chemical modification of rRNA and other RNAs |
| RNA of RNase P | cuts the 5′ end of tRNA precursors |
| Signal recognition particle RNA | helps to bring ribosomes to a membrane |
| Telomerase RNA | is the template for the repeats at chromosome ends |
| MicroRNA (miRNA), small interfering RNA (siRNA) | guide the silencing of messengers |
| Piwi-interacting RNA (piRNA) | guides the silencing of transposable elements, mainly in the animal germ line |
| CRISPR RNA | guides the cutting of invading DNA or RNA in many bacteria and archaea |
| Long non-coding RNA (lncRNA) | various; many have no known function |

The structure of an alanine tRNA from yeast, published in 1965, was the first of an ncRNA to be characterised. By quantity, rRNA and tRNA dominate: they make up most of the RNA in a cell, although their genes are a small part of the genome. In [translation](../../biochemistry/molecular-genetics/genetic-code-and-translation.md) both ideas of this page appear together. The anticodon of tRNA recognises by pairing, and the rRNA of the large subunit is the catalyst.

## Worked example: why ribosomal RNA needs many genes

A protein can be made in large amounts from one gene, because each mRNA is translated many times. An RNA that is itself the final product has no such second step. Does this matter?

Take a cell that must make $10^7$ ribosomes in a division cycle of $24\unit{h}$. Each needs one copy of every rRNA. The required rate is

$$\frac{10^7}{24 \times 3600\unit{s}} = 116\unit{s^{-1}}.$$

Suppose polymerases move at 40 nucleotides per second and are densely packed, one every 100 nucleotides. A gene then releases one finished RNA every $100/40 = 2.5\unit{s}$, or $0.4\unit{s^{-1}}$, whatever its length. The number of genes needed is

$$\frac{116\unit{s^{-1}}}{0.4\unit{s^{-1}}} \approx 290.$$

The inputs are assumed round values, so only the order of magnitude counts: hundreds of copies, not one or two. The observation agrees in kind. The genes of the large rRNAs are present in eukaryotes as long series of repeated copies, and a dedicated polymerase transcribes them.

## MicroRNAs: how a messenger is silenced

In 1993 the groups of Victor Ambros and Gary Ruvkun, studying the worm *Caenorhabditis elegans*, reported that the gene *lin-4*, which controls the timing of larval development, makes no protein. Its product is a small RNA, partly complementary to the 3′ untranslated region of the mRNA of another gene, *lin-14*, whose expression it lowers. Many such **microRNAs** are now known in animals and plants. They are about 22 nucleotides long. In animals the usual pathway is this.

1. A **primary transcript** contains a stretch that folds into a hairpin.
2. In the nucleus the enzyme **Drosha**, with a partner protein, cuts the base of the hairpin and frees the precursor.
3. The precursor is exported to the cytoplasm, where the enzyme **Dicer** cuts off the loop. A short duplex remains.
4. One strand, the *guide*, is loaded into a protein of the **Argonaute** family. The other is discarded. The two form the core of the *RNA-induced silencing complex* (RISC).
5. The complex binds messengers that carry a matching site, most often in the 3′ untranslated region. The key contact is the **seed**, nucleotides 2 to 8 of the guide.

![Top: a primary transcript folded into a hairpin is cut by Drosha in the nucleus; the precursor is exported and cut by Dicer into a duplex, and one strand is loaded into Argonaute. Bottom: an invented microRNA paired with its target. The boxed seed, nucleotides 2 to 8, pairs fully, there are four extra pairs further along, and the middle does not pair.](../../../figures/genetics/genes-and-genomes/microrna-pathway-and-seed.svg)

What happens next depends on the match. With pairing along the whole length, some Argonaute proteins cut the messenger. In animals the pairing is usually partial. The complex then recruits proteins that shorten the poly(A) tail, after which the mRNA loses its cap and is degraded; translation is reduced as well.

**How strong is the effect?** If an mRNA is made at rate $k$ and lost with rate constant $\gamma$, its steady level is $m = k/\gamma$. Let the microRNA add a further loss $\delta$. The level becomes $k/(\gamma + \delta)$, so the ratio to the original is

$$\frac{m'}{m} = \frac{\gamma}{\gamma + \delta}.$$

For $\delta = 0$ the ratio is 1, as it must be. For $\delta = \gamma/2$ it is $1/1.5 = 0.67$. A single microRNA site often has a modest effect of this kind, more like a volume control than a switch.

## Why one microRNA has many targets

A seed of seven bases is a short word. In a random sequence with equal base frequencies, a given word of seven letters appears at any position with probability $1/4^7 = 1/16\,384$. An untranslated region of 1,000 nucleotides offers $1000 - 7 + 1 = 994$ positions, so the expected number of chance matches is

$$\frac{994}{16\,384} = 0.061.$$

Over 19,000 genes with such a region this gives about 1,150 matches by chance alone. A microRNA can thus touch hundreds of messengers, and many messengers have sites for several microRNAs. For the same reason a seed match on its own is weak evidence that a messenger is a real target.

## Interference by double-stranded RNA

In 1998 Andrew Fire, Craig Mello and colleagues showed that double-stranded RNA is a potent trigger of silencing of genes with the same sequence. This is **RNA interference**. Dicer cuts the long duplex into **small interfering RNAs** of about 21 to 22 nucleotides, which are loaded into Argonaute as microRNAs are. As they usually match the target completely, the messenger is cut. In plants and many invertebrates the pathway is a defence against viruses, whose replication often produces double-stranded RNA.

## Long non-coding RNAs and an open question

RNAs longer than about 200 nucleotides without an evident coding sequence are called **long non-coding RNAs**. The limit is a convention. Some have a well-established role: Xist, in placental mammals, coats the X chromosome that makes it and starts its silencing.

For most of the thousands detected in human cells no function is known, and biologists disagree on what to expect. Some see a large layer of regulation still to be explored. Others regard most of these RNAs as by-products of imprecise transcription. Transcription alone does not prove a function.

## Common mistakes and limits

- **"Non-coding means useless."** rRNA and tRNA are among the most indispensable molecules of a cell.
- **"Non-coding RNA and non-coding DNA are the same."** Much non-coding DNA, such as promoters, acts without being copied into a stable RNA.
- **"MicroRNAs always repress."** Repression is the usual result, but activation of translation has been reported in particular conditions.
- **"The border is sharp."** Some RNAs act both as RNA and as messengers, and some supposed ncRNAs turned out to encode short peptides.

## Connections

The page builds on [gene structure](gene-structure.md) and on [the genetic code and translation](../../biochemistry/molecular-genetics/genetic-code-and-translation.md). *RNA splicing* shows the small nuclear RNAs at work, and *Transposable elements* the sequences that piRNAs keep silent. *X-chromosome inactivation* follows Xist in detail.
