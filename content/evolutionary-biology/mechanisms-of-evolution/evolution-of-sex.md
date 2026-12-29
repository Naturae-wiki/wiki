---
id: evolutionary-biology/mechanisms-of-evolution/evolution-of-sex
title: "Evolution of sex"
summary: "The twofold cost of sexual reproduction and the advantages of recombination that may repay it."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation, cell-biology/cell-division/meiosis]
tags: [evolution-of-sex, recombination, cost-of-males, mullers-ratchet, red-queen]
aliases: ["evoluzione del sesso", "evoluzione della riproduzione sessuale", "costo doppio del sesso"]
references:
  - title: "The two-fold cost of sex: Experimental evidence from a natural system"
    author: "Amanda K. Gibson, Lynda F. Delph, Curtis M. Lively"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6089407/"
    license: "CC-BY-4.0"
    note: "Maynard Smith's cost of males, recursion with cost c, snail experiment: 29% asexual, 1.60-fold rise, c = 2.14 (1.81 to 2.55), clones and parasites."
  - title: "Evolution of sexual reproduction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Evolution_of_sexual_reproduction"
    license: "CC-BY-SA-4.0"
    note: "Muller's ratchet, Kondrashov's hypothesis and mutation rates, C. elegans with a coevolving bacterium (2011), evidence against the Red Queen in geckos."
  - title: "Biology 2e, Sexual Reproduction"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66484/index.cnxml"
    license: "CC-BY-4.0"
    note: "Sex in most eukaryotes, rarity of exclusively asexual multicellular organisms, open question, Red Queen hypothesis."
  - title: "Biology 2e, Superphylum Lophotrochozoa: Flatworms, Rotifers, and Nemerteans"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66396/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bdelloid rotifers reproduce only by parthenogenesis, apparently for millions of years, and all are female."
  - title: "The power of randomization by sex in multilocus genetic evolution"
    author: "Liudmyla Vasylenko, Marcus W. Feldman, Adi Livnat"
    url: "https://doi.org/10.1186/s13062-020-00277-0"
    license: "CC-BY-4.0"
    note: "Fisher-Muller theory (Fisher 1930, Muller 1932): sex combines beneficial mutations that arose in different individuals, which asexuals must acquire in series."
  - title: "Biology 2e, Reproduction Methods"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66668/index.cnxml"
    license: "CC-BY-4.0"
    note: "Parthenogenesis occurs in water fleas and aphids, among other invertebrates (their occasional sexual generations are not mentioned)."
  - title: "Genomic imprinting"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genomic_imprinting"
    license: "CC-BY-SA-4.0"
    note: "No natural case of parthenogenesis is known in mammals, because of imprinted genes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Here is a puzzle of accounting. A female who could produce daughters by herself, copies of her own genome, would need no male, and each of her daughters could do the same. A sexual female of equal fertility spends about half of her offspring on sons, who bear no young. The lineage without sons should grow twice as fast and take over. Yet most eukaryotes reproduce sexually at least at times, and multicellular species that never do are rare. Something must repay the cost. The leading candidates all concern what [meiosis](../../cell-biology/cell-division/meiosis.md) and fertilisation do to combinations of genes: they take successful genomes apart and deal the pieces again.

## The cost of males

The argument was put into mathematical form by John Maynard Smith in the 1970s. Consider a population with separate sexes, in which males contribute only sperm. Let a mutation make some females asexual. Assume that every female, sexual or not, leaves the same number $k$ of surviving offspring; this is the *all else equal* assumption. Half of the offspring of a sexual female are sons.

Let there be $N_a$ asexual females and $N_s$ sexual individuals, of which $N_s/2$ are female. In the next generation

$$
N_a' = k\,N_a, \qquad N_s' = k\,\frac{N_s}{2} .
$$

Per individual, the asexual form has twice the [fitness](fitness-and-adaptation.md) of the sexual one. More generally, let the ratio of the two be $c$, the **cost of sex**. If $q$ is the frequency of asexuals, then $q' = W_a q/[W_a q + W_s(1-q)]$, and dividing by $W_s$ gives

