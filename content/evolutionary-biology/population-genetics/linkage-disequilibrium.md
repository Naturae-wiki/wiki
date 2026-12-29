---
id: evolutionary-biology/population-genetics/linkage-disequilibrium
title: "Linkage disequilibrium"
summary: "Alleles at different loci that occur together more often than chance, how recombination breaks the association, and selective sweeps."
prerequisites: [evolutionary-biology/population-genetics/hardy-weinberg-equilibrium, genetics/classical-genetics/linkage-and-recombination]
tags: [population-genetics, linkage-disequilibrium, recombination, haplotypes, selective-sweep]
aliases: ["linkage disequilibrium", "disequilibrio di associazione", "disequilibrio gametico"]
references:
  - title: "Linkage disequilibrium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Linkage_disequilibrium"
    license: "CC-BY-SA-4.0"
    note: "Definition of D, normalised D', r² as squared correlation, decay by a factor 1 − c per generation, causes other than linkage."
  - title: "Association of the Lactase Persistence Haplotype Block With Disease Risk in Populations of European Descent"
    author: "Shannon E. K. Joslin, Blythe P. Durbin-Johnson, Monica Britton, Matthew L. Settles, Ian Korf, Danielle G. Lemay"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7658388/"
    license: "CC-BY-4.0"
    note: "Block of 1.89 Mb with r² > 0.2 in 407 people, allele frequency near one half, at least nine genes, positive selection and hitchhiking."
  - title: "Chapter 11: Genome-Wide Association Studies"
    author: "William S. Bush, Jason H. Moore"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3531285/"
    license: "CC-BY-4.0"
    note: "Phase is inferred from genotypes, tag variants, shorter stretches of association in populations of African descent."
  - title: "Biology 2e, Mapping Genomes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66512/index.cnxml"
    license: "CC-BY-4.0"
    note: "Some parts of a genome are recombination hotspots, while others rarely recombine."
  - title: "Centimorgan"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Centimorgan"
    license: "CC-BY-SA-4.0"
    note: "About one centimorgan per million base pairs on average in humans, varying along the genome and between the sexes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A new mutation does not arise in the abstract. It appears on one particular chromosome, next to whatever alleles that chromosome already carries, and its first descendants inherit the whole neighbourhood. For a while, anyone who carries the mutation carries the neighbours too. Then crossing over, generation after generation, exchanges the surroundings, and the association fades from the outside in. **Linkage disequilibrium** is the statistical trace of this history: alleles at different loci found together more often, or less often, than their frequencies predict. The picture to keep in mind is a card stuck to its neighbours in a new pack, and a slow shuffle that separates them.

## Measuring the association

Take two loci with alleles $A, a$ and $B, b$. A gamete carries one allele of each, and the combination is called a **haplotype**. Let $p_A$ and $p_B$ be the allele frequencies and $p_{AB}$ the frequency of the haplotype $AB$. If the alleles were combined at random, $p_{AB}$ would be $p_Ap_B$. The **coefficient of linkage disequilibrium** is the difference:

$$
D = p_{AB} - p_A\,p_B .
$$

It is a pure number, and $D = 0$ is called *linkage equilibrium*. The rows and columns of the table must still add up to the allele frequencies, so one number describes all four haplotypes:

$$
p_{AB} = p_Ap_B + D,\quad p_{Ab} = p_Ap_b - D,\quad p_{aB} = p_ap_B - D,\quad p_{ab} = p_ap_b + D .
$$

The sign depends only on which alleles are named $A$ and $B$. The size of $D$ is limited, because no frequency can be negative, and the limit changes with the allele frequencies. Two rescaled measures are therefore used:

- $D' = D/D_\text{max}$, where $D_\text{max}$ is the largest value of the same sign that the allele frequencies permit: the smaller of $p_Ap_b$ and $p_ap_B$ if $D > 0$, the smaller of $p_Ap_B$ and $p_ap_b$ if $D < 0$. If $|D'| = 1$, at least one of the four haplotypes is missing.
- $r^2 = \dfrac{D^2}{p_Ap_a\,p_Bp_b}$, the squared correlation between the two loci when each allele is coded 0 or 1. It equals 1 only if two haplotypes exist, so that one locus predicts the other perfectly.

