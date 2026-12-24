---
id: evolutionary-biology/population-genetics/gene-flow-and-population-structure
title: "Gene flow and population structure"
summary: "Migration that makes populations alike, the island model, and the fixation index that measures how different they are."
prerequisites: [evolutionary-biology/population-genetics/genetic-drift]
tags: [population-genetics, gene-flow, migration, population-structure, fixation-index]
aliases: ["flusso genico", "struttura di popolazione", "indice di fissazione"]
references:
  - title: "Biology 2e, Population Genetics"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66524/index.cnxml"
    license: "CC-BY-4.0"
    note: "Gene flow by individuals or gametes, pollen and male lions, new variation brought in, clines. The island model and F_ST were derived and checked numerically, not taken from it."
  - title: "Biology 2e, Formation of New Species"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66520/index.cnxml"
    license: "CC-BY-4.0"
    note: "Free movement of alleles keeps a continuous population fairly homogeneous; separated populations can diverge."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Few species form one well-mixed population. They live in ponds, valleys, islands and herds, and individuals mate mostly with those nearby. Each local population, or **deme**, drifts on its own and may meet its own selection, so the demes tend to become different. **Gene flow** is the movement of alleles between them, and it works the other way. The picture to keep in mind is a row of water tanks joined by thin pipes: random splashes change each level separately, while the flow through the pipes evens them out. How different the levels are depends on the balance between the two.

## What counts as gene flow

An allele moves when an individual or a gamete moves and then leaves offspring. Pollen carried by wind or animals moves genes between plants that never move, and in lions the young males leave the pride where they were born and may breed in another. A visitor that does not reproduce moves no genes. In population genetics "migration" therefore means movement followed by breeding, not the seasonal journeys of birds, which often return to breed where they started.

The **migration rate** $m$ is the fraction of the gene copies in a deme that came from outside in the current generation. It is a pure number between $0$ and $1$.

## Migration makes populations alike

In the **island model** many demes each receive a fraction $m$ of their genes from a common pool that represents all of them equally. Distance plays no part. Let $p_t$ be the frequency of an allele in one deme and $\bar p$ its mean over all the demes. Of the copies in the next generation, a fraction $1-m$ is local and $m$ comes from the pool:

$$
p_{t+1} = (1-m)\,p_t + m\,\bar p .
$$

Subtract $\bar p$ from both sides:

$$
p_{t+1} - \bar p = (1-m)(p_t - \bar p) \quad\Longrightarrow\quad p_t - \bar p = (1-m)^t\,(p_0 - \bar p) .
$$

With equal demes the mean $\bar p$ itself does not change, because what one deme receives another has supplied. Every deviation shrinks by the factor $1-m$ in each generation. The time to halve it is $\ln 2/[-\ln(1-m)] \approx 0.69/m$.

For example, let $m = 0.02$, $p_0 = 0.2$ and $\bar p = 0.6$. The half-life is $34.3$ generations. After 35 generations $p = 0.6 - 0.4 \times 0.98^{35} = 0.403$, and after 100 it is $0.547$. Two limits agree with intuition: with $m = 0$ nothing changes, and with $m = 1$ the deme reaches the mean in one step.

## Measuring the differences: the fixation index

Take a locus with two alleles and demes of equal size with frequencies $p_i$, each in Hardy–Weinberg proportions. The expected [heterozygosity](genetic-drift.md) can be computed at two levels:

- within demes, $H_S$ is the mean of $2p_i(1-p_i)$ over the demes;
- in the total, $H_T = 2\bar p(1-\bar p)$ is what one random-mating population with the same alleles would show.

The **fixation index** is the fraction of the total heterozygosity that is missing because of the subdivision:

$$
F_{ST} = \frac{H_T - H_S}{H_T} .
$$

It is tied directly to the spread of the frequencies. The mean of $p_i^2$ is $\bar p^2 + \mathrm{Var}(p)$, so

$$
H_S = 2\bar p - 2\left[\bar p^2 + \mathrm{Var}(p)\right] = H_T - 2\,\mathrm{Var}(p)
\quad\Longrightarrow\quad
F_{ST} = \frac{\mathrm{Var}(p)}{\bar p\,(1-\bar p)} .
$$

If all demes have the same frequency, $F_{ST} = 0$. If each is fixed for one allele or the other, $H_S = 0$ and $F_{ST} = 1$. A variance cannot be negative, so $H_S \le H_T$: mixing demes that differ always gives fewer heterozygotes than the pooled frequencies predict. This shortage is the **Wahlund effect**.

## Worked example: three demes

Three equal demes have $p = 0.2$, $0.5$ and $0.8$, so $\bar p = 0.5$. Then

$$
H_S = \frac{0.32 + 0.50 + 0.32}{3} = 0.38, \qquad H_T = 0.50, \qquad F_{ST} = \frac{0.50 - 0.38}{0.50} = 0.24 .
$$

