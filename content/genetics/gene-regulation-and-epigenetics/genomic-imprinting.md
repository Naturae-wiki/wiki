---
id: genetics/gene-regulation-and-epigenetics/genomic-imprinting
title: "Genomic imprinting"
summary: "Genes expressed only from the copy of one parent, the methylation that marks them, and why imprinting may have evolved."
prerequisites: [genetics/gene-regulation-and-epigenetics/dna-methylation, genetics/classical-genetics/mendels-law-of-segregation]
tags: [genetics, epigenetics, imprinting, dna-methylation, parental-conflict]
aliases: ["Imprinting genomico", "Imprinting genetico"]
references:
  - title: "Do social insects support Haig's kin theory for the evolution of genomic imprinting?"
    author: "Pegoraro, Marshall, Lonsdale, Mallon"
    url: "https://doi.org/10.1080/15592294.2017.1348445"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: kinship theory and its limits, Mest in mice, ICRs, CTCF at H19/IGF2, ZFP57, demethylation after fertilisation, plants."
  - title: "Is ZFP57 binding to H19/IGF2:IG-DMR affected in Silver-Russell syndrome?"
    author: "Sparago, Cerrato, Riccio"
    url: "https://doi.org/10.1186/s13148-018-0454-7"
    license: "CC-BY-4.0"
    note: "Found through PubMed: CTCF on the bare maternal copy, ZFP57 on the methylated paternal copy; shares of the two growth syndromes with altered methylation."
  - title: "Synthetic DNA fragments bearing ICR cis elements become differentially methylated and recapitulate genomic imprinting in transgenic mice"
    author: "Matsuzaki et al."
    url: "https://doi.org/10.1186/s13072-018-0207-z"
    license: "CC-BY-4.0"
    note: "Found through PubMed: shared 3' enhancer, insulator made by CTCF on the maternal H19 ICR, two stages of upkeep after fertilisation."
  - title: "Retrotransposon silencing by DNA methylation can drive mammalian genomic imprinting"
    author: "Suzuki et al."
    url: "https://doi.org/10.1371/journal.pgen.0030055"
    license: "CC-BY-4.0"
    note: "Abstract read through PubMed: among mammals only eutherians and marsupials have imprinting, not the platypus; origin in the repression of foreign DNA."
  - title: "Genomic imprinting"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genomic_imprinting"
    license: "CC-BY-SA-4.0"
    note: "228 human and 260 mouse genes (2019), mouse embryos with two maternal or two paternal genomes, erasure in the germ line, rival hypotheses, platypus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In Mendel's crosses it makes no difference which parent an allele comes from. A pea plant $Rr$ is the same whether $R$ arrived with the pollen or with the egg. For most genes this is true of mammals as well. For a small set it is not: the copy from one parent is used, and the copy from the other is kept silent, although both may have the same sequence. The gene behaves as if it remembered its origin. The picture to keep in mind is a stamp, *from mother* or *from father*, put on the chromosome in the parent's germ cells, respected in the child's body, and replaced when the child makes its own eggs or sperm.

## What imprinting is

A gene is **imprinted** if its expression depends on the sex of the parent that transmitted it. It is called *paternally expressed* if the copy from the father is active, and *maternally expressed* in the opposite case. In some genes the silencing is complete, in others partial, and often it occurs only in certain tissues or stages.

Counts published by 2019 gave 228 imprinted genes in humans and 260 in mice, about 1% of the total. Many lie in clusters and are active in the placenta or the brain. Imprinting also occurs in flowering plants, mostly in the endosperm, the tissue that feeds the embryo.

In *sex linkage* the gene lies on a sex chromosome. In a *maternal effect* the mother's own genotype acts through the contents of the egg. In imprinting the gene is usually on an ordinary chromosome, and what counts is the route by which each copy came.

## The life cycle of an imprint

The mark must differ between egg and sperm, last through the divisions of the body, and be reversible. [DNA methylation](dna-methylation.md) at **imprinting control regions**, or ICRs, meets these demands in mammals. (At a few loci a histone mark, H3K27 methylation, appears to serve instead.)

1. **Erasure.** In the cells of an embryo that will give rise to its eggs or sperm, the marks inherited from both parents are removed.
2. **Writing.** While eggs or sperm form, de novo methyltransferases methylate one set of ICRs in females and another in males. All the gametes of one individual thus carry the marks of that individual's own sex.
3. **Survival.** After fertilisation most methylation in the genome is lost. The marked ICRs are spared. The protein **ZFP57** binds a short methylated sequence found in many of them and brings in partners, among them DNA methyltransferases. The bare copy must in turn be protected from the wave of new methylation that follows.
4. **Upkeep.** From then on the mark is copied at each division, as in the rest of the genome.
5. **Reading.** In each cell the mark decides which copy is expressed.

## Reading the mark: H19 and Igf2

*Igf2* encodes a growth factor active in the fetus. *H19*, its neighbour, produces an RNA that is not translated and is thought to restrain growth. They share an enhancer on the far side of *H19*, and an ICR lies between the two genes.

- On the **maternal** chromosome the ICR is bare. The protein CTCF binds it and acts as an insulator: the enhancer cannot reach *Igf2*, and activates *H19* instead.
- On the **paternal** chromosome the ICR is methylated. CTCF cannot bind, the enhancer reaches *Igf2*, and *H19* is silent.

Here methylation of the control region switches a gene *on*. The "silent" mark blocks a blocker. Other clusters work differently, often through a long non-coding RNA that is made from one copy and silences its neighbours.

