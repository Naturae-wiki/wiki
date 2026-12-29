---
id: genetics/genetic-methods/dna-sequencing
title: "DNA sequencing"
summary: "Reading the order of bases by chain termination, by synthesis on millions of clusters and from single molecules, with their error rates and coverage."
prerequisites: [genetics/genes-and-genomes/dna-as-the-genetic-material, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [genetics, dna-sequencing, sanger-method, long-reads, coverage, phred-score]
aliases: [sequenziamento del DNA, metodo di Sanger, sequenziamento di nuova generazione]
references:
  - title: "Biology 2e, DNA Structure and Sequencing"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66387/index.cnxml"
    license: "CC-BY-4.0"
    note: "Dideoxynucleotides lack the 3' OH; mixture with normal nucleotides, electrophoresis resolving one base, fluorescent labels; Nobel Prize 1980."
  - title: "DNA sequencing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/DNA_sequencing"
    license: "CC-BY-SA-4.0"
    note: "Chain termination, Sanger 1977; reversible terminators on clusters; read lengths and accuracies of Sanger (400-900 bases, 99.9%) and Illumina (50-600, 99.9%)."
  - title: "Opportunities and challenges in long-read sequencing data analysis"
    author: "Shanika L. Amarasinghe et al."
    url: "https://doi.org/10.1186/s13059-020-1935-5"
    license: "CC-BY-4.0"
    note: "SMRT and nanopore principles, release in 2011 and 2014, read lengths, single-pass accuracies, passes needed for Q20 and Q30, homopolymer errors."
  - title: "GC bias affects genomic and metagenomic reconstructions, underrepresenting GC-poor organisms"
    author: "Patrick Denis Browne et al."
    url: "https://doi.org/10.1093/gigascience/giaa008"
    license: "CC-BY-4.0"
    note: "Low coverage of GC-poor and GC-rich sequence depends on platform and library preparation; PCR a major cause; the nanopore workflow tested showed no GC bias."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The information in a DNA molecule is the order of its bases, and the four bases are far too small and too similar to be simply looked at under an ordinary microscope. Current sequencing methods get round this mainly in two ways. Most make a DNA polymerase copy the molecule and find out which nucleotide it adds at each step. Others pull the strand past a sensor that responds to the bases themselves. Every method returns **reads**: strings of letters, much shorter than most chromosomes and containing some errors. The rest is statistics, because a base is trusted when many reads agree on it.

## Chain termination: turning order into length

Frederick Sanger and his colleagues published the chain-termination method in 1977. It relies on one chemical fact. A polymerase extends a strand by joining the next nucleotide to the hydroxyl group on the 3′ carbon of the last sugar. A **dideoxynucleotide** (ddNTP) lacks that hydroxyl. It can be added to a strand, but nothing can be added after it.

1. The DNA is separated into single strands, and a short primer pairs with the template next to the region to be read.
2. Polymerase extends the primer in a mixture of the four normal nucleotides and a small proportion of the four ddNTPs, each carrying a dye of a different colour.
3. At each position a few strands receive a ddNTP and stop. The others go on. With very many template molecules, some strands stop at every position.
4. Electrophoresis sorts the products by length, with a resolution of a single base.
5. A detector notes the colour of each length in turn. The fragment one base longer than the primer shows the first base, the next one the second, and so on.

The proportion of ddNTP matters. If a strand stops at each position with probability $q$, the fraction still growing after $n$ positions is $(1-q)^n$. With $q=0.01$ only $0.7\%$ of the strands get past 500 bases, while with $q=0.002$ the figure is $37\%$. Too much terminator starves the long fragments of signal; too little starves the short ones. In addition, the relative difference between $n$ and $n+1$ bases shrinks as $n$ grows, so peaks merge. Typical reads have 400 to 900 bases, with about one error in a thousand.

![Left: ten fragments of a chain-termination reaction, shortest at the bottom. Each starts with the same grey primer and ends with a coloured, boxed letter, the terminator. Reading the boxed letters upwards gives TCGATAGCCA, complementary to the template. Right: Poisson probability that a base is covered by k reads. At mean coverage 5 (red, dashed) the point at zero is visibly above the axis; at mean 30 (blue, solid) few bases have less than 15 reads.](../../../figures/genetics/genetic-methods/chain-termination-and-coverage.svg)

## Sequencing by synthesis on millions of clusters

Each chain-termination reaction reads one kind of template. Short-read instruments gain their enormous output by reading many millions of templates side by side on one glass surface.

Fragments of DNA are fixed to the surface, and each is copied on the spot into a **cluster** of identical molecules, because one molecule would give too weak a signal. Then a cycle is repeated:

1. Add four nucleotides, each with its own label and a chemical block at the 3′ end. Each strand is extended by one base and stops.
2. Wash, and photograph the surface. The signal of each cluster gives its base.
3. Remove label and block, so that the next cycle can begin.

The terminator is *reversible*: this is the difference from Sanger's method, and the reason why no sorting by length is needed. A read is the series of signals from one spot.

Read length is limited by loss of step. If in each cycle a fraction $f$ of the strands of a cluster fails to extend, only $(1-f)^n$ are still in phase after $n$ cycles. For an illustrative $f=0.005$ that is $61\%$ after 100 cycles and $22\%$ after 300, and the image becomes a mixture of neighbouring bases. Hence reads of about 50 to 600 bases, depending on the instrument, with errors of the order of $0.1\%$, more frequent towards the end. Often both ends of a fragment are read (*paired ends*), which adds the information that the two reads lie a known approximate distance apart.

## Reading single molecules

If each molecule is observed on its own, there is no phase to lose, and reads can be very long. Two technologies, sold since 2011 and 2014, do this in different ways.

- **Single-molecule real-time sequencing.** One polymerase sits at the bottom of a tiny well, where only the bottom is observed. Each labelled nucleotide gives a flash while it is being added. The template is closed into a circle, so that the polymerase can go round it several times.
- **Nanopore sequencing.** A motor protein feeds a single strand through a protein pore in a membrane. The strand partly blocks the ionic current, by an amount that depends on the few bases inside the pore at that moment. A program converts the current trace into bases. No synthesis is needed, and there is no fixed maximum length: reads above two million bases have been reported.

The price is accuracy. A single pass of the 2017–2020 instruments was wrong at roughly 5 to 15% of the bases, often through missing or extra bases. In circular templates the passes can be compared with one another: about four give 99% accuracy and nine give 99.9%, at the cost of limiting the fragment to some tens of thousands of bases. Accuracy has kept improving, so any such figure needs a date.

## Quality scores and coverage

The estimated probability $p$ that a base is wrong is reported as the **Phred score**

$$
Q=-10\log_{10}p ,
$$

so $Q=20$ means one error in 100 and $Q=30$ one in 1000.

If $N$ reads of length $L$ come from a genome of $G$ bases, the **mean coverage** (or depth) is

$$
C=\frac{NL}{G} .
$$

Suppose the reads start at random positions. A given base is covered by the reads that start within the $L$ positions ending at it, and each read does so with probability $L/G$. The number of reads over the base is binomial with $N$ large and $L/G$ small, so it is close to [Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $C$:

$$
P(k)=\frac{C^k e^{-C}}{k!},\qquad P(0)=e^{-C}.
$$

## Worked example: a bacterial genome

A genome has $G=4.2\times10^6$ bases. We want $C=40$ with pairs of reads of 150 bases each.

- **Reads needed.** Each pair gives 300 bases, so $40\times4.2\times10^6/300=560\,000$ pairs.
- **Uncovered bases.** At $C=5$ a fraction $e^{-5}=0.0067$ would be missed, about $28\,000$ bases. At $C=40$ the expected number is $4.2\times10^6\,e^{-40}\approx2\times10^{-11}$, in practice zero.
- **Errors in the reads.** At $Q=30$ a read of 150 bases has on average $0.15$ errors, and a fraction $0.999^{150}=0.86$ has none. Yet the whole data set has $1.68\times10^8$ bases and about $168\,000$ errors.
- **Errors in the consensus.** Assume independent errors and take the majority at each position. With $p=0.001$, the probability that half or more of 10 reads are wrong is $\sum_{k\ge5}\binom{10}{k}p^k(1-p)^{10-k}\approx2.5\times10^{-13}$.

The same sum shows why inaccurate reads can still give an accurate sequence. With $p=0.1$ it is $1.6\times10^{-3}$ for 10 reads, but $3.6\times10^{-8}$ for 30. These values are upper bounds, since the wrong reads would also have to agree on the same wrong base.

**Check against real data.** Measured coverage is more uneven than the Poisson curve. Copying steps favour some sequences, and with many short-read protocols fragments very rich or very poor in G and C are under-represented. Projects therefore aim well above the coverage that the formula demands.

## Common mistakes and limits

- **"All modern sequencing uses dideoxynucleotides."** Some introductory texts say so. Clusters use reversible terminators, and the single-molecule methods use none.
- **"More coverage removes every error."** It removes independent errors. If a method tends to miscount a run of identical bases, as single-molecule methods do, the reads repeat the mistake and the consensus keeps it.
- **"Coverage 30 means that every base is read 30 times."** It is a mean.
- **Two alleles.** At a heterozygous site of a diploid each read shows one of two alleles. With $n$ reads the chance of seeing just one of them is $2(1/2)^n$, still $12.5\%$ for $n=4$ and $0.2\%$ for $n=10$.
- **A read is not a genome.** Reads say what the pieces are, not where they belong.

## Connections

The methods exploit the pairing and polarity described in [DNA as the genetic material](../genes-and-genomes/dna-as-the-genetic-material.md), and the coverage argument is an application of the [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). *Genome assembly* takes the next step and joins the reads into chromosomes. *Sequence alignment* explains how a read is placed on a known sequence, and *Gene expression profiling* uses sequencing as a counter of messenger RNA molecules. Sequenced families give the direct measurement of the *mutation rate*.