They answer different questions. A mutation of frequency 0.01 that has never been separated from an allele of frequency 0.3 has $D' = 1$ but $r^2 = 0.024$: it is always found with that allele, yet knowing the common allele says little about the rare one.

## How recombination removes it

Let $c$ be the recombination fraction between the loci. (The page on [linkage](../../genetics/classical-genetics/linkage-and-recombination.md) writes it $r$, a letter taken here by the correlation.) Assume random mating, a very large population, and no selection, mutation or migration. Pick a gamete of the next generation.

1. With probability $1 - c$ it has not recombined between the loci. It is then a copy of a haplotype of the previous generation, and is $AB$ with probability $p_{AB}$.
2. With probability $c$ it has recombined. Its two alleles come from the two different gametes that formed the parent. Under random mating these were independent draws, so the gamete is $AB$ with probability $p_Ap_B$.

Hence

$$
p_{AB}' = (1-c)\,p_{AB} + c\,p_Ap_B .
$$

Allele frequencies do not change. Subtracting $p_Ap_B$ from both sides gives

$$
p_{AB}' - p_Ap_B = (1-c)\,(p_{AB} - p_Ap_B) \quad\Longrightarrow\quad D_t = (1-c)^t D_0 ,
$$

where $t$ counts generations. The association halves in $\ln 2/[-\ln(1-c)]$ generations, about $0.69/c$ for small $c$: 69 generations for $c = 0.01$, 693 for $c = 0.001$.

**Limiting cases.** With $c = 0$ nothing decays. With $c = \tfrac12$, loci on different chromosomes, $D$ halves each generation but does not vanish at once. This is a contrast with [Hardy–Weinberg proportions](hardy-weinberg-equilibrium.md), which one round of random mating restores at a single locus: a double heterozygote is needed to break up a haplotype, and half of its gametes still repeat the old combinations.

![Left: fraction of the initial association D that remains over 100 generations. Unlinked loci (c = 0.5) lose it almost at once, while loci with c = 0.001 keep 90% of it. Right: model of variation left after a favoured allele has swept through a population, against distance from it. Both valleys reach zero at the selected site; the one for s = 0.05 (solid) is five times wider than the one for s = 0.01 (dashed).](../../../figures/evolutionary-biology/population-genetics/decay-and-sweep-valley.svg)

## Worked example

In an invented sample of 200 chromosomes the counts are 92 $AB$, 28 $Ab$, 18 $aB$ and 62 $ab$. Then $p_A = 120/200 = 0.60$, $p_B = 110/200 = 0.55$ and $p_{AB} = 0.46$, so

$$
D = 0.46 - 0.60 \times 0.55 = 0.13 .
$$

The limit is the smaller of $0.60 \times 0.45 = 0.27$ and $0.40 \times 0.55 = 0.22$, so the normalised value is $0.13/0.22 = 0.59$. The squared correlation is

$$
r^2 = \frac{0.13^2}{0.60 \times 0.40 \times 0.55 \times 0.45} = 0.285 .
$$

For $n$ chromosomes the chi-squared statistic of the two-by-two table is $\chi^2 = nr^2 = 56.9$, with one degree of freedom, far above the 5% threshold of 3.84. Chance in sampling is a very poor explanation of the association.

If $c = 0.01$, ten generations of random mating reduce $D$ to $0.13 \times 0.99^{10} = 0.118$. After 69 generations $D$ is halved and $r^2$, which contains its square, has fallen to a quarter, 0.071.

## What creates it

Recombination only removes the association. Several processes produce it.

