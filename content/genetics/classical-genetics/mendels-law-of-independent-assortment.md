---
id: genetics/classical-genetics/mendels-law-of-independent-assortment
title: "Mendel's law of independent assortment"
summary: "Genes on different chromosomes are inherited independently: the dihybrid cross, the nine-three-three-one ratio and its limits."
prerequisites: [genetics/classical-genetics/mendels-law-of-segregation]
tags: [genetics, dihybrid-cross, independence, meiosis, linkage]
aliases: [legge dell'assortimento indipendente, terza legge di Mendel, legge dell'indipendenza dei caratteri]
references:
  - title: "Biology 2e, Laws of Inheritance"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66488/index.cnxml"
    license: "CC-BY-4.0"
    note: "Statement of the law, dihybrid cross and 9:3:3:1, random orientation in meiosis I, product rule for several genes, linkage, seven chromosome pairs of the pea."
  - title: "Biology 2e, Chromosomal Theory and Genetic Linkage"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66491/index.cnxml"
    license: "CC-BY-4.0"
    note: "Carothers' grasshopper chromosomes; 17% recombination between body colour and wing length in Drosophila; recombination of 50% for unlinked genes."
  - title: "Biology 2e, The Process of Meiosis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66483/index.cnxml"
    license: "CC-BY-4.0"
    note: "Random orientation of homologous pairs at metaphase I and the number of chromosome combinations, over eight million in humans."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Segregation says what happens to the two alleles of one gene. Follow two genes at once and a new question appears: does the allele a gamete receives for the first gene say anything about the allele it receives for the second? If the genes lie on different chromosomes, it does not. A gamete is then like the result of tossing two separate coins, one for each gene. The practical consequence is large: characters that came together from one grandparent can be separated and recombined, and the proportions of every combination follow from multiplying the proportions for single genes.

## Statement of the law

Consider an individual heterozygous for two genes, $AaBb$. By the [law of segregation](mendels-law-of-segregation.md), a gamete carries $A$ or $a$ with probability $\tfrac12$ each, and $B$ or $b$ with probability $\tfrac12$ each.

**Law of independent assortment.** For genes on different chromosomes, the allele a gamete receives for one gene is statistically independent of the allele it receives for the other:

$$P(AB)=P(A)\,P(B)=\tfrac12\cdot\tfrac12=\tfrac14 ,$$

and likewise $P(Ab)=P(aB)=P(ab)=\tfrac14$.

This adds something to segregation. Segregation fixes $P(A)=P(B)=\tfrac12$, but it would be equally satisfied if every gamete were $AB$ or $ab$, with none of the other two kinds. Independence is a separate statement, and it can fail while segregation holds.

Two of the four kinds repeat the combinations that the individual received from its own parents, and are called **parental**. The other two are **recombinant**. If the parents were $AABB$ and $aabb$, the parental gametes are $AB$ and $ab$; if they were $AAbb$ and $aaBB$, the parental gametes are $Ab$ and $aB$.

## The mechanism: pairs of chromosomes orient independently

In the first division of *meiosis* the homologous chromosomes line up in pairs across the middle of the cell, each pair with one member facing each pole. Which member faces which pole is random, and the orientation of one pair does not influence that of another. Follow two pairs, the first carrying $A/a$ and the second $B/b$, as in panel (a) of the figure:

1. In half of the cells, on average, $A$ and $B$ face the same pole. After both divisions such a cell gives two $AB$ and two $ab$ nuclei.
2. In the other half, $A$ faces the same pole as $b$. Such a cell gives two $Ab$ and two $aB$ nuclei.
3. Over many cells the four kinds are equally frequent.

One cell, in this simple picture without exchanges between homologous chromosomes, produces two kinds of nuclei and not four. The four equal proportions belong to the whole population of gametes.

![(a) Two pairs of homologous chromosomes, each already copied, in the two equally likely orientations; arrows point to the poles. The first orientation gives AB and ab nuclei, the second Ab and aB. (b) Gamete frequencies of an individual that received AB from one parent and ab from the other. White bars: independent genes, all at 0.25. Blue bars: genes with 17% recombinants, 0.415 for each parental kind and 0.085 for each recombinant kind.](../../../figures/genetics/classical-genetics/independent-assortment-and-linkage.svg)

With $n$ pairs of chromosomes there are $2^n$ combinations of whole chromosomes in the gametes. The pea has $n=7$, hence 128. Humans have $n=23$, hence $2^{23}=8\,388\,608$, before counting the exchange of segments within each pair. The independence of chromosome pairs was observed directly under the microscope by Eleanor Carothers, in grasshoppers.

## The dihybrid cross and the 9:3:3:1 ratio

In the pea, *Pisum sativum*, round seeds ($R$) are dominant over wrinkled ($r$) and yellow seeds ($Y$) over green ($y$). A **dihybrid cross** starts from true-breeding lines, for example $RRYY$ and $rryy$. All the $F_1$ are $RrYy$, round and yellow. Then the $F_1$ plants fertilise themselves.