The other formula agrees: $\mathrm{Var}(p) = (0.09 + 0 + 0.09)/3 = 0.06$, and $0.06/0.25 = 0.24$. A biologist who sampled all three without noticing the boundaries would find 38% heterozygotes where 50% were expected, although mating is random inside each deme.

## Migration against drift

Without migration, [drift](genetic-drift.md) carries $F_{ST}$ towards $1$. With migration it settles at a balance. Let each of a very large number of demes contain $N$ diploid individuals that follow the Wright–Fisher model. Let $F_t$ be the probability that two gene copies drawn from the same deme are identical because they descend from one copy within that deme's history; in this model it corresponds to $F_{ST}$.

1. Two copies come from the same parental copy with probability $1/2N$, and are then identical.
2. Otherwise, with probability $1 - 1/2N$, they come from different copies, which were identical with probability $F_t$.
3. Either way, the identity counts only if neither copy is an immigrant, with probability $(1-m)^2$. With very many demes, an immigrant is practically never related to the other copy.

Therefore

$$
F_{t+1} = (1-m)^2\left[\frac{1}{2N} + \left(1 - \frac{1}{2N}\right)F_t\right] .
$$

At equilibrium $F_{t+1} = F_t = F$. When $m$ is small and $N$ large, use $(1-m)^2 \approx 1 - 2m$ and drop the small products $m/N$ and $m/N \cdot F$:

$$
F \approx \frac{1}{2N} + F - \frac{F}{2N} - 2mF
\quad\Longrightarrow\quad
F\left(1 + 4Nm\right) \approx 1
\quad\Longrightarrow\quad
F_{ST} \approx \frac{1}{1 + 4Nm} .
$$

The size and the rate enter only through $Nm$, the number of diploid migrants per deme in each generation. A large deme drifts slowly and so needs a smaller fraction of migrants. With $Nm = 1$ the formula gives $0.20$, and with $Nm = 10$ it gives $0.024$. Iterating the full recursion for $N = 100$ and $m = 0.01$ gives $0.198$, close to $0.20$; for $N = 10$ and $m = 0.1$, where $m$ is not small, it gives $0.176$.

![Left: four populations that start at different allele frequencies converge on the common mean 0.5 when 5% of the genes in each come from the pool every generation. Right: equilibrium fixation index of the island model against the number of migrants per generation. The curve falls steeply at first, to 0.50 at a quarter of a migrant and 0.20 at one migrant, and slowly afterwards.](../../../figures/evolutionary-biology/population-genetics/migration-and-fixation-index.svg)

## Migration against local selection

Gene flow can also oppose adaptation. Take the simplest case, a haploid deme where allele $A$ has fitness $1$ and $a$ has $1-s$, while all the immigrants carry $a$. After migration the frequency of $A$ is $(1-m)p$, and after selection

$$
p' = \frac{(1-m)p}{(1-m)p + (1-s)\left[1 - (1-m)p\right]} .
$$

Setting $p' = p \neq 0$, the denominator must equal $1-m$, so $1 - s + s(1-m)p = 1-m$ and

$$
\hat p = \frac{s-m}{s\,(1-m)} .
$$

The local allele persists if $m < s$. With $s = 0.1$ and $m = 0.01$, $\hat p = 0.909$; with $m$ above $0.1$ the local allele is swamped. Along an environmental gradient the same tension can produce a **cline**, a gradual change of a trait or allele frequency with distance.

## Common mistakes and limits

- **"One migrant per generation makes populations identical."** It keeps $F_{ST}$ near $0.2$ in this model, which is still a clear difference.
- **Reading $Nm$ off a measured $F_{ST}$.** Inverting the formula for the example gives $Nm = (1/0.24 - 1)/4 = 0.79$. This holds only if the demes are at equilibrium, equal, numerous and neutral at the locus. Populations that separated recently have a low $F_{ST}$ even with no migration at all.
- **"Gene flow is good, or bad."** It brings variation into small populations and can also bring alleles unsuited to the place.
- **Forgetting distance.** In many species neighbours exchange more migrants than remote demes, so differences grow with distance. This is **isolation by distance**, which the island model leaves out.
- **Comparing unlike loci.** The largest possible $F_{ST}$ depends on the variation within demes. At a locus with many alleles $H_S$ is high and $F_{ST}$ stays low even if the demes share no allele. Estimates from samples also need corrections for sample size.

## Connections

The page adds migration to the model of [genetic drift](genetic-drift.md), and $F_{ST}$ reads the loss of [Hardy–Weinberg](hardy-weinberg-equilibrium.md) heterozygosity as a measure of divergence. *Selection at one locus* treats the diploid form of the selection used here. When gene flow stops, demes can diverge until they no longer interbreed, the subject of *speciation*.
