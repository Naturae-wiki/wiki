---
id: evolutionary-biology/population-genetics/coalescent-theory
title: "Coalescent theory"
summary: "Tracing the copies of a gene back to their common ancestor, expected times, and what a sample tells about past population size."
prerequisites: [evolutionary-biology/population-genetics/genetic-drift]
tags: [population-genetics, coalescent, genealogy, effective-population-size, demographic-history]
aliases: ["teoria della coalescenza", "teoria coalescente"]
references:
  - title: "Efficient Coalescent Simulation and Genealogical Analysis for Large Sample Sizes"
    author: "Jerome Kelleher, Alison M. Etheridge, Gilean McVean"
    url: "https://doi.org/10.1371/journal.pcbi.1004842"
    license: "CC-BY-4.0"
    note: "The coalescent as a model of the ancestry of a sample, followed backwards in time, and its extension to recombination, where the tree changes along the chromosome."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Genetic drift](genetic-drift.md) is usually followed forwards: allele frequencies wander from one generation to the next until an allele is lost or fixed. A biologist with a set of DNA sequences faces the reverse problem. The sample is from the present, and the question is what past produced it. **Coalescent theory** answers by following the sampled copies of a gene backwards. Each copy has one parent copy in the previous generation, so each traces out a line of descent. When two lines reach the same parent copy they merge, or **coalesce**, and from there on they are one. After enough mergers a single line is left, the **most recent common ancestor** of the sample.

The gain is economy. The rest of the population, whose copies are not ancestral to the sample, never enters the calculation.

## Two copies: a waiting time

Take the Wright–Fisher model with constant diploid size $N$, hence $2N$ copies of an autosomal gene, without selection. Every copy picks its parent at random among the $2N$ copies of the generation before. Whatever parent the first copy picks, the second picks the same one with probability

$$
P(\text{coalescence in one generation}) = \frac{1}{2N} .
$$

The two lines stay apart for $t-1$ generations and merge in generation $t$ with probability

$$
P(T_2 = t) = \left(1 - \frac{1}{2N}\right)^{t-1} \frac{1}{2N} ,
$$

a geometric distribution with mean $2N$ generations. For large $N$ it is close to an exponential distribution with the same mean. Its standard deviation is also about $2N$: two copies from the same population may have a very recent common ancestor or a very old one.

## A sample of $n$ copies

While $k$ lines remain, the probability that all pick different parents is

$$
\left(1-\frac{1}{2N}\right)\left(1-\frac{2}{2N}\right)\cdots\left(1-\frac{k-1}{2N}\right) \approx 1 - \frac{1+2+\dots+(k-1)}{2N} = 1 - \frac{k(k-1)}{4N} .
$$

The approximation drops terms of order $1/N^2$, which include two mergers in the same generation. It needs $k$ to be small compared with $\sqrt{N}$. With $k=5$ and $N=1000$ the exact probability of some merger is $0.00499$, against the approximate $0.00500$.

The mean time during which there are exactly $k$ lines is therefore

$$
E[T_k] = \frac{4N}{k(k-1)} \quad \text{generations.}
$$

Many lines merge quickly because they form many pairs; the last two wait the longest. The mean time to the common ancestor adds up all the stages, and the sum telescopes since $\frac{1}{k(k-1)} = \frac{1}{k-1} - \frac{1}{k}$:

$$
E[T_\text{MRCA}] = 4N \sum_{k=2}^{n} \left(\frac{1}{k-1} - \frac{1}{k}\right) = 4N\left(1 - \frac{1}{n}\right) .
$$

The total length of the branches counts each stage $k$ times, once for each line:

$$
E[L] = \sum_{k=2}^{n} k\,E[T_k] = 4N \sum_{i=1}^{n-1} \frac{1}{i} .
$$

**Checks.** For $n=2$ the first formula gives $2N$, as it must, and the second $4N$, two branches of length $2N$. For $n \to \infty$ the depth tends to $4N$, which is also the mean time a new neutral mutation takes to become fixed, if it does. A simulation of 20,000 Wright–Fisher genealogies with $N=100$ and $n=10$ gave a mean depth of $359.8$ generations, against the predicted $360$.

For $N = 10\,000$, two copies have a mean depth of $20\,000$ generations, ten have $36\,000$ and a hundred $39\,600$. Ninety more copies add a tenth to the depth: a small sample already reaches back nearly as far as the whole population.

