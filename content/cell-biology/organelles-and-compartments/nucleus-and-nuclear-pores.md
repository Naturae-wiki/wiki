---
id: cell-biology/organelles-and-compartments/nucleus-and-nuclear-pores
title: "Nucleus and nuclear pores"
summary: "The double envelope around the genome, the pores that sort traffic between nucleus and cytoplasm, and the Ran gradient that gives transport its direction."
prerequisites: [microbiology/bacteria/prokaryotic-and-eukaryotic-cells]
tags: [cell-biology, nucleus, nuclear-pore-complex, nuclear-transport, ran-gtpase]
aliases: [nucleo cellulare, pori nucleari, trasporto nucleo-citoplasmatico]
references:
  - title: "Three-dimensional context rather than NLS amino acid sequence determines importin α subtype specificity for RCC1"
    author: "Rajeshwer S. Sankhala et al."
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5645467/"
    license: "CC-BY-4.0"
    note: "Introduction only (Nature Communications 2017, doi 10.1038/s41467-017-01057-7): RanGTP nuclear, RanGDP cytoplasmic; RCC1 on chromatin, RanGAP in cytoplasm; importins alpha and beta; FG repeats."
  - title: "Nuclear pore"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nuclear_pore"
    license: "CC-BY-SA-4.0"
    note: "About 2000 pores per vertebrate nucleus, 120 nm, eightfold symmetry, 40 kDa limit, up to 1000 translocations per second, GTP cost, mRNA export without Ran, disassembly in mitosis."
  - title: "Biology 2e, Eukaryotic Cells"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66449/index.cnxml"
    license: "CC-BY-4.0"
    note: "Double membrane of the envelope, pores, chromatin, nucleolus as the site where ribosomal subunits are assembled."
  - title: "Biology 2e, The Endomembrane System and Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66452/index.cnxml"
    license: "CC-BY-4.0"
    note: "The membrane of the endoplasmic reticulum is continuous with the nuclear envelope."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A eukaryotic cell keeps its genome in a separate room. DNA is copied and transcribed inside the nucleus, while proteins are made outside it, on ribosomes in the cytoplasm. The wall between the two creates a traffic problem: every polymerase and histone must be carried in, and every messenger RNA and ribosomal subunit must be carried out.

The picture to keep in mind is a wall with many identical doors. The doors let small things wander through and hold large ones back unless they come with an escort. The doors themselves do not push in either direction. Direction comes from a chemical label, the small protein Ran, whose state differs on the two sides and tells each escort where to pick up and where to let go.

## The envelope and what it encloses

The **nuclear envelope** is made of two lipid bilayers. The outer nuclear membrane is continuous with the endoplasmic reticulum and, like it, can carry ribosomes; the space between the two membranes is continuous with the interior of the reticulum. Proteins of the inner membrane bind chromatin. In animal cells it is lined by the **nuclear lamina**, a meshwork of intermediate filaments made of lamins that supports the envelope. Yeasts and plants lack lamins, although plants have other proteins in a similar position.

Inside lies the nucleoplasm with the **chromatin**, the complex of DNA and proteins, and usually one or more **nucleoli**. A nucleolus has no membrane. It forms around the genes for ribosomal RNA, and there that RNA is transcribed, processed and assembled with imported proteins into ribosomal subunits.

This separation matters because it lets a eukaryotic transcript be processed before a ribosome meets it. In [prokaryotic cells](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md), which have no such wall, ribosomes can start on a messenger RNA that is still being transcribed.

## The nuclear pore complex

At each pore the outer and inner membranes join, so that the hole is lined by one continuous sheet of membrane. The hole is filled by a **nuclear pore complex**, an assembly about $120\unit{nm}$ across in vertebrates, with eightfold rotational symmetry. It contains some hundreds of protein molecules, up to about a thousand, but only around 30 different kinds, called **nucleoporins**. A typical vertebrate nucleus has about 2000 of these complexes; the number varies with the cell type and the stage of its life.

