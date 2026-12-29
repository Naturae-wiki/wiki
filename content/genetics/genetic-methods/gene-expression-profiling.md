---
id: genetics/genetic-methods/gene-expression-profiling
title: "Gene expression profiling"
summary: "Measuring which genes are active by counting messenger RNA, from whole tissues to single cells, and how the counts are normalised."
prerequisites: [genetics/genetic-methods/dna-sequencing, genetics/gene-regulation-and-epigenetics/transcription-factors-and-enhancers]
tags: [genetics, transcriptomics, rna-seq, single-cell, normalisation]
aliases: ["Profilo di espressione genica", "Trascrittomica", "Sequenziamento dell'RNA (RNA-seq)"]
references:
  - title: "A survey of best practices for RNA-seq data analysis"
    author: "Ana Conesa et al."
    url: "https://doi.org/10.1186/s13059-016-0881-8"
    license: "CC-BY-4.0"
    note: "Genome Biology 2016, full text through PubMed: rRNA over 90%, mRNA 1-2%, RPKM, TPM, TMM, spike-ins, negative binomial, at least three replicates."
  - title: "Current best practices in single-cell RNA-seq analysis: a tutorial"
    author: "Malte D. Luecken, Fabian J. Theis"
    url: "https://doi.org/10.15252/msb.20188746"
    license: "CC-BY-4.0"
    note: "Mol. Syst. Biol. 2019, full text through PubMed: barcodes, UMIs, doublets, empty droplets, mitochondrial fraction, dropout, count depth scaling, log(x+1)."
  - title: "Biology 2e, Whole-Genome Sequencing"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66513/index.cnxml"
    license: "CC-BY-4.0"
    note: "DNA microarrays: fragments fixed to a slide or chip, used to detect gene expression."
  - title: "Transcriptomics technologies"
    author: "Lowe, Shirley, Bleackley, Dolan, Shafee"
    url: "https://doi.org/10.1371/journal.pcbi.1005457"
    license: "CC-BY-4.0"
    note: "PLoS Computational Biology 2017, found through PubMed: the dynamic range of microarrays is limited by saturation of the fluorescence."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cells with the same genome differ in the genes they use. To see the difference one can list the RNA molecules present and count how many come from each gene. The set of RNAs in a cell or tissue is its **transcriptome**, and measuring it for thousands of genes at once is **gene expression profiling**. The principle is that of a census by sampling: a small random share of the molecules is read, and the counts are used to infer the composition of the whole. Most of the difficulties come from two features of such a census. It gives *proportions*, not absolute numbers, and small counts are noisy.

## From RNA to a table of counts

Earlier genome-wide studies used **microarrays**: DNA fragments of known sequence are fixed to a slide, labelled copies of the sample's RNA pair with them, and the brightness of each spot indicates the abundance. Only sequences placed on the slide can be seen, and the brightest spots saturate. The usual method today is **RNA sequencing** (RNA-seq). In its common short-read form:

1. **Extract the RNA and select the part of interest.** Ribosomal RNA typically makes up over 90% of the total and messenger RNA only 1 to 2%. For eukaryotes one either captures molecules with a poly(A) tail or removes the ribosomal RNA.
2. **Copy it into DNA** with reverse transcriptase, break it into fragments (before or after the copying) and amplify them.
3. **Sequence** the ends of millions of fragments, as in [DNA sequencing](dna-sequencing.md).
4. **Assign** each read to a gene, by aligning it to the genome or comparing it with known transcripts. A read may cross a splice junction, and some reads fit several genes.

The result is a table with one row per gene, one column per sample, and in each cell a **count**: the number of reads assigned.

## What a count depends on

Let gene $i$ have $m_i$ mRNA molecules in the sample and an effective length of $L_i$ kilobases. Because the molecules are fragmented, a long mRNA yields more pieces than a short one. The chance that a read comes from gene $i$ is therefore proportional to $m_iL_i$, and with $N$ assigned reads the expected count is

$$
\mu_i = N\,\frac{m_iL_i}{\sum_j m_jL_j}.
$$

The count grows with the expression, but also with the depth $N$, the length $L_i$, and, through the sum, with the expression of *every other gene*. **Normalisation** tries to remove these three effects.

**Depth.** Counts per million, $\text{CPM}_i = 10^6\,k_i/N$, where $k_i$ is the observed count.

**Depth and length.** Divide each count by the length first, then scale so that the total is one million. These are the **transcripts per million**:

$$
\text{TPM}_i = 10^6\,\frac{k_i/L_i}{\sum_j k_j/L_j}.
$$

Replacing $k_i$ with $\mu_i$, the factors $N$ and $\sum_j m_jL_j$ cancel:

$$
\text{TPM}_i \approx 10^6\,\frac{m_i}{\sum_j m_j}.
$$

TPM estimates the share of a gene among the mRNA molecules. An older measure, RPKM, divides the same $k_i/L_i$ by the total number of reads in millions instead; its sum differs from sample to sample.

## Worked example: one gene changes, four seem to

Take a toy genome of four genes. Between samples 1 and 2 only gene D changes, from 50 to 1000 molecules; A, B and C stay at 100, 200 and 150. Sample 1 receives 2050 reads and sample 2 receives 6000.