- **Mutation**, as described above: a new allele starts on a single haplotype.
- **Drift.** In a small population, or one that passed through a bottleneck, some haplotypes become common by chance. Human populations of African descent have on average shorter stretches of association than those of European or East Asian descent, whose ancestors went through founding events.
- **Mixture.** Pool two equally large populations, each in equilibrium, with $(p_A, p_B) = (0.9, 0.8)$ and $(0.2, 0.3)$. The mixture has $p_A = p_B = 0.55$ and $p_{AB} = (0.72 + 0.06)/2 = 0.39$, so $D = 0.0875$. In general equal mixing gives $D = \tfrac14\,\Delta p_A\,\Delta p_B$, the product of the differences between the populations, even for loci on different chromosomes.
- **Selection**, either because certain combinations of alleles survive better, or because one favoured allele drags its neighbours along.

## Selective sweeps

The last case deserves a closer look. Let $B$ be a favoured allele that arose once, on one chromosome, and let each copy have an advantage $s$ per generation. As $B$ rises to fixation, alleles near it rise too, whatever their own effect: this is **hitchhiking**, and the resulting loss of variation around the site is a **selective sweep**.

How far does it reach? Follow a line of descent of $B$ and ask whether a neighbouring site, at recombination fraction $c$, is ever swapped for that of a chromosome without $B$. When $B$ has frequency $x$, this happens with probability $c(1-x)$ per generation. The frequency grows as $\dd x/\dd t = s\,x(1-x)$, so the total rate over the sweep, from the initial frequency $p_0$ to 1, is

$$
\int c(1-x)\,\dd t = \int_{p_0}^{1} \frac{c(1-x)}{s\,x(1-x)}\,\dd x = \frac cs \ln\frac{1}{p_0} .
$$

The probability of having escaped is $\varphi = 1 - e^{-(c/s)\ln(1/p_0)} = 1 - p_0^{\,c/s}$. Two chromosomes sampled after the sweep differ at the neighbouring site only if at least one escaped, and heterozygosity there falls to a fraction $1 - (1-\varphi)^2$ of its former value.

Take $s = 0.05$ and $p_0 = 10^{-4}$. Half of the variation is lost where $p_0^{\,2c/s} = \tfrac12$, that is at $c = 0.0019$. With one centimorgan per million base pairs, a rough average for the human genome, this is about 190 000 base pairs on each side. What counts is the ratio $c/s$: strong selection finishes before recombination can act, and leaves a wide valley.

**Comparison with an observation.** In people of European descent, an allele that keeps lactase active in adults has spread under strong recent selection. In a sample of 407 people it had a frequency near one half, and variants associated with it at $r^2 > 0.2$ spanned 1.89 million base pairs, with at least nine genes. This is a *partial* sweep, since the other allele is still common. A frequent allele on such a long shared haplotype is hard to explain without selection, because an allele that drifts to high frequency usually takes long enough for recombination to shorten its haplotype.

## Common mistakes and limits

- **"Linkage disequilibrium means linkage."** Linkage is a property of positions on chromosomes; disequilibrium is a property of a population. Mixture produces the second without the first, and closely linked loci can have $D = 0$.
- **"It falls smoothly with distance."** Only on average. Crossovers cluster in hotspots, so blocks of strong association alternate with sharp breaks, and each pair of loci has its own history.
- **"$D' = 1$ means that one variant can stand in for the other."** That requires $r^2$ near 1.
- **Counting haplotypes from genotypes.** A double heterozygote may be $AB/ab$ or $Ab/aB$, and ordinary genotyping does not tell which. Haplotype frequencies are usually estimated statistically.
- **Limits of the sweep model.** It assumes one original copy and deterministic growth. If selection acts on an allele already present on many haplotypes, the valley is shallower, and bottlenecks can imitate one.

## Connections

This page extends the idea of independence in [Hardy–Weinberg equilibrium](hardy-weinberg-equilibrium.md) from two alleles at one locus to alleles at two loci, and turns the [recombination fraction](../../genetics/classical-genetics/linkage-and-recombination.md) into a rate of decay. *Genome-wide association studies* depend on it twice: a genotyped marker can reveal a nearby causal variant that was not genotyped, and for the same reason the marker found is often not the cause. The association produced by mixture is one of the traps discussed there.
