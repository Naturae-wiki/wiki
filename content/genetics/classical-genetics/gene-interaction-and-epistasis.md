---
id: genetics/classical-genetics/gene-interaction-and-epistasis
title: "Gene interaction and epistasis"
summary: "When two genes affect one trait: modified dihybrid ratios, what they say about pathways, and pleiotropy."
prerequisites: [genetics/classical-genetics/mendels-law-of-independent-assortment, genetics/classical-genetics/dominance-and-multiple-alleles]
tags: [epistasis, gene-interaction, dihybrid-cross, complementation, pleiotropy]
aliases: ["Interazione genica ed epistasi", "Epistasi", "Pleiotropia"]
references:
  - title: "Biology 2e, Laws of Inheritance"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66488/index.cnxml
    license: CC-BY-4.0
    note: "Mouse coat 9:3:4, summer squash 12:3:1, shepherd's purse 15:1, the terms epistatic and hypostatic, pathways as a cause."
  - title: "Epistasis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Epistasis
    license: CC-BY-SA-4.0
    note: "Bateson's use of the word (1907), the broader definition by genetic background, synthetic lethality, intragenic complementation."
  - title: "Lethal allele"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lethal_allele
    license: CC-BY-SA-4.0
    note: "Effects of the yellow allele of the mouse: coat colour, embryonic death, obesity and diabetes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Genes act through their products, and those products work together. A pigment may need three enzymes in a row; a receptor needs both its signal and its target. When two genes contribute to one trait, the effect of an allele of the first can depend on which alleles of the second are present. The two genes still segregate and assort as Mendel described. What changes is the way genotypes map onto phenotypes, and the altered ratios in a cross reveal something about how the products are connected.

## Epistasis and the sixteen combinations

Cross two double heterozygotes, $AaBb\times AaBb$, for genes that [assort independently](mendels-law-of-independent-assortment.md) and each show complete dominance. Writing $A\_$ for "$AA$ or $Aa$", the four classes have probabilities

$$P(A\_B\_)=\tfrac34\cdot\tfrac34=\tfrac{9}{16},\quad P(A\_bb)=\tfrac34\cdot\tfrac14=\tfrac{3}{16},\quad P(aaB\_)=\tfrac{3}{16},\quad P(aabb)=\tfrac{1}{16}.$$

If all four look different, the ratio is $9:3:3:1$. If some look alike, their numbers are added. The genotype frequencies are untouched, so the new ratios are sums of 9, 3, 3 and 1.

In its classical sense, used by William Bateson from 1907, **epistasis** is masking: a genotype at one gene hides the differences produced by another. The masking gene is *epistatic* and the masked one *hypostatic*. Today the word is often used more broadly, for any case in which the effect of a variant depends on the genotype at another locus. Epistasis differs from [dominance](dominance-and-multiple-alleles.md), which is a relation between two alleles of the same gene.

![Each row divides the 16 equally likely F2 combinations into the classes 9, 3, 3 and 1; a dash stands for either allele. Within a row, boxes with the same number and shade have the same phenotype. Reading down, the widths never change: only the grouping does, and adding the boxes with equal numbers gives the ratio on the right.](../../../figures/genetics/classical-genetics/modified-dihybrid-ratios.svg)

## From pathway to ratio

**A chain of two enzymes gives 9:7.** Suppose a colourless precursor becomes a colourless intermediate through enzyme A, and the intermediate becomes a purple pigment through enzyme B. The alleles $a$ and $b$ make no working enzyme. Purple needs both steps, so only $A\_B\_$ is purple:

$$\tfrac{9}{16}\ \text{purple},\qquad \tfrac{3+3+1}{16}=\tfrac{7}{16}\ \text{white}.$$

This is *complementary gene action*, or duplicate recessive epistasis.

**A coloured intermediate, or a gene acting on the pigment type, gives 9:3:4.** In the mouse, gene *C* is needed to make pigment at all, and gene *A* affects how the pigment is distributed. Animals with $A\_C\_$ are agouti and those with $aaC\_$ are solid coloured. All $cc$ animals are albino, whatever their genotype at *A*, so $3+1=4$ sixteenths are albino. The recessive genotype $cc$ is epistatic to *A*.

**A dominant mask gives 12:3:1.** In summer squash, one copy of the dominant allele $W$ makes the fruit white. Only in $ww$ plants does the second gene show: $Y\_$ is yellow and $yy$ green. White collects $9+3=12$ sixteenths.

**Two genes that can do the same job give 15:1.** In shepherd's purse (*Capsella bursa-pastoris*) a dominant allele at either of two genes is enough for triangular seed capsules, and only the double recessive has ovoid ones. This is *redundancy*, common after a gene has been duplicated.

**A dominant inhibitor gives 13:3.** If colour needs $B\_$ and a dominant allele $A$ blocks it, colour appears only in $aaB\_$, that is in $3/16$.

