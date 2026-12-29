---
id: genetics/genes-and-genomes/rna-splicing
title: "RNA splicing"
summary: "How introns are cut out of messenger RNA precursors, and how alternative splicing makes several proteins from one gene."
prerequisites: [genetics/genes-and-genomes/gene-structure, biochemistry/molecular-genetics/transcription]
tags: [genetics, splicing, spliceosome, intron, alternative-splicing]
aliases: [splicing dell'RNA, splicing alternativo, spliceosoma]
references:
  - title: "RNA splicing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/RNA_splicing"
    license: "CC-BY-SA-4.0"
    note: "Consensus sequences, branch point 20 to 50 nucleotides upstream, roles of U1, U2, U4, U5 and U6, the two steps, minor spliceosome, group I and II introns, the 95% estimate."
  - title: "Biology 2e, Eukaryotic Post-transcriptional Gene Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66507/index.cnxml"
    license: "CC-BY-4.0"
    note: "Alternative splicing as regulation, five basic modes, order of the exons conserved, skipped exons."
  - title: "Relative and Absolute Quantification of Aberrant and Normal Splice Variants in HBB IVSI-110 (G > A) β-Thalassemia"
    author: "Petros Patsali et al."
    url: "https://doi.org/10.3390/ijms21186671"
    license: "CC-BY-4.0"
    note: "Full text through PubMed: c.93-21G>A, 19 retained nucleotides and their sequence, in-frame stop, normal splicing partly kept, about 10% of the normal protein in homozygotes."
  - title: "Transcript-Targeted Therapy Based on RNA Interference and Antisense Oligonucleotides: Current Applications and Novel Molecular Targets"
    author: "Vincenza Barresi, Camillo Musmeci, Alessandro Rinaldi, Daniele Filippo Condorelli"
    url: "https://doi.org/10.3390/ijms23168875"
    license: "CC-BY-4.0"
    note: "SMN2 exon 7 mostly skipped; nusinersen, an antisense oligonucleotide, targets an intronic splicing silencer."
  - title: "Human protein-coding genes and gene feature statistics in 2019"
    author: "Allison Piovesan et al."
    url: "https://doi.org/10.1186/s13104-019-4343-8"
    license: "CC-BY-4.0"
    note: "Median of 8 introns per human transcript, median intron of 1747 base pairs, 363 exons in titin."
  - title: "Domestication of self-splicing introns during eukaryogenesis: the rise of the complex spliceosomal machinery"
    author: "Julian Vosseberg, Berend Snel"
    url: "https://doi.org/10.1186/s13062-017-0201-6"
    license: "CC-BY-4.0"
    note: "Full text through PubMed: catalytic core of the spliceosome derived from group II introns, two metal ions, U4 inhibiting U6, U1 and U4 leaving before the reaction, minor spliceosome."
  - title: "Evolution of the Early Spliceosomal Complex—From Constitutive to Regulated Splicing"
    author: "Sonia Borao, José Ayté, Stefan Hümmer"
    url: "https://doi.org/10.3390/ijms222212444"
    license: "CC-BY-4.0"
    note: "Full text through PubMed: branch sequence conserved in budding yeast and degenerate in humans, SR proteins on exonic enhancers, splicing during transcription."
  - title: "Alternative Polyadenylation and Nonsense-Mediated Decay Coordinately Regulate the Human HFE mRNA Levels"
    author: "Rute Martins et al."
    url: "https://doi.org/10.1371/journal.pone.0035461"
    license: "CC-BY-4.0"
    note: "Introduction read: in mammalian cells a stop codon more than 50 to 54 nucleotides before an exon junction leads to nonsense-mediated decay."
  - title: "Splicing and Polyadenylation of Human Papillomavirus Type 16 mRNAs"
    author: "Chengjun Wu, Naoko Kajitani, Stefan Schwartz"
    url: "https://doi.org/10.3390/ijms18020366"
    license: "CC-BY-4.0"
    note: "Used only for the hnRNP proteins: hnRNP A1 often binds splicing silencers on cellular messengers and inhibits splicing."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [gene structure](gene-structure.md) of most eukaryotes poses a problem. The coding sequence is scattered over several exons, while a ribosome needs it in one piece. The gene is therefore [transcribed](../../biochemistry/molecular-genetics/transcription.md) whole, introns included, into a precursor (pre-mRNA), and the introns are then cut out and the exons joined. This is **RNA splicing**.

Think of editing a film: the unwanted scenes are removed and the ends glued, with the order of the rest kept. The same footage can also be edited in more than one way, which is the idea behind *alternative* splicing.

## The signals that mark an intron

Three short sequences in the RNA define a typical intron:

- the **5′ splice site**, where the intron begins, almost always with GU;
- the **branch point**, an adenosine usually 20 to 50 nucleotides before the end of the intron;
- the **3′ splice site**, where the intron ends, almost always with AG, preceded by a stretch rich in U and C (the *polypyrimidine tract*).

The bases next to these also have preferences. In humans they vary a good deal, and only GU, AG and the branch adenosine are nearly invariant; in baker's yeast the whole branch sequence is strongly conserved.

Are GU and AG enough? In a random sequence with equal base frequencies a given pair of bases appears once every $4^2 = 16$ positions. A human intron of median length, 1,747 nucleotides, would contain about $1747/16 \approx 109$ GU and as many AG by chance. The true sites must therefore be recognised by their wider context, by the match with the RNAs described below, and by proteins bound nearby, especially on the exons.

## The chemistry: two exchanges

A **transesterification** swaps one phosphodiester bond for another: a hydroxyl group attacks a phosphate and takes the place of the group that was there. Splicing is two such exchanges.

1. **Branching.** The 2′-OH of the branch adenosine attacks the phosphate at the 5′ splice site. Exon 1 is released with a free 3′-OH. The first G of the intron is now attached to the adenosine by an unusual 2′–5′ bond, so the intron forms a loop with a tail, the **lariat**. The adenosine keeps its two ordinary bonds as well and so has three neighbours.
2. **Exon ligation.** The new 3′-OH of exon 1 attacks the phosphate at the 3′ splice site. The two exons become joined by an ordinary 3′–5′ bond, and the intron leaves as a lariat. It is later opened and degraded.

![Schematic in three rows. Top: the precursor, with GU at the start of the intron, the branch adenosine, a pyrimidine stretch and AG at the end; a red arrow shows the adenosine attacking the 5′ splice site. Middle: free exon 1 and the lariat still attached to exon 2; a red arrow shows exon 1 attacking the 3′ splice site. Bottom: joined exons and the excised lariat.](../../../figures/genetics/genes-and-genomes/two-steps-of-splicing.svg)

Count the bonds: each step breaks one phosphodiester bond and makes one. The chemistry itself therefore needs no ATP. The cell nevertheless spends ATP on enzymes that rearrange the RNAs of the machine.

## The spliceosome

In the nucleus the reaction takes place in the **spliceosome**, which is assembled anew on each intron. Its core consists of five small nuclear RNAs (snRNAs), called U1, U2, U4, U5 and U6, each combined with proteins in a particle called an snRNP. Many other proteins join and leave. The usual order is:

1. **U1** pairs with the 5′ splice site, while proteins bind the branch point, the polypyrimidine tract and the AG.
2. **U2** pairs with the sequence around the branch point. The adenosine is left unpaired and bulges out, ready to react.
3. **U4, U5 and U6** arrive together. In this complex U4 is paired with U6 and keeps it inactive.
4. Enzymes that use ATP unwind the pairs. U6 takes the place of U1 at the 5′ splice site, U4 leaves, and U6 pairs with U2.
5. The two transesterifications take place. U5 holds the ends of the two exons in position.

The active site is made of RNA: U6, folded together with U2, holds two metal ions that assist both steps. The spliceosome is thus a ribozyme embedded in protein. **Group II introns**, found in some bacteria and organelles, fold into a similar active site, form a lariat and can splice themselves. A common ancestry with the spliceosome is widely accepted.

There are variants. A small minority of introns is removed by a *minor spliceosome*, which has U11, U12, U4atac and U6atac in place of U1, U2, U4 and U6. *Group I introns* splice themselves with a free guanosine and make no lariat. Introns in nuclear transfer RNA genes are removed by protein enzymes.

## How exact must it be?

A shift of one nucleotide changes the reading frame. Errors also accumulate with the number of introns. If each intron is removed correctly with probability $q$, independently of the others, a transcript with $n$ introns is entirely correct with probability $q^n$:

| Accuracy per intron, $q$ | $n = 8$ (human median) | $n = 362$ (longest titin transcript) |
|---|---|---|
| 0.99 | 0.923 | 0.026 |
| 0.999 | 0.992 | 0.696 |

The values of $q$ are assumed, and real introns differ from one another. An accuracy adequate for a short gene would ruin a long one. Part of the faulty products is caught later: an mRNA with a stop codon well before its last exon junction is in mammals usually destroyed by *nonsense-mediated decay*.

## Worked example: a new splice site in β-globin

A frequent cause of β-thalassaemia in the Mediterranean region is a single change of G to A inside the first intron of the β-globin gene, 21 bases before exon 2. It turns a GG into AG, and the spliceosome often uses this new AG in place of the normal one. The last 19 bases of the intron then stay in the mRNA:

$$\mathrm{UCUAUUUUCCCACCCUUAG}$$

What protein results? Exon 1 contains the first 92 coding bases. Since $92 = 30\times 3 + 2$, it holds 30 whole codons plus two bases, AG. Reading on through the retained piece:

$$\mathrm{AG\,U\;|\;CUA\;|\;UUU\;|\;UCC\;|\;CAC\;|\;CCU\;|\;UAG}$$

The seventh codon is UAG, a stop. Translation ends at codon 37 after 36 amino acids, instead of the 147 encoded by the normal message, and the mRNA is a likely target of nonsense-mediated decay. Even without that stop, 19 is not a multiple of 3, so the rest of the frame would be shifted.

The normal site is still used part of the time, so some normal β-globin is made. In people with two copies of the mutation the protein is about 10% of the usual amount, and the disease is severe. The mutation changes no codon at all: the exons alone cannot tell whether a gene works.

## Alternative splicing

For many genes the choice of splice sites varies between cells. The order of the exons is normally kept, but the selection changes. The main patterns are five:

| Pattern | What varies |
|---|---|
| Skipped (cassette) exon | an exon is included or left out |
| Mutually exclusive exons | one of two or more is included, not both |
| Alternative 5′ splice site | where an exon ends |
| Alternative 3′ splice site | where an exon begins |
| Retained intron | an intron stays in the mRNA |

The choice depends on proteins that bind the RNA near the sites and favour or hinder the assembly of the spliceosome. Those of the *SR* family often act as activators when bound to exons, and many *hnRNP* proteins as repressors, though the effect depends on position. Tissues with different sets of these proteins splice the same precursor differently.

The combinations grow quickly. A gene with $k$ cassette exons chosen independently can give $2^k$ mRNAs: 8 for $k = 3$, 1024 for $k = 10$. Skipping an exon whose length is a multiple of 3 removes some amino acids and leaves the rest unchanged; otherwise everything after it is altered.

The human gene *SMN2* shows a weak exon. Most of its transcripts skip exon 7 and give a truncated protein. A drug, nusinersen, is a short synthetic nucleic acid that pairs with a silencer in the neighbouring intron and hides it, so that exon 7 is included more often. This is direct evidence that sequences inside introns control the choice.

## Common mistakes and limits

- **"Introns are cut from the DNA."** The gene stays intact; only the RNA copy is edited.
- **"Splicing waits until transcription is over."** Much of it happens while the RNA is still being made.
- **"95% of human genes make several proteins."** The estimate is that about 95% of human transcripts from genes with several exons are alternatively spliced. Many of the variants are rare, some do not encode a protein, and how many yield a functional one is debated.
- **"Exons can be shuffled."** Joining in a different order, or between two RNAs (*trans-splicing*), does occur, but it is the exception in most organisms.

## Connections

The page builds on [gene structure](gene-structure.md) and on the synthesis of the precursor in [transcription](../../biochemistry/molecular-genetics/transcription.md). *Non-coding RNA* returns to the snRNAs as members of a larger family. *Point mutations* includes changes at splice sites, whose effects can be larger than those of a changed codon, and *Transposable elements* shows how inserted sequences can bring new splice sites into a gene.