Most nucleoporins build the ring-shaped scaffold. Others extend flexible, unfolded chains into the central channel. These chains contain many repeats of phenylalanine and glycine, and are called **FG repeats**. Together they form a crowded, weakly cohesive barrier with two properties:

- **Small molecules pass by diffusion.** Ions, nucleotides and small proteins find room between the chains. Passage becomes slower as size increases, and above roughly $40\unit{kDa}$ it is too slow for most needs. The change is gradual, not a sharp cut-off.
- **Transport receptors pass quickly whatever their size.** Their surface binds FG repeats weakly and briefly, so they can enter the barrier and move through it, carrying cargo that would be held back alone.

Exactly how the FG chains are arranged, as a gel, as a brush of moving bristles or as a mixture of the two, is still debated. In every version, the crossing itself is diffusion in both directions. Cargo usually passes folded, and particles as large as ribosomal subunits get through.

## Signals, receptors and the Ran switch

A protein destined for the nucleus carries a **nuclear localisation signal** (NLS), in the classical form one or two short clusters of basic amino acids. A protein to be exported carries a **nuclear export signal** (NES), often a short stretch with spaced hydrophobic residues such as leucine. The receptors that read them are **importins** and **exportins**, most of them members of one protein family, the β-karyopherins. In the classical import route an adaptor, importin α, holds the signal and is itself carried by importin β.

**Ran** is a small GTPase: a protein that exists in two shapes, one with GTP bound and one with GDP bound. Two enzymes convert one into the other, and they are kept in different places.

- **RCC1**, the exchange factor, sits on chromatin. It opens Ran so that GDP leaves and GTP, which is more abundant in the cell, takes its place. RanGTP is therefore made in the nucleus.
- **RanGAP** is in the cytoplasm. It speeds up the hydrolysis of the bound GTP, with the help of Ran-binding proteins. RanGTP that comes out is therefore soon turned into RanGDP.

The result is a steep difference: Ran is mostly RanGTP in the nucleus and mostly RanGDP in the cytoplasm. The two classes of receptor respond to RanGTP in opposite ways.

1. **Import.** In the cytoplasm an importin binds its cargo and crosses the pore. In the nucleus RanGTP binds the importin and forces the cargo off. The importin returns to the cytoplasm with RanGTP attached; hydrolysis there frees it for another round.
2. **Export.** An exportin holds its cargo firmly only when RanGTP binds too, so the complex forms in the nucleus. After it crosses, hydrolysis in the cytoplasm breaks it up, and the exportin returns empty.
3. **Recycling.** Both cycles carry Ran out of the nucleus. A dedicated carrier, NTF2, brings RanGDP back in, and RCC1 recharges it.

![Two transport cycles across the nuclear envelope, cytoplasm above and nucleus below. On the left, importin carries cargo down through a pore, exchanges it for RanGTP in the nucleus and returns with RanGTP. On the right, exportin carries cargo and RanGTP up together, and returns alone. In both, GTP is hydrolysed only on the cytoplasmic side, and RCC1 on chromatin makes RanGTP on the nuclear side. The return of RanGDP by NTF2 is not drawn.](../../../figures/cell-biology/organelles-and-compartments/ran-transport-cycle.svg)

## Why a Ran gradient gives a cargo gradient

A small model shows that passive doors and a Ran difference are enough to concentrate cargo. Let importin be either free (concentration $I$), bound to cargo ($IC$) or bound to RanGTP ($IR$), and let all three forms cross the pores with the same permeability. Write $C$ for free cargo, $R$ for RanGTP, and the subscripts n and c for nucleus and cytoplasm. Binding is taken to be at equilibrium in each compartment, with dissociation constants $K_C$ and $K_R$:

$$
IC = \frac{I\,C}{K_C}, \qquad IR = \frac{I\,R}{K_R}.
$$

