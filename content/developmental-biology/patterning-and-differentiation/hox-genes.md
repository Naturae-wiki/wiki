---
id: developmental-biology/patterning-and-differentiation/hox-genes
title: "Hox genes"
summary: "Genes in ordered clusters that give each part of the body axis its identity, shared by flies, mice and humans."
prerequisites: [developmental-biology/patterning-and-differentiation/drosophila-segmentation]
tags: [developmental-biology, hox-genes, homeobox, body-axis, homeosis, evolution]
aliases: [geni Hox, geni omeotici, omeobox]
references:
  - title: "Seeking Sense in the Hox Gene Cluster"
    author: "Stephen J. Gaunt"
    url: "https://doi.org/10.3390/jdb10040048"
    license: "CC-BY-4.0"
    note: "Homologous clusters, collinearity and its exceptions, Polycomb and Trithorax, posterior prevalence, mouse borders and Hox4, Hox10 and Hox11 knockouts, genome duplications."
  - title: "Hox gene"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hox_gene"
    license: "CC-BY-SA-4.0"
    note: "Fly complexes, 180-base-pair homeobox, TAAT core, Exd and Hth, 39 human genes and their chromosomes, over 200 homeobox genes, Antp and Ubx mutants."
  - title: "Biology 2e, Features of the Animal Kingdom"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66577/index.cnxml"
    license: "CC-BY-4.0"
    note: "Hox genes encode transcription factors; gene order follows the body axis; extra wings or legs on the head in mutants; none in sponges and comb jellies."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

There are fruit flies with a pair of legs on the head where the antennae should be. The legs are well formed; they are only in the wrong place. A change in one gene is enough. This tells us that the instruction "make a leg" is separate from the instruction "this is a thoracic segment". The second kind of instruction is the work of the **Hox genes**. They do not build structures themselves: they give each region of the body axis an identity, on which many other genes act.

## Homeotic mutations: the right organ in the wrong place

A mutation that changes one body part into the likeness of another is called **homeotic**. Two in *Drosophila melanogaster* are classic.

- ***Antennapedia*** (*Antp*). The gene is normally active in the thorax. In certain dominant mutants, often because a piece of chromosome has been inverted, it falls under the control of foreign regulatory DNA and is also expressed in the head. Legs grow there in place of antennae.
- ***Ultrabithorax*** (*Ubx*). Flies have wings on the second thoracic segment and, on the third, a pair of small balancing organs, the halteres. When *Ubx* function is lost from the third segment, that segment develops like the second. The result is a fly with four wings.

The two cases illustrate opposite errors. A Hox gene active where it should be silent can impose its identity on the region, above all when it is active too near the head. A Hox gene missing where it should act leaves the region to the genes that remain, and commonly the region then resembles one *nearer the head*.

## What the genes encode

Every Hox gene contains a **homeobox**, a stretch of 180 base pairs that encodes the **homeodomain**. Since three bases specify one amino acid, the homeodomain has $180/3 = 60$ amino acids. It folds into a compact unit that binds DNA. Hox proteins are transcription factors: they raise or lower the activity of many target genes.

There is a puzzle here. Hox proteins mostly recognise short sequences around the core TAAT, and these are common. In random DNA with equal base frequencies, a given four-base word starts at any position with probability $(1/4)^4 = 1/256$. TAAT can lie on either strand, so in $10{,}000$ base pairs we expect about

$$
10{,}000 \times \frac{2}{256} \approx 78
$$

sites. Such a motif alone cannot single out a few target genes. A specific site ten bases long would occur by chance only once in about $4^{10}/2 \approx 524{,}000$ base pairs. Part of the answer is cooperation: together with partner proteins, called Extradenticle and Homothorax in flies, Hox proteins recognise longer composite sites. Partners present in the cell and accessible DNA also help to explain how similar proteins have different effects.

## Order on the chromosome, order along the body

*Drosophila* has eight Hox genes on one chromosome, in two groups: the Antennapedia complex (*lab, pb, Dfd, Scr, Antp*) and the Bithorax complex (*Ubx, abd-A, Abd-B*). Edward Lewis, studying mutants of the second group, noticed that the order of the genes matches the order of the body regions that they affect. This correspondence is **spatial collinearity**.

Mice and humans have the same family of genes, arranged in the same order, in four clusters named A to D. By comparing sequences, vertebrate genes are assigned to 13 groups. The number 1 is at the end expressed closest to the head. Humans have 39 Hox genes, since no cluster has kept all 13.