One could draw a table of four kinds of egg cells by four kinds of pollen, with 16 cells of probability $\tfrac1{16}$. It is quicker to use independence. Each gene, taken alone, gives a monohybrid cross with $\tfrac34$ dominant and $\tfrac14$ recessive phenotypes. The genes are independent in the egg cell and in the pollen, and egg cell and pollen meet at random, so the phenotypes for the two characters are independent in the offspring too:

$$\begin{aligned}
P(\text{round, yellow})&=\tfrac34\cdot\tfrac34=\tfrac{9}{16},\\
P(\text{round, green})&=\tfrac34\cdot\tfrac14=\tfrac{3}{16},\\
P(\text{wrinkled, yellow})&=\tfrac14\cdot\tfrac34=\tfrac{3}{16},\\
P(\text{wrinkled, green})&=\tfrac14\cdot\tfrac14=\tfrac{1}{16}.
\end{aligned}$$

The sum is $\tfrac{16}{16}$. As a check, ignore colour: round seeds make up $\tfrac{9+3}{16}=\tfrac34$, the $3:1$ ratio of a single gene. Starting from $RRyy$ and $rrYY$ gives the same $F_1$ genotype, and for independent genes the same $F_2$.

## Worked example: counts, genotypes and three genes

**Counts.** Among 480 seeds of the $F_2$, the expected numbers are 270 round yellow, 90 round green, 90 wrinkled yellow and 30 wrinkled green. Round green and wrinkled yellow are combinations that neither original line had.

**Hidden genotypes.** How many of the 90 round green seeds will breed true? They are all $yy$, and must also be $RR$. The probability of $RRyy$ is $\tfrac14\cdot\tfrac14=\tfrac1{16}$, against $\tfrac3{16}$ for round green, so one third of them, about 30, are true-breeding. This is how crossing two varieties can yield a new stable one.

**Three genes.** Cross $AaBbCc$ with $AabbCc$, all three genes being independent. What fraction of the offspring shows the dominant phenotype for $A$, the recessive for $B$ and the dominant for $C$? Treat each gene by itself. The first and third are crosses between heterozygotes, giving $\tfrac34$ each; the second, $Bb\times bb$, is a test cross, giving $\tfrac12$. The answer is

$$\tfrac34\cdot\tfrac12\cdot\tfrac34=\tfrac{9}{32}\approx0.28 .$$

The full table would have $8\times4=32$ cells.

## Where the law stops: genes on the same chromosome

Chromosomes assort independently; genes do so if they ride on different chromosomes. Each chromosome carries many genes, and two that lie close together tend to enter the same gamete. They are **linked**. They are not bound for ever, because homologous chromosomes exchange segments in meiosis (*crossing over*).

Let $r$ be the fraction of recombinant gametes. For an individual that received $AB$ from one parent and $ab$ from the other,

$$P(AB)=P(ab)=\frac{1-r}{2},\qquad P(Ab)=P(aB)=\frac r2 .$$

For $r=\tfrac12$ all four are $\tfrac14$ and the law is recovered. For $r=0$ only parental gametes appear.

A cross with a double recessive, $aabb$, makes $r$ visible: that parent contributes only $ab$, so the phenotypes of the offspring appear in the same proportions as the gametes of the other parent. Independence predicts $1:1:1:1$. In the fruit fly *Drosophila melanogaster*, the genes for black body and vestigial wings gave Thomas Morgan about 17% recombinants instead of 50% (the heterozygous parent must be the female, since males of this species normally have no crossing over). With $r=0.17$, the four classes have frequencies 0.415, 0.415, 0.085 and 0.085, the blue bars in panel (b). Each gene alone still gives $0.415+0.085=\tfrac12$: segregation is intact, and independence has failed.

Being on the same chromosome does not always show. If two genes are far enough apart, exchanges between them are so frequent that $r$ comes close to $\tfrac12$, and they assort almost as if they were on different chromosomes. So a $9:3:3:1$ ratio does not prove that two genes are on different chromosomes.

## Common mistakes

- **"Independent assortment follows from segregation."** The fly example obeys one and not the other.
- **"Any departure from 9:3:3:1 means linkage."** The ratio also assumes complete dominance, equal survival of all classes, and one gene per character. Two genes that affect the same character can assort independently and still give ratios such as $12:3:1$, because classes of phenotype merge.
- **"Recombinant means crossing over."** For genes on different chromosomes, half of the gametes are recombinant with no exchange between them: the random orientation of the pairs is enough.
- **"The characters are independent, so the counts must fit exactly."** Expected numbers are averages. Deciding whether a departure is too large to be chance needs a statistical test.

## Connections

The page combines the [law of segregation](mendels-law-of-segregation.md) with the definition of independent events in the [probability axioms](../../probability-and-statistics/probability/probability-axioms.md). The comparison of real counts with $9:3:3:1$ is the subject of *Chi-squared test of genetic ratios*. *Gene interaction and epistasis* keeps independent assortment and changes the path from genotype to phenotype. *Linkage and recombination* studies $r$ and why it does not normally exceed $\tfrac12$, and *Genetic maps* turns it into distances. Adding up many independent genes of small effect leads to *polygenic traits*, with their continuous variation.
