---
id: evolutionary-biology/population-genetics/inbreeding
title: "Inbreeding"
summary: "Mating between relatives, the inbreeding coefficient computed from pedigrees, the excess of homozygotes, and inbreeding depression."
prerequisites: [evolutionary-biology/population-genetics/hardy-weinberg-equilibrium]
tags: [population-genetics, inbreeding, pedigrees, homozygosity, inbreeding-depression]
aliases: ["inincrocio", "consanguineità", "coefficiente di inbreeding"]
references:
  - title: "The Role of Inbreeding in the Extinction of a European Royal Dynasty"
    author: "Gonzalo Alvarez, Francisco C. Ceballos, Celsa Quinteiro"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2664480/"
    license: "CC-BY-4.0"
    note: "Definition of F; F of uncle-niece and sib matings; F = 0.254 for Charles II; survival data and regression slope -2.850, recomputed; 4.4% estimate for first cousins."
  - title: "Biology 2e, Population Genetics"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66524/index.cnxml"
    license: "CC-BY-4.0"
    note: "Inbreeding as mating of close relatives; exposure of rare recessive harmful alleles; inbreeding depression; use in managed populations."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

**Inbreeding** is mating between relatives. Relatives share ancestors, so they may carry copies of the very same ancestral piece of DNA. When they have a child, two of those copies can meet again in one individual. The picture to keep in mind is a loop in the family tree: a copy leaves an ancestor along two branches and both branches close on the same child. Inbreeding makes no new alleles. It changes how the existing ones are paired, so that homozygotes become more common, and with them the effects of recessive alleles that are usually hidden.

## The inbreeding coefficient

Two copies of a gene are **identical by descent** if both derive, without mutation, from one copy in a common ancestor. This differs from being the same allele: two unrelated people may both carry allele $a$ inherited from separate sources.

The **inbreeding coefficient** $F$ of an individual is the probability that its two copies at an autosomal locus are identical by descent. It is a pure number between $0$ and $1$. It is always relative to a base: the founders of the pedigree are taken as unrelated and not inbred. A deeper pedigree can reveal more loops and raise $F$.

## The excess of homozygotes

Let the base population have allele frequencies $p$ for $A$ and $q$ for $a$, with $p + q = 1$. For an individual with coefficient $F$ there are two cases.

- With probability $F$ the two copies are identical by descent. They are then one ancestral draw: $AA$ with probability $p$, $aa$ with probability $q$, and no heterozygotes.
- With probability $1 - F$ they are independent draws, and the [Hardy–Weinberg proportions](hardy-weinberg-equilibrium.md) $p^2$, $2pq$, $q^2$ apply.

Adding the two cases, and using $p - p^2 = pq$ and $q - q^2 = pq$,

$$
\begin{aligned}
f(AA) &= (1-F)p^2 + Fp = p^2 + Fpq, \\
f(Aa) &= 2pq(1-F), \\
f(aa) &= (1-F)q^2 + Fq = q^2 + Fpq .
\end{aligned}
$$

Heterozygotes fall by the fraction $F$, and what they lose is shared equally between the two homozygotes. The allele frequency does not move:

$$
f(AA) + \tfrac12 f(Aa) = p^2 + Fpq + pq(1-F) = p^2 + pq = p .
$$

Two limits check the formulas: $F = 0$ returns the Hardy–Weinberg proportions, and $F = 1$ gives only homozygotes, in proportions $p$ and $q$.

## Computing F from a pedigree

Take the child $I$ of first cousins $E$ and $G$, in the figure. The parents $C$ and $D$ of the cousins are siblings, with parents $A$ and $B$. Follow the ancestor $A$. For the two copies in $I$ to be the same copy of $A$, these independent events are needed:

1. $E$ passes to $I$ the copy received from $C$, and $C$ passes to $E$ the copy received from $A$: probability $\tfrac12 \times \tfrac12$.
2. The same along the other branch, through $D$ and $G$: $\tfrac12 \times \tfrac12$.
3. $A$ gave $C$ and $D$ the same copy: probability $\tfrac12$. If $A$ gave them its two different copies, these may still be identical by descent when $A$ is inbred, which adds $\tfrac12 F_A$. The total is $\tfrac12(1 + F_A)$.

The product is $\left(\tfrac12\right)^5(1 + F_A)$, and $5$ is the number of individuals on the path $E$–$C$–$A$–$D$–$G$. In general

$$
F_I = \sum_{\text{paths}} \left(\tfrac12\right)^{n} (1 + F_\text{anc}) ,
$$

where each path goes from one parent of $I$ up to a common ancestor and down to the other parent without passing twice through anyone, $n$ counts the individuals on it (both parents and the ancestor included, $I$ excluded), and $F_\text{anc}$ is the coefficient of that ancestor. The paths can be added because they describe mutually exclusive events.

For first cousins there are two paths, through $A$ and through $B$, so with non-inbred ancestors $F = 2 \times \tfrac{1}{32} = \tfrac{1}{16}$.

![Left: pedigree of the child I of first cousins E and G. The thick solid arrows form the loop through ancestor A; the loop through B, whose first steps are dashed, contributes as much, and the total is 1/16. Right: F over the generations. Selfing (filled circles, solid line) reaches 0.5 in one generation, brother–sister mating (open squares, dashed line) after three; both approach 1.](../../../figures/evolutionary-biology/population-genetics/inbreeding-pedigree-and-coefficient.svg)