$$
q' = \frac{c\,q}{1 + (c-1)\,q}, \qquad \frac{q'}{1-q'} = c\,\frac{q}{1-q} .
$$

The odds of being asexual are multiplied by $c$ every generation. With $c = 2$, a clone that starts as 1 in 10 000 reaches one half after $\log_2 9999 = 13.3$ generations, and exceeds 99% after 20.

**Limiting cases.** With $c = 1$ nothing changes. When $q$ is small, $q' \approx c\,q$, so a rare clone doubles its frequency if $c = 2$. When $q$ is near 1 there is little left to gain.

The factor of two is not universal. It is the *cost of males*, and it shrinks if fathers provide care or food that lets a couple raise more young. Where the fusing gametes are equal in size and both parents contribute equally, as in many single-celled eukaryotes, there is no such cost. Other costs include finding a mate and breaking up gene combinations that have just proved themselves.

## Worked example: measuring the cost in snails

The New Zealand freshwater snail *Potamopyrgus antipodarum* has sexual and asexual females living side by side. Gibson, Delph and Lively put 800 young snails from a lake into each of 24 outdoor tanks, over four years, and compared parents with offspring. Asexuals were on average 29% of the parents, and their frequency rose by a factor of 1.60.

Is that less than a twofold cost? The model predicts, for $c = 2$ and $q = 0.29$,

$$
q' = \frac{2 \times 0.29}{1 + 0.29} = 0.45, \qquad \frac{q'}{q} = 1.55 .
$$

A clone that is already common cannot double its share, so 1.60 is what a twofold cost should look like. Working back from the averages, $q' = 1.60 \times 0.29 = 0.464$ gives $c = \frac{0.464/0.536}{0.29/0.71} = 2.1$. The authors' full analysis of the 24 tanks gave $c = 2.14$, with a 95% confidence interval from 1.81 to 2.55. That sexual snails persist in the lake therefore needs an explanation.

![Left: model spread of asexual females from 1 in 10,000. With a cost of sex c = 2 (solid) they pass one half in about 13 generations, with 1.5 (dashed) in about 23, and with 1.1 (dotted) they are still rare after 60. Right: simulated populations of 500 genomes. Without sex the mean number of harmful mutations (solid) and the number in the least loaded genome (dotted) keep climbing; with sex (dashed) the mean settles near 5.](../../../figures/evolutionary-biology/mechanisms-of-evolution/cost-of-sex-and-mullers-ratchet.svg)

## What recombination can and cannot do

It is often said that sex is favoured because it creates variation. This needs care. Recombination does not make new alleles, and it does not change their frequencies. It moves combinations towards random association. Whether that increases variation in fitness depends on where the population starts.

Take haploid genomes with two genes, each with a better allele, $A$ and $B$, that multiplies fitness by 1.1. Suppose that half of the population is $Ab$ and half $aB$. Every individual has fitness 1.1, and selection has nothing to work on. After one round of mating with free recombination, the types $AB$, $Ab$, $aB$ and $ab$ have frequencies 0.125, 0.375, 0.375 and 0.125, with fitnesses 1.21, 1.1, 1.1 and 1. Now selection can act, and $AB$ can spread.

Start instead from half $AB$ and half $ab$, and the same process *reduces* the variation. Recombination helps when good alleles are found with bad ones more often than chance would have it. The main hypotheses are different answers to the question of why this should be so.

## Four hypotheses

**Bringing good mutations together.** In an asexual population, two favourable mutations that arise in different individuals are rivals: one lineage must displace the other, or the second mutation must occur again inside the first lineage. With recombination, both can end up in one genome. This idea, associated with Ronald Fisher and Hermann Muller, predicts faster adaptation with sex, above all in large populations where many favourable mutations are present at once.

**Muller's ratchet.** Let each genome receive on average $U$ new harmful mutations per generation, and let each reduce fitness by a factor $1-s$. In a very large asexual population the number of mutations per genome settles to a Poisson distribution with mean $\theta$. Two facts fix $\theta$:

