---
id: cell-biology/cell-division/chromosomes-and-chromatin
title: "Chromosomes and chromatin"
summary: "How two metres of DNA fit in a nucleus: nucleosomes, loops and territories, and the parts every linear chromosome needs."
prerequisites: [cell-biology/organelles-and-compartments/nucleus-and-nuclear-pores]
tags: [cell-biology, chromatin, chromosomes, nucleosome, dna-packing]
aliases: ["Cromosomi e cromatina", "Nucleosoma", "Cromatina"]
references:
  - title: "Biology 2e, Cell Division"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66477/index.cnxml"
    license: "CC-BY-4.0"
    note: "Two metres of DNA in 46 chromosomes, 2 nm helix, octamer of histones, sevenfold shortening by nucleosomes, 1 µm sister chromatids, cohesin, centromere."
  - title: "Biology 2e, DNA Replication in Eukaryotes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66391/index.cnxml"
    license: "CC-BY-4.0"
    note: "Why lagging-strand synthesis leaves chromosome ends short; human repeat TTAGGG; telomerase and its RNA template."
  - title: "Chromatin"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chromatin"
    license: "CC-BY-SA-4.0"
    note: "147 bp per core, linker of 20 to 60 bp, H1 at entry and exit, 10 to 11 nm fibre, 30 nm fibre in living cells debated."
  - title: "Taking cohesin and condensin in context"
    author: "Yuen, Gerton"
    url: "https://doi.org/10.1371/journal.pgen.1007118"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: SMC rings, loop extrusion as a model, CTCF, domains lost without cohesin while compartments remain, territories."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A human cell keeps about two metres of DNA in a nucleus about a hundredth of a millimetre across or less. The surprising part is where the difficulty lies. The DNA takes up little of the available *volume*: it is extremely long, but only 2 nm thick. The difficulty is *order*. A thread that long must be kept from tangling, read at thousands of chosen places, copied once, and then pulled apart into two exact sets. The cell meets these demands by leaving very little of the thread bare. DNA in the nucleus is wound on proteins, gathered into loops, and kept in a region of its own for each molecule.

## What the words mean

A **chromosome** is one long DNA molecule together with the proteins bound to it. In most eukaryotes the DNA in the nucleus is divided among several linear chromosomes; a typical human body cell has 46, in 23 pairs. **Chromatin** is the material they are made of: DNA, histones, and many other proteins and RNAs. A chromosome is therefore an object, and chromatin is its substance, at every stage of the cell's life.

After its DNA has been copied, a chromosome consists of two identical DNA molecules, the **sister chromatids**, held together by protein rings called cohesin. It is still counted as one chromosome until the sisters separate.

## Level one: the nucleosome

The backbone of DNA carries a negative charge on every phosphate, so a bare molecule repels itself and resists being folded. **Histones** are small proteins rich in the positively charged amino acids lysine and arginine. Eight of them, two copies each of H2A, H2B, H3 and H4, form a spool, and about 147 base pairs of DNA wrap around it in a little under two turns. Spool and wrapped DNA make the **nucleosome core**, a disc about 11 nm across. A stretch of **linker DNA**, commonly 20 to 60 base pairs, leads to the next one. A fifth histone, H1, often sits where the DNA enters and leaves the spool.

Most contacts are with the backbone, so nearly any sequence can be packed, although some bend around the spool more easily than others. The ends of the histones, the *tails*, stick out of the disc. Enzymes attach and remove chemical groups on them, and other enzymes use ATP to slide or eject nucleosomes. Packing is thus also a means of control, since it decides which sites are exposed.

## Level two: a flexible chain folded into loops

Textbooks often draw the string of nucleosomes coiled into a regular fibre 30 nm wide. Such fibres form in the test tube, but whether they are common in living cells is debated: imaging of many cell types shows an irregular, moving chain of nucleosomes instead.

The next level that is well supported is the **loop**. Cohesin, besides holding sisters together, can bring two distant points of the same DNA molecule side by side. In the leading model, *loop extrusion*, a cohesin complex binds the chain and uses ATP to reel it in, so that a loop grows until the complex falls off or meets an obstacle. In mammals the usual obstacle is CTCF, a protein that binds specific sequences and stops cohesin when it faces it. Between such boundaries lie **topologically associating domains**, stretches typically below a million base pairs whose parts touch one another more often than they touch their neighbours. Two observations support the model: loops disappear when cohesin is removed, and return when it is restored. A domain is an average over many cells, and a single cell need not show it.

## Level three: compartments and territories

On a larger scale, chromatin sorts itself by type. **Euchromatin** is looser and contains most of the active genes; **heterochromatin** is denser, poor in transcription, and often lies against the nuclear envelope or around the nucleolus. This sorting persists when cohesin is lost, so it must have another cause, probably attraction between chromatin of the same kind.

Finally, each chromosome of an interphase nucleus tends to occupy its own region, its **chromosome territory**, instead of mixing freely with the rest. Neighbours mingle at their borders.

![Upper row, four levels of packing, each at its own scale: the double helix, nucleosomes joined by linker DNA, a loop of nucleosomes with a cohesin ring at its base, and a nucleus where chromosomes A to E keep to separate territories around a grey nucleolus. Lower row: a linear chromosome with a telomere at each end, one centromere and several origins (diamonds), and the same chromosome replicated and condensed, with a kinetochore on each sister chromatid.](../../../figures/cell-biology/cell-division/chromatin-packing-and-chromosome-parts.svg)

