---
id: genetics/gene-regulation-and-epigenetics/transcription-factors-and-enhancers
title: "Transcription factors and enhancers"
summary: "How proteins that bind DNA switch genes on at a distance, and how combinations of them give each cell type its own pattern."
prerequisites: [genetics/genes-and-genomes/gene-structure, biochemistry/molecular-genetics/regulation-of-gene-expression]
tags: [genetics, gene-regulation, transcription-factors, enhancers, chromatin]
aliases: ["Fattori di trascrizione", "Enhancer", "Intensificatori della trascrizione"]
references:
  - title: "Biology 2e, Eukaryotic Transcription Gene Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66506/index.cnxml"
    license: "CC-BY-4.0"
    note: "General and specific transcription factors, hundreds per cell, promoter and enhancer positions, looping, Mediator, repressors."
  - title: "Functional Evolution of a cis-Regulatory Module"
    author: "Michael Z. Ludwig et al."
    url: "https://doi.org/10.1371/journal.pbio.0030093"
    license: "CC-BY-4.0"
    note: "PLoS Biology 2005, found through PubMed: factors and 18 binding sites of the eve stripe 2 enhancer, lethal deletion, rescue by enhancers of other species."
  - title: "Molecular Basis of the Function of Transcriptional Enhancers"
    author: "Airat N. Ibragimov, Oleg V. Bylino, Yulii V. Shidlovskii"
    url: "https://doi.org/10.3390/cells9071620"
    license: "CC-BY-4.0"
    note: "Cells 2020, full text through PubMed: pioneer factors on nucleosomal DNA, burst frequency, release of paused polymerase, cohesin, CTCF, enhancer RNA."
  - title: "Enhancer (genetics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Enhancer_(genetics)"
    license: "CC-BY-SA-4.0"
    note: "Size and distance of enhancers, independence of orientation, SV40 enhancer in 1981, loops held by CTCF or YY1, enhancer RNA, Pitx1 in sticklebacks."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Almost every gene transcribed by RNA polymerase II has a promoter, and the polymerase and its general factors are present in nearly all cells of an animal. Yet the genes for haemoglobin are used intensely in the precursors of red blood cells and hardly at all in most other cells. The information that makes the difference lies largely in other stretches of DNA, often far from the gene, and in the proteins that read them. The picture to keep in mind is a small committee: several proteins assemble on a piece of DNA, and the gene responds to the whole group rather than to any one member.

## Two kinds of sequence, two kinds of protein

A **transcription factor**, in the sense used here, is a protein that recognises a short DNA sequence and changes the rate at which a gene is transcribed. It typically has a *DNA-binding domain*, which touches the edges of the base pairs, and one or more *effector domains*, which attract other proteins. Factors that raise transcription are **activators**, those that lower it **repressors**. Many can do either, depending on their partners. The sequence a factor prefers is its **motif**, usually 6 to 12 base pairs long and tolerant of some mismatches.

An **enhancer** is a stretch of DNA, commonly some hundreds of base pairs, that carries binding sites for several factors and raises transcription from a promoter on the same DNA molecule. Three properties, seen when an enhancer is cut out and placed next to a test gene, separate it from a promoter:

- it works at a distance, from a few hundred to about a million base pairs;
- it can lie upstream of the gene, downstream, or inside an intron, even of a neighbouring gene;
- it generally still works when its orientation is reversed.

One of the first was described in 1981 in the virus SV40. Elements that bind repressors and lower transcription in the same manner are called **silencers**, and some elements act as enhancers in one tissue and silencers in another.

## Why one factor is not enough

A single motif carries too little information to mark a place in a large genome. Suppose a factor needs one exact sequence of 8 base pairs, and treat the genome as random, with the four bases equally frequent. Reading both strands, the chance that a site starts at a given position is $2/4^8 = 3.1\times10^{-5}$. In a genome of $3.1\times10^{9}$ base pairs that gives

$$
N = 3.1\times10^{9}\times\frac{2}{4^{8}} \approx 95\,000
$$

sites by chance alone, several for every gene.

Now ask for sites of three different factors in the same window of 500 base pairs. Each has a probability of about $500\times3.1\times10^{-5}=0.015$ of being there, all three together $0.015^3\approx3.6\times10^{-6}$. The genome holds $6.2\times10^{6}$ such windows, so about 22 of them qualify by chance. Requiring a *cluster* of sites turns a vague signal into a specific one. Real motifs are looser and real genomes are not random, so the figures are only orders of magnitude.

## From bound factors to transcription

1. **Access.** Much of the DNA is wrapped in [nucleosomes](../../cell-biology/cell-division/chromosomes-and-chromatin.md), which hide many sites. Some factors, called *pioneer factors*, can bind their sequence on nucleosomal DNA and help to open the region for others.
2. **Assembly.** Further factors bind the exposed sites. They help one another, by touching or by jointly displacing a nucleosome.
3. **Recruitment.** Their effector domains attract **coactivators**. Some are enzymes that acetylate histones or move nucleosomes; another, the large complex **Mediator**, connects the activators with the polymerase and the general factors.
4. **Contact.** The DNA between enhancer and promoter bends into a loop that brings them near each other. Proteins such as cohesin and CTCF shape these loops, and boundaries between chromatin domains reduce contacts with the wrong promoters.
5. **Output.** Polymerase starts more often, or is released more often from a pause just after the start. In many genes transcription comes in bursts, and enhancers seem to act mainly by making bursts more frequent.

