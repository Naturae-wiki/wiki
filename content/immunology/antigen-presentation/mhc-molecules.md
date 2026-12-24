---
id: immunology/antigen-presentation/mhc-molecules
title: "MHC molecules"
summary: "Class I and class II major histocompatibility complex molecules, which display peptides to T cells, and their great genetic diversity."
prerequisites: [immunology/antigen-presentation/antigens-and-epitopes]
tags: [immunology, mhc, hla, antigen-presentation, polymorphism]
aliases: [molecole MHC, complesso maggiore di istocompatibilità, sistema HLA]
references:
  - title: "Major Histocompatibility Complex (MHC) Class I and MHC Class II Proteins: Conformational Plasticity in Antigen Presentation"
    author: "M. Wieczorek, E. T. Abualrous, J. Sticht, M. Álvaro-Benito, S. Stolzenberg, F. Noé, C. Freund"
    url: "https://doi.org/10.3389/fimmu.2017.00292"
    license: "CC-BY-4.0"
    note: "Chains and domains, groove and anchor pockets, peptide lengths, cells expressing each class, CD8 and CD4, HLA loci, tapasin, HLA-DM, need for peptide."
  - title: "Fundamentals and Methods for T- and B-Cell Epitope Prediction"
    author: "J. L. Sanchez-Trincado, M. Gomez-Perosanz, P. A. Reche"
    url: "https://doi.org/10.1155/2017/2680160"
    license: "CC-BY-4.0"
    note: "Peptide lengths, closed and open groove, variants that bind distinct sets of peptides, different frequencies in different populations, supertypes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A virus that has entered a cell is out of reach of antibodies, and from outside the cell looks healthy. The body's answer is to make cells report on themselves. Each cell keeps cutting up samples of its proteins and puts the pieces on show at its surface, each piece held in a small protein tray. A passing T cell inspects the trays. The trays are the **MHC molecules**, and this page is about their construction: two designs for two sources of protein, and an extraordinary number of inherited versions.

The name is a historical accident. The genes were found because they decide whether a graft is accepted, and were called the **major histocompatibility complex**, from the Greek *histos*, tissue. In humans the molecules are named **HLA**, for human leukocyte antigen. Rejecting grafts is not their function; displaying peptides is.

## Two classes

| | Class I | Class II |
|---|---|---|
| Chains | one heavy chain with three domains (α1, α2, α3), plus **β2-microglobulin** | an α chain (α1, α2) and a β chain (β1, β2) |
| Anchored in the membrane by | the heavy chain only | both chains |
| Groove formed by | α1 and α2, of the same chain | α1 and β1, one from each chain |
| Peptide | usually 8 to 11 residues, most often 9 | longer, commonly 13 to 25, with a core of 9 in the groove |
| Where found | almost all nucleated cells | dendritic cells, macrophages, B cells, and some others when stimulated |
| Read by | CD8 T cells | CD4 T cells |
| Main human types | HLA-A, HLA-B, HLA-C | HLA-DR, HLA-DP, HLA-DQ |

The distribution fits the work. Any nucleated cell can be infected by a virus or turn into a cancer cell, so any of them must be able to display its internal proteins to CD8 T cells, which can kill it. Class II sits on the few cell types whose task is to take up material from outside and ask CD4 T cells for a decision. Red blood cells, which have no nucleus and make no new protein, carry very little class I.

## The groove

Despite their different chains, the two classes have almost the same shape at the top. Eight strands of protein form a flat floor (a β-sheet), and two α-helices lie on it as walls. The peptide lies stretched out between the walls. The receptor of the T cell comes down from above and touches both the peptide and the walls, so it reads a combination, never the peptide alone.

A tray that had to hold thousands of different peptides could not grip each of them at every point. It grips a few. The floor has **pockets** that accept the side chains of certain residues, called **anchor residues**. In class I the main anchors are usually the second residue and the last. In class II they are residues 1, 4, 6 and 9 of the core. The residues between the anchors are free to vary, and some of them point upwards to the T cell. One MHC molecule can thus bind many peptides that share the same anchors, though only one at a time.

The ends of the groove explain the lengths. In class I they are closed, by side chains that hold the two ends of the peptide, so a peptide much longer than 9 can fit only by bulging in the middle. In class II the ends are open and the peptide hangs out on both sides.

![Upper row: class I, a red heavy chain with domains alpha 1, alpha 2 and alpha 3 and a single membrane anchor, joined to the blue beta-2-microglobulin; class II, a red alpha chain and a blue beta chain, each with two domains and its own anchor. In both the peptide lies in a groove on top, between two domains. Lower row: the groove seen from above. In class I the ends are closed and a peptide of 9 residues fits inside, with anchors at positions 2 and 9; in class II the ends are open and a peptide of 15 residues sticks out, with anchors at positions 1, 4, 6 and 9 of the core.](../../../figures/immunology/antigen-presentation/mhc-class-i-and-ii.svg)

