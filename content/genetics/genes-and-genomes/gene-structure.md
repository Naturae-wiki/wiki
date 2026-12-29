---
id: genetics/genes-and-genomes/gene-structure
title: "Gene structure"
summary: "Exons, introns, promoters, enhancers and untranslated regions: what a gene looks like in eukaryotes and in bacteria."
prerequisites: [genetics/genes-and-genomes/dna-as-the-genetic-material]
tags: [genetics, gene, exon, intron, promoter, operon]
aliases: [struttura del gene, esoni e introni, organizzazione del gene]
references:
  - title: "Human protein-coding genes and gene feature statistics in 2019"
    author: "Allison Piovesan et al."
    url: "https://doi.org/10.1186/s13104-019-4343-8"
    license: "CC-BY-4.0"
    note: "Tables 1 and 2, read in full through PubMed: gene, mRNA, exon and intron numbers and lengths in human protein-coding genes, titin, summed lengths."
  - title: "Biology 2e, Eukaryotic Transcription Gene Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66506/index.cnxml"
    license: "CC-BY-4.0"
    note: "Core promoter and TATA box, proximal elements, positions of enhancers, bending of the DNA that brings enhancer and promoter together."
  - title: "Biology 2e, Prokaryotic Transcription"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66498/index.cnxml"
    license: "CC-BY-4.0"
    note: "Promoter elements at -10 and -35, compact genomes, polycistronic messengers."
  - title: "Intron"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Intron"
    license: "CC-BY-SA-4.0"
    note: "Discovery in adenovirus in 1977 by the groups of Sharp and Roberts; introns rare in bacteria and archaea, few in budding yeast."
  - title: "HBB"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/HBB"
    license: "CC-BY-SA-4.0"
    note: "Beta-globin gene: 1600 base pairs, three exons, 147 amino acids."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[DNA](dna-as-the-genetic-material.md) carries genetic information as a sequence of bases. A sequence is just a long string of four letters, so a cell needs marks that say where a message begins, where it ends and when to read it. A **gene** is a stretch of DNA that is copied into a functional RNA, together with the marks that control the copying. For most of the genes discussed here the RNA is a messenger (mRNA), which ribosomes then translate into a protein.

The picture to keep in mind is a printed recipe with instructions to the printer around it. Some parts end up in the dish (the coding sequence), some are on the page but only guide the cook (the untranslated regions), and some are for the print shop alone (the promoter and the enhancers). In eukaryotes there is one more kind: passages that are printed and then cut out (the introns).

## Reading conventions

One strand of the gene, the *template*, is read by RNA polymerase. The other, the *coding* strand, has the same sequence as the RNA, with T where RNA has U. Genes are written as the coding strand from 5′ to 3′. The first base copied into RNA is numbered $+1$. Bases before it have negative numbers and are called *upstream*; bases after it are *downstream*. There is no base zero.

Protein is encoded in triplets of bases, the *codons*. Translation usually begins at a codon AUG in the RNA and ends at the first of the stop codons UAA, UAG or UGA in the same register. The run of codons from start to stop is the **coding sequence**.

## The parts of a eukaryotic gene

Going along the DNA of a typical protein-coding gene, one meets the following.

- **Core promoter.** The region around $+1$ where the general transcription factors place RNA polymerase and give it a direction. Some promoters have a TATA box some 25 to 35 bases upstream of the start; many have none.
- **Proximal elements.** Short binding sites for further transcription factors, usually within a few hundred base pairs upstream.
- **Enhancers.** Clusters of binding sites that raise transcription. They may lie upstream, downstream or inside an intron, often thousands of base pairs away. The proteins bound to them reach the promoter because the DNA between bends into a loop. Sites that lower transcription are called *silencers*.
- **Exons.** The segments of the transcribed region that remain in the mature RNA.
- **Introns.** The segments between exons, transcribed and then removed.
- **Untranslated regions (UTRs).** The parts of the mature mRNA before the start codon (5′ UTR) and after the stop codon (3′ UTR). They belong to exons, and they influence how long the mRNA lasts, where it goes and how well it is translated.
- **Polyadenylation signal.** A sequence near the end, commonly AATAAA in the DNA, that marks where the RNA is cut and receives its tail of adenosines.

The definition of an exon does not mention protein. An exon can be wholly coding, partly coding or entirely untranslated.

The split arrangement was a surprise. In 1977 the groups of Phillip Sharp and Richard Roberts found that messengers of adenovirus match separate stretches of the viral DNA. Interrupted genes were then found in animals, plants, fungi and other eukaryotes.

## The parts of a bacterial gene

A bacterial gene usually has a continuous coding sequence. Its promoter is compact: in *Escherichia coli*, the main form of the polymerase recognises two short elements about 10 and 35 bases upstream of the start. Control sites, such as the *operators* bound by repressors, lie in the promoter or close to it in most cases.

