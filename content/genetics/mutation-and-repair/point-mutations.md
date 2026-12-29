---
id: genetics/mutation-and-repair/point-mutations
title: "Point mutations"
summary: "Changes of one or a few bases: transitions and transversions, silent, missense, nonsense and frameshift, and their effects on the protein."
prerequisites: [genetics/genes-and-genomes/gene-structure, biochemistry/molecular-genetics/genetic-code-and-translation]
tags: [genetics, mutation, genetic-code, frameshift, transition-transversion]
aliases: [mutazioni puntiformi, mutazioni geniche, sostituzioni di base]
references:
  - title: "Biology 2e, DNA Repair"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66392/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions of point mutation, transition, transversion, silent mutation, insertion, deletion and frameshift; repeat expansions; spontaneous and induced mutations."
  - title: "Biology 2e, Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66442/index.cnxml"
    license: "CC-BY-4.0"
    note: "Sickle-cell haemoglobin: valine in place of glutamate at position 6 of the beta chain, fibres, and distorted red cells."
  - title: "Point mutation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Point_mutation"
    license: "CC-BY-SA-4.0"
    note: "GAG to GUG in the beta-globin gene; conservative and non-conservative missense changes; loss of a stop or start codon."
  - title: "New insights into the generation and role of de novo mutations in health and disease"
    author: "Rocio Acuna-Hidalgo, Joris A. Veltman, Alexander Hoischen"
    url: "https://doi.org/10.1186/s13059-016-1110-1"
    license: "CC-BY-4.0"
    note: "New human transitions about twice as frequent as transversions; deamination of methylated cytosine gives G:T mismatches."
  - title: "Nonsense-Mediated mRNA Decay as a Mediator of Tumorigenesis"
    author: "Preeti Nagar, Md Rafikul Islam, Mohammad Alinoor Rahman"
    url: "https://doi.org/10.3390/genes14020357"
    license: "CC-BY-4.0"
    note: "Abstract: messenger RNAs with a premature stop codon are selectively recognised and rapidly degraded."
  - title: "Muver, a computational framework for accurately calling accumulated mutations"
    author: "Adam B. Burkholder, Scott A. Lujan, Christopher A. Lavender, Sara A. Grimm, Thomas A. Kunkel, David C. Fargo"
    url: "https://doi.org/10.1186/s12864-018-4753-3"
    license: "CC-BY-4.0"
    note: "Introduction: insertions and deletions arise by slippage of a DNA strand during replication of repetitive sequences."
  - title: "The dark matter of the cancer genome: aberrations in regulatory elements, untranslated regions, splice sites, non-coding RNA and synonymous mutations"
    author: "Sven Diederichs et al."
    url: "https://doi.org/10.15252/emmm.201506055"
    license: "CC-BY-4.0"
    note: "Synonymous changes can alter splicing, RNA stability and translation; exon skipping and intron retention."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A gene is read by a machine that knows no context. The ribosome takes three bases at a time and adds whatever amino acid they stand for. The effect of a small change in the DNA therefore depends less on its size than on how it meets this reading. Swapping one base for another alters at most one codon of a reading frame. Removing one base regroups every codon after it. A **point mutation** is a change of this small kind: one base pair replaced, or one or a few base pairs inserted or removed. (Some authors keep the term for single-base changes only.)

Two questions must be kept apart: what happened to the DNA, a matter of chemistry, and what happened to the protein, a matter of the genetic code.

## What happens to the DNA

A **substitution** replaces one base pair by another. Adenine and guanine are purines, with two fused rings; cytosine and thymine are pyrimidines, with one. This divides substitutions into two classes:

- a **transition** exchanges a purine for the other purine or a pyrimidine for the other pyrimidine: A↔G or C↔T;
- a **transversion** exchanges a purine for a pyrimidine or the reverse: A↔C, A↔T, G↔C or G↔T.

The class is the same whichever strand is read: A→G on one is T→C on the other.

Each base has one possible transition and two possible transversions. If all changes were equally frequent, transversions would be twice as common. In most genomes studied the observed bias goes the other way: among new mutations in humans, transitions are about twice as frequent. One reason is chemical: a cytosine that carries a methyl group and loses its amino group becomes thymine, which is a C→T transition. Another is probably geometric: a mispair between a purine and a pyrimidine, such as G with T, fits the double helix better than a pair of two purines, so it may escape notice more easily. If a G·T mispair is still there at the next replication, one of the two daughter molecules carries a transition.

An **insertion** adds base pairs and a **deletion** removes them; together they are called **indels**. Many arise in short repeats, such as a run of A, where the new strand can slip by one unit on its template during replication.

## What happens to the protein

For a change inside a coding sequence, compare the codons before and after.

- **Silent** (or synonymous): the new codon stands for the same amino acid.
- **Missense**: it stands for a different one. The change is *conservative* if the two side chains are similar, such as leucine and isoleucine, and *non-conservative* if they differ, for example in charge.
- **Nonsense**: it is a stop codon, and the protein ends early.
- **Frameshift**: the number of inserted or deleted bases is not a multiple of 3, so all later bases are grouped differently. With a multiple of 3 the change is **in-frame**: amino acids are gained or lost, but the rest keeps its order.

A mutated stop codon lets the ribosome read on beyond the normal end, and a mutated start codon may prevent translation or shift it to another AUG.

### One sequence, five mutations

Take this short invented coding strand, written $5'\rightarrow3'$ and already divided into codons:

