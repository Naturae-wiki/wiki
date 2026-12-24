---
id: cell-biology/cell-division/meiosis
title: "Meiosis"
summary: "Two divisions after one replication that halve the chromosome number, pair and recombine homologues, and shuffle them between gametes."
prerequisites: [cell-biology/cell-division/mitosis]
tags: [meiosis, homologous-chromosomes, crossing-over, chiasma, ploidy, nondisjunction]
aliases: ["Meiosi", "Divisione meiotica", "Divisione riduzionale"]
references:
  - title: "Biology 2e, The Process of Meiosis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66483/index.cnxml"
    license: "CC-BY-4.0"
    note: "Stages of both divisions, synapsis, chiasmata, orientation of the pairs, count of assortments for 23 pairs, comparison with mitosis."
  - title: "Biology 2e, Chromosomal Basis of Inherited Disorders"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66494/index.cnxml"
    license: "CC-BY-4.0"
    note: "Products of nondisjunction in the first and in the second division."
  - title: "Meiosis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Meiosis"
    license: "CC-BY-SA-4.0"
    note: "Spo11 breaks and the share that become crossovers, 42 and 27 human recombination events, shugoshin, substages of prophase I, oocyte arrest."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
When two cells fuse at fertilisation, their chromosome sets add up. If nothing compensated, the number of chromosomes would double in every generation. **Meiosis** is the compensation: a cell with two sets of chromosomes copies its DNA once, then divides twice, and each product receives a single set.

Halving a number is easy to describe and hard to do well. Each product needs one complete set, not just any half. The cell manages this by first matching the chromosomes in pairs and then pulling the partners apart. The matching involves cutting and rejoining DNA, so the chromosomes that come out are patchworks of those that went in. The picture to keep in mind is *pair, exchange, separate the partners, then separate the copies*.

## Counting chromosomes and DNA

A diploid cell has two versions of each chromosome, one inherited from each parent. The two are **homologous chromosomes**, or homologues: they carry the same genes in the same order, but often different alleles. The number of chromosomes in one set is $n$, so a diploid cell has $2n$. In humans $n = 23$.

Homologues must not be confused with **sister chromatids**, the two copies of one chromosome made by replication, which stay joined and count as a single chromosome until they separate. DNA is counted separately, in units of $C$, the content of one unreplicated set.

| Stage | Chromosomes per cell | DNA per cell |
|---|---|---|
| before replication | $2n$ | $2C$ |
| after replication | $2n$ | $4C$ |
| after meiosis I | $n$ | $2C$ |
| after meiosis II | $n$ | $1C$ |

The first division halves both columns, the second only the DNA. The number of chromosome sets is halved by the first division, called **reductional**. The second division halves the DNA again but leaves $n$ unchanged, because each two-chromatid chromosome becomes one chromosome in each daughter.

![A cell with 2n = 4 followed through meiosis, with one crossover in each pair. In metaphase I each homologue faces one pole (arrows); here the maternal long chromosome and the paternal short one happen to face up. Meiosis I separates homologues, so the chromosome number falls from 4 to 2; meiosis II separates sister chromatids, so only the DNA content falls. All four products differ.](../../../figures/cell-biology/cell-division/meiosis-chromosomes-through-two-divisions.svg)

## Prophase I: pairing and exchange

The S phase before meiosis replicates the DNA, and rings of the protein cohesin hold the sister chromatids together, as before mitosis. What follows has no counterpart in an ordinary mitosis. Prophase I is usually the longest stage, and it is divided by the appearance of the chromosomes.

1. **Leptotene.** The chromosomes condense into thin threads. In most organisms studied, the enzyme Spo11 deliberately cuts both strands of the DNA at many sites, some hundreds per cell in a mouse.
2. **Zygotene.** Broken ends search for a matching sequence and find it on the homologue. This helps the partners to align, and a protein lattice, the **synaptonemal complex**, begins to zip them together. The close pairing is called **synapsis**.
3. **Pachytene.** Synapsis is complete, and the breaks are repaired using a chromatid of the homologue as a template. A minority of the repairs, roughly 5 to 30 per cent in the species compared, end as **crossovers**: two non-sister chromatids have exchanged everything beyond the break.
4. **Diplotene.** The lattice comes apart and the homologues move away from each other, except where a crossover links them. Each visible link is a **chiasma**.
5. **Diakinesis.** The chromosomes condense further and the spindle begins to form.

A linked pair of homologues is a **bivalent**, or tetrad, since it contains four chromatids. What holds it together is not the crossover alone. Beyond the exchange point, a chromatid that starts on one homologue continues as a piece of the other, and there it is still held by cohesin to its former sister. Crossover and cohesin together make the link.

## The two divisions

