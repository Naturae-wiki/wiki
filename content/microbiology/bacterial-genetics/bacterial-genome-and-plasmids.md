---
id: microbiology/bacterial-genetics/bacterial-genome-and-plasmids
title: "Bacterial genome and plasmids"
summary: "The single circular chromosome of most bacteria and the small extra DNA molecules, plasmids, that can carry accessory genes."
prerequisites: [microbiology/bacteria/bacterial-cell-structure]
tags: [microbiology, bacteria, genome, chromosome, plasmid, copy-number, pan-genome]
aliases: [genoma batterico e plasmidi, cromosoma batterico, plasmidi]
references:
  - title: "Insights from 20 years of bacterial genome sequencing"
    author: "M. Land, L. Hauser, S.-R. Jun, I. Nookaew, M. R. Leuze, T.-H. Ahn, T. Karpinets, O. Lund, G. Kora, T. Wassenaar, S. Poudel, D. W. Ussery"
    url: "https://doi.org/10.1007/s10142-015-0433-4"
    license: "CC-BY-4.0"
    note: "Typical genome size and gene number, coding density, largest and smallest genomes known in 2014, core and pan-genome of 2085 E. coli genomes."
  - title: "Genomics of microbial plasmids: classification and identification based on replication and transfer systems and host taxonomy"
    author: "M. Shintani, Z. K. Sanchez, K. Kimbara"
    url: "https://doi.org/10.3389/fmicb.2015.00242"
    license: "CC-BY-4.0"
    note: "Sizes of 4602 plasmids, replication modes, incompatibility, conjugative, mobilisable and non-transmissible plasmids, linear plasmids, Borrelia."
  - title: "Examination of Prokaryotic Multipartite Genome Evolution through Experimental Genome Reduction"
    author: "G. C. diCenzo, A. M. MacLean, B. Milunovic, G. B. Golding, T. M. Finan"
    url: "https://doi.org/10.1371/journal.pgen.1004742"
    license: "CC-BY-4.0"
    note: "Chromosome, chromid and megaplasmid; the three replicons of Sinorhizobium meliloti; growth after removal of two of them; Vibrio and Brucella."
  - title: "Plasmid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plasmid"
    license: "CC-BY-SA-4.0"
    note: "Copy number and size, partition systems, toxin-antitoxin maintenance, functional classes of plasmids."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bacterium keeps its genetic information in two ways. The **chromosome** is like the reference library of a household: large, copied with care, handed to every child, and containing what is needed to live. **Plasmids** are like loose notebooks: small, sometimes present in many copies, often useful, sometimes lost, and occasionally passed to a neighbour. The distinction explains much of bacterial life. The library changes slowly. The notebooks allow a population to gain or lose an ability, such as resistance to an antibiotic, within a short time.

## The chromosome

Most bacteria have one chromosome, a single circular molecule of double-stranded DNA folded into the [nucleoid](../bacteria/bacterial-cell-structure.md). A typical genome has about 5 million base pairs (5 Mb) and codes for about 5000 proteins. Known extremes, as of 2014, are 14.8 Mb with 11 599 genes in a strain of the soil bacterium *Sorangium cellulosum*, and 0.11 Mb with 137 protein genes in *Nasuia deltocephalinicola*, a bacterium that lives only inside the cells of an insect.

**The DNA is densely used.** On average about 87 % of a bacterial genome codes for proteins. The average gene is easily estimated:

$$
\frac{5\times10^{6}\unit{bp}\times 0.87}{5000} = 870\unit{bp},
$$

enough for a protein of about $870/3 = 290$ amino acids. In the human genome, by contrast, protein-coding sequence is a small fraction of the total. Because the density varies little among most free-living bacteria, the number of genes grows nearly in proportion to genome size, at roughly one per thousand base pairs.

**There is one copy of most genes.** The cell is haploid, so a mutation is not masked by a second version and shows its effect at once.

**Exceptions exist.** Some bacteria divide their essential genes between two or more large molecules; species of *Vibrio* and *Brucella* do. Some have a linear chromosome. *Borrelia burgdorferi*, a cause of Lyme disease, has a linear one together with 12 linear and 9 circular plasmids in its type strain.

## The species has more genes than the cell

Two strains of one species may share only part of their genes. When 2085 genomes of *Escherichia coli* were compared, about 3200 gene families were found in nearly all. This is the **core genome**. All the families found in any of them, the **pan-genome**, numbered about 90 000. A single *E. coli* therefore holds less than a tenth of the genes known in its species. The genes that only some strains carry are called **accessory**. They lie partly in the chromosome, in inserted blocks, and partly on plasmids, and they decide much of what makes one strain a harmless resident of the gut and another a pathogen.

## Plasmids

A **plasmid** is a DNA molecule separate from the chromosome that replicates under its own control. The word *replicates* is essential. A plasmid has its own starting point for copying, the **origin of replication**, and without one a fragment of DNA in the cell would be diluted away as the cells divide.

**Size.** In a survey of 4602 completely sequenced plasmids the sizes ran from 744 bp to 2.6 Mb, with a mean of 80 kb and a cluster of small ones around 5 kb. Most are circular; linear ones are common in some groups, such as the actinobacteria.

