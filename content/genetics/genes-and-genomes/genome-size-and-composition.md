---
id: genetics/genes-and-genomes/genome-size-and-composition
title: "Genome size and composition"
summary: "What genomes contain, why their size does not follow the complexity of the organism, and the share of repeated sequences."
prerequisites: [genetics/genes-and-genomes/gene-structure]
tags: [genetics, genomes, c-value, repeated-sequences, non-coding-dna]
aliases: [dimensioni e composizione del genoma, valore C, paradosso del valore C]
references:
  - title: "The Case for Junk DNA"
    author: "Alexander F. Palazzo, T. Ryan Gregory"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4014423/"
    license: "CC-BY-4.0"
    note: "Range of genome sizes, onion comparison, share of coding, conserved and transposable sequence in humans, effective population size and drift, 80% claim of ENCODE. PLoS Genetics 2014."
  - title: "Distinct Gene Number-Genome Size Relationships for Eukaryotes and Non-Eukaryotes"
    author: "Yubo Hou, Senjie Lin"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2737104/"
    license: "CC-BY-4.0"
    note: "Regressions of gene number on genome size (Table 1), their size ranges, mean coding length 1.346 kb, Trypanosoma brucei gene count. PLoS ONE 2009."
  - title: "Giant lungfish genome elucidates the conquest of land by vertebrates"
    author: "Axel Meyer et al."
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7875771/"
    license: "CC-BY-4.0"
    note: "Australian lungfish: 43 Gb, other estimates of 52 and 75 Gb, 31,120 genes, about 90% repeats, mean intron 50 kb against 6 kb in humans, 39 Mb per Myr. Nature 2021."
  - title: "Genome"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genome"
    license: "CC-BY-SA-4.0"
    note: "Human genome of 3.1 billion bases; shares of LINEs 17%, Alu 11%, DNA transposons 3%, all transposable elements over 45%, tandem repeats 4%; about 500,000 LINE copies."
  - title: "Genome size"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genome_size"
    license: "CC-BY-SA-4.0"
    note: "One picogram of DNA is 978 megabases; genome size correlates with cell size and division rate; genome reduction in bacterial symbionts, with a bias towards deletions."
  - title: "Biology 2e, DNA Replication in Prokaryotes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66390/index.cnxml"
    license: "CC-BY-4.0"
    note: "Escherichia coli has 4.6 million base pairs in a single circular chromosome."
  - title: "Biology 2e, Superphylum Ecdysozoa: Nematodes and Tardigrades"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66398/index.cnxml"
    license: "CC-BY-4.0"
    note: "Caenorhabditis elegans has about 1,000 cells and about 20,000 genes."
  - title: "Genome sizes and repeatome evolution in zoantharians (Cnidaria: Hexacorallia: Zoantharia)"
    author: "Chloé Julie Loïs Fourreau et al."
    url: "https://doi.org/10.7717/peerj.16188"
    license: "CC-BY-4.0"
    note: "Introduction read: meaning of the terms C-value paradox and C-value enigma."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An onion has about five times as much DNA in a set of chromosomes as a human being, and an Australian lungfish about fourteen times as much. Neither has five or fourteen times as many genes. The size of a genome says little about how elaborate the organism is, because in most animals and plants the sequences that encode proteins are a small part of the DNA. The rest is introns, a few per cent of regulatory and structural sequence, and a large mass of repeated sequences. Genomes differ in size mainly because they differ in this last part.

## Measuring a genome

The **genome** is the complete DNA of an organism. For a eukaryote its size normally means the nuclear DNA in one haploid set of chromosomes, counted in base pairs; organelle DNA is listed separately. Its mass in picograms is the **C-value**. The two are related by

$$1\ \mathrm{pg}\approx 978\ \mathrm{Mb},$$

where $1\ \mathrm{Mb}=10^6$ and $1\ \mathrm{Gb}=10^9$ base pairs. The human genome, about $3.1\unit{Gb}$, weighs $3100/978\approx3.2\unit{pg}$. A diploid cell before replication has twice that.