- the mutation-free class keeps its frequency only if $e^{-U}/\bar w = 1$, because a fraction $e^{-U}$ of its offspring is again free of new mutations; so $\bar w = e^{-U}$;
- for a Poisson distribution with mean $\theta$, the average of $(1-s)^k$ is $\bar w = e^{-\theta s}$.

Hence $\theta = U/s$, and the best class contains

$$
n_0 = N e^{-U/s}
$$

individuals out of $N$. With $U = 0.1$, $s = 0.02$ and $N = 500$ this is $500\,e^{-5} = 3.4$. So few are sooner or later lost by chance. Without recombination, and with back mutation negligible, the lost class cannot be rebuilt: the next best becomes the best, and the ratchet has clicked. In the simulation of the figure, the least loaded asexual genome carries 15 mutations after 1000 generations. In the sexual population, two parents with different mutations can have offspring with fewer than either, and the mean stays near $U/s = 5$. For $N = 10^6$ the best class would number about 6700, and the ratchet would be far slower.

**Purging in groups.** Alexey Kondrashov pointed out that if each additional harmful mutation hurts more than the previous one, sex lets selection remove many of them together, in the few individuals that carry the most. This works in large populations too, but it needs more than about one new harmful mutation per genome per generation. Estimates quoted for yeast (0.0027 mutations per cell division) and the worm *Caenorhabditis elegans* (0.036 per generation, counting only the part of the genome where mutations tend to matter) are far lower. Mammals, with larger genomes and many more cell divisions per generation, have higher rates, so the idea may fit some organisms and not others.

**The Red Queen.** Parasites that adapt to common hosts turn yesterday's best genotype into today's worst. Rare combinations then have an advantage, and recombination keeps producing them. In *P. antipodarum*, common clones declined after becoming heavily infected by a sterilising worm. In experiments published in 2011, self-fertilising populations of *C. elegans* exposed to a coevolving bacterium died out, while outcrossing ones persisted. The evidence is not uniform: in a study of geckos, sexual animals carried more mites than asexual ones.

These explanations are not exclusive, and several forces may act together. Which matters most remains open.

## A check: short-term cost, long-term survival

If the advantages lay only in the distant future, clones would win before paying the price, since 20 generations are enough. Benefits must therefore be felt quickly, at least in species where asexual mutants appear often. In others they seldom appear or fail: mammals, for instance, need some genes from a father because these are imprinted.

At the scale of lineages, the prediction is that species without sex arise repeatedly but seldom last. This fits the scattered distribution of asexual species among sexual relatives. The bdelloid rotifers, often cited as an old group in which males are unknown, are the famous challenge to the rule. Many organisms also combine both modes: water fleas and aphids reproduce asexually for several generations and sexually now and then. Since a little recombination yields much of the benefit at a fraction of the cost, theory finds it harder to explain why so many animals are *always* sexual.

## Common mistakes and limits

- **"Sex exists for the good of the species."** The faster extinction of asexual lineages can shape which groups exist, but it does not stop a clone from spreading inside a population now.
- **"Sex means reproduction."** In many single-celled organisms cells divide without sex, and sex, when it happens, makes two cells into one.
- **Origin and maintenance** are different questions. The hypotheses above concern why sex persists; its origin, early in the history of eukaryotes, is less well understood.
- **Limits of the models.** They assume constant $c$, $U$ and $s$, and equal effects of all mutations.

## Connections

The cost of sex is an application of relative [fitness](fitness-and-adaptation.md) to modes of reproduction, and its possible benefits rest on the crossovers and independent assortment of [meiosis](../../cell-biology/cell-division/meiosis.md). *Coevolution* develops the Red Queen, *linkage disequilibrium* gives a measure of the associations that recombination dissolves, and *genetic drift* explains the chance losses behind the ratchet. *Sexual selection* starts where this page ends: once males exist, they compete.
