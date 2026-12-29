---
id: genetics/genes-and-genomes/transposable-elements
title: "Transposable elements"
summary: "DNA sequences that move or copy themselves within a genome, how they do it, and what they have done to genomes."
prerequisites: [genetics/genes-and-genomes/genome-size-and-composition]
tags: [genetics, transposons, retrotransposons, genome-evolution, mutation]
aliases: [elementi trasponibili, trasposoni, elementi genetici mobili]
references:
  - title: "Ten things you should know about transposable elements"
    author: "Guillaume Bourque et al."
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6240941/"
    license: "CC-BY-4.0"
    note: "Classes and mechanisms, L1 copies and active elements, birth rates of new insertions, maize and Drosophila figures, drift, silencing, rearrangements, Rag1/Rag2, syncytins. Genome Biology 2018."
  - title: "Transposable element"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transposable_element"
    license: "CC-BY-SA-4.0"
    note: "McClintock's work and dates, Ac and Ds, staggered cut, jumps in S phase, 26 new insertions in 437 births and rates by family, L1 insertion in the factor VIII gene, resistance genes."
  - title: "Biology 2e, Perspectives on the Phylogenetic Tree"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66532/index.cnxml"
    license: "CC-BY-4.0"
    note: "Transfer of transposons between rice and millet as an example of horizontal gene transfer."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most genes stay at the same place on a chromosome for a very long time. Some stretches of DNA do not. They carry, or borrow, the enzymes that cut them out or copy them and insert them somewhere else. These **transposable elements** (TEs) spread because they multiply inside genomes, not because they help the organism that carries them. At least 45% of the human genome consists of recognisable copies, nearly all of them now unable to move.

## Discovery in maize

In the winter of 1944–1945 Barbara McClintock grew maize plants whose chromosomes changed in unusual ways, and found that certain controlling elements changed position. She published the finding in 1950. One of her elements, *Dissociation* (*Ds*), moved only if another, *Activator* (*Ac*), was present in the same plant. When an element inserts in a gene for kernel pigment, the gene stops working. If the element leaves the gene in some cells of the growing kernel, their descendants make pigment again and form coloured spots on a pale background. A spotted kernel is thus a record of transposition in body cells.

The idea that genes could move met little response at first. It was accepted widely after mobile DNA was found in bacteria and other organisms, and McClintock received the Nobel Prize in 1983.

*Ac* and *Ds* also illustrate a general distinction. An **autonomous** element encodes the enzymes for its own movement. A **non-autonomous** one has lost them, or never had them, but keeps the sequences that such enzymes recognise. It moves when a related autonomous element supplies the enzyme.

## Two ways to move

Eukaryotic TEs are divided into two classes by the molecule that carries the information to the new site.

![(a) A DNA transposon is cut out by transposase and joined to another site; the gap at the donor site is repaired by the cell. (b) A retrotransposon is transcribed, and its RNA is copied into DNA at another site, so the old copy stays and the number rises by one. (c) A staggered cut in the target leaves single strands, five bases long here, beside the inserted element. When they are filled in, the target sequence stands on both sides.](../../../figures/genetics/genes-and-genomes/cut-and-paste-and-copy-and-paste.svg)

**Class 2: DNA transposons.** Most have short inverted repeats at their ends and one gene, for a **transposase**. The steps are:

1. transposase binds the two ends and brings them together;
2. it cuts the DNA at both ends and frees the element;
3. it cuts the target and joins the element to it.

This is *cut and paste*. A minority, such as the *Helitrons*, replicate through a circular DNA intermediate instead.

Cut and paste seems unable to raise the number of copies, yet it can. During DNA replication, an element may jump from a region already replicated to one not yet replicated, and is then copied again there. In addition, the cell can repair the gap at the donor site by copying the sister chromatid, which still contains the element.

**Class 1: retrotransposons.** The element is transcribed into RNA, and a **reverse transcriptase** makes DNA from this RNA. The original is never removed, so each event adds a copy: *copy and paste*. There are two main groups.

- **LTR retrotransposons** have long terminal repeats and resemble retroviruses. The DNA copy is made first, then an integrase inserts it. *Endogenous retroviruses*, remains of viruses that infected germ cells, belong here.
- **Non-LTR retrotransposons** include LINEs and SINEs. A protein of the LINE nicks the target DNA, and reverse transcription starts from the free end of the cut strand, directly on the chromosome. The process often stops early, so most LINE copies lack their beginning and are dead on arrival. SINEs such as Alu are short, encode no protein, and use the enzymes of LINEs.

## The footprint of an insertion

