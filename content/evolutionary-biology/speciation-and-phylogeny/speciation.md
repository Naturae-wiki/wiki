---
id: evolutionary-biology/speciation-and-phylogeny/speciation
title: "Speciation"
summary: "How one species becomes two, with and without geographic separation, hybrid zones, and speciation by polyploidy in plants."
prerequisites: [evolutionary-biology/speciation-and-phylogeny/reproductive-isolation, evolutionary-biology/population-genetics/gene-flow-and-population-structure, genetics/mutation-and-repair/aneuploidy-and-polyploidy]
tags: [speciation, allopatry, sympatry, hybrid-zones, polyploidy, gene-flow]
aliases: ["Speciazione", "Speciazione allopatrica e simpatrica", "Zona ibrida"]
references:
  - title: "Biology 2e, Formation of New Species"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66520/index.cnxml
    license: CC-BY-4.0
    note: "Allopatric (dispersal, vicariance) and sympatric speciation, spotted owls, Lake Apoyeque cichlids, auto- and allopolyploidy."
  - title: "Biology 2e, Reconnection and Speciation Rates"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66521/index.cnxml
    license: CC-BY-4.0
    note: "Outcomes of a hybrid zone: reinforcement, fusion, stability; gradual and punctuated change."
  - title: "Hybrid zone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hybrid_zone
    license: CC-BY-SA-4.0
    note: "Primary and secondary contact, tension zones, width of order sigma/sqrt(s), semipermeable zones, zones lasting up to 100,000 years. The factor sqrt(8) was derived and simulated."
  - title: "Cytonuclear Coordination Is Not Immediate upon Allopolyploid Formation in Tragopogon miscellus (Asteraceae) Allopolyploids"
    author: "Tina Sehrish, V. Vaughan Symonds, Douglas E. Soltis, Pamela S. Soltis, Jennifer A. Tate"
    url: https://doi.org/10.1371/journal.pone.0144339
    license: CC-BY-4.0
    note: "Parents, place, date and repeated origin of the two Tragopogon allotetraploids (introduction)."
  - title: "Multispecies Outcomes of Sympatric Speciation after Admixture with the Source Population in Two Radiations of Nicaraguan Crater Lake Cichlids"
    author: "Andreas F. Kautt, Gonzalo Machado-Schiaffino, Axel Meyer"
    url: https://doi.org/10.1371/journal.pgen.1006157
    license: CC-BY-4.0
    note: "Sympatric speciation: possible in theory, few accepted cases, continuing debate; how hard it is to exclude an earlier separation or a second colonisation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

**Speciation** is the splitting of one species into two. Under the biological species concept this means that [reproductive isolation](reproductive-isolation.md) evolves between parts of what was a single interbreeding population. Picture a rope slowly dividing into two strands. Selection, drift and mutation pull the strands apart, while [gene flow](../population-genetics/gene-flow-and-population-structure.md) keeps twisting them together again. The main question about any case is therefore: what weakened gene flow for long enough?

## Geography as a scale of gene flow

Let $m$ be the migration rate between two diverging populations, the fraction of gene copies in one that come from the other in each generation. The classical modes of speciation are regions on this scale.

- **Allopatric:** the populations are separated in space and $m \approx 0$.
- **Parapatric:** they are neighbours, and exchange genes along a common border.
- **Sympatric:** they live in the same place. Any individual could reach any other, so at the start nothing in the geography limits exchange.

The names describe positions along a continuum, and one pair of species may pass through several of them in its history.

## Speciation with separation

A range can be divided in two ways. In **vicariance** a barrier forms across it: a river changes course, a sea strait opens, a forest retreats to separate mountains. In **dispersal** a few individuals reach a new place, such as an island, and found a population there. What counts as a barrier depends on the organism. A valley that stops a snail may mean nothing to a hawk.

Once $m$ is practically zero, the steps are simple:

