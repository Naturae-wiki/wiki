---
id: genetics/classical-genetics/linkage-and-recombination
title: "Linkage and recombination"
summary: "Genes on the same chromosome tend to travel together; crossing over separates them at a rate that measures their distance."
prerequisites: [genetics/classical-genetics/mendels-law-of-independent-assortment, cell-biology/cell-division/meiosis]
tags: [genetics, linkage, crossing-over, recombination-frequency, test-cross]
aliases: [associazione genica, concatenazione, frequenza di ricombinazione]
references:
  - title: "Biology 2e, Chromosomal Theory and Genetic Linkage"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66491/index.cnxml"
    license: "CC-BY-4.0"
    note: "Janssens' chiasmata, Morgan's linked genes and 17% recombination, Sturtevant 1913, centimorgan, Creighton-McClintock and Stern 1931, maximum of 50%."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A chromosome carries hundreds or thousands of genes, and meiosis distributes chromosomes, not single genes. Two genes on one chromosome should therefore reach the same gamete, like two passengers in one carriage. They often do, but not always: during meiosis homologous chromosomes exchange corresponding segments, and an exchange that falls between the two genes separates alleles that had arrived together. The closer the genes, the smaller the stretch in which such an exchange can fall, and the rarer the separation. A count of offspring thus becomes a measurement of position on a chromosome.

## Linkage, phase and the recombination fraction

Take an individual heterozygous for two genes, $AaBb$. If the genes are on the same chromosome, the genotype is not fully described until we say which alleles sit on which homologue. This is the **phase**:

- in **coupling**, one homologue carries $A$ and $B$, the other $a$ and $b$, written $AB/ab$;
- in **repulsion**, one carries $A$ and $b$, the other $a$ and $B$, written $Ab/aB$.

Gametes that repeat one of the two inherited combinations are **parental**; the others are **recombinant**. The **recombination fraction** is

$$r=\frac{\text{number of recombinant gametes}}{\text{total number of gametes}} .$$

Two genes are **linked** when $r<\tfrac12$. The value $r=\tfrac12$ is that of [independent assortment](mendels-law-of-independent-assortment.md). For $AB/ab$ the gamete frequencies are

$$P(AB)=P(ab)=\frac{1-r}{2},\qquad P(Ab)=P(aB)=\frac r2,$$

and for $Ab/aB$ the two pairs change places. The members of a pair are equal because an exchange is normally reciprocal: the event that makes an $Ab$ chromatid also makes an $aB$ one.

## The mechanism: exchange between two of four chromatids

In prophase of the first [meiotic](../../cell-biology/cell-division/meiosis.md) division the homologues are paired and each has already been copied, so four chromatids lie side by side. A **crossover** breaks one chromatid of each homologue at the same position and joins them crosswise. It leaves a visible trace, the chiasma, where two chromatids remain connected.

One crossover involves two chromatids out of four. If it falls between the genes, the two chromatids that took part become recombinant and the other two stay parental: half of the products, not all of them. If it falls outside the interval, $A$ and $B$ stay together and nothing is detected with these two genes.

![Five cases for the four chromatids of a pair AB/ab, with one homologue shaded and the other white. Red vertical bars with dots mark the two strands that exchange. Below, the four products, with recombinant ones in bold red letters. No crossover gives 0 recombinants of 4 and one crossover 2 of 4. Two crossovers give 0, 2 or 4 of 4, according to the strands involved.](../../../figures/genetics/classical-genetics/crossovers-and-recombinant-chromatids.svg)

With two crossovers in the interval, the result depends on which strands take part. If the same two are used twice, the second exchange restores the original combination at the ends and no recombinant appears. If three strands are involved, two products are recombinant; if four, all of them are.

## Why recombination does not exceed one half

It might seem that very distant genes, with many crossovers between them, should be separated nearly always. They are not. Assume that each crossover involves one chromatid of each homologue chosen at random, regardless of the choices made by the others.

Follow one chromatid from $A$ towards $B$. At each point it carries material of one homologue. A crossover has probability $\tfrac12$ of involving the strand we are following, since it uses one of the two chromatids of that type; if it does, the strand switches to the other homologue. Let $p_k$ be the probability that, after $k$ crossovers, the strand is on the homologue opposite to the one it started from. The strand is recombinant after $k+1$ crossovers if it was recombinant and did not switch, or was parental and did:

$$p_{k+1}=\tfrac12\,p_k+\tfrac12\,(1-p_k)=\tfrac12 .$$

The value $p_k$ has cancelled. So $p_0=0$, and $p_k=\tfrac12$ for every $k\ge1$. The four equally likely choices for the second of two crossovers show the same thing: one gives 0 recombinants of 4, two give 2, and one gives 4, a mean of 2 out of 4.

