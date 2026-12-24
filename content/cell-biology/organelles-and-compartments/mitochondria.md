---
id: cell-biology/organelles-and-compartments/mitochondria
title: "Mitochondria"
summary: "The structure of the organelle that makes most of the ATP of aerobic eukaryotic cells, its own genome, and its fusion, fission and turnover."
prerequisites: [microbiology/bacteria/prokaryotic-and-eukaryotic-cells, physiology/cell-physiology/cellular-energy-metabolism]
tags: [cell-biology, organelles, mitochondria, mitochondrial-dna, mitophagy]
aliases: [mitocondri, mitocondrio, dinamica mitocondriale]
references:
  - title: "Biology 2e, Eukaryotic Origins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66552/index.cnxml"
    license: "CC-BY-4.0"
    note: "Length 1 to 10 µm or more, shapes, one to thousands per cell, origin only from existing mitochondria, gene transfer to the nucleus, iron-sulfur clusters, Monocercomonoides."
  - title: "Mitochondrion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mitochondrion"
    license: "CC-BY-SA-4.0"
    note: "Inner membrane about 5 times the outer in liver, protein to lipid ratios, cardiolipin, 1000 to 2000 per liver cell, 16 kb human mtDNA with 37 genes, code differences, cytochrome c."
  - title: "Mitochondrial Dynamics and Mitophagy in Skeletal Muscle Health and Aging"
    author: "Jean-Philippe Leduc-Gaudet, Sabah N. A. Hussain, Esther Barreiro, Gilles Gouspillou"
    url: "https://doi.org/10.3390/ijms22158179"
    license: "CC-BY-4.0"
    note: "Mfn1, Mfn2 and Opa1 in fusion, Drp1 and its adaptors in fission, PINK1 and Parkin on depolarised mitochondria, Parkin-independent routes, effects of deletions in mouse muscle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A **mitochondrion** is a compartment within a compartment: a space bounded by two membranes, in which the inner one is much larger than the outer and is packed into folds. The reason to care about this shape is that respiration is a membrane process. Electron transport pumps protons across a sheet that ions cannot easily cross, and [ATP synthase uses their return](../../physiology/cell-physiology/cellular-energy-metabolism.md). The more sheet a cell has, the more machinery it can hold. In aerobic eukaryotic cells that rely on respiration, this is where most of the ATP is made.

Two further ideas complete the picture. Mitochondria descend from bacteria, and still carry a small genome of their own. And they are not fixed beans floating in the cytosol: they fuse, divide, move and are destroyed, so that a cell has a changing *population* of them rather than a set of permanent parts.

## Two membranes, two spaces

Going from the cytosol inwards one meets four regions, two membranes and two spaces, shown in part a of the figure.

- **Outer membrane.** About equal weights of protein and lipid, pierced by channel proteins called **porins**. Ions and small metabolites pass through them; most folded proteins do not.
- **Intermembrane space.** Because of the porins, its small molecules are similar to those of the cytosol, but its proteins are different. One of them is cytochrome c, the mobile electron carrier.
- **Inner membrane.** More than three parts of protein to one of lipid by weight, and rich in **cardiolipin**, a phospholipid with four fatty acid chains instead of two. It holds the respiratory complexes and ATP synthase. Protons, ATP, ADP and pyruvate cross it only slowly unless a specific transport protein carries them, and this is what allows a proton gradient to last.
- **Matrix.** The innermost space, with the enzymes of the citric acid cycle and of fatty acid oxidation, the mitochondrial DNA and the mitochondrial ribosomes.

The folds of the inner membrane are the **cristae**. They are not separate sacs: each is joined to the rest of the inner membrane by a narrow neck, and the space inside it is continuous with the intermembrane space. Protons are therefore pumped from the matrix into the cristae and into the space around them. Cells with a high demand for ATP, such as those of heart muscle, tend to have mitochondria with densely packed cristae.

![Part a: a mitochondrion in section. The inner membrane is one continuous line that folds inwards to form the cristae, so the space inside a crista opens into the intermembrane space; the matrix, shaded, holds small rings of DNA and ribosomes. Part b: fusion joins mitochondria and mixes their contents, fission separates them, and a fragment that has lost its membrane potential Δψ (dashed outline) can be enclosed in an autophagosome and digested in a lysosome. The proteins listed are those of mammals.](../../../figures/cell-biology/organelles-and-compartments/mitochondrion-structure-and-dynamics.svg)

## Worked example: how much membrane do the cristae add?

Take a mitochondrion shaped like a rod with rounded ends, of total length $L = 2.0\unit{\mu m}$ and diameter $d = 0.50\unit{\mu m}$. The two half-spheres at the ends have area $\pi d^2$, and the cylinder between them $\pi d(L-d)$, so the outer membrane has area

$$
A_\text{out} = \pi d^2 + \pi d (L - d) = \pi d L = \pi \times 0.50 \times 2.0 = 3.1\unit{\mu m^2}.
$$

In liver mitochondria the inner membrane has about five times the area of the outer one, that is $5 \times 3.14 = 15.7\unit{\mu m^2}$. If about $3.1\unit{\mu m^2}$ of this simply lines the outer membrane, the cristae must supply the other $12.6\unit{\mu m^2}$.

Is that possible in so small a space? Model each crista as a flat disc of diameter $0.40\unit{\mu m}$ with two faces:

