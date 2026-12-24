---
id: cell-biology/cell-division/mitosis
title: "Mitosis"
summary: "The stages by which duplicated chromosomes are shared equally between two nuclei, the spindle and its forces, and the division of the cytoplasm."
prerequisites: [cell-biology/cell-division/cell-cycle, cell-biology/cell-division/chromosomes-and-chromatin, cell-biology/trafficking-and-cytoskeleton/microtubules]
tags: [cell-biology, mitosis, spindle, kinetochore, cytokinesis]
aliases: ["Mitosi", "Fuso mitotico", "Citodieresi"]
references:
  - title: "Biology 2e, The Cell Cycle"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66478/index.cnxml"
    license: "CC-BY-4.0"
    note: "Order and content of the five stages, polar and astral microtubules, contractile ring and cleavage furrow, phragmoplast and cell plate."
  - title: "Anaphase A: Disassembling Microtubules Move Chromosomes toward Spindle Poles"
    author: "Charles L. Asbury"
    url: "https://doi.org/10.3390/biology6010015"
    license: "CC-BY-4.0"
    note: "Review found through PubMed: speeds 1.2 and flux 0.2 µm/min in PtK1 and pig cells, 700 pN stall force, drag near 0.1 pN, curling protofilaments."
  - title: "Kinetochore"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kinetochore"
    license: "CC-BY-SA-4.0"
    note: "One microtubule per kinetochore in budding yeast, 15 to 35 in mammals; Ndc80, Aurora B, syntelic and merotelic attachment, Mad2 and Cdc20."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a cell enters mitosis its DNA has already been copied. What remains is a problem of sorting: from each duplicated chromosome, one copy must go to each side, for every chromosome, with no copy lost and none sent twice. The cell solves it without counting. It keeps the two copies tied together, attaches them to machinery that pulls in opposite directions, waits until every pair is attached, and only then cuts the ties. **Mitosis** is this division of the nucleus. It is usually followed by **cytokinesis**, the division of the rest of the cell.

## What is conserved

A diploid cell with $2n$ chromosomes enters mitosis with $2n$ chromosomes of two sister chromatids each, that is $4n$ DNA molecules. Each daughter nucleus receives $2n$ chromosomes of one DNA molecule each. For a human cell the numbers are 46 chromosomes and 92 molecules before, 46 and 46 in each nucleus after. Apart from rare errors of copying or sorting, both nuclei hold the same genetic information as the parent. The promise covers the nucleus only: mitochondria and other parts of the cytoplasm are shared roughly, and in some divisions very unequally.

## The stages

The stages are names for parts of a continuous process. The description fits a typical animal cell.

1. **Prophase.** Condensin folds the chromatin into compact chromatids, and the nucleolus disperses. The two centrosomes, copied earlier in the cycle, move apart and nucleate many short, rapidly changing microtubules.
2. **Prometaphase.** The nuclear envelope breaks down, so microtubules can reach the chromosomes. They grow and shrink from the poles until some meet a **kinetochore**, the protein plate built on the centromere of each chromatid.
3. **Metaphase.** Every chromosome is **bi-oriented**, with sister kinetochores attached to opposite poles. The pulls balance near the middle, and the chromosomes line up on the metaphase plate.
4. **Anaphase.** The cohesin that joins the sisters is cut, and each chromatid, now a chromosome in its own right, moves to its pole.
5. **Telophase.** Envelopes form around the two sets, the chromosomes decondense, nucleoli return and the spindle is taken apart.

![Upper row: the five stages in a cell with two chromosomes, a long one (red) and a short one (blue); white dots are kinetochores, green discs the spindle poles, ochre dots the cut ends of the contractile ring. Lower graph: distances computed for the model cell of the worked example. The kinetochores approach the poles for four minutes, while the poles move apart throughout, so the sisters separate fast at first and more slowly later.](../../../figures/cell-biology/cell-division/mitosis-stages-and-anaphase-distances.svg)

## The spindle and its forces

The spindle is built of [microtubules](../trafficking-and-cytoskeleton/microtubules.md) with their minus ends near the poles and their plus ends pointing away. They fall into three groups. **Kinetochore microtubules** end on a chromosome: one per kinetochore in budding yeast, about 15 to 35 in mammals. **Interpolar microtubules** from the two poles overlap in the middle. **Astral microtubules** reach towards the cell surface and help to position the spindle.

Several forces act at once.

- **Pulling by shrinking ends.** At a kinetochore, ring-like or fibrous complexes, Ndc80 among them, hold on to a microtubule whose tip is losing subunits. As the tip shortens, its protofilaments curl outward and release strain that was stored when GTP was hydrolysed. The kinetochore keeps its grip and is carried towards the pole. The fuel was therefore spent during assembly, and disassembly does the work.
- **Flux.** In many cells the microtubules also slide bodily towards the poles while losing subunits at their minus ends.
- **Sliding apart.** Motors of the kinesin-5 family cross-link antiparallel interpolar microtubules and walk towards both plus ends, which pushes the poles apart.
- **Pushing on the arms.** Motors bound to the chromosome arms, and growing microtubules that strike them, push chromosomes away from the poles.

Movement towards the poles is called **anaphase A**, and movement of the poles away from each other **anaphase B**. Cells combine them in different proportions.

## How attachment errors are corrected