In **metaphase I**, the bivalents, not single chromosomes, lie at the equator of the spindle. The two sister kinetochores of each homologue act as one unit and are held by [microtubules](../trafficking-and-cytoskeleton/microtubules.md) from the same pole, while the partner is held from the opposite pole. The poles pull, the chiasmata resist, and the resulting tension stabilises the correct attachment.

In **anaphase I**, cohesin is cut along the chromosome arms. The chiasmata lose their hold and whole homologues travel to opposite poles. Cohesin around the centromeres survives, because a protein called shugoshin protects it there. Sister chromatids therefore stay together.

A short pause may follow, but no DNA is replicated. In **meiosis II**, sister kinetochores face opposite poles, the protection of the centromeres is gone, the remaining cohesin is cut, and the sister chromatids separate. The result is four haploid nuclei, usually in four cells.

The number of functional gametes can be smaller. In female mammals the divisions are very unequal: one cell keeps nearly all the cytoplasm and becomes the egg, and the others are small polar bodies.

## How many different gametes?

Two processes make the products differ. The first is **independent assortment**. Which homologue faces which pole is, to a good approximation, settled at random and separately for each bivalent. With two outcomes for each of $n$ pairs, the number of combinations of centromeres is

$$
N = 2^n .
$$

In maize, *Zea mays*, with $n = 10$, this gives $2^{10} = 1024$. In a human it gives $2^{23} = 8\,388\,608$. The chance that a human gamete receives the centromeres of only maternal chromosomes is $1/2^{23}$, about 1 in 8.4 million. For one couple, the number of combinations in a zygote is $2^{23} \times 2^{23} = 2^{46} \approx 7.0 \times 10^{13}$.

The second process is **crossing over**, which mixes alleles within each chromosome. A human egg carries on average about 42 crossovers and a sperm about 27. Each crossover cuts one more boundary into the 23 chromosomes, so an egg inherits its genome in about $23 + 42 = 65$ blocks, alternately from one grandparent and the other, and a sperm in about $23 + 27 = 50$. Since the boundaries can fall at a huge number of places, $2^n$ greatly underestimates the possible variety.

**Check against the need for chiasmata.** A crossover involves two of the four chromatids, so a given product carries it with probability $1/2$. If gametes carry 42 and 27 crossovers, the parent cells had about 84 and 54. Shared among 23 bivalents, that is about 3.7 and 2.3 each. Both averages are above one, as they must be if every bivalent is to be held by at least one chiasma.

## When separation fails

Suppose a pair of homologues forms no crossover. In most species nothing then holds the partners together, and each may go to either pole. If they move at random, they end up at the same pole half of the time. The failure of chromosomes to separate is **nondisjunction**, and its result depends on when it happens:

- **in meiosis I**, both homologues go to one cell: two products have $n + 1$ chromosomes and two have $n - 1$;
- **in meiosis II**, the sister chromatids of one chromosome stay together in one cell: one product has $n + 1$, one has $n - 1$, and the other two are normal.

After fertilisation by a normal gamete, the zygote has three copies of a chromosome or one. The medical side is described in [chromosomal disorders](../../pathology/genetic-and-developmental-disease/chromosomal-disorders.md). In humans the risk rises with the age of the mother. Human oocytes enter prophase I before birth and stay arrested there until shortly before ovulation, so the cohesin that maintains the bivalents may have to last for decades. Its gradual loss is one leading explanation, probably not the whole one.

## Common mistakes and limits

- **"The cells are still diploid after meiosis I, because each has $2C$ of DNA."** Ploidy counts sets of chromosomes, not DNA. There is one set, with each chromosome in two chromatids.
- **"Meiosis I separates the two alleles of every gene."** It separates the homologous centromeres. A gene beyond a single crossover has both alleles in each daughter of meiosis I, and they separate in meiosis II.
- **"Sister chromatids are identical in meiosis II."** They were before the exchange. After it, they usually differ beyond the crossover points.
- **"Meiosis makes gametes."** In animals it does so directly. In plants it makes spores, which grow by mitosis into a haploid generation that later produces the gametes.
- **"Crossing over is indispensable."** Exceptions exist: males of the fruit fly *Drosophila melanogaster* separate their homologues without it, by another way of holding them together.

The account above assumes a diploid cell. Cells with four sets can also undergo meiosis, giving products with two.

## Connections

Meiosis reuses the spindle, the cohesin and the kinetochores of [mitosis](mitosis.md), and follows an S phase of the [cell cycle](cell-cycle.md); the centromeres it depends on are described in [chromosomes and chromatin](chromosomes-and-chromatin.md). The separation of homologues is the physical basis of *Mendel's law of segregation*, and the random orientation of bivalents that of his *law of independent assortment*. Crossovers explain *linkage and recombination*. Errors in separation lead to *aneuploidy and polyploidy*. *Gametogenesis* follows how eggs and sperm are built, and *the evolution of sex* asks why so costly a way of reproducing is widespread.