1. Different mutations arise on the two sides.
2. Selection favours different variants where environments differ, and may fix different variants even where they are alike. Drift changes allele frequencies too, most strongly in small populations.
3. Some of these changes happen to affect mating, fertilisation or the health of hybrids. Isolation appears as a by-product.
4. If the two meet again, the barriers are put to the test.

No selection *for* isolation is needed. The northern and the Mexican spotted owl, which live apart in North America and differ genetically and in appearance, illustrate a middle stage: they are classed as subspecies. Separation is a favourable condition and does not guarantee the outcome. If the barrier disappears early, the populations may simply merge.

## Speciation without separation

With gene flow, divergence has two obstacles. The first is swamping: a locally favoured allele persists only if selection on it is stronger than the inflow of the alternative, roughly $s > m$. The second is recombination. Suppose that some fish in a lake do best on large prey and others on small prey, with intermediates doing badly. This disruptive selection cannot split the population while mating is random, because every generation makes new intermediates. Mating must become **assortative**, like with like, and the genes for mating must stay associated with those for feeding, although recombination breaks the association up.

The difficulty is smaller when one trait does both jobs. If fish feed at different depths and mate where they feed, or insects mate on the plant they eat, a change of diet is also a change of partners.

Cichlid fishes in crater lakes are among the best-studied candidates. In Lake Apoyeque, Nicaragua, two forms with different shape and diet live together in a small basin, apparently derived from one recent colonisation, and may be at an early stage of splitting. To show that a pair arose in sympatry one must exclude an earlier period of separation or a second colonisation, which is hard. How common this mode is, apart from polyploidy, remains debated.

## When the two meet again: hybrid zones

A **hybrid zone** is a region where two diverged populations meet and produce hybrids. Many are thought to be **secondary contacts** between populations that had been separated. What follows depends on the hybrids:

- if they do about as well as the parents, the two may **fuse**;
- if they do poorly, selection may strengthen mating barriers (**reinforcement**);
- the zone may also stay **stable** for a long time.

The third case needs explaining. If hybrids are unfit, why does the zone not vanish? Because dispersal keeps bringing parents into it. A zone held by this balance is a **tension zone**, and its width can be calculated.

Let $p(x)$ be the frequency of allele $A_1$ at position $x$, and let the heterozygote $A_1A_2$ have fitness $1-s$, both homozygotes $1$. With $q = 1-p$ and mean fitness $1-2spq \approx 1$ for small $s$, selection changes $p$ in one generation by

$$
\Delta p \approx p(1-sq) - p(1-2spq) = s\,pq\,(2p-1).
$$

It pushes $p$ up where $A_1$ is already common and down where it is rare, so it steepens the transition. If $\sigma^2$ is the variance of the distance between birthplaces of parent and offspring along $x$, dispersal acts like diffusion and adds $\frac{\sigma^2}{2}\frac{\dd^2 p}{\dd x^2}$, which flattens it. In a steady state the two cancel:

$$
\frac{\sigma^2}{2}\frac{\dd^2 p}{\dd x^2} + s\,pq\,(2p-1) = 0 .
$$

Try the S-shaped curve $p = 1/(1+e^{-kx})$. It has $\frac{\dd p}{\dd x} = k\,pq$ and $\frac{\dd^2 p}{\dd x^2} = k^2 pq\,(1-2p)$. Substituting, the factor $pq(1-2p)$ cancels and leaves $\sigma^2k^2/2 = s$, so $k = \sqrt{2s}/\sigma$. The slope is greatest at the centre, where $pq = 1/4$. Defining the width $w$ as the inverse of this slope,

$$
w = \frac{4}{k} = \sqrt{\frac{8\sigma^2}{s}} .
$$

Since $\sigma$ is a distance and $s$ a pure number, $w$ is a distance, as it should be.

**Example.** For $\sigma = 0.5\unit{km}$ and $s = 0.1$, $w = \sqrt{8\times0.25/0.1} = 4.5\unit{km}$. With $s = 0.01$ it is $14\unit{km}$. Ten times weaker selection makes the zone only $\sqrt{10} \approx 3.2$ times wider.

