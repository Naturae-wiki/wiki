---
id: genetics/classical-genetics/dominance-and-multiple-alleles
title: "Dominance and multiple alleles"
summary: "Complete, incomplete and codominance, genes with more than two alleles, and lethal alleles that distort ratios."
prerequisites: [genetics/classical-genetics/mendels-law-of-segregation]
tags: [dominance, codominance, multiple-alleles, lethal-alleles, blood-groups]
aliases: ["Dominanza e allelia multipla", "Dominanza incompleta e codominanza", "Alleli letali"]
references:
  - title: "Biology 2e, Characteristics and Traits"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66487/index.cnxml
    license: CC-BY-4.0
    note: "Snapdragon, MN and ABO groups, the rabbit coat series and its order, Antennapedia, Curly, recessive and dominant lethals, the 2:1 ratio."
  - title: "Lethal allele"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lethal_allele
    license: CC-BY-SA-4.0
    note: "Yellow mice: Cuénot's crosses (1905), Castle and Little (1910), the loss of a quarter of the embryos, obesity and diabetes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A diploid individual carries two alleles of each autosomal gene. Dominance answers one question about them: when the two differ, what does the individual look like? The answer describes how a genotype is turned into a phenotype. It says nothing about how alleles are handed on. [Segregation](mendels-law-of-segregation.md) is the same whether an allele is dominant, recessive or lethal; what changes is how the three genotypes of a cross are grouped into visible classes, and whether all of them survive to be counted.

## Three relations between two alleles

Take two alleles $A$ and $a$, and compare the heterozygote $Aa$ with the two homozygotes for one stated trait.

- **Complete dominance:** $Aa$ cannot be told from $AA$. The allele $A$ is dominant and $a$ is recessive.
- **Incomplete dominance:** $Aa$ lies between the two homozygotes. In the snapdragon *Antirrhinum majus*, a red and a white true-breeding line give pink offspring.
- **Codominance:** $Aa$ shows the distinct products of both alleles side by side. In the human MN blood group, red cells of a heterozygote carry both the M and the N antigen.

A cross $Aa \times Aa$ gives genotypes in the ratio $1:2:1$ in every case. With complete dominance the first two classes merge and the phenotypes appear as $3:1$. With incomplete dominance or codominance nothing merges, so the phenotypic ratio is also $1:2:1$ and each genotype can be read directly from the individual.

Pink snapdragons are not evidence that alleles blend. When two pink plants are crossed, a quarter of the offspring are expected to be fully red and a quarter fully white: the alleles come out of the heterozygote unchanged.

## Why many loss-of-function alleles are recessive

Suppose $a$ makes no working enzyme. The heterozygote then often has about half the normal enzyme activity, and one might expect half the product. A small model shows why the loss is often much smaller.

Let a substrate with concentration $S$ be supplied from a reservoir at concentration $S_0$ with rate $\alpha(S_0-S)$, and be used by the enzyme with rate $\beta xS$. Here $x$ is the enzyme activity relative to the wild type, so $x=1$ for $AA$, $1/2$ for $Aa$ and $0$ for $aa$; $\alpha$ and $\beta$ are rate constants. At steady state supply equals use:

$$\alpha(S_0-S)=\beta xS \quad\Rightarrow\quad S=\frac{\alpha S_0}{\alpha+\beta x}.$$

The rate at which product forms is the flux

$$J(x)=\beta xS=\alpha S_0\,\frac{x}{x+k},\qquad k=\frac{\alpha}{\beta}.$$

Dividing by the wild-type value $J(1)=\alpha S_0/(1+k)$ gives the relative flux

$$y(x)=\frac{x(1+k)}{x+k},\qquad y\!\left(\tfrac12\right)=\frac{1+k}{1+2k}.$$

The fraction of the full loss that shows in the heterozygote is

$$h=1-y\!\left(\tfrac12\right)=\frac{k}{1+2k}.$$

If the enzyme has a large excess of capacity, $k$ is small. For $k=0.05$ the heterozygote makes $1.05/1.10=0.95$ of the normal flux: halving the enzyme costs only about 5%, because the substrate accumulates until the remaining enzyme works almost twice as fast. By eye, $A$ is dominant. For $k=10$ the enzyme itself limits the flux and $y=11/21=0.52$, which is incomplete dominance. The limits confirm the picture: $h\to0$ as $k\to0$, and $h\to1/2$ as $k\to\infty$.

![Left: relative flux against enzyme activity for three values of k. All curves join the same end points, aa with no flux and AA with flux 1, but at half activity the heterozygote has a flux of 0.95, 0.75 or 0.52: the same loss of enzyme looks recessive on the solid curve and incompletely dominant on the dotted one. Right: a cross between two yellow mice. Homozygotes for the yellow allele die before birth, so the classes conceived in the ratio 1:2:1 are born as 2 yellow to 1 agouti.](../../../figures/genetics/classical-genetics/dominance-from-enzyme-activity.svg)