| Parents (not inbred themselves) | Paths | $F$ of the child |
|---|---|---|
| Brother and sister | $2 \times (1/2)^3$ | $1/4$ |
| Parent and child | $1 \times (1/2)^2$ | $1/4$ |
| Half-siblings | $1 \times (1/2)^3$ | $1/8$ |
| Uncle and niece | $2 \times (1/2)^4$ | $1/8$ |
| First cousins | $2 \times (1/2)^5$ | $1/16$ |

## Worked example: a rare recessive condition

Let a recessive condition have allele frequency $q = 0.01$. With unrelated parents a child is affected with probability $q^2 = 0.0001$, or 1 in 10 000. For the child of first cousins,

$$
f(aa) = q^2 + Fpq = 0.0001 + 0.0625 \times 0.99 \times 0.01 = 0.00072 ,
$$

about 1 in 1400. The risk is multiplied by $7.2$, although it remains small in absolute terms. The ratio is

$$
\frac{q^2 + Fpq}{q^2} = 1 + \frac{Fp}{q} ,
$$

so it grows as the allele becomes rarer: $1.6$ for $q = 0.1$ and $63$ for $q = 0.001$. This explains why, among people with very rare recessive conditions, children of related parents are over-represented.

## Inbreeding generation after generation

Self-fertilisation, possible in many plants and some animals, is the extreme case. A homozygote gives only homozygotes and a heterozygote gives half heterozygotes, so heterozygosity halves each time:

$$
1 - F_t = \left(\tfrac12\right)^t, \qquad F = 0.5,\ 0.75,\ 0.875, \ldots
$$

For repeated brother–sister mating, the two copies in a child come from the same grandparent with probability $\tfrac12$, and are then identical with probability $\tfrac12(1 + F_{t-2})$. Otherwise they come from the two different grandparents, who are themselves mates, and are identical with probability $F_{t-1}$. Hence

$$
F_t = \tfrac14\left(1 + 2F_{t-1} + F_{t-2}\right), \qquad F = 0.25,\ 0.375,\ 0.5,\ 0.594, \ldots
$$

In this way breeders obtain nearly uniform lines. A set of many separate selfed lines still keeps both alleles, in different lines; variation is lost within each line, not from the whole.

## Inbreeding depression

**Inbreeding depression** is the reduction of survival, fertility or other components of fitness in inbred offspring. Let the fitnesses of $AA$, $Aa$ and $aa$ be $1$, $1 - hs$ and $1 - s$, where $s$ is the harm in the homozygote and $h$ the degree of dominance. The mean is

$$
\begin{aligned}
\bar w &= 1 - 2pq(1-F)hs - (q^2 + Fpq)s \\
&= \left(1 - 2pqhs - q^2 s\right) - F\,pq\,s\,(1 - 2h) .
\end{aligned}
$$

The first bracket is the mean under random mating. Fitness falls in a straight line with $F$ if $h < \tfrac12$, that is, if the harmful allele is at least partly recessive. If $h = \tfrac12$ there is no depression, since a heterozygote then lies exactly midway between the homozygotes. Two mechanisms fit the formula: exposure of partly recessive harmful alleles, thought to be the main one, and loss of heterozygotes at loci where they are the fittest ($h < 0$).

**A measured case.** The kings of the Spanish Habsburg dynasty often married relatives. A pedigree of more than 3000 people gives $F = 0.254$ for the last of them, Charles II. His parents were uncle and niece, which alone would give $0.125$; the rest comes from many remoter loops. In eight royal families, the fraction of children alive at ten years, leaving out those lost before or soon after birth, falls with a slope of $-2.85$ against $F$. At $F = \tfrac{1}{16}$ that is $2.85 \times 0.0625 = 0.18$, or 18 percentage points. Eight related families are a small sample, and the same study quotes a much smaller and uncertain figure for first-cousin marriages in present populations, $4.4\% \pm 4.6\%$. The two figures are not directly comparable, because the second also counts late miscarriages, stillbirths and deaths of newborns.

## Common mistakes and limits

- **"Inbreeding changes allele frequencies."** By itself it does not. It exposes recessive alleles to selection, and selection then changes the frequencies. This removal of harmful alleles, called **purging**, is slow and incomplete for alleles of small effect.
- **"Inbreeding causes harmful mutations."** The alleles were already there, hidden in heterozygotes.
- **"$F = \tfrac{1}{16}$ means that one sixteenth of the genome is identical."** That is the expected value. Chromosomes are inherited in long blocks, so real children of first cousins scatter around it, and DNA data can measure the actual share.
- **"Inbreeding is always harmful."** Many plants self regularly, and their populations may have lost much of their recessive load. The effect depends on the alleles present.
- **Confusing two uses of $F$.** The lack of heterozygotes in a sample, $1 - H_\text{obs}/2pq$, estimates the pedigree $F$ only if inbreeding is its cause. Hidden subdivision or genotyping errors give the same sign, and avoidance of relatives can make it negative.

## Connections

This page relaxes the random mating assumed by the [Hardy–Weinberg equilibrium](hardy-weinberg-equilibrium.md), and explains one source of the missing heterozygotes found by its test. In a small population all mates are related to some degree, so $F$ rises even with random mating: this is *genetic drift* seen through pedigrees. *Gene flow and population structure* uses the same algebra for differences between populations, and *kin selection* uses paths through common ancestors to compute relatedness. Conservation programmes track $F$ when they choose which animals to pair.