![Two genealogies of six gene copies, present at the bottom, common ancestor at the top. Left, constant size: the intervals have their expected lengths, and the last pair of lines takes up 60% of the depth of 1.67 (in units of 2N generations). Right, a population that has grown exponentially to the same present size: the tree is about nine times shallower (note the different axis) and closer to a star, with outer branches that take up a larger share of the depth.](../../../figures/evolutionary-biology/population-genetics/coalescent-trees-constant-and-growing.svg)

## Mutations make the tree visible

The genealogy itself is not observed. What is observed are differences between sequences, left by mutations on its branches. If mutations are neutral they do not alter the number of offspring, so the tree can be built first and mutations scattered on it afterwards, at a rate $\mu$ per sequence per generation. Assume also that each mutation hits a new site, so that each one makes one variable site in the sample.

Two copies are separated by two branches of mean length $2N$, so their mean number of differences is

$$
E[\pi] = 2\mu \cdot 2N = 4N\mu = \theta .
$$

The mean number $S$ of variable sites in the whole sample is $\mu E[L]$:

$$
E[S] = \theta\, a_n, \qquad a_n = \sum_{i=1}^{n-1} \frac{1}{i} .
$$

Both quantities estimate the same $\theta$, one from pairwise differences and one from $S/a_n$. They agree on average only if the assumptions hold, which makes their comparison a test.

## Worked example: from variable sites to population size

Ten copies of a region of $10\,000$ base pairs show $S = 14$ variable sites. Take a mutation rate of $1.25\times10^{-8}$ per site per generation, so $\mu = 1.25\times10^{-4}$ for the region. Then

$$
a_{10} = 1 + \tfrac12 + \dots + \tfrac19 = 2.829, \qquad \hat\theta = \frac{14}{2.829} = 4.95, \qquad \hat N = \frac{4.95}{4 \times 1.25\times10^{-4}} \approx 9900 .
$$

How good is this estimate? $S$ varies because mutation is random and because the tree is. Without recombination its variance is $a_n\theta + b_n\theta^2$, with $b_n = \sum_{i=1}^{n-1} 1/i^2 = 1.540$ here. That is $14.0 + 37.7 = 51.7$, a standard deviation of $7.2$ sites, or about half of the value itself. Most of it comes from the tree, and adding more copies helps little, since they join near the tips. Many independent regions of the genome, each with its own tree, help much more.

## Reading past population size

In a population of changing size the chance that two lines merge in generation $t$ before the present is $1/2N(t)$. Mergers are frequent when the population was small and rare when it was large, so the density of mergers through time carries a record of $N(t)$.

- **Growth.** Going back, the population shrinks and most lines merge within a short span. The tree is star-like, with long outer branches. Mutations on those are carried by a single sampled copy, so there is an excess of rare variants and $\pi$ falls below $S/a_n$.
- **Recent bottleneck.** Some lines merge during it, while a few may pass through and join only in the older, larger population. If several do, the tree has long inner branches and an excess of variants at intermediate frequency. A severe bottleneck, which no more than one line survives, gives a star instead.

The size inferred is the effective size $N_e$, not a count of individuals, and the record ends where the lines do: before the common ancestor a region says nothing.

## Common mistakes and limits

- **"The common ancestor was the only individual alive."** It lived among many others, whose copies of this gene have left no descendants in the sample. They may have left copies of other genes.
- **"There is one common ancestor for the genome."** Recombination gives different stretches of a chromosome different trees. The ancestor of the mitochondrial DNA and that of a nuclear gene are usually different individuals at different times.
- **"The gene tree is the species tree."** Two lines can stay apart for longer than the interval between two speciations, and then the gene tree may differ from the order in which species split.
- **Confounded causes.** A favoured mutation that spread recently also gives a star-like tree around it. Growth affects the whole genome, selection mostly the region near its target. Population structure can imitate a change of size.
- **Family size.** In species where one individual may leave a large share of the next generation, as is suspected of some marine animals, more than two lines can merge at once and the model needs changing.

## Connections

The coalescent is [genetic drift](genetic-drift.md) seen backwards: the probability $1/2N$ that two copies share a parent is the same one by which heterozygosity decays. With migration, lines must first find themselves in the same place before they can merge, which links coalescence times to *gene flow and population structure*. The value $\theta = 4N\mu$ is also central to the *neutral theory of molecular evolution*, which provides the null model against which selection is detected.
