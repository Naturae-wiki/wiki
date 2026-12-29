---
id: genetics/gene-regulation-and-epigenetics/dna-methylation
title: "DNA methylation"
summary: "The marking of cytosines in DNA, how the pattern is copied at each division, and its link with silent genes."
prerequisites: [cell-biology/cell-division/chromosomes-and-chromatin, genetics/genes-and-genomes/gene-structure]
tags: [genetics, epigenetics, dna-methylation, cpg-islands, gene-silencing]
aliases: ["Metilazione del DNA", "Isole CpG"]
references:
  - title: "Biology 2e, Eukaryotic Epigenetic Gene Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66505/index.cnxml"
    license: "CC-BY-4.0"
    note: "Methylation of cytosine in CG pairs, CpG islands in promoters, link with deacetylated histones and silent genes; persistence through divisions."
  - title: "The Growing Complexity of UHRF1-Mediated Maintenance DNA Methylation"
    author: "Xie, Qian"
    url: "https://doi.org/10.3390/genes9120600"
    license: "CC-BY-4.0"
    note: "Found through PubMed: C5 of cytosine, DNMT1, 3A, 3B, 3L, TET products, UHRF1 binding hemimethylated DNA, H3 ubiquitination, two ways to repress."
  - title: "DNA methylation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/DNA_methylation"
    license: "CC-BY-SA-4.0"
    note: "About 75% of CpGs methylated, CpGs at 21% of expectation, island criteria, gene bodies, mouse knockouts, bisulfite, yeast, worm and fly, adenine in bacteria."
  - title: "Do social insects support Haig's kin theory for the evolution of genomic imprinting?"
    author: "Pegoraro, Marshall, Lonsdale, Mallon"
    url: "https://doi.org/10.1080/15592294.2017.1348445"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: loss of methylation after fertilisation, active (TET3) and passive; below 2% of CpGs methylated in Hymenoptera, mostly in gene bodies."
  - title: "Acetylation- and Methylation-Related Epigenetic Proteins in the Context of Their Targets"
    author: "Javaid, Choi"
    url: "https://doi.org/10.3390/genes8080196"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: methyl donor, DNMT3 proteins bind histone H3 when lysine 4 is unmethylated, MeCP2 recruits histone deacetylases."
  - title: "On the length, weight and GC content of the human genome"
    author: "Piovesan et al."
    url: "https://doi.org/10.1186/s13104-019-4137-z"
    license: "CC-BY-4.0"
    note: "BMC Research Notes 2019, found through PubMed: 40.9% G+C and 3.09 billion base pairs in the human reference chromosomes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A liver cell that divides gives two liver cells, although its DNA holds the instructions for every other cell type too. Something besides the base sequence must therefore pass from mother cell to daughter. One carrier of this extra information is a small chemical mark on the DNA itself: a methyl group attached to some of the cytosines. The picture to keep in mind is a printed text with pencil dots over certain letters. The dots do not change what is written. They change how it is read, and a dedicated enzyme redraws them each time the text is copied.

## The mark and where it sits

In animals the methyl group is attached to carbon 5 of cytosine, giving **5-methylcytosine**. The donor is S-adenosylmethionine, and the enzymes are **DNA methyltransferases**, or DNMTs. The added group points into the major groove, away from the hydrogen bonds. Methylcytosine still pairs with guanine and the sequence is unchanged, but a protein that touches the edge of the base can feel the difference.

In mammals most of the methylated cytosines are followed by a guanine on the same strand. This two-letter sequence is called a **CpG site**, where p is the phosphate between the two bases. It has a useful symmetry: the complement of CG, read in its own 5′ to 3′ direction, is again CG. Every site thus has one cytosine on each strand, and three states are possible:

- **fully methylated**, with both cytosines marked;
- **hemimethylated**, with one marked;
- **unmethylated**, with neither.

About 75% of CpG sites in mammalian body cells are methylated. The main exceptions are **CpG islands**, stretches where the sequence is unusually dense. A common definition asks for more than 200 base pairs, a G+C content above 50%, and at least 0.6 times the CpG sites expected by chance. Some 60 to 70% of human genes have an island at their promoter, and most of these islands are unmethylated, whether or not the gene is active at the time.

## How the pattern is copied

Two tasks are shared among different enzymes, though the division is not strict.

**Setting the pattern.** DNMT3A and DNMT3B can methylate sites that carry no mark. This is **de novo** methylation, and it lays down much of the pattern in the early embryo and in germ cells. A relative without catalytic activity, DNMT3L, stimulates them.

**Keeping it.** Replication separates the two strands and pairs each with a new one, made from ordinary cytosine. What follows is the key step:

1. A fully methylated site becomes hemimethylated in both daughter molecules.
2. The protein **UHRF1** recognises hemimethylated DNA. It also attaches ubiquitin to nearby histone H3.
3. **DNMT1**, which on its own is held in an inactive shape, is recruited by UHRF1 and by the ubiquitinated histone, and is activated.
4. DNMT1 methylates the new strand opposite the old mark. The site is fully methylated again.

A site that was bare before replication is bare on both strands afterwards. It gives UHRF1 nothing to bind, so it tends to stay bare. The old strand serves as a template for the mark, just as it does for the sequence.

**Removing it.** If DNMT1 is absent or kept away, the mark is diluted at each division; this is *passive* loss. TET enzymes can also oxidise methylcytosine in steps. The products are poor templates for DNMT1, or are cut out by DNA repair and replaced with plain cytosine. In mammals, most of the methylation of egg and sperm is lost soon after fertilisation, and a new pattern is then built.