## Worked example: two white lines

Two true-breeding white-flowered lines of a plant are crossed. All the F1 are purple. Selfing the F1 gives 320 plants, 178 purple and 142 white.

**Step 1: the F1.** If both lines were white through recessive mutations in the same gene, the F1 would have no working copy of it and would normally be white. Purple F1 plants suggest two different genes: line 1 is $AAbb$, line 2 is $aaBB$, and each supplies what the other lacks. This is a **complementation test**.

**Step 2: the F2.** With $AaBb$ parents the model predicts

$$320\cdot\tfrac{9}{16}=180\ \text{purple},\qquad 320\cdot\tfrac{7}{16}=140\ \text{white},$$

within 2 plants of the counts. A single gene with $3:1$ would predict 240 and 80, far from what was seen.

**Step 3: a further prediction.** A good model says something new. Among the 9 purple sixteenths, 1 is $AABB$, 2 are $AABb$, 2 are $AaBB$ and 4 are $AaBb$. So when purple F2 plants are selfed, $1/9$ should breed true, $4/9$ should give $3:1$, and $4/9$ should give $9:7$ again. A test cross gives an independent check: $AaBb\times aabb$ produces four equally frequent classes, of which only $AaBb$ is purple, hence $1:3$.

## Ordering the steps of a pathway

Masking can tell which gene acts first. In a chain of biosynthetic steps

$$\text{precursor}\xrightarrow{\ A\ }\text{intermediate}\xrightarrow{\ B\ }\text{product},$$

a mutant $bb$ accumulates the intermediate and a mutant $aa$ accumulates the precursor. The double mutant $aabb$ also accumulates the precursor, because no intermediate is ever made. It looks like $aa$: the gene that acts **earlier** is epistatic.

In a chain of switches the rule is reversed. Suppose gene $A$ normally turns gene $B$ off, and the product of $B$ causes a response. Without $A$ the response is always on; without $B$ it is always off. The double mutant has no $B$ to be released, so it is always off, like $bb$: here the gene that acts **later** is epistatic. The type of pathway must therefore be known before the order is read, and the mutants should be complete losses of function with distinguishable phenotypes.

The step from ratio to mechanism is not unique. A $9:7$ ratio fits two enzymes in series, but also two subunits of one protein, or a regulator and its target. The ratio says that both functions are required, not what they are.

## One gene, several traits: pleiotropy

The converse of many genes acting on one trait is one gene acting on many: **pleiotropy**. The yellow allele of the mouse, met in [the page on dominance](dominance-and-multiple-alleles.md), changes the coat, makes heterozygotes prone to obesity and diabetes, and kills homozygous embryos. Pleiotropy arises when a product is used in several tissues, or when one early defect has a series of consequences. It has a signature in crosses: the traits do not separate. Two traits caused by two neighbouring genes, instead, can be separated by a rare recombinant.

## Limits and common mistakes

**Linkage also distorts ratios.** The sums of 9, 3, 3 and 1 require independent assortment. Let $g$ be the frequency of $ab$ gametes, equal in both parents. Then $P(aabb)=g^2$. Since each gene alone still gives $P(A\_)=P(B\_)=3/4$,

$$P(A\_B\_)=1-P(aa)-P(bb)+P(aabb)=1-\tfrac14-\tfrac14+g^2=\tfrac12+g^2.$$

Independent genes have $g=1/4$ and give $1/2+1/16=9/16$, as they should. In the cross of the two white lines, if the genes were so close that they never recombined, the F1 would form no $ab$ gametes: $g=0$, and the ratio would be $1:1$ instead of $9:7$.

**Other cautions:**

- Telling $9:7$ from $1:1$ needs numbers: in 32 plants the expected counts, 18 and 16 purple, differ by only 2. The *chi-squared test of genetic ratios* makes this precise.
- Complementation has exceptions. Dominant mutations cannot be tested in this way, and some pairs of mutations in the same gene do complement when the protein works as a complex of several copies.
- For a measured trait, epistasis depends on the scale. If one mutation reduces growth to 0.8 of normal and another to 0.5, a double mutant at 0.4 shows no interaction if effects multiply ($0.8\times0.5$), but it is above the 0.3 expected if the losses add ($1-0.2-0.5$). The null model must be stated.
- "Epistatic" is not a synonym of "dominant": in the mouse, the recessive genotype $cc$ is the one that masks.

An extreme case is **synthetic lethality**: two mutations, each tolerated alone, kill when combined, for instance because each gene covers for the loss of the other.

## Connections

The page combines [independent assortment](mendels-law-of-independent-assortment.md), which gives the sixteen combinations, with [dominance](dominance-and-multiple-alleles.md), which gives the classes. *Linkage and recombination* treats genes that do not assort independently. *Polygenic traits* moves from two genes with sharp classes to many genes of small effect, where a trait varies continuously and individual ratios are no longer visible.
