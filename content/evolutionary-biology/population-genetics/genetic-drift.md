---
id: evolutionary-biology/population-genetics/genetic-drift
title: "Genetic drift"
summary: "Random change of allele frequencies in finite populations: the Wright–Fisher model, loss of variation, effective size and bottlenecks."
prerequisites: [evolutionary-biology/population-genetics/hardy-weinberg-equilibrium, probability-and-statistics/probability/binomial-and-poisson-distributions, probability-and-statistics/stochastic-processes/markov-chains]
tags: [population-genetics, genetic-drift, wright-fisher-model, effective-population-size, bottleneck]
aliases: ["deriva genetica", "deriva genica"]
references:
  - title: "Biology 2e, Population Genetics"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66524/index.cnxml"
    license: "CC-BY-4.0"
    note: "Drift as the effect of chance, its strength in small populations, bottleneck and founder effect."
  - title: "Genetic drift"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genetic_drift"
    license: "CC-BY-SA-4.0"
    note: "Wright–Fisher sampling, fixation probability equal to the current frequency, Ellis–Van Creveld syndrome among the Amish."
  - title: "Genomic and fitness consequences of a near-extinction event in the northern elephant seal"
    author: "Joseph I. Hoffman et al."
    url: "https://doi.org/10.1038/s41559-024-02533-2"
    license: "CC-BY-4.0"
    note: "Hunting history, bottleneck of six generations with effective size 6 (95% CI 5.0–7.5), nucleotide diversity of the two species."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the [Hardy–Weinberg](hardy-weinberg-equilibrium.md) model an endless pool of gametes passes on the allele frequencies unchanged. A real generation is made from a finite number of gametes, and a finite sample rarely has exactly the composition of the pool it came from. Some individuals leave more offspring than others for reasons unrelated to their genotype, and a heterozygote passes on one allele or the other by the chance of segregation. The resulting random change of allele frequencies is **genetic drift**. The picture to keep in mind is a bag of coloured beads refilled again and again by copying a random handful: the proportions wander, with no tendency to return, until one colour is lost.

## The Wright–Fisher model

Take a diploid population of constant size $N$, with separate generations, random mating, no selection, no mutation and no migration. An autosomal locus has $2N$ gene copies, a fraction $p$ of which are allele $A$. The model builds the next generation by drawing $2N$ copies, independently and with replacement, from the present ones. The number $K$ of $A$ copies then follows the [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md):

$$
P(K = k) = \binom{2N}{k} p^k (1-p)^{2N-k}, \qquad p' = \frac{K}{2N} .
$$

The binomial mean $2Np$ and variance $2Np(1-p)$ give at once

$$
\mathbb{E}[p'] = p, \qquad \operatorname{Var}(p') = \frac{2Np(1-p)}{(2N)^2} = \frac{p(1-p)}{2N} .
$$

Drift has no preferred direction, and its typical step per generation is $\sqrt{p(1-p)/2N}$. For $p = 0.5$ the step is $0.079$ with $N = 20$ and $0.0079$ with $N = 2000$: a hundred times more individuals, a step ten times smaller.

## Every neutral allele is finally lost or fixed

The count $K$ depends only on the count one generation earlier, so it is a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) on the states $0, 1, \dots, 2N$. The two end states are absorbing: without mutation or migration, an allele that is absent cannot return ($K = 0$, **loss**), and one that has reached every copy stays there ($K = 2N$, **fixation**). From any state in between, there is a positive chance of reaching an end in a single generation, so the chain is absorbed sooner or later with probability one.

