---
id: evolutionary-biology/population-genetics/mutation-selection-balance
title: "Mutation–selection balance"
summary: "Why harmful alleles persist at low frequency: the balance between new mutations and their removal, and the mutation load."
prerequisites: [evolutionary-biology/population-genetics/selection-at-one-locus, genetics/mutation-and-repair/mutation-rate]
tags: [population-genetics, mutation, natural-selection, mutation-load, recessive-alleles]
aliases: ["equilibrio mutazione-selezione", "bilancio mutazione-selezione", "carico mutazionale"]
references:
  - title: "The population genetics of human disease: The case of recessive, lethal mutations"
    author: "Carlos Eduardo G. Amorim, Ziyue Gao, Zachary Baker, José Francisco Diesel, Yuval B. Simons, Imran S. Haque, Joseph Pickrell, Molly Przeworski"
    url: "https://doi.org/10.1371/journal.pgen.1006915"
    license: "CC-BY-4.0"
    note: "Equilibrium sqrt(u/s) for recessives, mean in a finite population, observed and expected frequencies of lethal recessive mutations in Europeans."
  - title: "Mutation–selection balance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mutation%E2%80%93selection_balance"
    license: "CC-BY-SA-4.0"
    note: "Haploid and diploid models, contrast between recessive and partly dominant alleles, Haldane's 1935 estimate from haemophilia."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Selection removes harmful alleles, and yet every large population carries many of them. The reason is that they keep arriving. Picture a basin with a tap that drips steadily and a drain that empties faster the fuller the basin is. The level settles where inflow equals outflow. Mutation is the tap, selection the drain, and the level is the frequency of the harmful allele. This page finds that level and shows how much it depends on dominance. It then asks what the constant inflow costs the population.

## The simplest case: haploids

Let $A$ be the working allele and $a$ a harmful one, with frequencies $p$ and $q = 1-p$. Here $a$ stands for *all* the harmful versions of the gene together. Its carriers have fitness $1-s$ relative to $A$. After selection a fraction $u$ of the $A$ copies mutates to $a$, where $u$ is the [mutation rate per gene per generation](../../genetics/mutation-and-repair/mutation-rate.md). Mutation back to $A$ is neglected, because $a$ is rare and there are many ways to break a gene but few to mend a given break. The population is very large.

It is easiest to follow $A$. Its frequency is multiplied by its fitness, 1, divided by the mean fitness $\bar w = 1 - sq$, and then reduced by mutation:

$$p' = \frac{p\,(1-u)}{\bar w}.$$

At equilibrium $p' = p$, so as long as $A$ is present $\bar w = 1-u$. Therefore $1 - sq = 1-u$ and

$$\hat q = \frac{u}{s}.$$

The result makes sense. A copy with disadvantage $s$ lasts on average about $1/s$ generations, and $u$ new ones arrive in each, so $u \times 1/s$ are present. For a lethal allele, $s=1$, only the newly made copies exist: $\hat q = u$.

## Diploids: dominance decides

Now take a random-mating diploid population with fitnesses $1$, $1-hs$ and $1-s$ for $AA$, $Aa$ and $aa$, as in [selection at one locus](selection-at-one-locus.md). The coefficient $h$ is the share of the harm suffered by the heterozygote. The marginal fitness of $A$ is $w_A = p + q(1-hs) = 1 - hsq$, so

$$p' = \frac{p\,w_A\,(1-u)}{\bar w}, \qquad \bar w = 1 - 2hs\,q(1-q) - s q^2 .$$

Equilibrium requires $\bar w = (1-u)\,w_A$, that is

$$1 - 2hsq + 2hsq^2 - sq^2 = 1 - hsq - u + u\,hsq .$$

Collecting terms gives a quadratic equation for the equilibrium frequency:

$$s(1-2h)\,q^2 + hs(1+u)\,q - u = 0 .$$

Two limits cover most cases.

- **Completely recessive**, $h = 0$. The linear term vanishes and
$$\hat q = \sqrt{\frac{u}{s}} .$$
- **Harm in heterozygotes**, with $hs$ much larger than $\sqrt{us}$. Then $q$ is so small that $q^2$ can be dropped, and
$$\hat q \approx \frac{u}{hs} .$$

In the second case homozygotes are so rare that selection acts almost entirely on heterozygotes: $hs$ takes the place of the haploid $s$. In the first, selection sees only homozygotes, a fraction $q^2$ of the population, so the allele must become much more common before removal matches arrival.

![Left, logarithmic scales: with u = 0.00001 and s = 1, mutation adds copies at a constant rate (horizontal line). Selection removes more as q rises, along the solid line for h = 0.02 and along the steeper dashed line for a recessive allele. The crossings (dots) are the equilibria, at q = 0.00049 and 0.0032. Right: a small harm in heterozygotes sharply lowers the equilibrium frequency (solid, left scale), while the load rises from u to nearly 2u (dashed, right scale).](../../../figures/evolutionary-biology/population-genetics/mutation-selection-equilibrium.svg)