![Left: on the maternal chromosome CTCF sits on the bare control region and the enhancer activates H19; on the paternal chromosome the region is methylated and the enhancer reaches Igf2. Right: marginal benefit of a growth factor falls as its amount x grows. It meets the cost line of the maternal allele at x = 1.39 and the lower line of the paternal allele at x = 2.08, so the paternal allele favours more.](../../../figures/genetics/gene-regulation-and-epigenetics/igf2-insulator-and-kinship-optima.svg)

## Worked example: crosses with an imprinted gene

Take a paternally expressed gene needed for normal growth, with a working allele $D$ and a disabled one $d$. An animal is small if the copy *from its father* is $d$, whatever the other copy is. By the [law of segregation](../classical-genetics/mendels-law-of-segregation.md) a heterozygote passes on each allele with probability $\tfrac12$.

| Mother | Father | Offspring genotypes | Small |
|---|---|---|---|
| $Dd$ | $DD$ | $\tfrac12\,DD$, $\tfrac12\,Dd$ | none |
| $DD$ | $Dd$ | $\tfrac12\,DD$, $\tfrac12\,Dd$ | $\tfrac12$ |
| $Dd$ | $Dd$ | $\tfrac14\,DD$, $\tfrac12\,Dd$, $\tfrac14\,dd$ | $\tfrac12$ |

The first two crosses are reciprocal and give the same genotypes, yet different phenotypes. In the third, the ratio is 1:1 instead of 3:1, since the outcome depends only on which allele the father gave.

Follow the allele further. A son of the first cross who carries $d$ is of normal size, because his copy came from his mother. He erases her mark and writes a paternal one, so half of his offspring by a $DD$ female are small. A small daughter, on the other hand, has no small offspring with a $DD$ male. The trait can vanish for generations of transmission through females and return through a male.

Segregation is untouched: the alleles still separate one to one. What fails is a different assumption, that a heterozygote has the same phenotype whichever way round it was formed.

**Comparison with observation.** In mice, inactivating the paternal copy of the gene *Mest* gives smaller pups, as expected for a paternally expressed gene that promotes growth. A broader test came from embryos built by moving nuclei between fertilised mouse eggs. Those with two maternal or two paternal genomes had full diploid sets, yet they failed to develop to term. The two parental genomes are not equivalent.

## Why might it have evolved?

Using one copy has a cost: a harmful recessive mutation in that copy is exposed. Something must outweigh it. The most widely discussed proposal is the **kinship theory** of David Haig. It applies where offspring draw on the mother's resources and her young may have different fathers.

Let $x$ be the amount of a growth factor made by the offspring. It brings the offspring a benefit $B(x)=1-\mathrm{e}^{-x}$, with diminishing returns, and costs the mother's other young $C(x)=cx$. An allele gains through a sib only if the sib carries a copy of it. For the allele from the mother that probability is $\tfrac12$. For the allele from the father it is $\tfrac{p}{2}$, where $p$ is the chance that the sib has the same father. Each allele is favoured to raise $x$ until marginal benefit equals weighted marginal cost:

$$\mathrm{e}^{-x_\text{m}}=\frac{c}{2},\qquad \mathrm{e}^{-x_\text{p}}=\frac{cp}{2}
\quad\Rightarrow\quad x_\text{p}-x_\text{m}=\ln\frac1p .$$

With $c=0.5$ and $p=0.5$, $x_\text{m}=\ln 4\approx1.39$ and $x_\text{p}=\ln 8\approx2.08$. If the total lies between the two, selection lowers the output of maternal copies and raises that of paternal ones. This stops when the maternal copy is silent and the paternal one makes $x_\text{p}$. For a gene that *restrains* growth the roles are reversed.

**Limiting case.** If all the young share one father, $p=1$, the optima coincide and the conflict disappears.

*Igf2*, *H19* and *Mest* fit the prediction, and so does the abundance of imprinting in placenta and endosperm. In the platypus, which lays eggs, searches have not found it. The theory is still debated. Rival or complementary ideas include *coadaptation* between mother and offspring, and an origin in the defence against foreign DNA.

## When the imprint goes wrong

An imprinted gene has one working copy, so a single fault can be enough. In humans, methylation of the maternal *H19/IGF2* region makes both copies of *IGF2* active; this is found in 5 to 10% of cases of Beckwith–Wiedemann syndrome, a condition of overgrowth. Loss of methylation from the paternal copy, with too little *IGF2*, is found in 40 to 60% of cases of Silver–Russell syndrome, a condition of poor growth.

## Common mistakes and limits

- **"Imprinted means maternal copy off."** Genes of both kinds exist, sometimes side by side.
- **"Maternally expressed genes are for daughters."** Sons and daughters both use the copy from the mother. Sex matters when they form gametes.
- **"Imprinting is a kind of dominance."** Dominance depends on which alleles are present, imprinting on where they came from.
- **"It is a permanent change."** It lasts one generation, then it is rewritten.
- The model takes simple forms for benefit and cost, and shows a direction of selection. It does not prove the history of any gene.

## Connections

The page combines the copying of [DNA methylation](dna-methylation.md) with [Mendel's law of segregation](../classical-genetics/mendels-law-of-segregation.md). *X-chromosome inactivation* is a related case in which one whole chromosome is silenced, in most tissues of placental mammals without regard to the parent of origin. *Non-Mendelian inheritance in disease* describes Prader–Willi and Angelman syndromes, and *kin selection* develops the idea of weighting costs by relatedness.