The haploid set matters because of polyploidy. A plant with four sets of chromosomes has twice the DNA of a diploid relative in each cell without any new kind of sequence. Comparisons between species must say which quantity they use.

## Two relations between size and gene number

In bacteria, archaea and viruses, genes are packed closely. Most of the DNA codes for something, so a genome twice as large has nearly twice as many genes. In eukaryotes this proportionality breaks down.

![(a) Fitted number of protein-coding genes against genome size, both axes logarithmic. The blue line (bacteria, archaea, viruses, organelles) has a slope near one. The red curve (eukaryotes) flattens as genomes grow; its dashed part is extrapolated. Circles are three individual genomes; the count for Trypanosoma brucei includes all annotated genes. (b) Approximate composition of the human genome: recognisable transposable elements fill at least 45%, protein-coding sequence with its untranslated regions about 2%.](../../../figures/genetics/genes-and-genomes/gene-number-against-genome-size.svg)

The curves are regressions on about 1100 sequenced genomes published in 2009. With $G$ the number of protein-coding genes and $L$ the genome size in kilobases, the fit for non-eukaryotes is

$$\log_{10}G = 0.045+0.977\,\log_{10}L .$$

The slope is close to 1, so the number of genes per kilobase hardly changes. For *Escherichia coli*, $L=4600$, the line gives $G\approx4200$, or one gene every $1.1\unit{kb}$. An average bacterial coding sequence is about a kilobase long, so little room is left between genes.

The curve for eukaryotes flattens. Between $10\unit{Mb}$ and $1\unit{Gb}$ the genome grows a hundredfold, and the fitted number of genes only about fivefold, from $5700$ to $29\,000$. The space per gene rises from about $2$ to about $34\unit{kb}$. The curve is a trend, not a law: for humans it predicts $38\,000$ genes, nearly twice the number usually counted, about $20\,000$.

## What fills a large genome

The human genome is a well-studied example. Its main components overlap, because many repeats lie inside introns, so percentages from different lists must not be added blindly.

- **Protein-coding exons**, with the untranslated regions of the messengers, make up about $1.5$ to $2.5\%$.
- **Introns** cover some $20$ to $40\%$, depending on which transcripts are counted.
- **Genes for functional RNA, promoters, enhancers and other regulatory sequences** are a small part, whose exact size is debated.
- **Interspersed repeats** are copies scattered over the chromosomes. Nearly all derive from *transposable elements*, sequences that can move or copy themselves. Recognisable ones fill about $45\%$ or more, and methods that search for old, degraded copies suggest up to two thirds.
- **Tandem repeats** are short units repeated head to tail: microsatellites of a few bases, minisatellites of tens of bases, and the long satellite arrays around centromeres. They take about $4\%$ in common estimates, more when centromeres are fully sequenced.
- **Pseudogenes** are damaged copies of genes, more than ten thousand of them.

Two families dominate the interspersed repeats. **LINEs**, long elements, form about $17\%$ of the genome in some $500\,000$ copies. **Alu** elements, of about $300$ bases, form about $11\%$. A check on these figures: $0.11\times3.1\times10^9/300\approx1.1\times10^6$ copies of Alu, more than fifty for every protein-coding gene.

## Worked example: human and lungfish

The Australian lungfish, *Neoceratodus forsteri*, has a genome of about $43\unit{Gb}$, in which $31\,120$ protein-coding genes were annotated. Take $1.35\unit{kb}$ as the average coding length of a gene, a typical value for eukaryotes. The coding fraction is the number of genes times this length, divided by the genome size:

$$f_\text{human}=\frac{20\,000\times1.35\times10^3}{3.1\times10^9}\approx0.9\%,\qquad
f_\text{lungfish}=\frac{31\,120\times1.35\times10^3}{43\times10^9}\approx0.1\% .$$