![Hox genes of the fly aligned with the four human clusters. The box colour and the column show related genes: groups 1 to 3, 4 and 5, 6 to 8, and 9 to 13. The fly genes Antp, Ubx and abd-A correspond to groups 6 to 8 taken together, not one to one. Abd-B corresponds to all of groups 9 to 13.](../../../figures/developmental-biology/patterning-and-differentiation/hox-clusters-fly-and-human.svg)

The likeness between animals whose lines separated more than half a billion years ago is explained by descent. Their last common ancestor already had a cluster, probably of at least seven genes, produced by repeated duplication of neighbouring genes. Early vertebrates then underwent two duplications of the whole genome, which made four clusters from one.

## How a region gets its code

1. **Setting up.** In the fly, gap and pair-rule proteins of the [segmentation cascade](drosophila-segmentation.md) switch each Hox gene on in a certain stretch of parasegments. In vertebrates the genes are activated in sequence as the body lengthens at its rear end, those of group 1 first.
2. **Overlap.** Each gene is typically active from a sharp anterior border backwards over a long stretch. Going towards the tail, more and more genes of the cluster become available.
3. **Reading.** Where several Hox genes are active, the more posterior one usually dominates. This is **posterior prevalence**. Some regions, however, need two genes together.
4. **Remembering.** Gap proteins vanish after a few hours. Proteins of the Polycomb group then keep the silent Hox genes in closed chromatin, and those of the Trithorax group keep the others open, through cell divisions.

Nesting limits the number of addresses. Eight genes that could be switched on independently would give $2^8 = 256$ combinations. Eight nested domains, each beginning further back than the last, give at most nine: no gene, the first, the first two, and so on. Animals obtain finer distinctions from different levels of expression and from domains that end or vary within a segment.

## Worked example: the vertebrae of a mouse

A mouse normally has 7 cervical vertebrae (neck), 13 thoracic (with ribs), 6 lumbar and 4 sacral, although the lumbar number varies between strains. Three transitions coincide with the anterior borders of Hox groups: group 6 at the first thoracic vertebra, number $7+1 = 8$; group 10 at the first lumbar, number $7+13+1 = 21$; group 11 at the first sacral, number $7+13+6+1 = 27$.

Now apply one rule: *the most posterior group present decides the type*. Then remove a group.

- **Without group 10**, vertebrae 21 to 26 have group 6 as their most posterior group. The rule predicts ribs on them: $13 + 6 = 19$ thoracic vertebrae and no lumbar ones.
- **Without group 11**, vertebrae 27 to 30 are left with group 10. The rule predicts $6+4 = 10$ lumbar vertebrae and no sacral ones.

![Bars at the top show where Hox groups 6, 10 and 11 are active along the mouse spine. Below, vertebral types predicted by the rule that the most posterior group decides. Without group 10 the six lumbar vertebrae gain ribs; without group 11 the four sacral vertebrae become lumbar.](../../../figures/developmental-biology/patterning-and-differentiation/hox-code-mouse-vertebrae.svg)

## Check against real mice

Mice lacking all the genes of group 10 have been bred. Ribs do grow in the lumbar region, as predicted. They also appear on the sacral vertebrae, which the rule had left unchanged. Mice without group 11 have lumbar-type vertebrae in place of sacral ones, and in the first part of the tail as well. The rule therefore gives the right direction of change, towards a more anterior type, but underestimates its extent. Groups 10 and 11 do not act as fully separate switches.

A second result concerns redundancy. To see the full effect one must remove *every* gene of the group, both copies in each of the clusters: six gene copies for group 10. If a single functional copy is left, the defect is much milder. Genes of the same group in different clusters can partly replace each other, a trace of their origin by duplication.

## Common mistakes and limits

- **"Homeobox gene" and "Hox gene" are not synonyms.** Humans have more than 200 homeobox genes, of which 39 are Hox genes.
- **"Hox genes make the segments."** In flies, segments are made by the segmentation genes. Hox mutants usually have the normal number of segments with altered identities.
- **"There is a gene for each organ."** The same Hox gene acts in several tissues, and vertebrates use Hox genes again in limbs.
- **Collinearity has exceptions.** The fly cluster is split, and its gene *Dfd* is turned round. In the small marine animal *Oikiopleura* the cluster has broken up altogether, yet expression still follows the ancestral order. Why clusters are so often kept is still debated.
- **Not every animal has them.** No Hox genes are known in sponges and comb jellies.
- **More genes do not mean a better animal.** Most invertebrates have diversified greatly with one set.

## Connections

The page builds on [segmentation in Drosophila](drosophila-segmentation.md), which supplies the units and the first positional signals. *Limb development* shows Hox genes at work along a second axis, from shoulder to fingers. *Evolutionary developmental biology* asks how shifts in Hox expression, and changes in the DNA that responds to Hox proteins, have contributed to the variety of animal bodies.