How close and how lasting the contact must be is still debated. Active enhancers are often themselves transcribed into short-lived RNAs, whose role is also under discussion.

![(a) Schematic of an enhancer with three bound activators, A, B and C, joined through Mediator and other coactivators to the polymerase at a promoter that may be far away along the DNA; the intervening DNA forms the loop. (b) A computed model: an activator (solid) falls from front to back, repressor R1 (dashed) is present at the front and R2 (dotted) in the middle. The enhancer output is high in a stripe between the repressors, with only a faint trace behind R2.](../../../figures/genetics/gene-regulation-and-epigenetics/enhancer-loop-and-stripe-model.svg)

## Combining two factors: a calculation

Let an enhancer have one site for factor A and one for B. Write $a=c_\text{A}/K_\text{A}$ and $b=c_\text{B}/K_\text{B}$ for the concentrations divided by the dissociation constants. At equilibrium the four states of the DNA occur in the proportions

$$
\text{empty}:\text{A only}:\text{B only}:\text{both} = 1 : a : b : \omega ab .
$$

The first three follow from the definition of $K$. In the last, $\omega$ is the **cooperativity**: how many times more tightly one factor binds when the other is present. The fraction of time with both bound is

$$
P_\text{AB}=\frac{\omega ab}{1+a+b+\omega ab}.
$$

Suppose the gene is active only when both are bound, and take scarce factors, $a=b=0.1$, with an assumed $\omega=100$:

$$
P_\text{AB}=\frac{100\times0.01}{1+0.1+0.1+1}=0.45 .
$$

A cell that lacks either factor has $P_\text{AB}=0$: the enhancer behaves like a logical AND. Without cooperativity ($\omega=1$) the value would be only $0.01/1.21=0.0083$, 55 times lower.

**Checks.** For $\omega=1$ the formula factorises into $\frac{a}{1+a}\cdot\frac{b}{1+b}$, the product of two independent occupancies, as it must. For large $a$ and $b$ it tends to 1. If one of the two gene copies for A is lost and $a$ falls to $0.05$, $P_\text{AB}$ drops to $0.30$, two thirds of its former value. This is one reason why losing a single copy of a transcription factor gene can have visible effects.

## A real enhancer: the second stripe of *even-skipped*

In the early embryo of the fruit fly *Drosophila melanogaster*, the gene *even-skipped* is transcribed in seven stripes, and separate enhancers produce different stripes. The enhancer for the second one has been dissected in detail. Eighteen binding sites were identified in it, for the activators Bicoid (5) and Hunchback (3) and for the repressors Krüppel (6), Giant (3) and Sloppy-paired (1). The activators are abundant over a broad anterior region; Giant and Krüppel are concentrated on either side of the stripe. This enhancer is active where the activators are sufficient *and* the repressors are low. Panel (b) shows that this logic is enough to give a stripe, though none of the inputs has the shape or position of that stripe: two are broad domains and one a gradient. Its curves are illustrative, not measured.

Two experiments show what such an element is worth. Flies homozygous for a deletion of this enhancer, with the coding sequence intact, die as embryos. Adding a copy of the enhancer from *Drosophila pseudoobscura* rescues them about as well as the native one, although only 3 of the 18 sites are fully conserved. The sequence of an enhancer can thus change considerably while its function remains. The degree of kinship is no guarantee, however: the enhancer of *Drosophila erecta*, a much closer relative, failed to rescue in the same test.

## One genome, many cell types

A cell contains hundreds of different transcription factors. Even ten that were simply present or absent would allow $2^{10}=1024$ combinations. A cell type corresponds roughly to a combination that keeps itself going, since many factors activate their own genes and one another's. A gene used in several tissues often has a separate enhancer for each. A mutation in one enhancer can therefore alter one part of the body and spare the others. In several freshwater populations of the threespine stickleback, *Gasterosteus aculeatus*, loss of an enhancer of *Pitx1* active in the pelvic region goes with loss of the pelvic spines, without a need for any change in the protein itself.

## Common mistakes and limits

- **"The enhancer acts on the nearest gene."** Often it does, but it may skip genes. Proximity is a guess to be tested.
- **"A bound factor means an active gene."** Many binding events have no detectable effect.
- **"Enhancers contain the code for the factors."** The factors are encoded elsewhere and diffuse to the site (they act in *trans*); the enhancer acts in *cis*, on its own DNA molecule.
- **"Each cell type has its own enhancers in its genome."** The sequences are the same in nearly all cells; which are accessible and occupied differs.
- The equilibrium model ignores nucleosomes and the energy cells spend on moving them. It shows why combinations are sharp, but does not predict real expression levels.

## Connections

The page extends the control of the promoter in [regulation of gene expression](../../biochemistry/molecular-genetics/regulation-of-gene-expression.md) to the elements around the gene described in [gene structure](../genes-and-genomes/gene-structure.md). *DNA methylation* and *Histone modifications* treat the chemical marks that accompany active and silent regions. *Gene expression profiling* measures the outcome for all genes at once, and *Segmentation in Drosophila* follows the network to which *even-skipped* belongs.
