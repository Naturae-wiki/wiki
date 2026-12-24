---
id: evolutionary-biology/speciation-and-phylogeny/species-concepts
title: "Species concepts"
summary: "What biologists mean by a species: biological, morphological and phylogenetic definitions, and the cases each handles badly."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/evidence-for-evolution]
tags: [species, taxonomy, speciation, phylogeny, evolution]
aliases: ["Concetto di specie", "Concetto biologico di specie", "Definizioni di specie"]
references:
  - title: "Biology 2e, Formation of New Species"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66520/index.cnxml
    license: CC-BY-4.0
    note: "Biological definition and its restriction to sexual organisms, hybrids between similar species, dogs and eagles as cases where looks mislead."
  - title: "Species concept"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Species_concept
    license: CC-BY-SA-4.0
    note: "Mayr 1942, phylogenetic, evolutionary and ecological concepts, count of concepts, 48% figure, ring species, crows, bramble microspecies, 16S threshold."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A species name looks like a plain fact: this bird is a hooded crow, that one is a carrion crow. Yet asking what makes them two species, and not two varieties of one, has no single agreed answer. The reason lies in evolution itself. If living things descend from common ancestors, as the [evidence for evolution](../mechanisms-of-evolution/evidence-for-evolution.md) shows, then most species began as populations of an earlier species, and the separation usually took many generations. A definition has to draw a line across a gradual process.

The picture to keep in mind is a river that divides into two channels. Far upstream there is clearly one river, far downstream clearly two. In between there are sandbars and side streams, and the place where "one" becomes "two" depends on what you decide to measure.

## Two questions hidden in one word

It helps to separate two questions.

- **What is a species?** A widely shared answer is that it is a lineage: a set of populations, connected through time by descent, that evolves separately from other such sets.
- **How do we recognise one?** Here the answers differ: by failure to interbreed, by a gap in form, by a shared ancestry visible in DNA.

Much of the disagreement concerns the second question. Lists of species concepts run to more than twenty entries, but three families cover most practical use.

## The biological concept: who breeds with whom

In the form given by Ernst Mayr in 1942, a species is a group of natural populations whose members actually or potentially interbreed, and which is reproductively isolated from other such groups.

Each part carries weight. *Populations* means that the test is not applied to single individuals: a sterile animal still belongs to its species. *Natural* excludes matings that happen only in captivity. *Potentially* covers populations of the same species that never meet because of distance. *Isolated* means that genes do not pass freely, and this gives the concept its strength: it names a cause. Interbreeding keeps mixing the variants of a population, so its members change together; without that exchange, two groups can change independently.

It has four weak points.

1. **Asexual organisms.** Where offspring come from one parent without mating, there is no interbreeding to test. Bacteria do exchange DNA, but in fragments and sometimes between distant relatives, which is not what the definition describes.
2. **Fossils.** Nobody can observe the matings of extinct animals.
3. **Populations that never meet.** Whether they could "potentially" interbreed in nature is often a guess.
4. **Partial isolation.** Many recognised species produce some fertile hybrids. Carrion and hooded crows interbreed where their ranges touch, yet are commonly listed as two species. Isolation comes in degrees, and the definition does not say how much is enough.

A striking form of the last problem is the **ring species**: neighbouring populations interbreed all the way round an obstacle, but the two ends, where they meet, do not. Neighbours pass the test and the ends fail it, so the relation "belongs to the same species as" cannot be carried along the chain. Clean cases are rare.

## The morphological concept: gaps in form

Under the morphological concept, a species is a set of individuals that resemble one another and are separated from other sets by a gap in form: number of petals, shape of a tooth, pattern of a shell. It works on dead specimens, fossils and asexual organisms, and most named species were first described in this way.

What counts is the gap, not the amount of difference. Dog breeds differ greatly in size and shape, but most of them can interbreed and they are placed together. The opposite error is as common. **Cryptic species** look almost identical to us but do not exchange genes, often because they recognise each other by sound or scent. Males and females, or larvae and adults, can also be mistaken for separate species. The concept therefore needs a judgement about which characters matter.

## The phylogenetic concept: branches of a tree

Phylogenetic concepts define species by descent. There are two main versions.

- **Diagnosable:** the smallest group of populations sharing a unique combination of character states, that is, one that can be told apart from every other by inherited features.
- **Monophyletic:** the smallest group worth naming that contains an ancestor and all its descendants, supported by features that arose in that ancestor.

