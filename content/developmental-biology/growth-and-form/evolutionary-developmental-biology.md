---
id: developmental-biology/growth-and-form/evolutionary-developmental-biology
title: "Evolutionary developmental biology"
summary: "How changes in the switches of shared developmental genes make different bodies."
prerequisites: [developmental-biology/patterning-and-differentiation/hox-genes, evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [developmental-biology, evolution, evo-devo, enhancers, gene-regulation]
aliases: [biologia evolutiva dello sviluppo, evo-devo]
references:
  - title: "Whole-genome comparisons identify repeated regulatory changes underlying convergent appendage evolution in diverse fish lineages"
    author: "Heidi I. Chen, Yatish Turakhia, Gill Bejerano, David M. Kingsley"
    url: "https://doi.org/10.1101/2023.01.30.526059"
    license: "CC-BY-4.0"
    note: "Pitx1 and its pelvic enhancer PelA: repeated deletions in stickleback lakes, removal and rescue experiments, independent deletions in distant fishes."
  - title: "Seeking Sense in the Hox Gene Cluster"
    author: "Stephen J. Gaunt"
    url: "https://doi.org/10.3390/jdb10040048"
    license: "CC-BY-4.0"
    note: "Ubx borders and maxillipeds in 13 crustaceans, Hox6 and neck length, Hox10 and snake ribs, differing repression of limbs in arthropods, genome duplications."
  - title: "Functional Evolution of a cis-Regulatory Module"
    author: "Michael Z. Ludwig, Arnar Palsson, Elena Alekseeva, Casey M. Bergman, Janaki Nathan, Martin Kreitman"
    url: "https://doi.org/10.1371/journal.pbio.0030093"
    license: "CC-BY-4.0"
    note: "Stripe 2 enhancers of four Drosophila species: same expression pattern, diverged sequence; the D. erecta version fails to rescue D. melanogaster."
  - title: "Evolutionary developmental biology"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Evolutionary_developmental_biology"
    license: "CC-BY-SA-4.0"
    note: "Toolkit genes, pleiotropy and modular regulatory elements, Pax6 and deep homology, Distal-less, heterochrony, rejection of Haeckel's recapitulation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A fly, a fish and a human look so different that one might expect each to be built by its own set of genes. To a large extent they are not. The transcription factors and signals that lay out their bodies belong to the same families, inherited from common ancestors. **Evolutionary developmental biology**, or *evo-devo*, asks how animals with similar genes come to have different forms. Much of the answer lies in *where*, *when* and *how much* the shared genes are used.

## A shared toolkit

The genes that control development are a small fraction of the genome, often called the **toolkit**. Most encode transcription factors or parts of signalling pathways. [Hox genes](../patterning-and-differentiation/hox-genes.md) are the best-known example. *Distal-less* and its vertebrate relatives are another: they take part in the growth of legs in flies and of fins in fish, and in the eyespots on butterfly wings.

A striking case is *Pax6*. Flies and mice need it to form eyes, and it is active in the developing eyes of animals as distant from both as squid. The eye of a fly, with its many facets, and that of a mouse, with one lens, were not inherited as finished organs from a common ancestor. Yet both use related regulatory genes, probably because that ancestor already used them in simpler light-sensitive cells. Such a sharing of old genetic machinery by structures that are not themselves homologous as organs is called **deep homology**.

## Why change the switch and not the gene

A toolkit gene is typically used in several places. If a mutation damages its protein, all of them suffer. An effect of one gene on several characters is called **pleiotropy**, and it makes most changes to such proteins harmful.

The regulatory DNA is divided up differently. As for the stripes of *even-skipped* in the [fly embryo](../patterning-and-differentiation/drosophila-segmentation.md), separate **enhancers** often drive a gene in separate tissues. A mutation in one enhancer can alter expression in one tissue and leave the others as they were. Four kinds of change can result:

- **place**: the gene is expressed in a new region, or no longer in an old one;
- **time**: expression begins earlier, later or for longer; a shift in developmental timing is called *heterochrony*;
- **amount**: more or less product is made;
- **target**: another gene acquires or loses binding sites for the factor, and so enters or leaves its control.

None of these changes occurs because it would be useful. Mutations in enhancers arise like any others, and [natural selection](../../evolutionary-biology/mechanisms-of-evolution/natural-selection.md) or chance then changes their frequency.

## Shifting Hox borders

Many crustaceans have *maxillipeds*, front limbs of the thorax that handle food instead of serving for walking. Their number differs between species, from none to three pairs. In a comparison of 13 species, the first segments with strong expression of the Hox genes *Ubx* and *abd-A* lay further back in those with more maxillipeds. The kit of genes is alike; the border has moved.

Vertebrates show the same principle. The change from neck to rib-bearing vertebrae coincides with the front border of the Hox6 genes, which lies further back along the vertebral column in long-necked birds such as geese than in mice.

A change can also occur downstream. In mice, Hox10 proteins suppress ribs in the lumbar region. Snakes have ribs along most of the trunk although they have Hox10 genes: an enhancer of a target gene, *Myf5*, has changed so that the suppression no longer works.

## A case followed to the DNA: sticklebacks without a pelvis

The threespine stickleback (*Gasterosteus aculeatus*) lives in the sea and in fresh water. Marine fish have a pelvic girdle with spines. In several lakes formed when glaciers melted, within the last 20,000 years, populations have lost it independently.

The gene involved is *Pitx1*, which encodes a transcription factor needed for hind appendages and also used elsewhere, for example in the pituitary gland. The evidence was assembled in steps:

1. Crosses between fish with and without a pelvis traced much of the difference to the region of *Pitx1*.
2. The causal change was found outside the coding sequence. Fish from pelvis-less populations lack a stretch of DNA upstream of the gene, the enhancer PelA. The deletions differ in length and in their end points, which shows that several arose separately.
3. Deleting PelA experimentally in fish with a pelvis reduces the pelvis.
4. Giving fish without a pelvis a copy of *Pitx1* driven by PelA restores pelvic structures.

Steps 3 and 4 test cause in both directions. A correlation between a deletion and a missing structure would not be enough.

The same enhancer has been lost independently in other fishes with reduced pelvic fins, such as pufferfishes and pipefishes. In the laboratory, their remaining sequences drive expression more weakly than those of relatives with complete fins. Their lineages separated from that of sticklebacks over 100 million years ago.

## Worked example: two ways to lose a structure

Suppose that in some lake losing the pelvis raises the number of offspring by a fraction $s = 0.02$. An allele with the enhancer deleted has only this effect, so its relative fitness is

$$
w_\text{enh} = 1 + s = 1.02 .
$$

An allele with a damaged protein also loses the pelvis, but it harms other tissues, at a cost $c = 0.10$:

$$
w_\text{cod} = (1+s)(1-c) = 1.02 \times 0.90 = 0.918 .
$$

For simplicity, let each individual carry one copy of the gene. If the mutant has frequency $p$ and the original allele has fitness 1, then after one generation the ratio $p/(1-p)$ is multiplied by $w$. After $n$ generations

$$
\frac{p_n}{1-p_n} = \frac{p_0}{1-p_0}\,w^n
\quad\Rightarrow\quad
n = \frac{1}{\ln w}\,\ln\!\left[\frac{p_n\,(1-p_0)}{(1-p_n)\,p_0}\right].
$$

Start from $p_0 = 0.001$. The enhancer allele reaches a frequency of 0.99 when the odds have grown from $1/999$ to $99$, a factor of $98{,}901$:

$$
n = \frac{\ln 98{,}901}{\ln 1.02} = \frac{11.50}{0.0198} \approx 581 .
$$

If a generation lasted two years, this would be about 1,160 years, well within the age of the lakes. The coding allele instead declines, by a factor of a hundred in 54 generations.

![Top: a gene with three enhancers. Deleting the pelvic enhancer removes the protein from the pelvis only; damaging the coding sequence removes working protein from the pelvis, jaw and pituitary. Bottom: computed frequencies on a logarithmic scale, from 0.001. The enhancer allele spreads almost to 1, the coding allele (dashed) disappears.](../../../figures/developmental-biology/growth-and-form/enhancer-loss-and-pleiotropy.svg)

**Check.** When does the coding route succeed? It needs $(1+s)(1-c) > 1$, that is

$$
c < \frac{s}{1+s} = \frac{0.02}{1.02} = 0.0196 .
$$

If the side effects are absent ($c=0$), the two alleles fare equally well. The advantage of the switch is therefore not a law. It depends on how much else the protein does, and genes with a single use can readily change in their coding sequence. The values of $s$ and $c$ are illustrative, and the calculation ignores dominance and chance; a new mutation present in one copy is usually lost by [genetic drift](../../evolutionary-biology/population-genetics/genetic-drift.md) even when it is favourable.

## Same pattern, different sequence

Regulatory DNA can also change without changing the body. The enhancers for the second *even-skipped* stripe in four species of *Drosophila* have gained and lost binding sites, and yet each drives a stripe in the same place. The version from *D. erecta*, however, is too weak to replace that of *D. melanogaster*. The parts of a network evolve together, and conserved form does not imply unchanged machinery.

## Common mistakes and limits

- **"Embryos replay their evolutionary history."** Ernst Haeckel's claim that development passes through adult ancestral forms has been rejected. Embryos of related species can resemble each other, but they are not a series of ancestors.
- **"Only enhancers matter."** Proteins evolve too. *Ubx*, *abd-A* and *Abd-B* all suppress abdominal limbs in flies, but none does so in the crustacean *Parhyale*. Gene duplication supplies new genes, as with the four Hox clusters of vertebrates. The relative weight of regulatory and coding changes is debated.
- **"The same gene means the same organ."** Shared use of *Pax6* or *Distal-less* does not by itself make two organs homologous.
- **Loss is easier to study than gain.** Destroying an enhancer takes one deletion. How new structures and new enhancers arise is less well known.
- Expression that correlates with form suggests a cause but does not prove it. Experiments like steps 3 and 4 are available for few species.

## Connections

The page joins the logic of [Hox genes](../patterning-and-differentiation/hox-genes.md) to that of [natural selection](../../evolutionary-biology/mechanisms-of-evolution/natural-selection.md): development determines which variants a mutation can produce, and selection and drift determine which of them spread. The repeated loss of the pelvis is a case of [convergent evolution](../../evolutionary-biology/speciation-and-phylogeny/convergent-evolution.md) through the same piece of DNA. *Limb development* examines the change from fins to limbs with the same tools.
