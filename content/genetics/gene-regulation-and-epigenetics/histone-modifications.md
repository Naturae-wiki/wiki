---
id: genetics/gene-regulation-and-epigenetics/histone-modifications
title: "Histone modifications"
summary: "Chemical marks on histone tails, the proteins that write, read and erase them, and open and closed chromatin."
prerequisites: [cell-biology/cell-division/chromosomes-and-chromatin, genetics/genes-and-genomes/gene-structure]
tags: [genetics, epigenetics, histones, chromatin, acetylation, polycomb]
aliases: ["Modificazioni istoniche", "Codice istonico", "Acetilazione degli istoni"]
references:
  - title: "Biology 2e, Eukaryotic Epigenetic Gene Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66505/index.cnxml"
    license: "CC-BY-4.0"
    note: "Acetyl, methyl and phosphate groups on histone tails, effect of acetylation on charge and on the hold of DNA, open and closed chromatin."
  - title: "Acetylation- and Methylation-Related Epigenetic Proteins in the Context of Their Targets"
    author: "Javaid, Choi"
    url: "https://doi.org/10.3390/genes8080196"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: writers, readers and erasers, acetyl and methyl donors, bromodomains, LSD1 and JmjC demethylases, BPTF, PRC2."
  - title: "Single-cell chromatin state transitions during epigenetic memory formation"
    author: "Fujimori et al."
    url: "https://doi.org/10.1126/sciadv.aeb0060"
    license: "CC-BY-4.0"
    note: "Found through PubMed: KRAB and HDAC4 recruited to a reporter gene; 5 days of silencing, partial memory, H3K9me3 lost, DNA methylation gained; SUV39H1, HP1."
  - title: "Roles of SETD2 in Leukemia—Transcription, DNA-Damage, and Beyond"
    author: "Skucha, Ebner, Grebien"
    url: "https://doi.org/10.3390/ijms20051029"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: SETD2, the enzyme that trimethylates H3K36, binds the tail of elongating RNA polymerase II."
  - title: "Replication-Coupled Chromatin Remodeling: An Overview of Disassembly and Assembly of Chromatin during Replication"
    author: "Duc, Thiriet"
    url: "https://doi.org/10.3390/ijms22031113"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: after replication chromatin is half recycled parental and half new histones, with old ones on both daughter strands."
  - title: "Histone code"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Histone_code"
    license: "CC-BY-SA-4.0"
    note: "Typical places of H3K4me3, H3K36me3, H3K27ac, H3K9me3 and H3K27me3; H3 serine 10 and 28 phosphorylation; the code as a hypothesis."
  - title: "Nucleosome conformation dictates the histone code"
    author: "Marunde et al."
    url: "https://doi.org/10.7554/eLife.78866"
    license: "CC-BY-4.0"
    note: "eLife 2024, found through PubMed: BPTF binds H3K4me3 and acetylated lysines on one H3 tail of a nucleosome; its preference for acetylated H4 is seen only with peptides."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

DNA in a nucleus is wound on spools of histone proteins, and a gene can be read only if the machinery of transcription gets to it. Cells control this access partly by decorating the spools. Small chemical groups are attached to the loose ends of the histones and removed again. Some loosen the packing directly. Most act as labels: other proteins recognise them, bind, and bring in enzymes that open or close the region. The picture to keep in mind is a set of coloured tags on the spools, put on by one group of workers, consulted by a second and taken off by a third.

## The tags and how they are named

Each nucleosome has eight histones, two each of H2A, H2B, H3 and H4. Their ends, or **tails**, stick out of the disc and are rich in lysine (K) and arginine (R), which carry a positive charge at the pH of the cell. The common modifications are:

- **acetylation** of lysine, which removes its positive charge;
- **methylation** of lysine, with one, two or three methyl groups, or of arginine; the charge stays;
- **phosphorylation** of serine or threonine, which adds negative charge;
- **ubiquitination** of lysine, the attachment of a whole small protein.

A mark is named by histone, residue and group. *H3K27me3* is histone H3, lysine 27 counted from the start of the chain, with three methyl groups. *H3K27ac* is the same lysine with an acetyl group. One lysine cannot carry both at once, so the two marks exclude each other on a given tail.

The place matters as much as the group. Some frequent associations in animals are these.

| Mark | Where it is typically found |
|---|---|
| H3K4me3 | promoters of active genes |
| H3K27ac | active enhancers and promoters |
| H3K36me3 | bodies of genes being transcribed |
| H3K27me3 | genes silenced in some cell types and usable in others |
| H3K9me3 | lastingly silent chromatin, such as repeats |

So "histone methylation" by itself says nothing about activity: on lysine 4 it goes with active genes, on lysine 9 with silent ones.

## Writers, erasers and readers

**Writers** add the groups. Histone acetyltransferases take the acetyl group from acetyl-CoA. Methyltransferases use S-adenosylmethionine and are often specific for one lysine: the enzyme of **Polycomb repressive complex 2** (PRC2) methylates H3K27, and SUV39H1 methylates H3K9.

**Erasers** remove them. Histone deacetylases (HDACs) cut off acetyl groups. Lysine demethylases fall into two families. One, with LSD1, works by oxidation with the cofactor FAD; the other has a JmjC domain and acts on more of the sites.