Neither asks about mating, so both apply to asexual lineages and to populations that never meet. The cost is resolution without a natural stopping point: with enough DNA, even neighbouring villages of mice may be distinguishable. In surveys compared with one another, those using a phylogenetic concept recognised about 48% more species than those using other concepts, with smaller populations and ranges. The organisms were the same; the ruler had changed.

There are further proposals. The *ecological* concept looks at the niche a group occupies, the *evolutionary* concept at whether a lineage keeps its own identity through time.

## Worked example: one split, three verdicts

Suppose a population divides into two, with no exchange afterwards, each with $N = 10\,000$ breeding adults and a generation of $2$ years. When does DNA show two separate branches?

Not immediately. Both populations inherit a mixture of the old gene copies, so for a while a copy in one may be more closely related to a copy in the other than to its neighbours. Trace $k$ copies of a gene back within one population. Each pair has probability $1/(2N)$ per generation of coming from the same parental copy, and there are $k(k-1)/2$ pairs, so the average wait until some pair merges is

$$
t_k = \frac{2N}{k(k-1)/2} = \frac{4N}{k(k-1)}\ \text{generations.}
$$

Adding the waits from $k = n$ down to $k = 2$, and using $\frac{1}{k(k-1)} = \frac{1}{k-1} - \frac{1}{k}$, gives a mean time back to one ancestor

$$
\bar t = 4N\left(1 - \frac{1}{n}\right).
$$

For $n = 10$ copies, $\bar t = 36\,000$ generations. We count a gene as "passing" when the ten copies sampled in each population go back to a single ancestor that lived after the split. The full distribution of the waits gives the probability of this, drawn below. Mitochondrial DNA, in species where it passes only through mothers and in a single version, has about a quarter as many transmitted copies when the sexes breed in equal numbers, so it runs four times faster.

![Three curves of probability against time since separation, in units of 2N generations. Mitochondrial DNA reaches one half at 0.53, one nuclear gene at 2.11 and twenty nuclear genes all together at 4.96. The strips below translate this into verdicts: at time 1 the same two populations are two species by mitochondrial DNA and one species by either nuclear criterion.](../../../figures/evolutionary-biology/speciation-and-phylogeny/species-criteria-over-time.svg)

One unit on the axis is $2N = 20\,000$ generations, or $40\,000$ years. The probability reaches one half at

| Criterion | Units of $2N$ generations | Years |
|---|---|---|
| mitochondrial DNA | $0.53$ | $21\,000$ |
| one nuclear gene | $2.11$ | $84\,000$ |
| twenty independent nuclear genes, all | $4.96$ | $198\,000$ |

A biologist sampling these populations $40\,000$ years after the split could well report two species from mitochondrial DNA and one from nuclear genes. Meanwhile the biological concept could say one species, if they would still interbreed freely on meeting, and the morphological concept could say either, depending on whether selection had changed their appearance.

**Check.** At time zero every curve is at zero, as it must be: populations separated a moment ago have no history of their own. At very long times all three approach one and the verdicts agree. Disagreement is confined to the middle, just where the river picture puts it. Doubling $N$ doubles every time in years, because larger populations keep old variation longer.

The model assumes constant size, no exchange and no selection on the genes. Even a little gene flow can delay the pattern or prevent it.

## Common mistakes and limits

- **"Different species can never have fertile offspring."** Many can. The biological concept asks whether groups stay distinct in nature, not whether a hybrid is possible.
- **"Since the line is blurred, species are not real."** Day and night differ although dusk has no sharp edge. Many species living side by side are clearly separate; the doubtful cases are mostly recent splits, separated populations and lineages with unusual reproduction.
- **"One percentage of DNA difference settles it."** For bacteria a similarity of about $98.7\%$ in one ribosomal RNA gene has been used as a screening value, but such a number describes a habit of classification, not a law.
- **Counting without stating the concept.** Brambles, many of which set seed without fertilisation, can be counted as a few variable species or as hundreds of microspecies.

In practice, taxonomists combine evidence from form, DNA, behaviour and geography, and trust a boundary more when independent lines agree.

## Connections

This page builds on the [evidence for evolution](../mechanisms-of-evolution/evidence-for-evolution.md), which supplies common descent. *Reproductive isolation* examines the barriers on which the biological concept rests, and *speciation* follows how they arise as one species becomes two. *Phylogenetic trees* makes monophyly precise, and *coalescent theory* develops the backward tracing used in the example. The special difficulties of prokaryotes appear in [microbial diversity and classification](../../microbiology/bacteria/microbial-diversity-and-classification.md).