Neighbouring genes with related tasks are often transcribed together from one promoter. Such a unit is an **operon**, and its mRNA is *polycistronic*: it carries several coding sequences in a row. Each has its own start and stop codons, and typically its own ribosome-binding site just before the start, so that ribosomes can begin at each gene. Most eukaryotic mRNAs instead carry one main coding sequence, which ribosomes usually reach by scanning from the 5′ end.

![Three rows, each with its own scale bar. Top, an invented eukaryotic gene: an enhancer far upstream, a promoter, and three exons separated by two introns. Tall blue boxes are coding, low white boxes are untranslated. Middle, its mature mRNA, magnified: the exons are joined at the red lines, and the coding sequence starts in exon 1 and ends in exon 3. Bottom, an invented bacterial operon: one promoter, three uninterrupted genes almost touching, one mRNA.](../../../figures/genetics/genes-and-genomes/split-gene-and-operon.svg)

## Worked example: from coordinates to protein

The gene in the figure is invented, but the arithmetic is what one does with a real annotation. Its exons occupy positions 1–180, 1001–1150 and 4001–4700. The A of the start codon is base 122, and the last base of the stop codon is base 4121.

**Exons.** A segment from $a$ to $b$ contains $b - a + 1$ bases, so the exons measure $180$, $150$ and $700$. The mature mRNA, without its tail, has $180 + 150 + 700 = 1030$ nucleotides.

**Introns.** They measure $1000 - 181 + 1 = 820$ and $4000 - 1151 + 1 = 2850$. Check: $1030 + 820 + 2850 = 4700$, the length of the transcribed region.

**Untranslated regions.** The 5′ UTR is bases 1–121, so 121 nucleotides. The 3′ UTR is bases 4122–4700, so 579.

**Coding sequence.** What is left is $1030 - 121 - 579 = 330$ nucleotides. This is $330/3 = 110$ codons, as it must be a whole number. The last is the stop codon, so the protein has 109 amino acids when it is made.

**Where the introns fall.** Exon 1 contributes $180 - 121 = 59$ coding bases, which is 19 codons and 2 bases over. The first intron therefore interrupts codon 20. Nothing in the DNA respects the codons at that point: the reading frame exists only in the spliced message. An error of one base in cutting would shift every codon that follows.

Only $330/4700 = 7.0\%$ of the transcribed region codes for protein. In the operon of the figure, three genes of 900, 750 and 600 bases share a transcript of 2364, and the coding fraction is $2250/2364 = 95\%$.

## Check against real genes

How typical is the invented gene? A 2019 survey of 19,116 human protein-coding genes gives these medians:

| Quantity | Median in humans |
|---|---|
| Length of the gene | 26,018 bp |
| Length of the mRNA | 2,938 nt |
| Exons per transcript | 9 |
| Length of an exon | 131 bp |
| Length of an intron | 1,747 bp |

Most exons are short, though the last one is usually longer; introns are long and very variable, with a mean of 6,938 bp, about four times the median. Counting each segment once, the coding parts of the exons add up to 25.8 million base pairs, against 1,274 million for the genes: about 2%. The invented gene is thus compact for a human one.

The extremes are wide. The gene of β-globin, a subunit of haemoglobin, has three exons in about 1,600 bp and encodes 147 amino acids. With the stop codon that is $148 \times 3 = 444$ bases, 28% of the gene. The gene of the muscle protein titin has a transcript with 363 exons and 109,224 nucleotides.

Other eukaryotes differ. Most genes of baker's yeast, *Saccharomyces cerevisiae*, have no intron at all, so "eukaryotic" does not imply "interrupted".

## Common mistakes and limits

- **"Exons are the coding part."** They are the part kept in the mature RNA, UTRs included. In the example, 700 of the 1030 exonic bases are untranslated.
- **"The promoter is transcribed into the start codon."** Transcription starts at $+1$, translation at the start codon further on. The two are different points with different signals.
- **"An enhancer acts on the nearest gene."** Often it does, but it may skip over a gene and act on a more distant one.
- **"Introns are absent from bacteria."** They are rare, not absent: some bacterial genes, for example certain transfer RNA genes, contain introns, and some of these can catalyse their own removal.
- **"A gene makes one protein."** Many genes have more than one promoter, set of exons or end point, and many make an RNA that is never translated.

These cases also show the limit of the definition. Transcribed regions can overlap, lie inside the intron of another gene or share enhancers, so the borders of a gene are partly a convention, and gene counts change as annotations are revised.

## Connections

The page builds on [DNA as the genetic material](dna-as-the-genetic-material.md). *Transcription* describes how the polymerase uses the promoter, and *RNA splicing* how introns are recognised and removed. *Non-coding RNA* covers genes whose product is not a protein, and *Transcription factors and enhancers* explains control at a distance. *Point mutations* uses this map to predict the effect of a change from its position, and *Genome size and composition* asks how much of a genome the genes fill.
