---
id: genetics/genetic-methods/genome-assembly
title: "Genome assembly"
summary: "Joining short and long reads into chromosomes: coverage, overlaps, repeats, and the statistics that describe the result."
prerequisites: [genetics/genetic-methods/dna-sequencing, genetics/genes-and-genomes/genome-size-and-composition]
tags: [genetics, genome-assembly, contigs, repeats, de-bruijn-graph, n50]
aliases: [assemblaggio del genoma, assemblaggio de novo]
references:
  - title: "Ten steps to get started in Genome Assembly and Annotation"
    author: "Victoria Dominguez Del Angel et al."
    url: "https://doi.org/10.12688/f1000research.13598.1"
    license: "CC-BY-4.0"
    note: "Overlap-layout-consensus and de Bruijn assemblers, effect of repeats, ploidy and GC, polishing, scaffolding with Ns, definition and limits of N50, BUSCO."
  - title: "Probably Correct: Rescuing Repeats with Short and Long Reads"
    author: "Monika Cechova"
    url: "https://doi.org/10.3390/genes12010048"
    license: "CC-BY-4.0"
    note: "Repeated share of human (50-69%) and maize genomes, collapsed repeats, HiFi reads, telomere-to-telomere X and 8, marker spacing in the X centromere."
  - title: "Opportunities and challenges in long-read sequencing data analysis"
    author: "Shanika L. Amarasinghe et al."
    url: "https://doi.org/10.1186/s13059-020-1935-5"
    license: "CC-BY-4.0"
    note: "Roles of short, long and ultra-long reads, optical maps and Hi-C in assembly; rare k-mers as errors; polishing."
  - title: "Biology 2e, Whole-Genome Sequencing"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66513/index.cnxml"
    license: "CC-BY-4.0"
    note: "Shotgun sequencing, contigs, reads from both ends of a fragment."
  - title: "Unicycler: Resolving bacterial genome assemblies from short and long sequencing reads"
    author: "Ryan R. Wick, Louise M. Judd, Claire L. Gorrie, Kathryn E. Holt"
    url: "https://doi.org/10.1371/journal.pcbi.1005595"
    license: "CC-BY-4.0"
    note: "Short reads are smaller than many bacterial repeats, so short-read assemblies are fragmented into dozens of contigs; long reads can complete them."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sequencing machine returns millions of short strings and does not say where they came from. Yet if the genome was broken at random many times over, the pieces overlap, and the end of one read repeats the beginning of another. Assembly uses these overlaps to rebuild the original sequence, like restoring a book from many shredded copies. The difficulty is the same as with the book: a sentence that occurs on a hundred pages does not tell which page a scrap belongs to. How many reads are needed is an easy question; what to do with repeated sequences is the hard one.

## From reads to contigs, scaffolds and chromosomes

In **shotgun sequencing** many copies of a genome are cut at random and the fragments are read. An assembly without a guide sequence, called *de novo*, then proceeds in stages.

1. **Contigs.** Overlapping reads are merged into continuous stretches of known sequence.
2. **Scaffolds.** Contigs are ordered and oriented with information from longer distances, for example pairs of reads from the two ends of one fragment. The gaps between them are written as runs of the letter N.
3. **Chromosomes.** Data of still longer range place the scaffolds along whole chromosomes. They include optical maps, *Hi-C* (which counts how often two sites touch inside the nucleus) and *genetic maps*.
4. **Polishing.** Reads are aligned back to the draft, and remaining errors in single bases are corrected by majority.

## How many contigs to expect

Assume first a genome with no repeats. Let it have $G$ bases, and let $N$ reads of length $L$ start at random positions, with coverage $C=NL/G$. Two reads are joined only if they share at least $T$ bases, because a shorter overlap could be due to chance.

Count the contigs by counting their last reads. A read is the last one of its contig if no other read starts early enough to overlap it by $T$ bases, that is, if no read starts within the next $L-T$ positions. Read starts occur at a mean rate of $N/G=C/L$ per base, so the number in that stretch is Poisson with mean

$$
\frac{C}{L}(L-T)=C\left(1-\frac{T}{L}\right),
$$

and the probability of none is the exponential of minus this mean. Multiplying by the number of reads gives the expected number of contigs:

$$
n=N\,e^{-C(1-T/L)}=\frac{CG}{L}\,e^{-C(1-T/L)} .
$$

At low coverage each new read is usually an isolated island, and $n$ grows. At higher coverage new reads mostly close gaps, and $n$ falls exponentially.

**Worked example.** Take $G=4\times10^6$, reads of 150 bases and $T=50$, so $1-T/L=2/3$.

- At $C=5$: $N=133\,333$ and $n=133\,333\,e^{-3.33}\approx4760$ contigs.
- At $C=10$: $N=266\,667$ and $n\approx339$.
- At $C=20$: $n\approx0.9$, and at $C=30$: $n\approx0.002$. As a number of contigs this loses its literal meaning below one, since at least one contig exists. But each end counted is also a break in the chain: about one gap is still expected at $C=20$, and practically none at $C=30$.

A simulation with random starts gives 4703 contigs at $C=5$ and 328 at $C=10$, in agreement with the formula.

Reads of $15\,000$ bases with $T=1500$ need far less: $n\approx15$ already at $C=5$. The main reason is that the same coverage is made of a hundred times fewer reads, so there are fewer ends at which a chain can break.