## Worked example: the budget of a human nucleus

Take a diploid genome of $6.2\times10^{9}$ base pairs, each adding $0.34\unit{nm}$ to the helix:

$$L = 6.2\times10^{9}\times 0.34\times10^{-9}\unit{m} \approx 2.1\unit{m}.$$

**Volume.** Treat the helix as a cylinder of radius $1\unit{nm}$:

$$V = \pi\,(10^{-9}\unit{m})^2\times 2.1\unit{m} \approx 6.6\times10^{-18}\unit{m^3} = 6.6\unit{\mu m^3}.$$

A spherical nucleus $6\unit{\mu m}$ in diameter has a volume of $113\unit{\mu m^3}$, so the bare DNA fills about 6% of it. For a diameter of $10\unit{\mu m}$ the share falls to 1.3%.

**Nucleosomes.** With one nucleosome every 195 base pairs (147 wrapped and 48 of linker) the genome needs $6.2\times10^{9}/195 \approx 3.2\times10^{7}$ of them, about 32 million spools, and eight histones for each.

**Shortening.** Those 195 base pairs would measure $195\times0.34 = 66\unit{nm}$ if straight. If the beads touch, they occupy about $10\unit{nm}$ along the chain, so the chain is 6 to 7 times shorter than the DNA. This agrees with the factor of about seven usually quoted.

**The free coil.** A long flexible molecule in solution does not stay straight; it wanders like a random walk. For DNA the independent steps are about $b = 100\unit{nm}$ long. A chromosome of 250 million base pairs, close to the largest human one, has $L = 85\unit{mm}$, hence $N = L/b = 8.5\times10^{5}$ steps, and its ends would lie at a typical distance

$$\sqrt{N}\,b = \sqrt{8.5\times10^{5}}\times 0.1\unit{\mu m} \approx 92\unit{\mu m}.$$

One bare chromosome, left to itself, would spread over a region some ten times wider than the nucleus. In this sense DNA "does not fit": the obstacle is its sprawl, not its volume.

## The condensed chromosome

Before division the packing changes. Cohesin leaves most of the chromosome arms in many animal cells, and a related ring complex, **condensin**, builds dense arrays of loops along each chromatid. The molecule of $85\unit{mm}$ above ends as a rod roughly $10\unit{\mu m}$ long, a shortening of about 8500 times. Compare this with the factor of seven from nucleosomes: most of the length is taken up by folding the chain sideways into loops, not by winding it on spools. Rods a few micrometres long can be sorted within a cell; threads of centimetres cannot.

## The parts a linear chromosome needs

A piece of DNA survives as a linear chromosome through many divisions if it has three kinds of element.

1. **Origins of replication**, where copying starts. Large chromosomes have many. A single origin would send out two forks, and at an assumed 2000 base pairs per minute for each they would need $250\times10^{6}/4000 = 62\,500$ minutes, about 43 days, for our example.
2. **A centromere**, where the **kinetochore** assembles, the protein structure that grips the spindle. In most species its position is marked by a special form of histone H3, called CENP-A, more than by a fixed sequence; budding yeast, with a short defined sequence, is a well-known exception. Without a centromere a fragment is shared out by chance and soon lost. With two active ones it may be pulled both ways and broken.
3. **Telomeres**, the ends. They solve two problems. The machinery that copies DNA cannot finish the extreme end of the lagging strand, so ends without upkeep shorten at each round; the enzyme telomerase, where it is active, adds repeats (TTAGGG in humans). And a natural end must not be mistaken for a break: telomeric proteins hide it from the repair systems, which would otherwise join chromosomes together.

Circular chromosomes, as in most [bacteria](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md), have no ends and need no telomeres.

## Common mistakes and limits

- **"Chromosomes appear at division."** They become *visible* then. Each one exists, as a separate molecule, throughout the cycle.
- **"An X shape is a pair of homologues."** The two rods of an X are sister chromatids, copies of one molecule. Homologues, one from each parent, are different molecules and carry similar but not identical sequences.
- **"Packed means silent."** Active genes also carry nucleosomes. What differs is their spacing, their chemical marks and their neighbours.
- **"All eukaryotes do it alike."** Yeast and the nematode *Caenorhabditis elegans* lack CTCF. Some species, *C. elegans* among them, attach the spindle along the whole chromosome instead of at one centromere. In the sperm of many animals protamines replace most histones.
- The random coil above ignores the walls of the nucleus, the proteins, and the fact that DNA cannot pass through itself without help from topoisomerases. It gives a scale, not a structure.

## Connections

The page starts from the compartment described in [nucleus and nuclear pores](../organelles-and-compartments/nucleus-and-nuclear-pores.md), through whose pores newly made histones enter. *Mitosis* uses the condensed chromatids, cohesin and the kinetochore. *Cellular senescence and telomeres* follows the ends as they shorten, and *Histone modifications* and *DNA methylation* explain the marks that open and close chromatin. *DNA as the genetic material* tells how the thread, and not its spools, was recognised as the carrier of heredity.
