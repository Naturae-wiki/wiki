---
id: developmental-biology/early-development/cleavage-and-blastula
title: "Cleavage and blastula"
summary: "Rapid divisions without growth that turn the egg into many cells, the patterns set by yolk, and the first cavities."
prerequisites: [developmental-biology/early-development/fertilisation, cell-biology/cell-division/mitosis]
tags: [developmental-biology, cleavage, blastula, blastocyst, yolk, mid-blastula-transition]
aliases: [segmentazione, blastula, blastocisti]
references:
  - title: "Biology 2e, Fertilization and Early Embryonic Development"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66678/index.cnxml"
    license: "CC-BY-4.0"
    note: "Cleavage without increase in mass, blastomeres, blastula of over 100 cells, holoblastic and meroblastic cleavage, inner cell mass and trophoblast."
  - title: "Biology 2e, Features Used to Classify Animals"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66578/index.cnxml"
    license: "CC-BY-4.0"
    note: "Spiral and radial cleavage, determinate and indeterminate development, twins from separated blastomeres."
  - title: "Temporal Gradients Controlling Embryonic Cell Cycle"
    author: "Boyang Liu, Han Zhao, Keliang Wu, Jörg Großhans"
    url: "https://doi.org/10.3390/biology10060513"
    license: "CC-BY-4.0"
    note: "13 fast cycles in Drosophila, 12 in Xenopus, 4 min S phases, extra cycle in haploids, 70 and 76 to 124 per cent DNA, limiting factors, Chk1, mouse gap phases."
  - title: "The Xenopus Oocyte System: Molecular Dynamics of Maturation, Fertilization, and Post-Ovulatory Fate"
    author: "Ken-Ichi Sato"
    url: "https://doi.org/10.3390/biom16010022"
    license: "CC-BY-4.0"
    note: "Diameter of the Xenopus laevis egg, about 1.2 mm."
  - title: "Unraveling the regulative development and molecular mechanisms of identical sea urchin twins"
    author: "Haruka Suzuki, Junko Yaguchi, Koki Tsuyuzaki, Shunsuke Yaguchi"
    url: "https://doi.org/10.1038/s41467-025-63111-z"
    license: "CC-BY-4.0"
    note: "Sea urchin blastomeres isolated at the 2-cell stage each develop into a complete individual."
  - title: "Cleavage (embryo)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cleavage_(embryo)"
    license: "CC-BY-SA-4.0"
    note: "Yolk types and patterns, mammalian divisions every 12 to 24 h, compaction, sodium pumping into the blastocyst, start of transcription in mouse and human."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A fertilised egg is one very large cell with one small nucleus. An embryo needs many cells of ordinary size, which can move, stick together and become different. **Cleavage** makes the change by cutting. The egg divides again and again, but the embryo as a whole does not grow, so each generation of cells is smaller than the last. It is like slicing a loaf: the number of slices increases, the amount of bread does not.

The cells produced are called **blastomeres**. Cleavage commonly leads to a **blastula**, a stage of a hundred to many thousands of cells, often arranged around a cavity.

## A cell cycle without growth

In a growing tissue a cell roughly doubles its mass before it divides. Early blastomeres of many animals skip this. Their cycle alternates DNA replication and [mitosis](../../cell-biology/cell-division/mitosis.md) with almost no gap phases between. This is possible because the egg was stocked during [gametogenesis](gametogenesis.md) with proteins, messenger RNAs and building blocks. The genes of the embryo itself are at first nearly silent.

The result is speed. In the fruit fly *Drosophila melanogaster* the first replication phases take about four minutes, against several hours in a typical cell of an adult mammal. Many starting points of replication are used at the same time. The divisions are also nearly synchronous.

## What repeated halving does

Let a spherical egg have diameter $d_0$ and volume $V$, and let every cell divide into two equal, roughly spherical cells. After $n$ rounds there are $N = 2^n$ cells. Because $V$ is constant, each has volume $V/2^n$. Volume varies as the cube of the diameter, hence

$$
d_n = d_0\,2^{-n/3} .
$$

The diameter halves every *three* divisions, not every one. The total cell surface is $N\pi d_n^2$, so

$$
A_n = 2^n\,\pi d_0^2\,2^{-2n/3} = A_0\,2^{n/3} .
$$

**Worked example.** The egg of the frog *Xenopus laevis* is about $1.2\unit{mm}$ across and goes through 12 fast divisions. That gives $2^{12} = 4096$ cells with a mean diameter of $1200\times2^{-4} = 75\unit{\mu m}$. The total surface rises by a factor $2^4 = 16$, from $\pi(1.2)^2 = 4.5\unit{mm^2}$ to $72\unit{mm^2}$. Cleavage adds no mass, but it needs a great deal of new membrane, supplied largely from material stored in the egg.

**Check.** At $n = 0$ the formulas return $d_0$ and $A_0$. Total volume is $2^n d_n^3 = d_0^3$, as required. Real frog cells are unequal, smaller at the top and larger at the bottom, so $75\unit{\mu m}$ is only an average.

## How the embryo knows when to stop

The DNA doubles at each round while the cytoplasm does not. The ratio of DNA to cytoplasm therefore doubles too, and can act as a clock. Suppose that fast cycles end once the ratio reaches a threshold. If an embryo starts with a fraction $f$ of the normal diploid amount of DNA, the ratio after $n$ rounds is proportional to $f\,2^n$. A haploid embryo has $f = 1/2$, and

$$
\tfrac12\,2^{\,n+1} = 2^{\,n} ,
$$