**Readers** carry a domain with a pocket that fits a mark. **Bromodomains** bind acetylated lysine. **Chromodomains** and several other types bind methylated lysine; the protein HP1 recognises H3K9me3 in this way and helps to form compact chromatin. Many proteins have more than one such domain. BPTF, part of a complex that moves nucleosomes, binds H3K4me3 with one domain and acetylated lysines with another. On whole nucleosomes it holds best where both marks lie on the same H3 tail.

## From mark to open or closed chromatin

Two routes lead from a tag to a change in access.

1. **Directly, through charge.** The backbone of DNA is negative and the tails positive. The first 20 residues of human histone H4 contain five lysines and three arginines, about eight positive charges. Acetylating lysines 5, 8, 12 and 16 leaves four. The tail then holds less firmly to its own DNA and to neighbouring nucleosomes.
2. **Indirectly, through readers.** At a gene being activated, a transcription factor binds its site and recruits an acetyltransferase. Bromodomain proteins gather on the acetylated tails, among them complexes that slide or remove nucleosomes, and the promoter becomes accessible. At a gene being silenced, HDACs remove the acetyl groups, a methyltransferase marks H3K9 or H3K27, and readers of that mark compact the region.

Methylation has to work by the second route, since it hardly changes the charge.

![Top: the first 37 residues of the H3 tail. Marks common at active genes, drawn above, are methylation of lysines 4 and 36 and acetylation of 9, 14 and 27. Marks common in silent chromatin, below, are trimethylation of 9 and 27. Bottom: computed level of a silent mark, halved at every replication. With strong feedback it recovers each time to 0.95. With weak feedback it fades within a few cycles.](../../../figures/genetics/gene-regulation-and-epigenetics/histone-h3-tail-and-mark-inheritance.svg)

## Can a mark survive cell division?

When DNA is replicated, the old H3 and H4 are shared between the two daughter molecules, and new histones, without these marks, fill the gaps. The density of the mark is roughly halved. It can be restored if the writer is attracted, or stimulated, by the mark it makes. PRC2 has this property for H3K27me3, and SUV39H1, which has a chromodomain, for H3K9me3. This **read–write feedback** can be put into a small model.

Let $m$ be the fraction of nucleosomes marked in a region. A bare nucleosome is marked at a rate proportional to the marked ones around it:

$$\frac{\dd m}{\dd t}=r\,m(1-m).$$

Differentiating $m/(1-m)$ gives $\dot m/(1-m)^2 = r\,m/(1-m)$, so this ratio grows exponentially. In a cell cycle of length $T$ it is multiplied by $g=\mathrm{e}^{rT}$. A cycle starts with replication, which turns $m$ into $m/2$ and the ratio into $m/(2-m)$. At the end of the cycle the ratio is $gm/(2-m)$, and therefore

$$m'=\frac{gm}{2+(g-1)m}.$$

A lasting level requires $m'=m$, that is $2+(g-1)m=g$:

$$m^{*}=\frac{g-2}{g-1},\qquad g>2.$$

**Strong feedback.** For $g=20$, $m^{*}=18/19\approx0.95$. The mark falls to $0.47$ at replication and climbs back before the next.

**Weak feedback.** For $g=1.5$ there is no positive solution. Starting from $0.95$, the level after successive cycles is $0.58$, $0.38$, $0.26$, and it goes on falling.

**Limiting cases.** With $g=1$ the writer does nothing and $m'=m/2$, pure dilution. When $m$ is small, $m'\approx (g/2)\,m$: the writer must at least double the mark in each cycle to make up for the halving. Heredity of the mark is therefore a matter of a threshold, not a property that every mark has.

## Check: silencing a gene on demand

Association does not show cause, but a repressor can be brought to a chosen gene and then released. In a study of human cells published in 2026, a repressor domain called KRAB was held at a reporter gene for five days. H3K9me3 built up and the gene went silent. After release, some cells switched it on again and others kept it off for weeks. Recruiting a deacetylase, HDAC4, for one day also silenced the gene, but left no memory.

Two features agree with the model. Removing acetyl groups can stop transcription without creating a heritable state. And H3K9me3 decayed more slowly than by dilution alone, yet it did decay: feedback was present but below the threshold. In the cells that stayed silent, DNA methylation had taken over.

## Common mistakes and limits

- **"The code can be read letter by letter."** The *histone code* is a hypothesis: combinations of marks recruit particular proteins. No dictionary gives the state of a gene from one mark.
- **"Marks cause activity."** Some do contribute, as the experiment shows. Others are laid down by passing RNA polymerase and are partly a consequence of transcription. H3K36me3 is an example: the enzyme that makes it travels with the elongating polymerase.
- **"All histone marks are epigenetic memory."** Many acetyl groups turn over quickly, and the phosphorylation of H3 at serine 10 and 28 comes and goes with the condensation of chromosomes at mitosis.
- **"Acetylation only matters through charge."** It also creates binding sites for bromodomains.
- The model has no erasers, boundaries or DNA sequences that recruit the writer. With $g>2$ it would let any trace of the mark fill the whole region, which real cells prevent. It also treats $m$ as a smooth average, while a short region has few nucleosomes and can lose its marks by chance.

## Connections

The spools, loops and compartments are those of [chromosomes and chromatin](../../cell-biology/cell-division/chromosomes-and-chromatin.md); promoters and enhancers come from [gene structure](../genes-and-genomes/gene-structure.md). *DNA methylation* describes a mark that is copied strand by strand and often cooperates with H3K9me3. *Transcription factors and enhancers* explains how writers are brought to particular genes. *X-chromosome inactivation* shows these marks spread over an entire chromosome.