Let $P_0$ be the probability that a meiosis has no crossover between the genes. Then

$$r=0\cdot P_0+\tfrac12\,(1-P_0)=\frac{1-P_0}{2}.$$

This contains the main facts about linkage:

- $r$ lies between $0$ and $\tfrac12$. It approaches $\tfrac12$ when almost every meiosis has at least one crossover in the interval.
- For close genes, where two crossovers in the interval are very rare, $1-P_0$ is nearly the mean number of crossovers, and $r$ is half that mean. It grows in proportion to the size of the interval in which crossovers can occur.
- For distant genes $r$ saturates and stops measuring distance.

## Distance in centimorgans

The proportionality at short range suggests a unit. A **centimorgan** (cM), or map unit, is the distance over which $r$ is 1%, for intervals short enough that multiple crossovers can be neglected. Alfred Sturtevant, a student in Thomas Morgan's laboratory, used this idea in 1913 to place genes of the fruit fly *Drosophila melanogaster* in a line.

A genetic distance counts crossovers, not base pairs. Crossovers are not spread evenly along the DNA: they are usually rare near centromeres and often concentrated in short hotspots. Equal numbers of centimorgans can thus correspond to very different lengths of DNA, although in general the order of the genes is the same.

## Worked example: a test cross

A plant $AB/ab$ is crossed with $ab/ab$. The second parent contributes only $ab$, so each phenotype in the offspring reveals the gamete of the first. Suppose the counts are:

| Phenotype | Gamete | Number |
|---|---|---|
| dominant for both | $AB$ | 521 |
| recessive for both | $ab$ | 509 |
| dominant for $A$ only | $Ab$ | 107 |
| dominant for $B$ only | $aB$ | 113 |

1. **Total:** $521+509+107+113=1250$.
2. **Segregation of each gene:** $A$ appears in $521+107=628$ and $a$ in $622$; $B$ in $634$ and $b$ in $616$. Each gene alone is close to $1:1$, so there is no sign that one allele of either gene lowers survival, which could also distort the four classes.
3. **Recombination fraction:** $r=(107+113)/1250=0.176$.
4. **Uncertainty:** the number of recombinants is binomial, so the standard error is $\sqrt{0.176\cdot0.824/1250}\approx0.011$. The estimate is $0.176\pm0.011$, about thirty standard errors below $\tfrac12$. The genes are linked, at roughly 18 cM, or slightly more because some double crossovers have gone unseen.
5. **Meioses with a crossover:** from $r=(1-P_0)/2$, $1-P_0=0.352$ under the assumptions above. About 35% of meioses had a crossover in the interval, twice the fraction of recombinants.

Phase must be known to do this. Had the parent been $Ab/aB$, the common classes would have been $Ab$ and $aB$. In a test cross with linked genes the two most frequent classes reveal the phase.

Selfing shows how much phase matters. With $r=0.17$ in both sexes, $AB/ab$ gives double recessives with frequency $(0.83/2)^2\approx0.172$, while $Ab/aB$ gives $(0.17/2)^2\approx0.0072$. Independence would give $\tfrac1{16}=0.0625$, between the two.

## Checks against observation

In *Drosophila*, the genes for black body and vestigial wings show about 17% recombination, far from both 0 and 50%.

The physical claim, that recombination of alleles goes with exchange of chromosome segments, was tested in 1931. Harriet Creighton and Barbara McClintock in maize, and Curt Stern in *Drosophila*, used homologues that looked different under the microscope. Offspring with recombined alleles carried chromosomes with recombined visible features.

## Common mistakes and limits

- **"Genes on the same chromosome are linked."** They are *syntenic*. If far apart they can have $r\approx\tfrac12$ and be indistinguishable from genes on different chromosomes.
- **"17% recombinants means 17% of meioses had a crossover."** Each single crossover leaves two parental chromatids, so the fraction of meioses is about double.
- **"Recombinant means a new phenotype."** It means a combination different from those inherited by the parent. In repulsion, $AB$ is recombinant.
- **"$r$ is a constant of the two genes."** It can differ between sexes, strains and conditions. Male *Drosophila* normally have no crossing over, so the heterozygous parent in such a cross must be the female.
- **Assumption of random strands.** The bound $\tfrac12$ rests on it. Real departures are generally small, and an estimate slightly above 0.5 is usually sampling error.

## Connections

This page completes the [law of independent assortment](mendels-law-of-independent-assortment.md), which is the case $r=\tfrac12$, and rests on the events of [meiosis](../../cell-biology/cell-division/meiosis.md). *Genetic maps* takes up three genes at once, interference between crossovers and the functions that correct for hidden ones. In populations, repeated recombination gradually breaks up associations between alleles, faster when $r$ is larger; this is the subject of *linkage disequilibrium*, and it is what allows genetic markers to point to nearby genes.