First contacts are made partly by chance. Suppose, as a crude model, that each kinetochore were caught by either pole with equal probability. A pair would then be bi-oriented with probability $1/2$, and all 46 human chromosomes together with probability $2^{-46}\approx 1.4\times10^{-14}$. The geometry of back-to-back kinetochores makes the real odds better, but correct sorting plainly needs correction.

Correction works through tension. If both sisters are held by the same pole (*syntelic* attachment), nothing pulls them apart. The kinase Aurora B, which sits between the sister kinetochores, then phosphorylates Ndc80 and loosens the grip, and the kinetochore tries again. When attachment is to opposite poles, tension draws the kinetochores away from the enzyme and the grip becomes firm. Wrong attachments are thus unstable and right ones last.

Meanwhile each unattached kinetochore produces a "wait" signal, the **spindle checkpoint**. Mad2 and its partners block Cdc20, the activator of a ubiquitin ligase called APC/C. When the last kinetochore is occupied the signal fades, and APC/C marks two proteins for destruction: *securin*, which frees the protease separase to cut cohesin, and cyclin B, whose loss lets the cell leave mitosis. Because destruction cannot be undone, the step is sharp and one-way.

## Worked example: the speed and the force of anaphase

Take a model spindle $12\unit{\mu m}$ long, with kinetochores $6\unit{\mu m}$ from each pole. Let them approach the pole at $1.2\unit{\mu m/min}$, a speed measured in cultured pig and rat kangaroo kidney cells, for 4 minutes, while the poles separate at an assumed $1.0\unit{\mu m/min}$ for 6 minutes. With $P$ the distance between poles and $D$ that from kinetochore to pole, the sisters are $S = P - 2D$ apart.

- After 4 min: $P = 16\unit{\mu m}$, $D = 6 - 4.8 = 1.2\unit{\mu m}$, so $S = 13.6\unit{\mu m}$.
- After 6 min: $P = 18\unit{\mu m}$, $D$ unchanged, so $S = 15.6\unit{\mu m}$.

Anaphase A contributed $2\times4.8 = 9.6\unit{\mu m}$ and anaphase B $6\unit{\mu m}$, which add up to $15.6\unit{\mu m}$ as they must.

**Subunits lost.** In those cells flux accounts for $0.2\unit{\mu m/min}$, so $1.0\unit{\mu m/min}$ is lost at the plus end. A microtubule of 13 protofilaments with dimers $8\unit{nm}$ long has $13\times125 = 1625$ dimers per micrometre, and therefore sheds about 27 a second.

**Force.** How hard is it to drag a chromosome? Model it as a sphere of radius $r = 1.5\unit{\mu m}$ in a fluid of viscosity $\eta = 0.3\unit{Pa\,s}$, an assumed value some 300 times that of water. Stokes' law with $v = 1.2\unit{\mu m/min} = 2.0\times10^{-8}\unit{m/s}$ gives

$$F = 6\pi\eta r v = 6\pi(0.3)(1.5\times10^{-6})(2.0\times10^{-8})\unit{N} \approx 1.7\times10^{-13}\unit{N} = 0.17\unit{pN}.$$

Published drag estimates are close, near $0.1\unit{pN}$. Yet a classic needle experiment on grasshopper spermatocytes (cells in meiosis, with a similar spindle) needed about $700\unit{pN}$ to stop a chromosome, some 4000 times our estimate. Laser-trap work on crane flies and flatworms suggests stall forces perhaps a hundred times lower, though its calibration is uncertain; even these exceed the drag. The spindle is thus far stronger than transport requires, so its speed cannot be set by drag; it is governed by how fast microtubules are taken apart. Large forces matter earlier, when tension tests the attachments.

## Dividing the cytoplasm

In animal cells, signals from the overlapping microtubules of the spindle's middle mark the cell surface halfway between the poles, usually during anaphase. A **contractile ring** of actin filaments and myosin II forms there under the membrane and tightens, making the **cleavage furrow**. A thin bridge remains and is cut last. The spindle thus decides where the cell divides, which ensures that the cut passes between the two nuclei.

A plant cell, enclosed by a stiff wall, builds outward instead. Vesicles from the Golgi apparatus travel along microtubules of the *phragmoplast*, fuse at the centre into a **cell plate**, and extend it until it meets the side walls.

Nuclear division without cytokinesis gives a cell with several nuclei. This is an error in some tissues and normal in others, such as the early embryo of *Drosophila melanogaster*.

## Common mistakes and limits

- **"DNA is copied in prophase."** It is copied in S phase, before mitosis begins.
- **"Mitosis halves the chromosome number."** It keeps it. Halving belongs to meiosis.
- **"The fibres contract like muscle."** Kinetochore microtubules shorten by losing subunits. The contracting structure is the actomyosin ring.
- **"The checkpoint sees every error."** A single kinetochore held by both poles (*merotelic* attachment) is occupied and under tension, so it can escape notice. It may lag in anaphase and leave a daughter with a wrong chromosome number.
- **"The scheme is universal."** Yeasts divide the nucleus with its envelope largely intact, and flowering plants build spindles without centrosomes.

## Connections

Mitosis fills the short M phase of the [cell cycle](cell-cycle.md) and sorts the condensed, cohesin-bound chromatids described in [chromosomes and chromatin](chromosomes-and-chromatin.md). *Control of the cell cycle* places the spindle checkpoint among the others. *Meiosis* changes the rules of attachment and cohesion to halve the chromosome number. *Stem cells* and *Cleavage and blastula* show what repeated, sometimes unequal, mitoses build.