## No peptide, no display

MHC molecules are unstable when empty. Class I molecules are loaded in the endoplasmic reticulum, where helper proteins, among them **tapasin**, favour peptides that bind tightly; molecules without a suitable peptide are mostly held back. Class II molecules leave the endoplasmic reticulum with their groove blocked by another protein, the **invariant chain**. In an acidic compartment, where ingested material is digested, the plug is cut down to a fragment called **CLIP**, and **HLA-DM** helps to exchange it for a peptide.

Two things follow. A complex at the surface shows what was in the cell when it was loaded, not whatever peptide floats by. And what is displayed is mostly the body's own: MHC molecules do not distinguish self from foreign. That is the T cell's task. The pathways are described in *antigen processing and presentation*.

## Diversity: many genes, very many variants

The variety has two sources, which are easily confused.

- **Polygeny.** Each person has several MHC genes with the same job. The three classical class I genes and the class II genes lie close together on the short arm of chromosome 6.
- **Polymorphism.** Each gene exists in the population in a large number of versions, or alleles. The international database of HLA sequences listed more than 35,000 in 2022, against 964 in its first release in 1998. Most are rare, and part of the growth reflects better sequencing.

The differences between alleles are concentrated in the groove. They change the pockets, hence the anchors, hence the set of peptides displayed. The alleles are **codominant**: both inherited copies are expressed. A person with two different alleles at HLA-A, HLA-B and HLA-C therefore has $3 \times 2 = 6$ types of classical class I molecule on each nucleated cell; a person with identical copies throughout has 3.

## Worked example: what a second set of alleles buys

Suppose that a given class I molecule binds 2 % of the candidate peptides of a small viral protein, as assumed on the page about [antigens and epitopes](antigens-and-epitopes.md), and that different molecules bind independently of each other. Both are simplifications. Take a protein with $N = 30$ candidate peptides. One molecule type fails to bind a given peptide with probability 0.98, so $k$ types all fail on all $N$ peptides with probability

$$
P(\text{nothing displayed}) = 0.98^{Nk} .
$$

With $k = 3$, $P = 0.98^{90} = 0.16$. With $k = 6$, $P = 0.98^{180} = 0.026$. The person with six types is about six times less likely to be blind to this protein.

**Checks.** For $k = 0$ the formula gives 1: with no MHC molecule nothing is displayed. For a large protein with $N = 300$ even three types give $0.98^{900} \approx 10^{-8}$, so the advantage matters for small proteins, or when only a few peptides provoke a response. It also shows why variety across a population is useful: a virus that changes its anchor residues to escape one person's molecules may meet others in the next.

## Inheritance and transplantation

Because the HLA genes lie close together they are usually inherited as a block, the **haplotype**, one from each parent. Two siblings receive the same block from their mother with probability $1/2$ and the same from their father with probability $1/2$, following the rules of [Mendelian inheritance](../../pathology/genetic-and-developmental-disease/mendelian-disorders.md). So they share both blocks with probability

$$
\tfrac12 \times \tfrac12 = \tfrac14 ,
$$

one block with probability $\tfrac12$ and none with probability $\tfrac14$. Among $n$ siblings the probability that at least one is identical is $1 - (3/4)^n$: 0.25 for one, 0.44 for two. Parent and child always share exactly one block, unless the parents happen to have one in common. Occasional exchange between the two copies of the chromosome makes these figures slightly inexact.

A graft that carries other HLA types is seen by the recipient's T cells as foreign, often strongly, which is why closeness of HLA type matters in transplantation.

## Misconceptions and limits

**"MHC molecules recognise foreign antigen."** They bind any peptide that fits. A healthy cell displays thousands of self peptides.

**"The MHC is as variable as antibodies."** Antibody and T cell receptor genes are cut and rejoined in each lymphocyte, so one person has a vast number of receptors. MHC genes are not rearranged: one person has a handful of types, the same in every cell that makes them, and the variety is between people.

**"Class I means inside, class II means outside."** This is a good first rule with exceptions. Some dendritic cells load material taken up from outside onto class I, a process called **cross-presentation**.

**Certain alleles go with certain diseases.** Several autoimmune diseases are commoner in people with particular HLA alleles. These are shifts in probability: most people with such an allele never develop the disease.

## Place in the wiki

This page explains the tray that was only named under [antigens and epitopes](antigens-and-epitopes.md). How peptides are made and loaded is the subject of *antigen processing and presentation*, and how the T cell reads the result is described in *T cell receptor and T cell activation*.