![Left: a DNA duplex with three CpG sites, the outer two methylated on both strands. After replication the new strand, dashed, is bare; UHRF1 and DNMT1 then mark it opposite each old mark and leave the middle site alone. Right: computed methylation level over 60 divisions. Without upkeep it halves each time. With 98% accurate copying alone it still drifts down. With some de novo methylation as well, it approaches 0.75 from above and from below.](../../../figures/genetics/gene-regulation-and-epigenetics/maintenance-of-cpg-methylation.svg)

## Worked example: why copying alone is not enough

Let $m$ be the fraction of cytosines methylated in a set of similar CpG sites. After replication, half of the strands are old and half are new. The old ones keep the level $m$. On a new strand, a cytosine opposite a marked one is methylated with probability $\mu$, and one opposite a bare one with probability $\delta$, the de novo rate. The new strands therefore have level $\mu m+\delta(1-m)$, and the average of old and new is

$$m' = \tfrac12 m+\tfrac12\left[\mu m+\delta(1-m)\right] = \frac{1+\mu-\delta}{2}\,m+\frac{\delta}{2}.$$

**No upkeep.** With $\mu=\delta=0$, $m'=m/2$: a tenth of a per cent remains after ten divisions, since $2^{-10}\approx0.001$.

**Copying only.** Assume $\mu=0.98$ and $\delta=0$. The factor is $0.99$, and $0.99^{n}=\tfrac12$ gives $n\approx69$. Even with 2% of failures the pattern fades within the life of a tissue that divides often.

**Copying with de novo methylation.** A steady level needs $m'=m$. Solving,

$$m^{*}=\frac{\delta}{1-\mu+\delta}.$$

With $\mu=0.98$ and $\delta=0.06$ this gives $0.06/0.08=0.75$, whatever the starting level. The distance from $m^{*}$ shrinks by the factor $(1+0.98-0.06)/2=0.96$ per division, and so halves in about 17.

Our rates were chosen to give the typical mammalian level; they are not measurements. The lesson is in the form of the result. A region stays bare over many divisions only if something keeps $\delta$ very low there, or removes new marks as they appear. At active promoters the histones do part of this, because histone H3 methylated at lysine 4 repels the DNMT3 enzymes. The limiting cases also make sense: $\mu=1$ with $\delta>0$ ends at $m^*=1$, and $\mu=1$ with $\delta=0$ preserves any level.

## Check: the missing CpG sites

Methylation leaves a trace in the genome. Cytosine that loses its amino group turns into uracil, which is foreign to DNA and is efficiently repaired. Methylcytosine that does so turns into thymine, a normal base. Over many generations methylated CpG sites in the germ line tend to mutate to TG, or to CA when the change is on the other strand.

Take a genome with 41% G+C, so that C and G each have frequency $0.205$. If neighbours were independent, CG would start at a fraction $0.205^2=0.042$ of positions, once every 24 bases. The observed frequency in the human genome is about 21% of that, or $0.0088$: once in about 113 bases. In $3.1\times10^{9}$ base pairs this makes some 27 million sites instead of 130 million. Islands that are unmethylated in the germ line have largely escaped this loss, which is a reason why they stand out.

## The link with silent genes

A methylated promoter island usually goes with a silent gene. Two mechanisms contribute. The methyl group can block a transcription factor whose binding site contains CpG. It can also attract proteins with a methyl-binding domain, such as MeCP2, which bring in histone deacetylases and so favour closed chromatin.

The order of events varies. A gene is often shut down first by other means, and methylation then locks the silence in place. Many genes are switched off with an island that remains unmethylated. The mark matters for development: mouse embryos without DNMT1 die at about day 9. It also keeps many transposable elements silent.

## Common mistakes and limits

- **"Methylated means off."** This holds for promoter islands as a tendency. The *bodies* of highly transcribed genes are often heavily methylated.
- **"Methylation is a mutation."** The sequence is unchanged and the mark can be removed. It does, however, raise the chance of a later mutation.
- **"All organisms do it like mammals."** The yeast *Saccharomyces cerevisiae*, the worm *Caenorhabditis elegans* and the fly *Drosophila melanogaster* have little or none. In the bees, ants and wasps studied, under 2% of CpG sites are marked, mostly in gene bodies. Plants also methylate cytosines outside CpG, and many bacteria methylate adenine.
- **"A level of 0.75 means three quarters of a mark."** A single cytosine is marked or not. Intermediate levels are averages over sites, strands and cells.
- **Measurement.** Bisulfite converts plain cytosine to uracil and spares methylcytosine, so sequencing can tell them apart. The basic method does not separate methylcytosine from its first oxidation product.
- The model treats sites as independent. Real neighbours influence one another.

## Connections

The page builds on [chromosomes and chromatin](../../cell-biology/cell-division/chromosomes-and-chromatin.md) and on the promoters described in [gene structure](../genes-and-genomes/gene-structure.md). The hemimethylated stage follows from semiconservative [DNA replication](../../biochemistry/molecular-genetics/dna-replication.md), and the loss of CpG sites is seen today as a hot spot in the [mutation rate](../mutation-and-repair/mutation-rate.md). *Histone modifications* treats the marks that work together with this one. *Genomic imprinting* and *X-chromosome inactivation* are two cases in which the two copies of a gene carry different methylation, and one is silent while the other, in the same nucleus, is active.
