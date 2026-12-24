---
id: ecology/communities/species-diversity
title: "Species diversity"
summary: "Richness and evenness, the Shannon and Simpson indices, effective numbers of species, and comparing samples of different size."
prerequisites: [ecology/populations/scope-of-ecology]
tags: [ecology, community, biodiversity, diversity-index, rarefaction]
aliases: [diversità di specie, indice di Shannon, indice di Simpson]
references:
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Species diversity as number of species and relative abundance; definitions of richness, evenness and relative abundance."
  - title: "Diversity index"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diversity_index"
    license: "CC-BY-SA-4.0"
    note: "Shannon and Simpson indices, their probability meaning, sampling with and without replacement, effective numbers for q = 0, 1, 2."
  - title: "Estimating and comparing microbial diversity in the presence of sequencing errors"
    author: "Chun-Huo Chiu, Anne Chao"
    url: "https://doi.org/10.7717/peerj.1634"
    license: "CC-BY-4.0"
    note: "Hill numbers and diversity profiles, rarefaction to equal size or equal coverage, sample coverage, Chao1 estimator."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two meadows each hold ten species of plants. In the first the ten are about equally common; in the second one grass makes up nine tenths of the plants, and the other nine species share the rest. A walker would call the first more diverse, although the species lists are equally long. **Species diversity** therefore has two components: **richness**, the number of species, and **evenness**, how equally the individuals are divided among them.

This page puts numbers on the idea. The most useful question to keep in mind is: *how many equally common species would give a community as diverse as this one?*

## Richness, relative abundance and evenness

Let a [community](../populations/scope-of-ecology.md) contain $S$ species, with $N_i$ individuals of species $i$ and $N = \sum_i N_i$ in all. The **relative abundance** of species $i$ is

$$
p_i = \frac{N_i}{N}, \qquad \sum_{i=1}^{S} p_i = 1 .
$$

The richness is $S$. It ignores the $p_i$ completely: a species with a single individual counts as much as one with a million. All other measures weigh the species by their abundances in some way.

Instead of individuals one may use biomass or the area covered, which suits plants and corals, where an individual is hard to define. The numbers obtained are then not comparable with those from counts.

## The Shannon and Simpson indices

The **Shannon index** is the average "surprise" of learning the species of a randomly chosen individual,

$$
H' = -\sum_{i=1}^{S} p_i \ln p_i ,
$$

the same expression as the [Shannon entropy](../../information-theory/information-and-entropy/shannon-entropy.md) of a message. It is $0$ when there is one species and reaches its maximum, $\ln S$, when all are equally common. The base of the logarithm is a choice (with base 2 the result is in bits), so it must be stated.

The **Simpson index** is a probability. Draw an individual at random, put it back, and draw again. The chance that both belong to species $i$ is $p_i^2$, so the chance that the two are of the same species is

$$
\lambda = \sum_{i=1}^{S} p_i^2 .
$$

This is high when *diversity is low*, so the complement $1-\lambda$, the **Gini–Simpson index**, is often reported: the probability that two individuals belong to different species. Without replacement, as in a real sample, the second draw is made from $N-1$ individuals, and $\lambda$ is replaced by $\sum_i N_i(N_i-1)/[N(N-1)]$. The difference matters in small samples.

Since squaring makes small numbers much smaller, $\lambda$ depends mostly on the commonest species. $H'$ gives rare species more weight, and $S$ gives them as much as the common ones.

## Effective number of species

The indices have different units and scales, and they do not respond in proportion to diversity. Take 100 equally common species and remove 50, leaving the rest equally common. Diversity has been halved in any everyday sense, yet $1-\lambda$ falls just from $0.99$ to $0.98$ and $H'$ from $4.61$ to $3.91$.

The remedy is to translate every index into the number of equally common species that gives the same value. Consider the general sum $\sum_i p_i^q$, where the number $q \ge 0$ is called the **order**. For $D$ equally common species, each with $p = 1/D$, it equals

$$
\sum_{i=1}^{D} \left(\frac{1}{D}\right)^{q} = D \cdot D^{-q} = D^{1-q}.
$$

Setting this equal to the sum for the real community and solving for $D$ gives the **effective number of species**, or **Hill number**, of order $q$:

$$
{}^{q}D = \left(\sum_{i=1}^{S} p_i^{\,q}\right)^{1/(1-q)}, \qquad q \neq 1 .
$$

Three orders recover the measures above.

- $q=0$: every term is $1$, so ${}^{0}D = S$.
- $q=2$: ${}^{2}D = 1/\lambda$, the inverse Simpson index.
- $q \to 1$: the exponent diverges, so take the logarithm, $\ln {}^{q}D = \ln\left(\sum_i p_i^q\right)/(1-q)$. Numerator and denominator both tend to $0$, and by l'Hôpital's rule the limit is the ratio of their derivatives with respect to $q$: the numerator gives $\sum_i p_i^q \ln p_i / \sum_i p_i^q \to \sum_i p_i \ln p_i$, the denominator gives $-1$. Hence $\ln {}^{1}D = H'$ and ${}^{1}D = e^{H'}$.

