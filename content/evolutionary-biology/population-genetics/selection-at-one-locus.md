---
id: evolutionary-biology/population-genetics/selection-at-one-locus
title: "Selection at one locus"
summary: "The recursion for allele frequency under selection, the time an allele takes to spread, and balance by heterozygote advantage."
prerequisites: [evolutionary-biology/population-genetics/hardy-weinberg-equilibrium, evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation]
tags: [population-genetics, natural-selection, allele-frequency, dominance, balanced-polymorphism]
aliases: ["selezione a un locus", "vantaggio dell'eterozigote", "polimorfismo bilanciato"]
references:
  - title: "Biology 2e, Ecology of Protists"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66556/index.cnxml"
    license: "CC-BY-4.0"
    note: "One copy of the HbS allele gives resistance to malaria; two copies cause sickle cell disease."
  - title: "Biology 2e, Adaptive Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66718/index.cnxml"
    license: "CC-BY-4.0"
    note: "Selection acts on existing variation and changes allele frequencies; directional selection. The equations were derived and checked numerically, not taken from it."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a sexual population selection acts on individuals, but individuals do not pass on their genotype: they pass on one allele at a time. An allele therefore prospers or declines according to the company it keeps. The picture to keep in mind is a cycle with two steps. Selection changes the proportions of the genotypes between birth and reproduction; then random mating breaks the genotypes up and builds new ones from the pool of gametes. Following one allele around this cycle gives a short equation, which shows how fast a favoured allele spreads, why dominance matters so much, and how selection can preserve two alleles instead of removing one.

## The recursion for allele frequency

Consider one autosomal locus with alleles $A$ and $a$, at frequencies $p$ and $q = 1 - p$ among newborns. Generations do not overlap, mating is random, the population is very large, and mutation and migration are absent. The genotypes $AA$, $Aa$ and $aa$ have constant relative [fitnesses](../mechanisms-of-evolution/fitness-and-adaptation.md) $w_{11}$, $w_{12}$ and $w_{22}$, the same in both sexes. The differences may be taken as differences in survival.

Newborns are in [Hardy–Weinberg proportions](hardy-weinberg-equilibrium.md). Each genotype then contributes in proportion to its frequency times its fitness:

| | $AA$ | $Aa$ | $aa$ |
|---|---|---|---|
| Newborns | $p^2$ | $2pq$ | $q^2$ |
| After selection | $p^2 w_{11}/\bar w$ | $2pq\,w_{12}/\bar w$ | $q^2 w_{22}/\bar w$ |

The **mean fitness** $\bar w = p^2w_{11} + 2pq\,w_{12} + q^2w_{22}$ makes the second row add up to one. All the gametes of $AA$ and half of those of $Aa$ carry $A$, so in the next generation

$$
p' = \frac{p^2 w_{11} + pq\,w_{12}}{\bar w} = p\,\frac{w_A}{\bar w}, \qquad w_A = p\,w_{11} + q\,w_{12} .
$$

Here $w_A$ is the **marginal fitness** of the allele: the mean fitness of the individuals in which its copies are found. A copy of $A$ is paired with another $A$ with probability $p$ and with $a$ with probability $q$. Likewise $w_a = p\,w_{12} + q\,w_{22}$, and $\bar w = p\,w_A + q\,w_a$. The change in one generation is

$$
\Delta p = \frac{p\,(w_A - \bar w)}{\bar w} = \frac{pq\,(w_A - w_a)}{\bar w}
= \frac{pq\left[\,p\,(w_{11} - w_{12}) + q\,(w_{12} - w_{22})\right]}{\bar w} ,
$$

where the second step uses $w_A - \bar w = w_A(1-p) - q\,w_a = q\,(w_A - w_a)$. The factor $pq$ says that selection needs variation: it is zero when either allele is absent. The bracket gives the direction.

## Dominance sets the speed

Let $A$ be favoured, with fitnesses $1$, $1 - hs$ and $1 - s$. The **selection coefficient** $s$ measures the disadvantage of $aa$, and $h$ the fraction of it suffered by the heterozygote. Then $w_{11} - w_{12} = hs$ and $w_{12} - w_{22} = (1-h)s$, so

$$
\Delta p = \frac{s\,pq\left[\,hp + (1-h)q\right]}{\bar w} .
$$

For weak selection $\bar w \approx 1$, and three cases stand out:

- **$A$ dominant** ($h = 0$): $\Delta p \approx s\,p\,q^2$. The start is quick, but when $a$ is rare it sits mostly in heterozygotes, where selection cannot see it.
- **Additive** ($h = \tfrac12$): $\Delta p \approx \tfrac12 s\,pq$, the symmetrical case.
- **$A$ recessive** ($h = 1$): $\Delta p \approx s\,p^2 q$. While $A$ is rare its homozygotes are far rarer still, and almost nothing happens.

At $p = 0.01$ with $s = 0.05$ the exact change is $5.2\times10^{-4}$ for a dominant allele and $5.2\times10^{-6}$ for a recessive one, a hundred times smaller.

## How long an allele takes to spread

When the change per generation is small, $p$ can be treated as a continuous function of time $t$ in generations. In the additive case $\dd p/\dd t = \tfrac12 s\,p(1-p)$. Since $\frac{1}{p(1-p)} = \frac1p + \frac{1}{1-p}$, integration from $p_0$ to $p_1$ gives