**Check.** For $s \to 0$ the width has no finite limit: without selection the cline spreads for ever. After $t$ generations its width is $\sigma\sqrt{2\pi t}$, or $40\unit{km}$ after 1000 generations here. A zone $4.5\unit{km}$ wide would need less than 13 generations of free mixing. If the contact is known to be thousands of generations old, something must be holding the zone narrow. A generation-by-generation simulation gave $4.3$ and $14.1\unit{km}$ for the two values of $s$, close to the formula, which assumes weak selection.

![Left: three clines across a contact zone for dispersal of 0.5 km per generation. The solid curve, with s = 0.1, is steep, the dashed one, with s = 0.01, is broader, and the dotted one, without selection 1000 generations after contact, is much flatter. Right: seed output of tetraploids relative to diploids against their frequency. Both curves lie below 1 until tetraploids are half of the population; with half of the seeds selfed the penalty for being rare is smaller.](../../../figures/evolutionary-biology/speciation-and-phylogeny/hybrid-zone-clines-and-minority-tetraploids.svg)

Genes differ in how they cross such a zone. Those that lower the fitness of hybrids are stopped, while neutral ones not linked to them can pass. The boundary is semipermeable, and two species may stay distinct while exchanging part of their genomes.

## Polyploidy: a new species in a few generations

In plants, a [doubling of the chromosome sets](../../genetics/mutation-and-repair/aneuploidy-and-polyploidy.md) can isolate a lineage almost at once. Take two invented species with $2n = 12$ and $2n = 14$. Their hybrid has $6 + 7 = 13$ chromosomes, which do not pair properly, and is nearly sterile. After doubling, the plant has $26$: every chromosome has a partner, and gametes carry $13$. Crossed back to the first parent it gives $13 + 6 = 19$, again an unbalanced set. The **allotetraploid** is fertile with its own kind and largely isolated from both parents, without any geographic barrier.

A real case is recent. In the early 1900s three European goatsbeards, *Tragopogon dubius*, *T. pratensis* and *T. porrifolius*, had been brought to the Palouse region in the north-west of the United States. Hybrids between *T. dubius* and each of the other two, with doubled chromosomes, gave rise within decades to two new species, *T. miscellus* and *T. mirus*. Both arose more than once.

The first tetraploid has a problem: whom can it mate with? Let tetraploids be a fraction $x$ of the plants. Every plant fertilises a fraction $a$ of its ovules itself, and the rest receive pollen at random; pollen of the wrong ploidy gives no useful seed. The successful fractions are

$$
W_4 = a + (1-a)\,x, \qquad W_2 = a + (1-a)(1-x).
$$

With $a = 0$ and $x = 0.01$, $W_4/W_2 = 0.01/0.99 \approx 0.01$: the rare type is almost shut out. With $a = 0.5$ the ratio is $0.505/0.995 = 0.51$. A new tetraploid is therefore helped by selfing, vegetative spread, long life or a habitat of its own. If its seed number is larger by a factor $f$, it can increase from very low frequency when $fa > 1$ in this model.

## Common mistakes and limits

- **"A mountain range makes two species."** It separates populations. Speciation is the evolution of inherited barriers.
- **"Hybrids prove that speciation has not happened."** Many accepted species hybridise along a border for very long periods.
- **"New species always form slowly."** Polyploidy takes a few generations; other routes commonly take many thousands or more, and rates vary greatly among groups.
- **"The population splits in order to use two foods."** There is no aim. Intermediates leave fewer descendants, and in some conditions mating patterns change as a result.
- **Reading $s$ from one width.** The formula holds for one gene at equilibrium. In real zones many genes act together, and a zone may also follow a change of habitat.

## Connections

The page joins the barriers of [reproductive isolation](reproductive-isolation.md) to the balance of migration, drift and selection in [gene flow and population structure](../population-genetics/gene-flow-and-population-structure.md). *Adaptive radiation* treats many splits in quick succession, *phylogenetic trees* draws each split as a node, and the *latitudinal diversity gradient* asks whether speciation is faster in the tropics.
