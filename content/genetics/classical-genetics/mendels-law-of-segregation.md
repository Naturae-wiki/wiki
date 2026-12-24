---
id: genetics/classical-genetics/mendels-law-of-segregation
title: "Mendel's law of segregation"
summary: "The two alleles of a gene separate into different gametes: monohybrid and test crosses and the three-to-one ratio."
prerequisites: [probability-and-statistics/probability/probability-axioms]
tags: [genetics, alleles, monohybrid-cross, test-cross, gametes]
aliases: [legge della segregazione, seconda legge di Mendel, legge della disgiunzione]
references:
  - title: "Biology 2e, Mendel’s Experiments and the Laws of Probability"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66486/index.cnxml"
    license: "CC-BY-4.0"
    note: "Mendel's crosses, publication in 1866, reciprocal crosses, blending theory, and the F2 counts of the seven experiments."
  - title: "Biology 2e, Characteristics and Traits"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66487/index.cnxml"
    license: "CC-BY-4.0"
    note: "Genotype and phenotype, monohybrid cross, F3 result (one third true-breeding), test cross, 2:1 ratio with a recessive lethal."
  - title: "Biology 2e, Laws of Inheritance"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66488/index.cnxml"
    license: "CC-BY-4.0"
    note: "Statement of the law and its basis in the separation of homologous chromosomes in meiosis."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cross a pea line that breeds true for round seeds with one that breeds true for wrinkled seeds, and every seed that results is round. Yet when these seeds grow into plants and the plants fertilise themselves, some of the seeds they bear are wrinkled again, as wrinkled as those of the grandparent. Whatever causes the wrinkled form was not diluted by a generation spent in a round seed. The law of segregation explains this: hereditary information comes in discrete units, an individual carries two for each gene, and the two part company, undamaged, when gametes are made. The picture to keep in mind is a coin with a different allele on each face, tossed once for every gamete.

## Genes, alleles and the statement of the law

A **gene** occupies a definite place, a *locus*, on a chromosome. Its alternative versions are **alleles**. A *diploid* organism has chromosomes in pairs, one member from each parent, and so has two alleles at most loci. A **gamete** (an egg cell or a sperm cell) is *haploid*: it has one chromosome of each pair, and one allele.

Take a gene with alleles $R$ and $r$. The pair an individual carries is its **genotype**. The genotypes $RR$ and $rr$ are *homozygous*; $Rr$ is *heterozygous*. What can be observed, here the shape of the seed, is the **phenotype**. The allele $R$ is *dominant* over $r$, and $r$ *recessive*, if $Rr$ has the same phenotype as $RR$.

**Law of segregation.** The two alleles of a gene in a diploid individual separate when gametes are formed, so that each gamete receives one of them, and each allele is received with probability $\tfrac12$.

For a heterozygote this says

$$P(\text{gamete } R)=P(\text{gamete } r)=\tfrac12 .$$

For a homozygote the law still holds, but it is invisible, since the two alleles are alike. The statement does not mention dominance: segregation concerns what enters a gamete, dominance concerns what an individual looks like.

## The mechanism: homologous chromosomes separate

Mendel published his crosses in 1866 without knowing what carried his units. The physical basis is *meiosis*, the pair of cell divisions that leads to haploid cells:

1. The two chromosomes of a pair, called homologous, are copied. The cell of a heterozygote now holds four copies of the gene, two $R$ and two $r$.
2. The homologous chromosomes pair up, and each pair is oriented towards the two poles of the cell at random.
3. In the first division the homologous chromosomes go to opposite poles. In the second, the two copies in each chromosome separate.
4. The result is four haploid nuclei, two with $R$ and two with $r$.

If a single exchange of segments has taken place between the gene and the centromere, the region that is pulled to the pole, $R$ and $r$ part in the second division instead of the first. The count is still two and two. The probability $\tfrac12$ for a gamete follows from this equality, provided that both kinds of product are equally likely to become working gametes and to take part in fertilisation.

## The monohybrid cross and the 3:1 ratio

A **monohybrid cross** follows one gene. Cross two true-breeding lines, $RR$ and $rr$. The first gives only $R$ gametes, the second only $r$, so the whole first generation, $F_1$, is $Rr$ and shows the dominant phenotype.

Now let the $F_1$ plants fertilise themselves, or cross them with one another. Assume that fertilisation is random: which allele the egg cell carries has no influence on which the pollen brings. The two events are then independent, and their probabilities multiply:

$$P(RR)=\tfrac12\cdot\tfrac12=\tfrac14,\qquad P(rr)=\tfrac12\cdot\tfrac12=\tfrac14 .$$

A heterozygote arises in two mutually exclusive ways, $R$ from the egg cell and $r$ from the pollen or the reverse, and their probabilities add:

$$P(Rr)=\tfrac14+\tfrac14=\tfrac12 .$$

The three sum to 1, as they must. The second generation, $F_2$, therefore has genotypes in the ratio $1:2:1$. If $R$ is dominant, the first two look alike:

