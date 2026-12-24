---
id: genetics/classical-genetics/extranuclear-inheritance
title: "Extranuclear inheritance"
summary: "Traits carried by the DNA of mitochondria and chloroplasts, inherited mostly from one parent, and the sorting of mixed populations of organelles."
prerequisites: [cell-biology/organelles-and-compartments/mitochondria, cell-biology/organelles-and-compartments/chloroplasts-and-plastids, genetics/classical-genetics/mendels-law-of-segregation]
tags: [genetics, mitochondrial-dna, chloroplast-dna, maternal-inheritance, heteroplasmy, vegetative-segregation]
aliases: ["Eredità extranucleare", "Eredità citoplasmatica", "Eredità extracromosomica"]
references:
  - title: "Inheritance of chloroplast and mitochondrial genomes in cucumber revealed by four reciprocal F1 hybrid combinations"
    author: "Hyun-Seung Park, Won Kyung Lee, Sang-Choon Lee, Hyun Oh Lee, Ho Jun Joh, Jee Young Park, Sunggil Kim, Kihwan Song, Tae-Jin Yang"
    url: "https://doi.org/10.1038/s41598-021-81988-w"
    license: "CC-BY-4.0"
    note: "Reciprocal crosses in cucumber: plastids from the mother, mitochondria from the father; conifers, alfalfa, evening primroses and wild banana."
  - title: "Natural and Artificial Mechanisms of Mitochondrial Genome Elimination"
    author: "Elvira G. Zakirova, Vladimir V. Muzyka, Ilya O. Mazunin, Konstantin E. Orishchenko"
    url: "https://doi.org/10.3390/life11020076"
    license: "CC-BY-4.0"
    note: "Heteroplasmy, thresholds of 60 to 90%, bottleneck from about 100,000 to 200 copies, its debated mechanism, removal of paternal mtDNA."
  - title: "Organelle Genome Inheritance in Deparia Ferns (Athyriaceae, Aspleniineae, Polypodiales)"
    author: "Li-Yaung Kuo, Te-Yen Tang, Fay-Wei Li, Huei-Jiun Su, Wen-Liang Chiou, Yao-Moan Huang, Chun-Neng Wang"
    url: "https://doi.org/10.3389/fpls.2018.00486"
    license: "CC-BY-4.0"
    note: "Survey of inheritance modes in land plants: about 20% of flowering plant genera with putatively biparental plastids; paternal cases in conifers."
  - title: "Extranuclear inheritance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Extranuclear_inheritance"
    license: "CC-BY-SA-4.0"
    note: "Vegetative segregation, the poky mutant of Neurospora and its maternal inheritance, biparental mitochondria in budding yeast."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most genes of a plant, an animal or a fungus sit on chromosomes in the nucleus, and the two parents contribute to them almost equally. A few genes do not. [Mitochondria](../../cell-biology/organelles-and-compartments/mitochondria.md) and [chloroplasts](../../cell-biology/organelles-and-compartments/chloroplasts-and-plastids.md) have small genomes of their own, and these travel with the cytoplasm. In many species the egg supplies nearly all the cytoplasm of the zygote, so the offspring get these genes from the mother.

This is **extranuclear inheritance**, also called cytoplasmic inheritance. It differs from Mendel's scheme in two ways. The organelle genes come mostly from one parent, and a cell holds not two copies of them but tens to many thousands, shared out at division with no spindle to count them. The picture to keep in mind is a bag of mixed beads that is doubled and split by hand, again and again.

## Why Mendel's ratios fail