| Gene | Length (kb) | Reads, 1 | Reads, 2 | TPM, 1 | TPM, 2 |
|---|---|---|---|---|---|
| A | 2 | 400 | 800 | 200 000 | 68 966 |
| B | 1 | 400 | 800 | 400 000 | 137 931 |
| C | 4 | 1200 | 2400 | 300 000 | 103 448 |
| D | 0.5 | 50 | 2000 | 100 000 | 689 655 |

Within sample 1, A and B have the same count, but B is twice as abundant because it is half as long; TPM shows this correctly. Between samples TPM misleads: A, B and C all seem to fall to 0.34 of their value. Nothing happened to them. Gene D took up a larger share of the total, so the shares of the others shrank. This is the **composition effect**.

A remedy uses the assumption that *most genes do not change*. For each gene take the ratio of the counts, sample 2 over sample 1: 2, 2, 2 and 40. The median, 2, is taken as the ratio of the effective depths, the **size factor**. Dividing the counts of sample 2 by 2 gives 400, 400, 1200 and 1000. Now A, B and C are unchanged and D has risen 20 times, which is the truth. Widely used programs apply refined versions of this idea.

![(a) Ratios of sample 2 to sample 1 for the four genes of the example, on a logarithmic scale. Light bars: from TPM, genes A, B and C seem to fall to about a third and D to rise 7 times. Dark marks: after median-of-ratios scaling A, B and C stay at 1 and D rises 20 times. (b) Probability that a gene leaves no count in a single cell, against its number of mRNA molecules, when 5% (solid), 10% (dashed) or 30% (dotted) of the molecules are captured.](../../../figures/genetics/genetic-methods/composition-effect-and-missed-genes.svg)

The assumption can fail. If a treatment raised the RNA from all genes twofold, the counts would look the same as before, by any of these methods. Detecting such a change needs an external reference, for example a known amount of foreign RNA added per cell.

## Noise and replicates

If one RNA sample were sequenced repeatedly, each count would vary almost as a [Poisson variable](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), with variance equal to its mean $\mu$. Different animals or cultures also differ biologically. A common model, the negative binomial distribution, adds a term:

$$
\text{variance} = \mu + \alpha\mu^2,
\qquad
\text{CV}^2 = \frac{\text{variance}}{\mu^2} = \frac{1}{\mu} + \alpha ,
$$

where CV is the relative standard deviation and $\alpha$ the biological part. With $\mu=100$ and an assumed $\alpha=0.04$, $\text{CV}=\sqrt{0.01+0.04}=22\%$. Ten times more reads give $\sqrt{0.001+0.04}=20\%$, hardly better. Averaging three independent replicates at the original depth gives $22\%/\sqrt3=13\%$. Beyond a certain depth, further replicates are worth more than further reads, and at least three per condition is a usual recommendation. Since thousands of genes are tested together, the significance threshold must also be corrected: at a level of 0.05, a thousand unchanged genes would yield about fifty false positives.

## One cell at a time

A profile of a tissue is an average. If a gene doubles, every cell may have doubled it, or a cell type that expresses it may have become more common. **Single-cell RNA-seq** separates these cases. Cells are isolated in wells or tiny droplets, and there, in many protocols, each copied mRNA receives two short tags: a **barcode**, common to the cell, and a **unique molecular identifier** (UMI), which differs between molecules. After sequencing, reads with the same barcode, gene and UMI are counted once, because they are amplified copies of one original molecule.

The price is sparse data. If each molecule is captured with probability $p$, a gene with $m$ molecules is missed altogether with probability

$$
P(0) = (1-p)^m .
$$

For $p=0.1$ and $m=10$ this is $0.9^{10}=0.35$. A zero in one cell therefore does not show that the gene is silent. Pooling 20 similar cells, with 200 molecules in all, makes a miss practically impossible ($0.9^{200}\approx7\times10^{-10}$). This is why cells are grouped by similarity and interpreted as groups.

Quality checks look for barcodes that are not single healthy cells. Empty droplets have few counts, *doublets* (two cells together) unusually many. A high share of mitochondrial RNA together with few counts suggests a broken cell that has lost its cytoplasm. Counts are then usually divided by a size factor for each cell and transformed as $\log(x+1)$.

## Common mistakes and limits

- **"More mRNA means faster transcription."** The amount also depends on how quickly the mRNA is degraded.
- **"mRNA level equals protein level."** Translation and protein degradation intervene.
- **"TPM values can be compared between any two samples."** Only if their composition is similar, as the example shows.
- **"A thousand cells from one animal are a thousand replicates."** They share that animal's history. For conclusions about a population, the replicate is the animal.
- Profiles show association. That a factor and a gene rise together does not prove that one controls the other.

## Connections

The method applies [DNA sequencing](dna-sequencing.md) to copies of RNA, and it reads the outcome of the control described in [transcription factors and enhancers](../gene-regulation-and-epigenetics/transcription-factors-and-enhancers.md): a cell type appears as a pattern of counts. For a few genes, quantitative *Polymerase chain reaction* is a simpler and independent check. Assigning reads to genes relies on *Sequence alignment*.