$$
t = \frac{2}{s}\left[\ln\frac{p}{1-p}\right]_{p_0}^{p_1} .
$$

For a dominant allele, $\frac{1}{p(1-p)^2} = \frac1p + \frac1{1-p} + \frac1{(1-p)^2}$, and for a recessive one $\frac{1}{p^2(1-p)} = \frac1p + \frac1{1-p} + \frac1{p^2}$. Hence

$$
t_\text{dom} = \frac1s\left[\ln\frac{p}{1-p} + \frac{1}{1-p}\right]_{p_0}^{p_1}, \qquad
t_\text{rec} = \frac1s\left[\ln\frac{p}{1-p} - \frac{1}{p}\right]_{p_0}^{p_1} .
$$

With $s = 0.05$, from $1\%$ to $99\%$, the additive formula gives $\frac{2}{0.05}\times 2\ln 99 = 368$ generations. The other two give $2164$ each: a dominant allele loses at the end the time that a recessive one loses at the start. Iterating the exact recursion gives 359, 2157 and 2063 generations. The approximation is good to about 5%, and the small gaps come from setting $\bar w = 1$ and time continuous. In every case $t$ is proportional to $1/s$.

![Left: a favoured allele starting at 1%, with s = 0.05. The dominant allele (solid) rises early and then creeps towards 1; the additive one (dashed) completes the rise quickly; the recessive one (dotted) stays rare for about 1700 generations and then shoots up. Right: with heterozygote advantage, populations that start at 0.02 (solid) and 0.99 (dashed) converge on the same frequency, 0.87.](../../../figures/evolutionary-biology/population-genetics/selection-spread-and-balance.svg)

## Worked example: one generation

Take $p = 0.2$ and additive fitnesses $1$, $0.95$ and $0.9$, so $s = 0.1$. Then

$$
\bar w = 0.04 \times 1 + 0.32 \times 0.95 + 0.64 \times 0.9 = 0.92, \qquad
p' = \frac{0.2\,(0.2 \times 1 + 0.8 \times 0.95)}{0.92} = \frac{0.192}{0.92} = 0.2087 .
$$

The formula for the change agrees: $\Delta p = 0.1 \times 0.16 \times 0.5/0.92 = 0.0087$. Two limits also check. If all fitnesses are equal, $p' = p$, as Hardy–Weinberg requires. If $aa$ is lethal and the others are equal, $\bar w = 1 - q^2$ and $q' = pq/(1-q^2) = q/(1+q)$, so $1/q$ grows by one each generation: halving a recessive lethal at $q = 0.02$ takes 50 generations.

## Balance by heterozygote advantage

Now let the heterozygote be the fittest, with $w_{11} = 1 - s$, $w_{12} = 1$ and $w_{22} = 1 - t$, where $s$ and $t$ are positive selection coefficients against the two homozygotes ($t$ is no longer time). The bracket becomes $-sp + tq$, and

$$
\Delta p = \frac{pq\,(tq - sp)}{\bar w} .
$$

It vanishes inside the interval when $sp = tq$, that is at

$$
\hat p = \frac{t}{s+t}, \qquad \hat q = \frac{s}{s+t} .
$$

Below $\hat p$ the change is positive and above it negative, so the frequency is pushed back from both sides: the equilibrium is stable. The mechanism is the company each allele keeps. A rare allele is found almost only in heterozygotes, the fittest type, and so it increases. This is a **balanced polymorphism**.

The standard case is the allele HbS of the human β-globin gene. One copy gives resistance to malaria; two copies cause sickle cell disease. Let $a$ be HbS. With illustrative values, $s = 0.12$ (loss of $AA$ people to malaria) and $t = 0.8$ (loss of people with the disease), the balance is

$$
\hat q = \frac{0.12}{0.12 + 0.8} = 0.130 .
$$

At birth $\hat q^2 = 1.7\%$ have two copies and $2\hat p\hat q = 22.7\%$ have one. A severe disease allele is thus kept common. Set $s = 0$, as where malaria is absent, and $\hat q = 0$: the allele is then only harmful and declines. The same allele is favoured or not according to the environment.

If the heterozygote is instead the least fit, $s$ and $t$ are negative. The same equilibrium exists but is unstable: the population moves away from it, towards loss of whichever allele started below its threshold.

## Common mistakes and limits

- **"Selection always removes the worse homozygote's allele."** HbS shows otherwise.
- **"Dominant means favoured."** Dominance changes the speed; the order of the fitnesses sets the direction.
- **"The balance is the best possible state."** With constant fitnesses $\bar w$ is greatest at $\hat p$ among random-mating populations, yet it is $1 - \frac{st}{s+t} = 0.896$ here. Segregation keeps producing the less fit homozygotes.
- **Rare alleles and chance.** The recursion is deterministic. In a real population a new favourable allele exists as one copy, and *genetic drift* often removes it.
- **Constant fitness.** Fitness may depend on the frequency of the types, on density, age or sex, or on other loci. The recursion must then be changed, and mean fitness need not rise.

## Connections

The page joins the [Hardy–Weinberg](hardy-weinberg-equilibrium.md) proportions to the [fitness](../mechanisms-of-evolution/fitness-and-adaptation.md) of genotypes. *Mutation–selection balance* adds a steady supply of harmful alleles to the slow removal found here for recessives. *Genetic drift* supplies the element of chance, and *gene flow and population structure* shows how migrants can oppose selection that differs from place to place.