$$P(\text{dominant phenotype})=\tfrac14+\tfrac12=\tfrac34,\qquad P(\text{recessive phenotype})=\tfrac14 .$$

This is the $3:1$ ratio. The *Punnett square* in panel (a) is the same calculation as a table: gametes along the edges, one product in each cell.

![(a) Punnett square for the cross between two heterozygotes: each cell has probability 1/2 × 1/2 = 1/4, and three of the four cells contain at least one R and are round. (b) Fraction of F₂ with the dominant trait in Mendel's seven experiments (dots), with n the number of offspring scored and bars of two standard deviations on each side. All seven bars cross the dashed line at 3/4, and they are shorter where n is larger.](../../../figures/genetics/classical-genetics/monohybrid-cross-and-mendels-counts.svg)

## Check against Mendel's counts

In the garden pea, *Pisum sativum*, Mendel counted 5474 round and 1850 wrinkled seeds in the $F_2$, a total of $n=7324$. The law predicts $\tfrac34\times7324=5493$ and $\tfrac14\times7324=1831$. The observed ratio is $5474/1850=2.96$.

Is a discrepancy of 19 seeds large? For $n$ independent offspring, each dominant with probability $p$, the count of dominants scatters around $np$ with standard deviation $\sqrt{np(1-p)}$, a property of the [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). Here

$$\sqrt{7324\times\tfrac34\times\tfrac14}\approx 37 ,$$

so a miss of 19 is about half a standard deviation, well within chance. Panel (b) repeats the comparison for all seven characters. The least precise ratio, $428:152=2.82$ for pod colour, comes from the smallest sample.

The $3:1$ ratio alone does not show that the round seeds are of two kinds. The next generation does. Among the $F_2$ with the dominant phenotype, the fraction of heterozygotes should be

$$P(Rr\mid\text{dominant})=\frac{1/2}{3/4}=\frac23 .$$

Mendel let such plants self-fertilise, following seed colour, and found that about a third bred true while two thirds again gave both types. The hidden $1:2:1$ is there.

## The test cross: reading a hidden genotype

A round-seeded plant may be $RR$ or $Rr$. A **test cross** mates it with $rr$. The tester supplies only $r$, so the phenotype of each offspring reveals the allele received from the plant under test:

- $RR\times rr$ gives only $Rr$, all round;
- $Rr\times rr$ gives $\tfrac12\,Rr+\tfrac12\,rr$, a $1:1$ ratio. This is the $\tfrac12$ of the law seen directly.

One wrinkled offspring proves that the plant is $Rr$ (setting aside a new mutation or stray pollen). Round offspring never quite prove that it is $RR$. Suppose the plant is a round $F_2$, so that it is $Rr$ with probability $\tfrac23$, and that all of 5 test-cross offspring are round. A heterozygote does this with probability $(1/2)^5=1/32$, a homozygote with probability 1. By Bayes' theorem

$$P(Rr\mid 5\text{ round})=\frac{\tfrac23\cdot\tfrac1{32}}{\tfrac23\cdot\tfrac1{32}+\tfrac13\cdot1}=\frac{1}{17}\approx0.059 .$$

With no offspring the formula returns $\tfrac23$, the starting value; as their number grows it tends to zero.

## Common mistakes and limits

- **"Three out of every four."** The ratio is a probability for each offspring, not a quota. Two heterozygous parents with four children have exactly one $rr$ child with probability $4\times\tfrac14\times(\tfrac34)^3\approx0.42$, and none with probability $(\tfrac34)^4\approx0.32$.
- **"Dominant means common, strong or beneficial."** Dominance only describes the phenotype of the heterozygote. A dominant allele can be rare or harmful.
- **"A 3:1 ratio is the law."** The law is the $1:1$ ratio of gametes. The $3:1$ ratio also needs two heterozygous parents, complete dominance, random fertilisation and equal survival. If $Rr$ looks different from both homozygotes, the phenotypes appear as $1:2:1$; if $R$ is dominant but $RR$ dies before it is counted, the survivors appear as $2:1$. Segregation is normal in both cases.
- **Real exceptions.** Homologous chromosomes sometimes fail to separate, and a gamete then gets two copies or none. Some alleles bias meiosis or disable gametes that lack them, and reach clearly more than half of the offspring (*meiotic drive*). Genes in mitochondria and chloroplasts do not segregate in this way, and a gene with one copy in an individual, like most genes on the X chromosome of a male mammal, has no partner to separate from.

## Connections

The derivation uses only the product rule, the sum rule and Bayes' theorem from the [probability axioms](../../probability-and-statistics/probability/probability-axioms.md). *Mendel's law of independent assortment* asks what happens when two genes are followed together. *Dominance and multiple alleles* changes the step from genotype to phenotype while leaving segregation intact, and *Sex chromosomes and sex linkage* treats genes without a matching partner. Applied to a whole population mating at random, the same multiplication of gamete probabilities gives the *Hardy–Weinberg equilibrium*; applied to relatives, the factor $\tfrac12$ per generation is the basis of relatedness in *kin selection*.