so it should need exactly *one more* round to reach the same value. This is what is seen: diploid flies make 13 fast nuclear cycles, haploid ones 14.

Experiments with fly embryos that have intermediate amounts of DNA locate the threshold. With 76 per cent of the normal amount there are still 13 cycles; below 70 per cent there is an extra one. The threshold is therefore near $f_\text{c} = 0.73$ of the value a diploid reaches after 13 rounds. The same rule predicts a cycle *fewer* only above $2f_\text{c} = 1.46$. Embryos with 124 per cent of the normal DNA, below that limit, indeed make the usual 13.

The molecular reading of the ratio involves substances laid down in limited amounts, such as replication factors, free histones and DNA precursors. As DNA accumulates it uses them up. Replication slows, a checkpoint kinase (Chk1) restrains the cell cycle, and gap phases appear. Around the same time the embryo's own genes are switched on in large numbers and maternal RNAs are removed. This is the **mid-blastula transition**. The ratio is not the only timer: many genes switch on at the normal time in haploid embryos too.

![Top, four patterns of cleavage, not to scale, with yolk shaded: equal cells in a sea urchin, small upper and large lower cells in a frog, a disc of cells on the yolk in a bird, nuclei below the surface in an insect. Bottom, ratio of DNA to cytoplasm in fly embryos relative to the threshold, on a doubling scale. The diploid (circles) crosses it at division 13; the haploid (squares), with half the DNA, crosses it one division later.](../../../figures/developmental-biology/early-development/cleavage-patterns-and-dna-ratio.svg)

## Yolk shapes the pattern

Yolk is a store of protein and lipid. Its dense granules hinder the cleavage furrow. Where yolk is plentiful, division is slow or incomplete. Eggs often have a **vegetal** pole, rich in yolk, and an opposite **animal** pole.

| Yolk | Cleavage | Examples |
|---|---|---|
| Little, evenly spread | complete, cells often similar | sea urchins, many mammals |
| Moderate, towards the vegetal pole | complete, unequal | frogs |
| Very abundant, filling most of the egg | partial, in a disc | birds, many fishes |
| In the centre | partial, at the surface | most insects |

Complete cleavage is called **holoblastic**, partial cleavage **meroblastic**. In a hen's egg only a small disc on the yolk divides. In *Drosophila* the nuclei divide 13 times without cytokinesis. Most move to the surface, where membrane then grows in between some 6000 of them and makes a single layer of cells almost at once.

The orientation of the spindles adds a second difference. In **radial** cleavage, as in sea urchins, tiers of cells lie directly above one another. In **spiral** cleavage, found in many molluscs and annelids, spindles are tilted and each upper cell sits over the groove between two lower ones. In mammals the two cells of the first division often divide in different planes, called **rotational** cleavage.

Embryos also differ in how early the fate of cells is fixed. Separate the first two cells of a sea urchin, and each can form a complete, smaller larva. In many spirally cleaving animals, and in nematodes, an isolated cell forms only part of the body, because the first divisions already share out different maternal substances or signals.

## The first cavity

In many blastulas the outer cells become a sealed epithelium. They pump ions, mainly sodium, inwards, and water follows by [osmosis](../../physiology/cell-physiology/osmosis-and-cell-volume.md). Fluid gathers in a space, the **blastocoel**. A sea urchin has one layer of cells around a large central blastocoel. In a frog the blastocoel lies in the animal half, under a roof a few cells thick, above a mass of yolky cells. The cavity gives cells room to move inwards at gastrulation and keeps groups of cells apart that would otherwise signal to each other too early.

## Mammals: slow and different

The egg of a placental mammal has little yolk and cleaves slowly, with divisions roughly 12 to 24 hours apart that soon lose synchrony. Gap phases are present from early on in the mouse. The embryo's genes start early as well: mainly at the two-cell stage in the mouse, around the eight-cell stage in humans. The threshold model above does not describe these embryos.

At about the eight-cell stage in the mouse, the cells flatten against each other, held by E-cadherin. This is **compaction**. Cells on the outside and inside then take different paths. The outer ones form the **trophoblast**, which pumps fluid inwards and will contribute to the placenta. The inner ones form the **inner cell mass**, the source of the embryo itself and of some of its membranes. The whole is a **blastocyst**. It resembles a blastula with a cavity, but its outer wall, the trophoblast, does not normally become part of the body.

## Common mistakes and limits

- **"The embryo grows during cleavage."** Cell number grows; total mass does not, and may fall slightly as stores are burned.
- **"Cells halve in diameter at each division."** They halve in volume.
- **"Every blastula is a hollow ball."** A bird's is a flat disc, and a fly's has yolk where the cavity would be.
- **"Protostomes cleave spirally and deuterostomes radially."** This is a rough guide. Insects are protostomes without spiral cleavage, and mammals are deuterostomes with a rotational pattern.
- **"More yolk means a more advanced animal."** Yolk reflects how the embryo is fed. Most mammals, nourished through a placenta, have less of it than their egg-laying relatives.

## Connections

Cleavage applies [mitosis](../../cell-biology/cell-division/mitosis.md) to a cell activated by [fertilisation](fertilisation.md). The return to ordinary proportions between nucleus and cytoplasm can be compared with [cell size and surface-to-volume ratio](../../cell-biology/organelles-and-compartments/cell-size-and-surface-to-volume-ratio.md). *Gastrulation* starts from the blastula and moves its cells into layers; the differences in yolk seen here explain why it looks so different in a sea urchin, a frog and a bird. How cells that receive different contents become different types is the subject of *Cell differentiation*.