## What repeats do

By this formula a bacterial genome should close into one piece at coverage 30 with short reads. Real bacterial assemblies from short reads usually stop at dozens of contigs or more, and adding coverage hardly helps. The model left out repeats.

![Left: expected number of contigs, on a logarithmic scale, against coverage for a repeat-free genome of 4 million bases. The solid red curve for reads of 150 bases rises to about 15 thousand and falls to about one near coverage 20; the dashed blue curve for reads of 15 kb reaches one before coverage 10. Right: a genome A R B R C R D, and the graph built from reads shorter than R. The three copies merge into one node, and two orders of B and C fit it.](../../../figures/genetics/genetic-methods/contigs-coverage-and-repeats.svg)

Suppose that a sequence $R$, longer than a read, occurs three times: $A\,R\,B\,R\,C\,R\,D$. Reads that lie inside $R$ are identical whichever copy they come from. Reads across its borders show that $R$ follows $A$, $B$ and $C$, and that $B$, $C$ and $D$ follow $R$. Both

$$
A\,R\,B\,R\,C\,R\,D\qquad\text{and}\qquad A\,R\,C\,R\,B\,R\,D
$$

satisfy all these facts. No amount of coverage can decide, because every additional read of the same length repeats what is already known. A cautious assembler breaks the sequence at the borders and reports $A$, $B$, $C$, $D$ and a single $R$. A less cautious one may join the wrong neighbours. The merged $R$ gives itself away by its depth: with coverage 40 elsewhere, it has about 120.

What resolves the ambiguity is a read that contains the whole repeat and some unique sequence on both sides. If a repeat has length $R$ and a unique anchor of $a$ bases is required on each side, a useful read must start within a window of $L-R-2a$ positions. The expected number of such reads is therefore

$$
m=\frac{C}{L}\,(L-R-2a)\qquad (L>R+2a),
$$

and zero for shorter reads. For $L=15\,000$, $R=6000$, $a=500$ and $C=30$ it is $30\times8000/15\,000=16$: ample evidence. With $L=150$ there is none at any coverage.

## Two kinds of graph

Software represents the problem as a graph and looks for paths through it.

- **Overlap graph.** Each read is a node, and an edge joins reads that overlap. A layout is chosen, and each base is decided by consensus. This tolerates errors and suits long reads, but comparing all pairs is costly.
- **De Bruijn graph.** Each read is cut into all its words of length $k$, the **k-mers**, and consecutive words are linked. Identical words from different reads merge automatically, so no pairwise comparison is needed. This suits billions of accurate short reads.

The choice of $k$ is a compromise. A read has $L-k+1$ words, so the mean number of times a word is seen is $C(L-k+1)/L$. For $C=40$, $L=150$ and $k=51$ this is $26.7$. A larger $k$ separates more repeats but lowers this number. A sequencing error creates up to $k$ words that are absent from the genome, but most of them appear once or twice rather than 27 times, and can be discarded.

## Describing the result

The usual measure of contiguity is **N50**. Sort the contigs from the longest to the shortest and add their lengths until half of the total is reached. N50 is the length of the contig at which this happens.

**Example.** Contigs of 1200, 900, 700, 500, 300, 200, 150 and 50 kb total 4000 kb. The first two sum to 2100 kb, more than half, so $\text{N50}=900\unit{kb}$.

The number has two weaknesses:

- **It depends on the total.** If the genome really has 4600 kb, half is 2300 kb, and the third contig is needed. This variant, called NG50, is 700 kb.
- **It ignores correctness.** Joining the first two contigs by mistake raises N50 to 2100 kb.

It should be read together with *completeness*, for instance the share found of a set of genes expected in nearly every member of the group (the BUSCO score), and with *accuracy*, such as errors per base and disagreements with independent maps.

## Check: the human genome

An estimated 50 to 69% of the human genome is repetitive, and as much as 80% of that of maize (*Zea mays*). As the argument predicts, the gaps that remained longest in the human reference were in long repeated arrays, such as those of the centromeres. That of the X chromosome measures from 0.5 to 5 million bases in different people, longer than typical long reads. It could be assembled because its copies are not perfectly identical: distinctive variants occur every 2.3 kb on average, with a largest spacing of 42 kb. Reads longer than that spacing link one marker to the next. Combining very long reads with accurate ones made it possible to complete the sequences of the human X chromosome and of chromosome 8.

## Common mistakes and limits

- **"Enough coverage always gives a complete genome."** Coverage closes random gaps; read length resolves repeats.
- **"A larger N50 means a better assembly."** Not if it was bought with wrong joins.
- **"A repeat found once in the assembly occurs once."** Copies may have been merged.
- **Two genomes in one.** A diploid organism has two versions of each chromosome. Assemblers may merge them into a mosaic that neither parent transmitted, or report divergent regions twice.
- **The random model.** Real coverage is uneven, so real gaps are more frequent than $n$ suggests.

## Connections

The page takes reads, errors and coverage from [DNA sequencing](dna-sequencing.md), and the abundance of repeats from [Genome size and composition](../genes-and-genomes/genome-size-and-composition.md). Many of those repeats are *transposable elements*. When a related genome is already known, reads can be placed on it by *sequence alignment*, which is easier than assembly but tends to miss what the known genome lacks. Assembled genomes are the starting material for comparing species and for *genome-wide association studies*.