Most of these enzymes cut the two strands of the target a few bases apart. Suppose the target contains the five base pairs CTGAA, and the cut leaves them as a single strand on each side: one strand stays with the left part, the complementary one with the right part, as in part (c) of the figure. The element is joined to the ends, and the cell fills in the missing strands by complementary pairing. The five base pairs, present once before, are now present twice, once on each side of the element.

This **target-site duplication** is not part of the element. Its length depends on the enzyme: two base pairs in the *Tc1/mariner* group, eight in the group of *Ac* (Muñoz-López and García-Pérez, *Current Genomics*, 2010). It lets us recognise old insertions in a sequenced genome. When a DNA transposon leaves, some of the duplicated bases usually remain, so even an excision can leave a small mutation behind.

## Worked example: new insertions in humans

In humans the active elements are the LINE called L1 and those that use its enzymes, chiefly Alu. One estimate gives a new Alu insertion in one birth out of 21, and a new L1 insertion in one out of 95. Adding them,

$$u=\frac1{21}+\frac1{95}\approx0.058,$$

about one new insertion in every 17 births. An independent study of families found 26 new insertions in 437 births, or one in $16.8$. The totals agree, but the shares do not: the study puts Alu at one birth in 40, and L1 and a third family, SVA, at one in 63 each. The rate of a single family is therefore known only roughly.

*How often does this damage a gene?* Protein-coding sequence is about $1\%$ of the genome. If insertions fell at random, the probability of one in coding sequence would be about $0.058\times0.01\approx6\times10^{-4}$ per birth, or about six in ten thousand. This is an order of magnitude only, because insertion sites are not random. Such cases are known: insertions of L1 in the gene for clotting factor VIII cause haemophilia A.

*How fast could L1 spread?* The genome contains some $500\,000$ copies of L1, but each person carries only about $100$ that can still move. The rate for each active element is therefore about

$$\frac{1/95}{100}\approx1\times10^{-4}$$

new copies per generation, or $1.6\times10^{-4}$ with the rate of one in 63. Take the first value. If every new copy were active and none were ever lost, the number of active elements would double in $\ln2/10^{-4}\approx7000$ generations. In fact most new copies are truncated and active ones are disabled by mutation. The active population is small and is continually renewed, while its inactive remains accumulate.

## Why genomes are not overrun

An element faces two opposing demands: too little activity and it dies out by mutation, too much and it harms the host on which it depends. Three processes limit its spread.

- **Selection** removes insertions that break important genes. New L1 insertions do occur in exons, yet very few, if any, have become fixed in human coding regions.
- **Silencing** by the host stops transcription of the elements. Methylation of DNA, compact chromatin, repressor proteins and small RNAs that match the elements all take part.
- **Mutation** slowly destroys every copy that selection does not maintain.

Insertions with little effect can become fixed by genetic drift, particularly in small populations. New hosts can also be reached by **horizontal transfer** between species. The movement of a transposon between rice and millet is one example, and similar cases are known in many groups. A family dying out in one species can thus persist in another.

## What they have done to genomes

- **Size.** In maize, LTR retrotransposons alone make up $60$ to $70\%$ of the genome.
- **Mutation.** More than half of the known visible mutants of *Drosophila melanogaster* that arose spontaneously in the laboratory are caused by insertions. In humans the share is far smaller.
- **Rearrangement.** Similar copies at distant sites can pair and recombine by mistake. Deletions, duplications and inversions follow, even if the elements have long been unable to move.
- **Raw material.** Occasionally a sequence from an element is put to use. The genes *Rag1* and *Rag2*, which cut DNA to assemble antibody genes in vertebrates, derive from a DNA transposon. *Syncytins*, which fuse cells in the placenta of many mammals, derive from envelope genes of retroviruses. Some elements have become promoters or enhancers of nearby genes.

In bacteria, transposons can carry genes for antibiotic resistance and jump onto plasmids that pass between cells.

## Common mistakes and limits

- **"Transposons jump all the time."** In humans over 99.9% of the L1 copies cannot move. In other species, such as maize, far more are active.
- **"They exist to create variation for evolution."** They persist because they replicate. Useful effects are by-products of some insertions among very many harmful or neutral ones.
- **"A TE that is transcribed or bound by proteins has a function for the host."** Elements carry promoters that serve their own copying. A role for the organism needs evidence of its own, such as conservation by selection or a defect when the sequence is removed.

## Connections

The page explains the origin of most of the interspersed repeats counted in [genome size and composition](genome-size-and-composition.md). *Point mutations* and *chromosomal rearrangements* describe other changes of the DNA, and *DNA methylation* one way of silencing. *Transposons and integrons* treats the mobile elements of bacteria, and *Retroviruses* the viruses that share the machinery of LTR elements.