**Copy number.** Large plasmids are usually kept at one or a few copies per cell, and small ones may reach tens or hundreds. A rough estimate shows why both can be tolerated. One copy of a 100 kb plasmid and twenty copies of a 5 kb plasmid each add 100 kb of DNA, about 2 % to a 4.6 Mb chromosome.

**Incompatibility.** Two plasmids that use the same system to control replication or partition cannot be stably kept in the same cell line, since the cell cannot tell them apart when counting. They belong to one **incompatibility group**.

**Transfer.** *Conjugative* plasmids code for the whole apparatus that passes a copy to another cell. *Mobilisable* ones have the site where transfer begins but borrow the rest from another plasmid. Others are not transmissible in this way. The process belongs to *horizontal gene transfer*.

**What they carry.** Plasmid genes are typically useful in some places and useless in others: resistance to antibiotics or metals, toxins and attachment factors, bacteriocins that kill competitors, or enzymes that degrade unusual compounds. Some plasmids have no known benefit to the host.

![Left, on a logarithmic scale: plasmids range from about 0.7 kilobases to 2.6 megabases, with a mean of 80 kilobases in a survey of 4602; whole genomes range from 0.11 to 14.8 megabases, with E. coli at 4.6. Right: calculated percentage of cells still carrying a plasmid over 50 generations when copies are shared out at random. With 2 copies in the dividing cell it falls to about 6 per cent after 10 generations; with 4 copies it falls to 4 per cent after 50; with 6 copies to 46 per cent; with 10 copies it is still 95 per cent.](../../../figures/microbiology/bacterial-genetics/replicon-sizes-and-plasmid-loss.svg)

## Worked example: can chance keep a plasmid?

Suppose a cell has $2n$ copies of a plasmid just before it divides, and each copy goes to either daughter with probability $\tfrac12$, independently of the others. A given daughter receives none with probability

$$
\left(\tfrac12\right)^{2n} = 4^{-n}.
$$

So in each generation a fraction $4^{-n}$ of the daughters of plasmid-bearing cells has no plasmid. If cells with and without it grow equally fast, and those that keep it return to $2n$ copies before the next division, the fraction still carrying it after $g$ generations is

$$
F_g = \left(1 - 4^{-n}\right)^{g}.
$$

| copies before division | plasmid-free daughters | $F_{10}$ | $F_{50}$ |
|---|---|---|---|
| 2 | 25 % | 5.6 % | $6\times10^{-7}$ |
| 4 | 6.3 % | 52 % | 4.0 % |
| 6 | 1.6 % | 85 % | 46 % |
| 10 | 0.1 % | 99 % | 95 % |
| 20 | $10^{-6}$ | 99.999 % | 99.995 % |

With twenty copies chance is good enough. With two it is hopeless: a plasmid present at one copy per newborn cell would be all but gone from a culture after a night of growth.

**Yet large low-copy plasmids persist.** The calculation therefore predicts that they must have something better than chance, and they do. Many have a **partition system**, proteins that move the copies to opposite halves of the cell before it divides. Many also carry a **toxin–antitoxin system**: the plasmid codes for a long-lived toxin and a short-lived antidote, so a daughter that has lost the plasmid runs out of antidote and is killed or stops growing. Conjugative plasmids can, in addition, re-enter cells that have lost them.

**Checks.** With $g = 0$ all cells carry the plasmid. As $n$ grows, $4^{-n}$ goes to zero and loss stops. Perfect partition of two copies would give $F_g = 1$ for ever. The model is optimistic in one respect, because a plasmid costs the cell material and energy, so cells without it often grow a little faster. It is also optimistic if copies stick together, since they are then inherited as fewer units.

## Chromosome or plasmid?

Size alone does not decide. The largest plasmids are bigger than the smallest chromosomes, as the figure shows. The usual criterion is **what happens when it is lost**. The nitrogen-fixing bacterium *Sinorhizobium meliloti* has a 3.7 Mb chromosome and two further molecules of 1.7 and 1.4 Mb. When its essential genes had been moved to the chromosome, both could be removed, 45 % of the genome, and the strain still grew in simple medium and in sterile soil. It had lost the ability to use 55 of 74 carbon sources tested. The extra molecules held mainly genes for special circumstances. The 1.7 Mb one, which did contain a few essential genes, is called a **chromid**, a type between a chromosome and a megaplasmid.

## Common mistakes and limits

- **"Plasmids are resistance genes."** Many carry none, and resistance can also arise by mutation in the chromosome. See *mechanisms of antimicrobial resistance*.
- **"Exposure creates the plasmid."** An antibiotic selects cells that already have the gene or receive it. It does not write it.
- **"All bacteria have plasmids."** Many strains have none, and grow normally.
- **"Bacterial DNA is naked and free."** It is attached to proteins and supercoiled, though not wrapped in histone nucleosomes in the eukaryotic manner.
- **Averages hide variety.** Sequenced genomes over-represent bacteria that can be cultured or that matter to people, so "typical" values describe the databases as well as nature.

## Place in the wiki

This page follows [bacterial cell structure](../bacteria/bacterial-cell-structure.md). *Horizontal gene transfer* explains how plasmids and other DNA move between cells, *transposons and integrons* how genes jump onto plasmids, and *mechanisms of antimicrobial resistance* what many of those genes do.