[Mendel's law of segregation](mendels-law-of-segregation.md) rests on a precise machine. A diploid cell has two alleles of a gene, and meiosis sends one to each gamete, giving each allele a probability of $1/2$. Organelle DNA has no such mechanism:

- it is replicated many times in some molecules and not at all in others, without strict coordination with the cell cycle;
- its copies are divided between daughter cells more or less at random;
- at fertilisation, one parent's copies are usually left out, diluted or destroyed.

If all the copies in a cell are alike, the cell is **homoplasmic**. If two or more versions coexist, it is **heteroplasmic**. Heteroplasmy is not the same as heterozygosity: a heterozygote has the two alleles in the ratio 1:1, while a heteroplasmic cell can have any share $h$ of the mutant version between 0 and 1, and the share can change during life.

## The test: reciprocal crosses

The classical sign of extranuclear inheritance is a difference between **reciprocal crosses**, in which the same two lines are crossed twice with the sexes swapped. For an autosomal nuclear gene the two crosses normally give the same offspring. For a maternally transmitted organelle gene, each cross gives offspring like its own mother.

The slow-growing *poky* mutant of the mould *Neurospora crassa* is an example. When the mutant is the maternal parent, the progeny are *poky*; when it is the paternal parent, they are normal. The defect was later traced to a small deletion in the mitochondrial DNA.

A difference between reciprocal crosses is not proof by itself, because two other causes can produce it:

- **Sex linkage.** Sons and daughters then differ in a regular way, which an organelle gene does not predict.
- **Maternal effect.** The egg is stocked with products of the mother's *nuclear* genes. Her genotype decides the phenotype of her offspring, but the genes themselves segregate, and the pattern breaks up in later generations.

Repeated backcrossing separates the cases. Take a female of line X, cross her with a male of line Y, and cross the daughters with Y males again and again. The first generation has $1/2$ of its nuclear genes from X, and each backcross halves this on average. After six backcrosses the share is

$$
\left(\tfrac12\right)^{7} = \tfrac{1}{128} \approx 0.8\% .
$$

If the X trait still passes undiminished from mother to offspring, a nuclear cause is very unlikely: the nucleus is almost entirely Y and only the cytoplasm is X.

## Mostly the mother, but not always

Maternal transmission is common, not universal. In mammals the sperm brings some mitochondria into the egg, but they are marked and destroyed, at least in large part by the cell's own digestive system. Rare reports of paternal mitochondrial DNA in humans exist and are debated, since copies of mitochondrial genes inserted in the nucleus can imitate it.

Plants are more varied. In about a fifth of the genera of flowering plants the plastids may come from both parents, as in alfalfa and evening primroses. Most conifers studied so far inherit plastids from the father. The two organelles can even take opposite routes: in reciprocal crosses of cucumber, *Cucumis sativus*, each hybrid had the chloroplast DNA of its mother and the mitochondrial DNA of its father. In budding yeast, *Saccharomyces cerevisiae*, the two mating cells are of similar size and both contribute mitochondria.

## Sorting of mixed populations

Suppose a cell has $N$ organelle genomes, a share $h$ of them mutant. In the simplest model it copies each once, making $2N$, and one daughter receives $N$ of these drawn at random. The average share in the daughters is still $h$, because the draw favours neither type. But individual daughters differ. Drawing $N$ objects from $2N$ without replacement gives a variance of the share

$$
V_1 = \frac{h(1-h)}{N}\cdot\frac{2N-N}{2N-1} = \frac{h(1-h)}{2N-1}.
$$

To follow many divisions, look at $h(1-h)$, which measures how mixed a cell is. Since the mean of $h^2$ equals the mean squared plus the variance, the mean of $h(1-h)$ after one division is $h(1-h)-V_1$, that is $h(1-h)$ times $1-\frac{1}{2N-1}$. Each further division multiplies it by the same factor. After $g$ divisions, starting from $h_0$, the variance between cell lines is therefore

$$
V_g = h_0(1-h_0)\left[1-\left(1-\frac{1}{2N-1}\right)^{g}\right].
$$

**Check.** For $g=1$ this returns $V_1$. For $g\to\infty$ the bracket tends to 1 and $V_g \to h_0(1-h_0)$, the variance when a fraction $h_0$ of the lines is purely mutant and the rest purely normal. A line that has become pure cannot turn back without a new mutation. This random drift towards purity is **vegetative segregation**.

![Random sorting computed for cells that start half mutant. Left, with N = 20 copies: the shares spread out, and the lines pile up at 0 and 1, where they stay. Right: the fraction of pure lines rises faster when there are fewer copies; half of the lines are pure after 18 divisions for N = 10, 40 for N = 20 and 105, just beyond the axis, for N = 50.](../../../figures/genetics/classical-genetics/sorting-of-organelle-dna.svg)

The process can be seen by eye. In many variegated plants, the zygote inherited both normal plastids and plastids that cannot make chlorophyll. As the shoot grows, some cell lines become purely green and others purely white, and leaves show patches. In a plant with maternal inheritance, such as the four o'clock, *Mirabilis jalapa*, the seeds of a green branch give green seedlings and those of a white branch give white ones, which soon die, whatever pollen is used. Seeds of a variegated branch give green, white and variegated seedlings, in no fixed ratio.

## The bottleneck between mother and child

In mammals a fertilised egg has of the order of 100,000 copies of mitochondrial DNA, while an early germ cell has only about 200. Such a **bottleneck** makes the share of a mutation jump between generations.

Take a mother with $h = 0.30$ and treat the bottleneck as a single random draw of $N_\text{b}$ units. The standard deviation among her eggs is $\sqrt{h(1-h)/N_\text{b}}$:

- with $N_\text{b} = 200$ it is $\sqrt{0.21/200} = 0.032$, so about 95% of eggs lie between 0.24 and 0.36;
- with $N_\text{b} = 20$ it is $\sqrt{0.21/20} = 0.10$, and the range widens to about 0.10 to 0.50.

This matters because many mitochondrial mutations disturb a cell only when the mutant share passes a **threshold**, often somewhere between 60% and 90%, which depends on the mutation and the tissue. In the draw of 20 units, about 0.5% of eggs reach 60%; in the draw of 200, practically none do. Siblings can thus differ widely, although all receive their mitochondria from the same mother. How the narrowing arises is debated: fewer molecules, molecules inherited in clusters, or replication of only a few of them could each reduce the effective number.

## Common mistakes and limits

- **"A mitochondrial disease is always inherited from the mother."** Most mitochondrial proteins are encoded in the nucleus, and mutations in those genes follow Mendel's rules.
- **"Only daughters inherit it."** A mother passes her mitochondrial DNA to children of either sex. The difference comes one generation later: her daughters can pass it on, while in humans her sons hardly ever do.
- **"Maternal inheritance and maternal effect are the same."** In the first the gene is in the cytoplasm; in the second it is in the mother's nucleus.
- **The model is neutral.** It ignores selection against, or in favour of, one type, uneven replication, and clustering of copies. A mean share that changes steadily between parent and offspring is a sign that one of these is at work.

## Connections

The random draws here are close relatives of the [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), and the sequence of cell divisions is a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) with two absorbing states. The same mathematics, applied to alleles in a population instead of organelles in a cell, is *genetic drift*. *Pedigree analysis* uses the maternal pattern to recognise mitochondrial traits, and *sex chromosomes and sex linkage* explains the other common reason why reciprocal crosses differ. Because the DNA of mitochondria usually follows a single line of descent with little mixing, it is also a convenient marker of ancestry.