$$\text{ATG GCT CGA GAA GTA CTG AAA TGG CAT TGA}$$

It is read as Met-Ala-Arg-Glu-Val-Leu-Lys-Trp-His, then stop. Now change it in five ways.

| Change | New reading | Type |
|---|---|---|
| GCT → GCC (transition) | Met-Ala-Arg-Glu-Val-Leu-Lys-Trp-His | silent |
| GAA → GTA (transversion) | Met-Ala-Arg-**Val**-Val-Leu-Lys-Trp-His | missense |
| CGA → TGA (transition) | Met-Ala, stop | nonsense |
| loss of the G of GAA | Met-Ala-Arg-**Lys-Tyr**, stop | frameshift |
| loss of all of GAA | Met-Ala-Arg-Val-Leu-Lys-Trp-His | in-frame deletion |

In the fourth row the codons have become ATG GCT CGA AAG TAC TGA. Losing three bases does less damage here than losing one.

## Counting every possible substitution

How much protection does the code give? Go through the 61 sense codons. Each has three positions and three possible replacements at each, so there are $61\times3\times3 = 549$ single-base changes. Looking up each result in the table of the [genetic code](../../biochemistry/molecular-genetics/genetic-code-and-translation.md) gives

$$134\ \text{silent} + 392\ \text{missense} + 23\ \text{nonsense} = 549,$$

that is 24.4%, 71.4% and 4.2%.

![All 549 single-base changes of the 61 sense codons, sorted by position in the codon and by class. White is silent, blue missense, and red at the right end nonsense, with its number beside the bar. Changes of the third base are mostly silent, and transitions there almost always are. No change of the second base is silent.](../../../figures/genetics/mutation-and-repair/point-mutation-outcomes.svg)

The two classes behave differently. Among the 183 transitions, 62 are silent (33.9%) and 5 are nonsense. Among the 366 transversions, 72 are silent (19.7%) and 18 are nonsense. The difference comes mainly from the third base, where 58 of 61 transitions leave the amino acid unchanged. In the standard code the two pyrimidines are always equivalent in that place, and the two purines nearly always.

The mix of mutations therefore matters. Suppose that transitions are twice as frequent as transversions in total, as in the human genome. The expected silent fraction is then

$$\frac{2\times0.339+1\times0.197}{3} = 0.29,$$

instead of the 0.24 found when all changes are equally likely. Every codon has the same weight here; a real gene uses some codons more than others, so its own figure differs.

## How far does a shifted frame run?

After a frameshift the ribosome reads triplets that were never selected as codons. As a rough model, let the four bases be equally frequent and independent. Three of the 64 triplets are stops, so each new codon is a stop with probability $q = 3/64$. The probability that the first stop is the $k$-th shifted codon is

$$P(k) = (1-q)^{k-1}q .$$

The mean of this geometric distribution is $1/q = 64/3 \approx 21$ codons. The chance of reading 50 shifted codons without a stop is $(61/64)^{50} = 0.09$, and of 100 it is 0.008. A frameshift thus usually does double harm: a stretch of wrong amino acids, then a premature end.

**Check.** Turn the argument round. An open stretch of 300 codons should appear by chance in a given frame with probability $(61/64)^{300} \approx 6\times10^{-7}$. Long open reading frames do exist in genomes, and this is why they are taken as a sign of a gene, preserved by selection against the mutations that would interrupt it.

## From the altered protein to its function

The place of the change matters as much as its type. A missense mutation on the surface of a protein may have no measurable effect, while one in the active site or the tightly packed core may abolish function. The best-known case is sickle-cell haemoglobin. In the gene for the β chain one codon changes from GAG to GTG, a transversion, and valine replaces glutamate at position 6 of the chain. A charged side chain has given way to a nonpolar one on the surface. The haemoglobin molecules can then stick together in long fibres that deform the red blood cell.

A nonsense mutation or a frameshift near the start of a gene usually destroys its function. The same mutation in the last few codons may be harmless. In eukaryotes there is a further effect: a messenger RNA with a premature stop is often recognised and degraded, so little of the shortened protein is made.

Point mutations outside coding sequences matter too. In the terms of *gene structure*, a change in a promoter can alter how much RNA is made, and a change at the border of an intron can make splicing skip an exon or keep an intron.

## Common mistakes and limits

- **"Silent means without effect."** The protein sequence is unchanged, but splicing, the stability of the RNA or the speed of translation can be altered. *Synonymous* is the safer word.
- **"An insertion of three bases is a frameshift."** It is not, since the frame is kept. It can still change one existing codon if it falls inside it, or create a stop.
- **"A frameshift affects the whole protein."** Only the part after the change. A second indel nearby, of opposite sign, can restore the frame from there on.
- **"Mutations are harmful."** Many have little or no effect and a few are advantageous in a particular environment. Mutations do not arise because they would be useful.

## Connections

This page applies the reading rules of *gene structure* and the [genetic code](../../biochemistry/molecular-genetics/genetic-code-and-translation.md) to altered DNA. How often changes arise is the subject of [mutation rate](mutation-rate.md), and how most damage is removed first belongs to *DNA repair*. Changes too large to be described base by base are *chromosomal rearrangements*. *Sequence alignment* starts from the same list of events, substitutions and indels, and works backwards from two sequences. *Phylogenetic inference* uses the unequal rates of transitions and transversions when it estimates how many changes separate two species.
