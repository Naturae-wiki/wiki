---
id: evolutionary-biology/speciation-and-phylogeny/phylogenetic-inference
title: "Phylogenetic inference"
summary: "Building trees from sequences: distances corrected for repeated changes, parsimony, likelihood and support for branches."
prerequisites: [evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees, genetics/mutation-and-repair/point-mutations, probability-and-statistics/stochastic-processes/markov-chains]
tags: [phylogenetics, maximum-likelihood, parsimony, jukes-cantor, bootstrap, long-branch-attraction]
aliases: ["Inferenza filogenetica", "Ricostruzione filogenetica", "Costruzione di alberi filogenetici"]
references:
  - title: "Computational phylogenetics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Computational_phylogenetics"
    license: "CC-BY-SA-4.0"
    note: "UPGMA and neighbour joining, parsimony, likelihood and pruning, long-branch attraction, bootstrap and its 70% rule of thumb, Bayesian support, substitution models."
  - title: "Biology 2e, Determining Evolutionary Relationships"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66531/index.cnxml"
    license: "CC-BY-4.0"
    note: "Maximum parsimony as the choice of the fewest events; homologies against analogies; DNA sequences that can mislead."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nobody watched the lineages split. What we have are the sequences at the tips of the tree, and the task is to infer the branching that produced them. The picture to keep in mind is that of copied manuscripts: copies that share the same mistakes probably descend from the same earlier copy. The difficulty is that DNA has only four letters. The same "mistake" can occur twice independently, and a later one can erase an earlier one. The methods below differ mainly in how they deal with these hidden changes.

## The data and the size of the problem

The starting point is an **alignment**: a table with one row per species and one column, or *site*, per position, arranged so that the bases in a column descend from the same ancestral base. An error here spoils everything that follows.

Then comes the search. Three species have one unrooted tree with three branches. A fourth can be attached to any of the three, a fifth to any of the five branches that result, and so on: a tree with $n-1$ tips has $2n-5$ branches. The number of unrooted trees that always split in two is therefore

$$
1\cdot3\cdot5\cdots(2n-5).
$$

It is 3 for four species, 15 for five, $2\,027\,025$ for ten and about $2.2\times10^{20}$ for twenty. Beyond small data sets, programs explore the trees by rearranging promising ones, without a guarantee of finding the best.

## Correcting distances for repeated changes

Let $p$ be the proportion of sites at which two sequences differ, and $d$ the mean number of substitutions per site that really separate them. Since [substitutions](../../genetics/mutation-and-repair/point-mutations.md) can fall on the same site, $d \ge p$ on average.

The **Jukes–Cantor model** treats each site as a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) on the states A, C, G, T, in continuous time. Substitutions occur at total rate $r$, and each of the three other bases is equally likely. Let $q(t)$ be the probability that a site shows its initial base after time $t$. The site leaves that base at rate $r$, and from any other base returns to it at rate $r/3$:

$$
\frac{\dd q}{\dd t} = -r\,q + \frac r3\,(1-q) = -\frac{4r}{3}\left(q-\frac14\right).
$$

With $q(0)=1$ the solution is

$$
q(t) = \frac14+\frac34\,e^{-4rt/3} .
$$

The model looks the same in both directions of time, so the path from one species up to the ancestor and down to the other counts as a single chain with $rt = d$. Then $p = 1-q$, and solving for $d$:

$$
p = \frac34\left(1-e^{-4d/3}\right), \qquad d = -\frac34\ln\left(1-\frac{4p}{3}\right).
$$

**Checks.** For small $p$, $\ln(1-x)\approx -x$ gives $d\approx p$: few changes, few repeats. As $p\to\frac34$, the value for random sequences, $d\to\infty$. For $p=0.30$ the formula gives $d=0.383$, so more than a fifth of the substitutions are invisible. With 1000 sites the standard error of this $d$ is about $0.024$.

Richer models allow transitions to be more frequent than transversions, unequal base composition, and rates that differ from site to site.

## Trees from distances

On a tree the distance between two tips is the sum of the branches joining them. For four species with the grouping $AB|CD$ and an inner branch of length $m$,

$$
d_{AB}+d_{CD} = S, \qquad d_{AC}+d_{BD} = d_{AD}+d_{BC} = S+2m ,
$$

where $S$ is the sum of the four outer branches: only the last two pairings cross the inner branch, each of them twice. The smallest of the three sums reveals the true grouping. **Neighbour joining** extends this kind of reasoning to many species and does not need equal rates. The older method **UPGMA** repeatedly joins the closest pair, which is justified only if all lineages change at the same rate.

Distances are fast to use, but reduce each pair of sequences to one number and lose the information in single sites.

## Parsimony

**Maximum parsimony** chooses the tree that needs the fewest changes. With four species only one type of site can distinguish the trees: two species share one base and the other two share another. A site with $A=B\ne C=D$ needs one change on the tree $AB|CD$ and two on the other trees. Such sites are called **informative**; a site where a single species differs costs one change on every tree.