The equilibrium is stable. Below it more copies arrive than are removed; above it, the reverse. The return is slow, however. For $h > 0$ a small deviation shrinks by a fraction of about $hs$ per generation, for a recessive by only about $2s\hat q$.

## Worked example: a lethal allele

Take $u = 10^{-5}$ per generation and $s = 1$.

| | $h = 0$ | $h = 0.02$ |
|---|---|---|
| $\hat q$ | $3.16\times10^{-3}$ | $4.89\times10^{-4}$ |
| Affected at birth, $\hat q^2$ | 1 in 100,000 | 1 in 4.2 million |
| Carriers, $2\hat p\hat q$ | 1 in 159 | 1 in 1024 |

In the recessive case the frequency of affected people equals the mutation rate per gene copy, $\hat q^2 = u$, but carriers are hundreds of times more common. A disadvantage of 2% in heterozygotes, too small to notice in a clinic, cuts the frequency more than sixfold. The approximation $u/(hs)$ gives $5.0\times10^{-4}$, close to the exact value.

For a visible dominant disease take $h = \tfrac12$ and $s = 0.2$, so that carriers have fitness $0.9$. Then $\hat q \approx 10^{-5}/0.1 = 10^{-4}$, and 1 person in 5000 carries the allele. New mutations make up $2u$ out of $2\hat q$ carriers, a fraction $hs = 10\%$. The more severe a dominant condition is, the larger the share of cases with unaffected parents. If carriers never reproduce ($hs = 1$), all cases are new.

The balance can also be read backwards, to estimate $u$ from the frequency of a disease. J. B. S. Haldane did so in 1935 with haemophilia. That gene is on the X chromosome, a third of whose copies are in males, where they are exposed. The loss per generation is then about $sq/3$, and $\hat q \approx 3u/s$.

## The mutation load

The **mutation load** is the fraction by which harmful mutation lowers mean fitness below that of the best genotype, $L = 1-\bar w$ when $AA$ has fitness 1. From $\bar w = (1-u)(1-hsq)$:

- recessive, $h = 0$: $L = u$ exactly;
- harm mainly in heterozygotes, $hs\hat q \approx u$: $L \approx 2u$.

Remarkably, $s$ has disappeared. A mildly harmful allele costs as much as a lethal one, because it is more frequent in exact proportion. The factor 2 has a simple origin. At equilibrium each new mutation must be matched by one copy removed. Two new copies per $1/u$ individuals enter each generation. If selection acts on homozygotes, one failure to reproduce removes two copies; if it acts on heterozygotes, it removes one.

Over many loci, suppose that fitness effects multiply and loci are independent. With loads of $2u_i$, mean fitness is $\prod_i (1-2u_i) \approx e^{-U}$, where $U = 2\sum_i u_i$ is the number of new harmful mutations per diploid individual. Then $L = 1-e^{-U}$: 10% for $U = 0.1$, but 63% for $U = 1$. This does not mean that 63% of the offspring must die. The load compares the average with an ideal genotype without harmful mutations, which may not exist. If individuals compete with each other for limited places, what matters is their fitness relative to the others.

## Comparison with observations

A study of 2017 tested the recessive formula on several hundred human mutations reported to cause lethal recessive diseases, using data from over 33,000 people of European ancestry. For a mutation at one base pair $u$ is only about $1.5\times10^{-8}$, and $\sqrt{u/s}$ would be $1.2\times10^{-4}$. But so rare an event is dominated by chance: in a population of effective size $N$ with $2Nu \ll 1$ most such alleles are absent at any moment. The expected mean is then $u\sqrt{2\pi N/s}$, or $5.3\times10^{-6}$ for $N = 20\,000$, more than twenty times lower.

Compared with simulations that included past changes in population size, the most mutable class (changes from C to T at CG sites) had about the expected frequency, 1.2 times the prediction. The other classes were on average 5 to 30 times too frequent. The authors attribute this mainly to a bias: mutations that happen to be common are more likely to have been discovered. They also discuss heterozygote advantage in some genes.

## Common mistakes and limits

- **"Selection will eventually eliminate the disease."** Not while mutation continues; the frequency tends to $\hat q$, not to zero.
- **Using $u/s$ for a recessive.** With $u=10^{-5}$ and $s=1$ this is wrong by a factor of about 300.
- **"The allele is common, so its mutation rate must be high."** *Genetic drift*, a founder event or heterozygote advantage may be the reason. The allele for sickle cell disease is far too common for this balance.
- **Mixing rates.** Use the rate per gene for all harmful alleles together, the rate per base pair for one specific change.
- **Random mating.** Inbreeding exposes recessives in homozygotes and lowers $\hat q$.
- **Changed conditions.** If an effective treatment lowers $s$, the frequency rises only over very many generations.

## Connections

The page adds the [mutation rate](../../genetics/mutation-and-repair/mutation-rate.md) to the recursion of [selection at one locus](selection-at-one-locus.md). The hidden recessives it predicts are the raw material of the harm described in *inbreeding*. When $s$ falls below roughly $1/(2N_e)$, with $N_e$ the effective population size, chance overrides selection and the *neutral theory* takes over.