The human value is below the $1.5$ to $2.5\%$ quoted above, mostly because untranslated regions were left out here and human coding sequences are somewhat longer than the average used.

Now compare the two genomes. The ratio of sizes is $43/3.1\approx14$; the ratio of gene counts is $31\,120/20\,000\approx1.6$. The extra $40\unit{Gb}$ must be something else. About $90\%$ of the lungfish genome is repetitive, which is $39\unit{Gb}$. The remaining $4\unit{Gb}$ is of the same order as an entire human genome. Introns have grown too: they average $50\unit{kb}$ in the lungfish and $6\unit{kb}$ in humans. The growth is therefore spread through the genome, within genes and between them.

## Why size varies so much

Among animals genome size varies at least $7000$-fold, and among vertebrates about $350$-fold. That such differences do not follow the complexity of the organism was called the **C-value paradox**. Repeated and other non-coding DNA removes the paradox in its original form: more DNA need not mean more genes. It leaves a real question, sometimes called the C-value enigma: why do some lineages accumulate so much more than others?

Size is the result of a balance. DNA is gained by insertion of transposable elements, by duplication of segments and by duplication of whole genomes. It is lost by deletions, small and large. If gains exceed losses slightly for a long time, the genome grows. For the lungfish lineage the recent average has been estimated at $39\unit{Mb}$ per million years. That is only $39$ base pairs per year, spread over a genome of $43$ billion.

What decides whether an insertion stays? Several influences are discussed, and their relative weight is not settled:

1. **Drift against selection.** An extra kilobase in a genome of gigabases costs the organism very little. If the disadvantage $s$ is smaller than about $1/N_e$, with $N_e$ the effective population size, selection cannot see it and chance decides. With $N_e\approx10^4$, a value often used for the human past, insertions that lower fitness by much less than one part in ten thousand behave almost as neutral. In bacteria $N_e$ is usually far larger, which helps to explain their compact genomes, though a bias of mutation towards deletions also matters.
2. **Activity and control of transposable elements**, which differ between lineages.
3. **Effects of the amount of DNA itself.** Across many groups, larger genomes go with larger cells and slower cell division, so size can be under selection whatever the sequence says.

## How much of it matters?

A sequence can be transcribed or bind a protein without affecting the organism. The word "function" therefore needs a definition. In 2012 the ENCODE project assigned a biochemical activity to $80\%$ of the human genome. Comparisons between mammals, instead, find that roughly $5\%$ is conserved by selection, perhaps up to $9\%$ if sequence constrained only in some lineages is added. The two numbers answer different questions.

The onion offers a simple test for any claim that most DNA is needed. If a proposed role requires a certain amount of DNA in a complex organism, it should also explain why an onion needs $16\unit{Gb}$, and why related species of the same genus differ more than fourfold without polyploidy. Many biologists conclude that a large part of big genomes has no function for the organism, and call it **junk DNA**. Others stress roles still unknown or independent of the sequence. Nobody disputes that some non-coding DNA is essential.

## Common mistakes and limits

- **"Non-coding means useless."** Promoters, enhancers, telomeres, centromeres and genes for ribosomal RNA do not encode proteins and are indispensable.
- **"A larger genome is more advanced."** Size records a history of gains and losses. Some parasites and bacterial symbionts have very small genomes derived from larger ones.
- **"Humans have the most genes."** The nematode *Caenorhabditis elegans*, with about a thousand cells, has a similar number.
- **Sizes are measurements.** For the Australian lungfish, sequencing gives $43\unit{Gb}$, and two older methods gave $52$ and $75\unit{Gb}$. Repeats are the hardest part to assemble, and incomplete assemblies underestimate them.

## Connections

This page builds on [gene structure](gene-structure.md), which explains exons, introns and regulatory regions. *Transposable elements* describes how the most abundant repeats copy themselves. *Genome assembly* shows why repeats longer than a sequencing read are hard to place, and *Genetic drift* treats the fate of nearly neutral insertions.