Suppose cargo crosses only with importin. In the steady state there is no net flow of cargo, so $IC_\text{n} = IC_\text{c}$. Cancelling $K_C$ gives

$$
I_\text{n} C_\text{n} = I_\text{c} C_\text{c}
\quad\Rightarrow\quad
\frac{C_\text{n}}{C_\text{c}} = \frac{I_\text{c}}{I_\text{n}} .
$$

There is no net flow of importin in all its forms either. With equal permeabilities the total is then the same on both sides; since the $IC$ terms are already equal, $I + IR$ must be equal too:

$$
I_\text{n}\left(1 + \frac{R_\text{n}}{K_R}\right) = I_\text{c}\left(1 + \frac{R_\text{c}}{K_R}\right).
$$

Combining the two,

$$
\frac{C_\text{n}}{C_\text{c}} = \frac{1 + R_\text{n}/K_R}{1 + R_\text{c}/K_R}.
$$

RanGTP occupies the importin in the nucleus, so few free importins are there to pick cargo up again, while many are available in the cytoplasm.

**Numbers.** Take $R_\text{n}/K_R = 200$ and $R_\text{c}/K_R = 0.2$, values chosen for illustration. Then $C_\text{n}/C_\text{c} = 201/1.2 \approx 168$. Real cargo reaches less if it can also leak through the pore by itself or is exported.

**Checks.** With no Ran difference, $R_\text{n} = R_\text{c}$, the ratio is exactly 1: receptors and pores alone only speed up equilibration. If the gradient is reversed, the ratio falls below 1 and import receptors would deplete the nucleus. The energy also adds up. Holding a ratio of 168 at $310\unit{K}$ costs $RT\ln 168 \approx 13\unit{kJ/mol}$ (here $R$ is the gas constant), well below the roughly $50\unit{kJ/mol}$ released by hydrolysing GTP in a cell. The GTP is spent on keeping Ran out of equilibrium, not on a push inside the pore.

## Worked example: histones for a new genome

Before it divides, a human cell copies about $6.4\times10^{9}$ base pairs, and the new DNA needs its own histones, made in the cytoplasm. With one nucleosome of eight histones for about every 200 base pairs,

$$
N = \frac{6.4\times10^{9}}{200}\times 8 \approx 2.6\times10^{8}\ \text{histones}.
$$

If they enter during $10\unit{h} = 3.6\times10^{4}\unit{s}$ through 2000 pores, each pore must admit

$$
\frac{2.6\times10^{8}}{3.6\times10^{4}\times 2000} \approx 3.6\ \text{histones per second}.
$$

A pore complex can handle up to about 1000 translocations per second, so this large delivery uses well under one per cent of the capacity, even if histones enter one at a time.

## Common mistakes and limits

- **"The pore is a pump."** It has no motor that pushes importin cargo. Energy enters through Ran, away from the crossing step.
- **"Everything large uses Ran."** Bulk messenger RNA leaves with a different receptor that does not depend directly on RanGTP; an RNA helicase on the cytoplasmic side, powered by ATP, strips the receptor off and prevents return.
- **"Nuclear proteins stay because the envelope traps them."** Small ones can leak out, and many are retained by binding to chromatin.
- **"The envelope is permanent."** In most animal cells it breaks down in mitosis and the pore complexes come apart, then both re-form around the separated chromosomes. Budding yeast, by contrast, divides its nucleus with the envelope and pores in place.
- **The model is simplified.** It ignores leakage, unequal permeabilities and slow binding. It explains the direction of transport, not the exact ratio for a given protein.

## Connections

This page adds a mechanism to the nucleus introduced in [prokaryotic and eukaryotic cells](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md). The *endoplasmic reticulum* continues the outer membrane. *Protein sorting* compares nuclear signals with those for other compartments. *Chromosomes and chromatin* explains how the DNA is packed inside, and the *cell cycle* follows the nucleus from one division to the next.