The probability of each outcome follows from the mean. Since $\mathbb{E}[p'] = p$ at each step, the expected frequency stays equal to its initial value $p_0$ for ever. After absorption the frequency is $1$ with probability $u$ and $0$ with probability $1-u$, so its mean is $u$. Therefore

$$
u = p_0 .
$$

A neutral allele is fixed with probability equal to its present frequency. A new mutation, present as one copy, has $u = 1/2N$; nearly all new neutral mutations disappear.

## How fast variation is lost

Measure variation by the **expected heterozygosity** $H = 2p(1-p)$, the probability that two copies drawn at random with replacement are different alleles. After one generation, using $\mathbb{E}[p'^2] = \operatorname{Var}(p') + p^2$,

$$
\mathbb{E}[H'] = 2\left(\mathbb{E}[p'] - \mathbb{E}[p'^2]\right) = 2\left(p - p^2 - \frac{p(1-p)}{2N}\right) = \left(1 - \frac{1}{2N}\right)H .
$$

The factor is the same in every generation, so after $t$ generations

$$
\mathbb{E}[H_t] = H_0\left(1 - \frac{1}{2N}\right)^t \approx H_0\,e^{-t/2N} .
$$

On average half of the heterozygosity is gone after $2N\ln 2 \approx 1.39N$ generations. The loss within populations is matched by divergence between them. Among many isolated populations that start at $p_0$, the same calculation gives a variance of allele frequency equal to $p_0(1-p_0)\left[1 - (1 - 1/2N)^t\right]$, which rises towards $p_0(1-p_0)$, the value reached when every population is fixed for one allele or the other.

![Left: allele frequency in four simulated populations of 20 individuals starting at 0.5; the paths spread widely, and a dot marks each loss or fixation. Centre: four populations of 500 stay much closer to 0.5. Right: the expected heterozygosity after 60 generations has fallen to 0.22 of its initial value for N = 20 (dashed) and only to 0.94 for N = 500 (solid).](../../../figures/evolutionary-biology/population-genetics/drift-trajectories-and-heterozygosity.svg)

## Worked example: twenty individuals, ten generations

Let $N = 20$ and $p_0 = 0.5$, so $H_0 = 0.5$ and $1 - 1/2N = 0.975$. After ten generations $0.975^{10} = 0.776$, hence

$$
\mathbb{E}[H_{10}] = 0.5 \times 0.776 = 0.388, \qquad \operatorname{Var}(p_{10}) = 0.25 \times (1 - 0.776) = 0.056 .
$$

The standard deviation is $0.24$, so frequencies of $0.3$ or $0.7$ are ordinary results.

These formulas can be checked by multiplying the full $41 \times 41$ transition matrix, which gives the same two values. The matrix adds what the averages hide: the allele has been lost by generation 10 with probability $0.011$, by generation 50 with probability $0.30$, and fixation has the same probabilities by symmetry. The mean time to absorption is $54$ generations. A standard approximation for large $N$, $-4N\left[p_0\ln p_0 + (1-p_0)\ln(1-p_0)\right]$, gives $55$.

## Effective population size

Real populations break the model's rules: some animals never breed, the sexes may be unequal in number, sizes fluctuate. The **effective population size** $N_e$ is the size of the ideal Wright–Fisher population that would drift at the same rate. It replaces $N$ in the formulas above.

**Unequal sex ratio.** Suppose that $N_m$ males and $N_f$ females breed. Half of the genes in the next generation come from each sex. Two random copies both come from males with probability $\tfrac14$, and then from the same male with probability $1/N_m$; likewise for females. In the ideal population two copies come from the same parent with probability $1/N_e$, so

$$
\frac{1}{N_e} = \frac{1}{4N_m} + \frac{1}{4N_f}, \qquad N_e = \frac{4N_mN_f}{N_m + N_f} .
$$

With 10 breeding males and 90 females, $N_e = 36$, not 100. With equal numbers $N_m = N_f = N/2$ the formula returns $N$, as it should.

**Changing size.** Heterozygosity is multiplied by $1 - 1/2N_i$ in generation $i$. For sizes that are not too small the product over $t$ generations is close to $1 - \sum_i 1/2N_i$, and comparing it with $1 - t/2N_e$ gives the harmonic mean, $1/N_e = \frac1t\sum_i 1/N_i$. Sizes of 1000, 1000, 20, 1000 and 1000 have $N_e \approx 93$, although their ordinary mean is 804. One bad generation dominates.

## Bottlenecks and founders

A **bottleneck** is a sharp temporary reduction in size. A **founder effect** is the similar event in which a few individuals start a new population. The northern elephant seal (*Mirounga angustirostris*) was hunted almost to extinction in the nineteenth century. A genomic study found that its data were best described by a bottleneck of six generations with $N_e \approx 6$. The expected fraction of heterozygosity kept is then

$$
\left(1 - \frac{1}{12}\right)^6 = 0.59 .
$$

Even so severe an event leaves more than half. Rare alleles fare much worse: one at frequency $0.01$ is missing from the first sample of 12 copies with probability $0.99^{12} = 0.89$. A bottleneck therefore removes rare alleles far more effectively than heterozygosity, and its length matters as much as its depth.

The same study reports a nucleotide diversity of $0.0003$ in this species and $0.0017$ in the southern elephant seal, a ratio of about $0.18$. This is well below $0.59$, so in this simple model the bottleneck alone does not account for the difference; the two species need not have had equal diversity before the hunting.

Founders can also make a rare allele common. Ellis–Van Creveld syndrome, a recessive condition, is much more frequent among the Amish of Pennsylvania than elsewhere, because the allele was carried by members of the small founding group.

## Common mistakes and limits

- **"Drift happens only in small populations."** It acts in every finite population; size sets its speed.
- **"Drift pulls frequencies back to the average."** The mean over many populations stays at $p_0$, but each single population wanders without a restoring force.
- **"Lost alleles were harmful."** Neutral and even beneficial alleles are lost by chance, especially while rare. Selection dominates only when the fitness difference is large compared with roughly $1/N_e$.
- **Taking recovery of numbers for recovery of variation.** After a bottleneck the population can grow in a few generations, while new alleles wait for mutation or migration.
- **Reading $N_e$ as a head count.** It is often much smaller than the census size, and different definitions, based on inbreeding or on variance, can differ when the size changes.

## Connections

Drift is the [Hardy–Weinberg](hardy-weinberg-equilibrium.md) model with a finite population, and its mathematics is that of a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) with absorbing states. The fixation probability $1/2N$ of a new mutation is the starting point of the *neutral theory of molecular evolution*. The chance that two copies share a parent copy, followed backwards in time, leads to *coalescent theory*. Migration opposes the divergence of isolated populations, which is the subject of *gene flow and population structure*.