Dominant mutant alleles need another explanation. Sometimes half the product is not enough for a normal phenotype (*haploinsufficiency*). Sometimes the mutant protein spoils complexes that it forms with the normal one. Sometimes it has a new activity, or is made in a new place: in *Drosophila melanogaster*, certain *Antennapedia* mutations switch the gene on in the head, and a fly with one such copy grows legs where its antennae should be.

## More than two alleles

An individual has at most two alleles of an autosomal gene, but a population may hold many. With $n$ alleles there are $n$ homozygotes and $n(n-1)/2$ different heterozygotes, so the number of genotypes is

$$n+\frac{n(n-1)}{2}=\frac{n(n+1)}{2}.$$

Two alleles give 3 genotypes, three give 6 and four give 10.

The human **ABO** gene has three main classes of allele. $I^A$ and $I^B$ encode versions of an enzyme that attach different sugars to a carbohydrate on the cell surface; $i$ usually encodes no active enzyme. The dominance relations follow from this. A single copy of $I^A$ or $I^B$ makes enough antigen to be detected, so both are dominant to $i$. In $I^AI^B$ both sugars are attached, so the two alleles are codominant. Six genotypes give four phenotypes: A ($I^AI^A$, $I^Ai$), B ($I^BI^B$, $I^Bi$), AB ($I^AI^B$) and O ($ii$).

The coat colour gene *C* of the rabbit forms an **allelic series** of four: wild type $C^+$ (brown), chinchilla $c^{ch}$, Himalayan $c^h$ (dark only at the cooler extremities, because its enzyme works only at lower temperature) and albino $c$. $C^+$ is dominant to the rest, $c^{ch}$ is incompletely dominant to $c^h$ and $c$, and $c^h$ is dominant to $c$.

**Example.** Cross a brown rabbit $C^+c^h$ with a rabbit $c^{ch}c$. Each parent makes two kinds of gamete, half and half, so four genotypes have probability $1/4$ each:

- $C^+c^{ch}$ and $C^+c$: brown;
- $c^{ch}c^h$: intermediate between chinchilla and Himalayan;
- $c^hc$: Himalayan.

The expected ratio is $2:1:1$. A Himalayan offspring appears although neither parent looks Himalayan: the brown parent carried $c^h$ hidden behind $C^+$.

## Lethal alleles

Many genes are essential. An allele that destroys such a gene can persist in heterozygotes and kill homozygotes: a **recessive lethal**. It becomes easy to notice when the same allele has a visible effect in single copy.

In 1905 Lucien Cuénot reported that yellow mice never bred true. Yellow crossed with wild type (agouti) gave $1:1$, so yellow mice were heterozygotes, $A^yA$. Yellow crossed with yellow gave yellow and agouti, but no homozygous yellow animal was ever found. In 1910 William Castle and Clarence Little confirmed the $2:1$ ratio with larger numbers and concluded that the missing quarter, the homozygotes, die as embryos. If the homozygotes $A^yA^y$ are lost, the survivors make up $3/4$ of the conceptions, and

$$P(\text{yellow}\mid\text{born})=\frac{1/2}{3/4}=\frac23,\qquad P(\text{agouti}\mid\text{born})=\frac{1/4}{3/4}=\frac13.$$

**Check with counts.** Imagine 160 pups from yellow parents, 108 yellow and 52 agouti. A $3:1$ ratio predicts 120 and 40, and a $2:1$ ratio predicts 106.7 and 53.3. The counts fit the second far better. Two independent signs should agree: every yellow survivor, crossed with agouti, must give yellow and agouti offspring, and yellow parents should lose about a quarter of their embryos.

A **dominant lethal** kills heterozygotes too. If it acts before reproduction it disappears with its carrier. It can be passed on when it acts late, as the allele for Huntington's disease often does.

## Common mistakes and limits

- **"Dominant means common."** Dominance concerns one individual; frequency concerns a population. The Huntington allele is dominant and rare, while the $i$ allele of the recessive group O is common in many populations.
- **"The dominant allele switches off the recessive one."** Usually both copies are transcribed. In the model above $a$ is recessive only because the product of $A$ is sufficient.
- **"Dominance is a property of the allele."** It belongs to a pair of alleles and a trait. The allele $A^y$ is dominant for coat colour and recessive for lethality.
- **Resolution matters.** With $k=0.05$ a heterozygote looks normal, yet a precise assay of enzyme activity would separate it from $AA$. The same pair can be completely dominant to the eye and intermediate in the test tube.
- The flux model treats one simple steady state. It does not apply to structural proteins, or to genes whose expression rises to compensate for a lost copy.

## Connections

This page builds on [Mendel's law of segregation](mendels-law-of-segregation.md), which supplies the $1:2:1$ genotypes. *Gene interaction and epistasis* asks the matching question for two genes: how the products of different loci combine into one phenotype. *Pedigree analysis* uses dominance to infer genotypes in families, where small numbers hide the ratios, and *sex chromosomes and sex linkage* treats genes for which males have only one copy, so that dominance does not apply to them.