$$
A_\text{crista} = 2 \times \frac{\pi (0.40)^2}{4} = 0.25\unit{\mu m^2},
\qquad
N = \frac{12.6}{0.25} \approx 50 .
$$

Fifty discs along $2.0\unit{\mu m}$ sit $2.0/50 = 0.040\unit{\mu m} = 40\unit{nm}$ apart. This is a check on the claim. A bilayer is only about $5\unit{nm}$ thick, so two membranes, the gap inside the crista and a layer of matrix still fit into $40\unit{nm}$, but without much room to spare. The factor of five needs closely stacked folds, which is what electron micrographs show.

Now scale up to a liver cell with $1500$ such mitochondria. The total inner membrane is $1500 \times 15.7 \approx 23\,600\unit{\mu m^2}$. The surface of a smooth sphere $20\unit{\mu m}$ across, about the size of the cell, is $4\pi(10)^2 \approx 1260\unit{\mu m^2}$. The cell carries roughly nineteen times more respiratory membrane than it could have on a smooth surface. (Real liver cells have microvilli, which lower the ratio.)

## A small genome and a borrowed proteome

Human mitochondrial DNA is a circle of about 16 thousand base pairs, present in several copies in each mitochondrion. It has 37 genes: 13 for proteins, 22 for transfer RNAs and 2 for ribosomal RNAs. The 13 proteins are all subunits of the respiratory complexes or of ATP synthase, and they are translated in the matrix on mitochondrial ribosomes. The genetic code used there differs slightly from the standard one: in human mitochondria UGA codes for tryptophan instead of stopping translation. Size and gene content vary widely among eukaryotes, and plants have much larger mitochondrial genomes.

Thirteen proteins cannot build the organelle. A study of human heart mitochondria identified 615 different proteins, so genes in the mitochondrial DNA account for at most $13/615 \approx 2\,\%$ of that list. The rest are encoded in the nucleus, made on cytosolic ribosomes and imported through protein translocases in the two membranes. The likely history is that many genes of the bacterial ancestor moved to the host's nucleus over evolutionary time, while others were lost. As a result:

- a mitochondrion cannot live outside the cell;
- the respiratory chain is built from two genomes, and a fault in either can impair it. In humans complexes I, III, IV and ATP synthase are mixtures, while complex II is entirely nuclear.

## Growth, fusion and fission

Cells do not make mitochondria from scratch. Existing ones grow by importing proteins and lipids and then divide; at cell division they are shared out with the cytoplasm. A mitochondrion is commonly $1$ to $10\unit{\mu m}$ long, but the shape ranges from short ovals to branched networks, and depends on the balance of two opposite processes, best known in mammals.

**Fusion** happens in two steps, because there are two membranes. Mitofusins (Mfn1 and Mfn2) on the outer membranes of two mitochondria join these first; then Opa1 joins the inner membranes. The matrices mix. A mitochondrion with a damaged protein or a mutated DNA molecule can then be supplied with working copies by its partner, which is called *complementation*.

**Fission** is carried out by Drp1, a protein of the dynamin family. It is recruited from the cytosol by adaptors on the outer membrane, assembles in a ring or spiral around the organelle, and uses the energy of GTP hydrolysis to constrict it. Fission yields pieces small enough to be moved along the cytoskeleton, shared between daughter cells, or removed.

Neither process is good or bad in itself. In mice, deleting both mitofusins in skeletal muscle impairs mitochondrial function and exercise performance, and deleting Drp1 also causes muscle wasting.

## Turnover: how a cell recognises a bad mitochondrion

Damaged mitochondria are enclosed in a double membrane, the autophagosome, and digested in lysosomes. This selective autophagy is called **mitophagy**. The best studied route uses the membrane potential as a test of quality:

1. In a healthy mitochondrion, the kinase PINK1 is imported towards the inner membrane and quickly degraded. This import needs the membrane potential.
2. If the potential collapses, import stops and PINK1 accumulates on the outer membrane.
3. There it recruits and activates Parkin, an enzyme that attaches ubiquitin to outer membrane proteins, mitofusins included. With its mitofusins marked for destruction, the damaged piece is less able to fuse back into the network.
4. Adaptor proteins bind the ubiquitin and bring the autophagosome.

Much of this scheme was worked out in cultured cells treated with uncouplers, and other routes work without Parkin, so it should not be taken as the universal mechanism.

## Common mistakes and limits

- **"Mitochondria make all the ATP."** Glycolysis makes some in the cytosol, and mature human red blood cells, which have no mitochondria, depend on it.
- **"Making ATP is their only job."** They also assemble iron–sulfur clusters, take up calcium, and release cytochrome c, which can trigger programmed cell death.
- **"Plants have chloroplasts instead."** Plant cells have both.
- **"Every eukaryote has them."** Some anaerobic species keep only reduced relatives of mitochondria, and in the protist *Monocercomonoides* no trace has been found.
- **Counting mitochondria.** In a network that fuses and divides, the number at one instant says little; total volume or membrane area is a better measure.

## Connections

This page adds structure to [Cellular energy metabolism](../../physiology/cell-physiology/cellular-energy-metabolism.md), and develops one organelle from [Prokaryotic and eukaryotic cells](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md). *Chloroplasts and plastids* describes the other organelle with a bacterial ancestor, *Extranuclear inheritance* follows mitochondrial DNA from parent to offspring, and *Origin of eukaryotes* discusses how the merger may have happened. The role of cytochrome c in cell death is treated in [Apoptosis](../../pathology/cell-injury/apoptosis.md).