All three are now counted in species. The larger $q$, the less the rare species matter, so ${}^{q}D$ never increases with $q$; it stays constant when all species are equally common. In the example above, ${}^{q}D$ goes from 100 to 50 at every order.

## A worked example: which community is more diverse?

The counts are invented. Community A has seven species with $50, 25, 12, 6, 4, 2$ and $1$ individuals; community B has five species with $20$ each. Both total $100$.

For A,

$$
H' = 0.347 + 0.347 + 0.254 + 0.169 + 0.129 + 0.078 + 0.046 = 1.369,
$$

$$
\lambda = 0.2500 + 0.0625 + 0.0144 + 0.0036 + 0.0016 + 0.0004 + 0.0001 = 0.3326 .
$$

| | A | B |
|---|---|---|
| Richness ${}^{0}D$ | $7$ | $5$ |
| ${}^{1}D = e^{H'}$ | $3.93$ | $5$ |
| ${}^{2}D = 1/\lambda$ | $3.01$ | $5$ |

A is richer, B is more diverse at orders $1$ and $2$. Neither answer is wrong, because the two communities are ranked by different questions. A graph of ${}^{q}D$ against $q$, the **diversity profile**, shows this at once: the profiles cross near $q = 0.51$. When two profiles do not cross, the ranking holds at every order.

A common measure of evenness is $J = H'/\ln S$, here $1.369/\ln 7 = 0.70$ for A and $1$ for B.

![Two communities of 100 individuals each: A has seven species of very unequal abundance (solid), B has five equally common species (dashed). Left: the effective number of species falls with the order q for A, passing 7, 3.93 and 3.01 at q = 0, 1 and 2, and stays at 5 for B. Right: expected number of species in a random subsample; in small subsamples B shows slightly more species, in larger ones A does.](../../../figures/ecology/communities/hill-profile-and-rarefaction.svg)

## Comparing samples of different size

Real communities are sampled, and the number of species found grows with the number of individuals examined. The first few captures are mostly common species; rare ones turn up later. Comparing the species found among 1000 insects in one wood with those among 100 in another confuses diversity with effort.

**Rarefaction** asks how many species the larger sample would have shown had it been smaller. Draw $m$ individuals at random, without replacement, from a sample of $N$. There are $\binom{N}{m}$ possible draws, and $\binom{N-N_i}{m}$ of them avoid species $i$. Species $i$ is therefore present with probability one minus the ratio, and adding over species gives the expected number

$$
E[S_m] = \sum_{i=1}^{S}\left[1 - \frac{\binom{N-N_i}{m}}{\binom{N}{m}}\right].
$$

Treat A as a sample and take $m = 20$. The species with one individual is missed with probability $80/100$, so it adds $0.2$ to the sum; the commonest is almost sure to be present. The total is $4.85$ species for A and $4.97$ for B. With $m = 50$ the values are $6.18$ and $5.00$: the curves have crossed, and the ranking of richness depends on the size chosen.

**Check.** For $m=1$ the formula gives $\sum_i N_i/N = 1$, as it must. For $m=2$ the expected number is $1$ plus the probability that the second individual is of a different species. For A the formula gives $1.674$, and the Gini–Simpson index without replacement is $0.674$. The initial rise of the curve measures the Simpson diversity; its far end is the richness.

Equal numbers of individuals may still be unequal effort: 100 trees describe a boreal stand well and a rainforest poorly. One can instead compare samples at equal **coverage**, the fraction of individuals in the community that belong to species already found. Coverage can be estimated from the number of species seen once, $f_1$: many singletons suggest that much is still missing. With $f_2$ species seen twice, the *Chao1* estimator adds about $f_1^2/(2f_2)$ unseen species to those observed. It is a lower bound for richness, not a count.

## Common mistakes and limits

- **"Diversity" without the index.** A statement such as "diversity fell by 10%" means little unless the measure, and for $H'$ the base, is given.
- **Reading $H'$ or $1-\lambda$ as proportional.** A difference of $0.01$ in $1-\lambda$ is large near $1$ and negligible near $0$. Convert to effective numbers first.
- **Taking the observed richness as the true one.** In a sample it is usually too low, and rare species are the ones missed. Orders $1$ and $2$ depend less on sample size.
- **Extrapolating with rarefaction.** It interpolates downwards from the larger sample; it does not predict what more sampling would find. It also assumes that individuals are drawn at random, whereas a clump of one species caught in a single net breaks this.
- **Forgetting who the species are.** The indices are blind to identity. A community in which native species are replaced by introduced ones may keep the same diversity. Nor do they record whether the species are close relatives or play different roles.
- **More is not always "better".** A salt marsh is naturally poor in plant species. Low diversity is not by itself a sign of damage.

## Connections

The definition of a community and the problems of replication come from the [scope of ecology](../populations/scope-of-ecology.md). *Ecological succession* follows how richness and evenness change after a disturbance. *Island biogeography* explains richness as a balance of arrivals and extinctions and studies how it grows with area, a different curve from the one for individuals sampled here. The *latitudinal diversity gradient* applies these measures across the globe, where unequal sampling is a constant danger, and *biodiversity loss* follows them through time. The probability $\lambda$ also appears in population genetics, where the $p_i$ are allele frequencies and $1-\lambda$ is the expected heterozygosity.
