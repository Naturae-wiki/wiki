---
id: genetics/classical-genetics/genetic-maps
title: "Genetic maps"
summary: "Ordering genes from recombination frequencies: three-point crosses, interference, and mapping functions that correct for hidden crossovers."
prerequisites: [genetics/classical-genetics/linkage-and-recombination, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [genetics, genetic-map, three-point-cross, crossover-interference, mapping-function]
aliases: [mappe genetiche, mappa di associazione, reincrocio a tre punti]
references:
  - title: "Biology 2e, Chromosomal Theory and Genetic Linkage"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66491/index.cnxml"
    license: "CC-BY-4.0"
    note: "Sturtevant's 1913 map, linear order of genes, centimorgan, additive distances and their failure near 50%."
  - title: "Predicting recombination frequency from map distance"
    author: "Mikko Kivikoski, Pasi Rastas, Ari Löytynoja, Juha Merilä"
    url: "https://doi.org/10.1038/s41437-022-00585-3"
    license: "CC-BY-4.0"
    note: "Map distance as expected crossovers per gamete; formulas of Haldane (1919) and Kosambi (1944); both underpredict r in human and stickleback data."
  - title: "Coefficient of coincidence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coefficient_of_coincidence"
    license: "CC-BY-SA-4.0"
    note: "Definitions of coincidence and interference; negative interference in phage T4 (no numbers taken)."
  - title: "Centimorgan"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Centimorgan"
    license: "CC-BY-SA-4.0"
    note: "Human map lengths of 4460 cM (female) and 2590 cM (male); about 1 cM per million bases, variable by region and sex."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If recombination between two genes becomes more frequent as they lie farther apart, the frequencies measured between many pairs of genes can be turned into a map, as a table of distances between towns can be turned into the line of a road. In 1913 Alfred Sturtevant drew the first map of this kind, for genes of the fruit fly *Drosophila melanogaster*. Two complications make the subject interesting. Over long distances some crossovers cancel one another and go unseen, and crossovers are not independent of one another. A cross with three genes at once reveals both.

## Why distances do not simply add

The [recombination fraction](linkage-and-recombination.md) $r$ between two genes is the fraction of gametes with a new combination of alleles. For genes in the order $b$, $a$, $c$, call $r_1$ the fraction for the interval $b$–$a$, $r_2$ that for $a$–$c$, and $r_{12}$ that for the outer pair $b$–$c$.

A gamete can be recombinant in the first interval, in the second, in both or in neither. If it is recombinant in *both*, the outer genes are back in their original combination: $b$ and $c$ look parental. Let $D$ be the frequency of these double recombinants. Gametes recombinant in one interval only have frequencies $r_1-D$ and $r_2-D$, so

$$
r_{12}=(r_1-D)+(r_2-D)=r_1+r_2-2D .
$$

The outer fraction falls short of the sum by twice the double recombinants, since each of them is counted once in $r_1$, once in $r_2$ and not at all in $r_{12}$. The middle gene is what makes them visible. Without it they would be classed as parental.

## The three-point test cross

An individual heterozygous for three linked genes is crossed with a homozygous recessive one. Each phenotype in the offspring then shows the gamete received from the heterozygote. There are $2^3=8$ classes, in four pairs of complementary gametes. The analysis has four steps:

1. The most frequent pair is **parental** and gives the phase.
2. The rarest pair is the **double recombinant**, because it needs two events.
3. **The middle gene** is the one that has changed partners between the parental and the double recombinant classes.
4. The distances follow by counting, with the double recombinants included in *both* intervals.

**Worked example.** A heterozygote received $A$, $B$, $C$ from one parent and $a$, $b$, $c$ from the other. The order is unknown, so the alleles are listed alphabetically. Among 2000 offspring:

| Gamete | Number | Gamete | Number | Sum |
|---|---|---|---|---|
| $A\,B\,C$ | 718 | $a\,b\,c$ | 708 | 1426 |
| $a\,B\,c$ | 104 | $A\,b\,C$ | 110 | 214 |
| $A\,B\,c$ | 171 | $a\,b\,C$ | 163 | 334 |
| $a\,B\,C$ | 14 | $A\,b\,c$ | 12 | 26 |

The rarest pair, $aBC$ and $Abc$, differs from the parental pair in the $A$ gene alone. So $a$ lies in the middle, and the order is $b$–$a$–$c$ (or $c$–$a$–$b$, which is the same map read from the other end). In the second row $B$ has separated from $A$ and $C$, an exchange in $b$–$a$. In the third, $C$ has separated from $A$ and $B$, an exchange in $a$–$c$. Therefore

$$
r_1=\frac{214+26}{2000}=0.120,\qquad r_2=\frac{334+26}{2000}=0.180,\qquad r_{12}=\frac{214+334}{2000}=0.274 .
$$

The sum $r_1+r_2=0.300$ exceeds $r_{12}$ by $0.026$, which is $2\times26/2000$, as the formula requires. The largest of the three fractions belongs to the outer pair, which confirms the order.

![Left: the four pairs of gametes of the worked example, drawn as chromosomes with gene order b, a, c. Tan and white mark the two homologues, capital letters the alleles of the tan one. Double recombinants keep the outer genes together and change only the middle one. Right: recombination fraction against map distance. The dotted straight line is r = d, the solid blue curve Kosambi's function and the dashed red curve Haldane's; all agree near zero and none exceeds one half.](../../../figures/genetics/classical-genetics/three-point-cross-and-map-functions.svg)

## Interference

If recombination in the two intervals were independent, the expected frequency of double recombinants would be $r_1r_2$. The ratio of observed to expected is the **coefficient of coincidence** $c$, and the **interference** is $I=1-c$:

$$
c=\frac{D}{r_1r_2},\qquad I=1-c .
$$

Here independence predicts $0.120\times0.180\times2000=43.2$ double recombinants, but 26 were found. So $c=26/43.2=0.60$ and $I=0.40$. With only 26 events the uncertainty is about $1/\sqrt{26}\approx20\%$, so $c=0.60\pm0.12$.

Positive interference, with $c<1$, is the usual finding in eukaryotes: a crossover makes another one nearby less likely. It tends to be strong over short distances and to fade over long ones. There are exceptions, and in some systems, such as the phage T4, exchanges appear in clusters over short distances and $c$ exceeds 1.

## Mapping functions

A map needs a distance that adds. The natural choice is the mean number of crossovers per gamete in an interval, $d$, measured in **morgans**; $0.01$ morgan is a centimorgan (cM). Means always add, whether or not the events are independent. A **mapping function** connects this $d$ to the measurable $r$.

Extend an interval of length $d$ by a very small piece $h$. For so small a piece the recombination fraction is $h$ itself. The relation above, with $D=c\,r\,h$, gives

$$
r(d+h)=r(d)+h-2c\,r(d)\,h .
$$

Subtract $r(d)$, divide by $h$ and let $h\to0$:

$$
\frac{\dd r}{\dd d}=1-2c\,r,\qquad r(0)=0 .
$$

Here $c$ is the coincidence between the interval and the small piece next to it. An assumption about $c$ yields a function.

**Haldane (1919): no interference, $c=1$.** The equation $\dd r/\dd d=1-2r$ has the solution

$$
r=\tfrac12\left(1-e^{-2d}\right),\qquad d=-\tfrac12\ln(1-2r).
$$

The same result follows from counting. Without interference the number of crossovers on a gamete is [Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $d$, and the outer alleles are recombined when the number is odd:

$$
r=e^{-d}\left(d+\frac{d^3}{3!}+\frac{d^5}{5!}+\dots\right)=e^{-d}\,\frac{e^{d}-e^{-d}}2=\tfrac12\left(1-e^{-2d}\right).
$$

**Kosambi (1944): $c=2r$.** Coincidence is zero for tiny intervals, where interference is complete, and rises to one as $r\to\tfrac12$, where it vanishes. Then $\dd r/\dd d=1-4r^2$, and

$$
r=\tfrac12\tanh 2d,\qquad d=\tfrac14\ln\frac{1+2r}{1-2r}.
$$

**Limits.** For small $d$ both give $r\approx d$, so the correction is negligible for close genes: at $d=0.01$ the values are $0.0099$ and $0.0100$. For large $d$ both tend to $\tfrac12$.

## Check: which function suits the example?

A good function should give distances that add. Apply each to the three measured fractions:

| | $b$–$a$ | $a$–$c$ | Sum | $b$–$c$ directly |
|---|---|---|---|---|
| Uncorrected | 12.0 | 18.0 | 30.0 | 27.4 |
| Haldane (cM) | 13.7 | 22.3 | 36.0 | 39.7 |
| Kosambi (cM) | 12.2 | 18.8 | 31.1 | 30.8 |

Uncorrected fractions fall short over the longer interval, and Haldane's function corrects too much, because it assumes more hidden doubles than there are. Kosambi's distances nearly add. This was to be expected: for intervals with $r_1=0.12$ and $r_2=0.18$ it predicts $r_{12}=0.276$, hence a coincidence of $0.55$, close to the observed $0.60$. (Sums are taken before rounding.)

## Common mistakes and limits

- **"A map longer than 50 cM is impossible."** Fractions stop at 50%, but distances add over many short intervals. The human map measures about 2590 cM in males and 4460 cM in females, divided among more than twenty chromosomes.
- **Forgetting the double recombinants.** They belong to both intervals.
- **"The largest class is always $ABC/abc$."** That depends on the phase of the parent.
- **A centimorgan is not a length of DNA.** In humans it corresponds on average to roughly a million bases, but the ratio varies along the chromosome and between the sexes.
- **Mapping functions are models.** In human and stickleback data both of these, applied to long distances, predict less recombination than is observed. With dense markers the choice hardly matters, since neighbouring intervals are very short.

## Connections

The page builds on [linkage and recombination](linkage-and-recombination.md), where the bound of one half is derived. With DNA variants as markers, maps contain thousands of points instead of a few visible traits. They help to order the pieces of a *genome assembly* and to locate genes that influence a trait. *Chromosomal rearrangements*, such as inversions, show up as changes of gene order or as regions where recombinants are missing.