Parsimony is transparent and works well when changes are rare. It has no way of allowing for hidden repeated changes.

## Likelihood

**Maximum likelihood** asks: for which tree, with which branch lengths, would the observed alignment have been most probable? It needs an explicit model of substitution, such as Jukes–Cantor.

Take two sequences first. If $x$ of $L$ sites differ, the likelihood is proportional to $p^x(1-p)^{L-x}$. The derivative of its logarithm, $x/p-(L-x)/(1-p)$, vanishes at $p=x/L$. The corrected distance found above is thus also the maximum-likelihood estimate, for $x/L<\frac34$.

For a tree, the bases at the inner nodes are unknown, so one sums over all of them. For four species with inner nodes $x$ (joined to $A$ and $B$) and $y$ (joined to $C$ and $D$), the probability of the bases $a,b,c,d$ at one site is

$$
P(a,b,c,d) = \sum_{x}\sum_{y} \tfrac14\, P_{xa}P_{xb}\,P_{xy}\,P_{yc}P_{yd} ,
$$

where each $P_{ij}$ is the transition probability along the corresponding branch: $q$ if $i=j$, $(1-q)/3$ otherwise. Taking the sites as independent, the likelihood of the tree is the product over all sites. The **pruning algorithm** arranges the sums from the tips inwards, so that the work grows in proportion to the number of species and not exponentially.

**Bayesian inference** uses the same likelihood, multiplies it by prior probabilities, and samples trees in proportion to their posterior probability. The support for a clade is the share of sampled trees that contain it.

## Worked example: two long branches

Let the true tree be $AB|CD$ with branches of $0.8$ substitutions per site to $A$ and $C$, and $0.05$ for $B$, for $D$ and for the inner branch. The site formula gives exact expected counts. In 1000 sites, the informative ones are on average

- 19 supporting the true grouping $AB|CD$,
- 70 supporting $AC|BD$,
- 9 supporting $AD|BC$.

Parsimony chooses $AC|BD$. The fast lineages $A$ and $C$ have often changed to the same base independently, and these coincidences outnumber the traces of real kinship. This is **long-branch attraction**, and it is systematic: more data make the wrong answer more certain.

The distances tell the same story. The raw proportions give the sums $1.02$, $0.80$ and $1.05$ for $AB|CD$, $AC|BD$ and $AD|BC$, so the wrong pairing is smallest. After correction they are $1.70$, $1.80$ and $1.80$: the true pairing is smallest, and half of the difference, $0.05$, is the length of the inner branch. Likelihood with the right model also favours the true tree, by about $3.9$ units of log-likelihood per 1000 sites on expected counts.

![Left: the true tree, in which A and C have branches of 0.8 and B, D and the inner branch 0.05, and below it the wrong tree chosen by parsimony, which joins A with C. Right: share of 300 simulated alignments that recover the true grouping. Corrected distances rise from 0.47 at 100 sites to 0.81 at 1000 and 1 at 10000; parsimony and raw distances stay at or near 0.](../../../figures/evolutionary-biology/speciation-and-phylogeny/long-branch-attraction-and-recovery.svg)

## How well is a branch supported?

A method always returns a tree, even from noise. The **bootstrap** estimates how far the result depends on the particular sites sampled:

1. Draw $L$ columns from the alignment at random *with replacement*, making a new alignment of the same length.
2. Build a tree from it with the same method.
3. Repeat many times. The support for a branch is the percentage of the trees that contain it.

A simulated alignment of 1000 sites from the tree above, resampled 1000 times, gave the true grouping 81% support with corrected distances. With parsimony the *wrong* grouping received 100%. The bootstrap measures the uncertainty due to a finite sample. It does not detect an error built into the method.

So a support of 95% is not a 95% probability that the clade is real. A common rule of thumb regards branches below 70% as unresolved. It goes back to tests on viruses with a known history, where 70% support corresponded to about 95% correct clades under favourable conditions. Bayesian supports are often higher than bootstrap values, and the two should not be read on the same scale.

## Common mistakes and limits

- **"The most similar sequences are the closest relatives."** In the example, $B$ and $D$ differ at 14% of sites and are not sisters, while the sisters $A$ and $B$ differ at 51%.
- **Reading a root into the result.** With the usual time-reversible models the tree is unrooted; an outgroup or a further assumption must place the root.
- **"Likelihood is immune to error."** It relies on its model. If base composition or rates vary in ways the model ignores, it too can be misled.
- **Confusing the tree of a gene with that of the species.** Gene duplication, transfer between lineages, hybridisation and old polymorphisms can make them differ. Many genes and models that include these processes help.

Useful precautions are adding species that break up long branches, removing saturated sites and comparing models.

## Connections

This page supplies the methods behind the diagrams read in [phylogenetic trees](phylogenetic-trees.md). Its model of substitution is a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) whose stationary distribution gives each base probability $\frac14$. The *molecular clock* turns the corrected distances into dates. *Convergent evolution* studies at the level of traits the same phenomenon that causes long-branch attraction in sequences: independent arrival at the same state.
