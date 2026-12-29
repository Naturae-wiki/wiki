---
id: developmental-biology/early-development/neurulation
title: "Neurulation"
summary: "The folding of the ectoderm into the neural tube, the role of the notochord, and the neural crest."
prerequisites: [developmental-biology/early-development/gastrulation]
tags: [developmental-biology, neurulation, neural-tube, notochord, neural-crest, vertebrates]
aliases: [neurulazione, formazione del tubo neurale, cresta neurale]
references:
  - title: "Biology 2e, Organogenesis and Vertebrate Axis Formation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66679/index.cnxml"
    license: "CC-BY-4.0"
    note: "The central ectoderm forms the neural plate, which rolls into the tube that gives brain and spinal cord; somites lie on either side."
  - title: "Biology 2e, Chordates"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66588/index.cnxml"
    license: "CC-BY-4.0"
    note: "Notochord and dorsal hollow nerve cord as chordate characters; the notochord contributes to the nucleus pulposus of the discs."
  - title: "Insights into the Etiology of Mammalian Neural Tube Closure Defects from Developmental, Genetic and Evolutionary Studies"
    author: "Diana M. Juriloff, Muriel J. Harris"
    url: "https://doi.org/10.3390/jdb6030022"
    license: "CC-BY-4.0"
    note: "Hinge points and their mechanisms, closure sites, notochord and Shh, convergent extension, secondary neurulation, open defects, 1 in 1000 births, folate."
  - title: "Wnt Signaling in Neural Crest Ontogenesis and Oncogenesis"
    author: "Yu Ji, Hongyan Hao, Kurt Reynolds, Moira McMahon, Chengji J. Zhou"
    url: "https://doi.org/10.3390/cells8101173"
    license: "CC-BY-4.0"
    note: "Origin of the crest at the neural plate border, delamination, migration routes, derivatives by region, Hirschsprung disease."
  - title: "Neurulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neurulation"
    license: "CC-BY-SA-4.0"
    note: "Human timing: folding from about day 20, cranial neuropore closed about day 24 and caudal neuropore about day 28. Switch from E-cadherin to N-cadherin in the closing tube."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The brain and spinal cord begin as part of the outer surface of the embryo. After [gastrulation](gastrulation.md), a strip of ectoderm along the back thickens, its edges rise like the two sides of a closing book, and they join. What was a flat sheet is now a tube lying under the skin. **Neurulation** is this process, and its product, the **neural tube**, is the source of the central nervous system of vertebrates. Along the line where the edges meet, a second population of cells appears, the **neural crest**, which leaves the tube and builds structures far away from it.

## The starting point: plate, notochord and surface ectoderm

At the end of gastrulation the ectoderm covers the embryo, and beneath its midline lies the **notochord**, a flexible rod of mesoderm. Three regions of ectoderm can then be distinguished:

- the **neural plate** in the centre, made of tall columnar cells, which will become the tube;
- the **surface ectoderm** on the two sides, which will become epidermis;
- the **neural plate border** between them, the source of the neural crest and of some sense organs of the head.

How the central ectoderm is told to become neural is the subject of *Embryonic induction*. Here the plate is taken as given, and the question is how it closes.

The cells of the plate are an epithelium, joined to their neighbours by [adhesive junctions](../../cell-biology/cells-in-tissues/cell-adhesion-and-junctions.md). Their *apical* side faces outwards, towards the fluid around the embryo, and their *basal* side faces the notochord. When the plate rolls up, the apical side ends up lining the cavity of the tube. In the adult, that cavity persists as the ventricles of the brain and the central canal of the spinal cord.

## Primary neurulation step by step

Over most of the length of an amniote embryo (a reptile, bird or mammal) the tube forms by folding:

1. **Lengthening.** Cells of the plate slide between one another towards the midline. The plate becomes narrower and longer, a movement called *convergent extension*.
2. **Median bending.** The plate bends along the midline, at the **median hinge point**, just above the notochord. The two halves rise as **neural folds**.
3. **Lateral bending.** At many levels of the body each fold bends again, inwards, at a **dorsolateral hinge point**. This brings the two edges towards each other.
4. **Fusion.** The edges touch and fuse, first at certain points and then zipping along the axis. In the mouse several closure points have been described.
5. **Separation.** The tube detaches from the surface ectoderm, which closes above it as a continuous sheet. A change in the adhesion molecules on the cells accompanies this separation.

![Four cross-sections of a neural plate of constant width. 1: the plate is flat above the notochord, with neural crest at its edges and surface ectoderm, dashed, beyond. 2: each half has risen by 45 degrees about the median hinge and the gap is 71% of the plate width. 3: each half stands at 75 degrees and two lateral hinges add a 20 degree bend, leaving 14%. 4: the tube is closed under a continuous surface ectoderm and crest cells, drawn as dots, leave it.](../../../figures/developmental-biology/early-development/neural-plate-to-neural-tube.svg)

The openings that remain at the two ends are the **neuropores**. In a human embryo folding starts at about day 20 after fertilisation, the cranial neuropore closes at about day 24 and the caudal one at about day 28.

At the tail end there are no folds. A solid cord of cells gathers under the surface and then hollows out, a process called **secondary neurulation**. The two tubes join into one.

## The geometry of closing

A simple model shows why two sets of hinges help. Take a plate of width $W$ and let each half rise by an angle $\alpha$ from the horizontal. The distance between the edges is

$$
g = W\cos\alpha .
$$

With the median hinge alone, the gap vanishes only at $\alpha = 90^\circ$, when the folds are vertical and pressed against each other. Now add a lateral hinge at a fraction $f$ of the half-width from the edge, bent inwards by a further angle $\delta$. The inner part of each half still contributes $(1-f)\cos\alpha$, and the outer part contributes $f\cos(\alpha+\delta)$, which is negative once $\alpha+\delta$ exceeds $90^\circ$:

$$
g = W\left[(1-f)\cos\alpha + f\cos(\alpha+\delta)\right].
$$

**Worked example.** Let $f = 1/3$ and let the folds stop at $\alpha = 75^\circ$. Without lateral hinges $g = 0.26\,W$, and the tube stays open. The edges meet if

$$
\cos(75^\circ+\delta) = -\frac{1-f}{f}\cos 75^\circ = -2\times 0.259 = -0.518 ,
$$

so $75^\circ + \delta = 121.2^\circ$ and $\delta = 46.2^\circ$. A moderate second bend completes the closure.

**Check.** For $\delta = 0$ the second formula returns the first. For a flat plate, $\alpha = \delta = 0$, the gap is the whole width $W$. The gap is also proportional to $W$: with folds held at $75^\circ$ and no lateral hinge, a plate $300\unit{\mu m}$ wide leaves $78\unit{\mu m}$, and one twice as wide leaves $155\unit{\mu m}$. This agrees with experiment. In mouse mutants whose cells fail to converge towards the midline, the plate stays short and broad, the folds are too far apart to meet, and most of the tube remains open.

## How cells make a hinge

A sheet bends when its cells become wedges, narrow at the apical side and wide at the basal side. For a sheet of thickness $h$ bent through an angle $\theta$ (in radians) over $n$ cells, the apical arc has length $na = r\theta$ and the basal arc $nb = (r+h)\theta$, where $a$ and $b$ are the apical and basal widths of a cell and $r$ is the inner radius. Subtracting,

$$
b - a = \frac{h\,\theta}{n}.
$$

With $h = 30\unit{\mu m}$, $n = 15$ and $\theta = 150^\circ = 2.62$, the difference is $5.2\unit{\mu m}$: cells with a mean width of $5\unit{\mu m}$ would be about $2.4\unit{\mu m}$ wide at the apex and $7.6\unit{\mu m}$ at the base. (These sizes are illustrative.)

Cells can become wedges in more than one way. In the head, a belt of actin and myosin under the apical surface contracts like a purse string. In the median hinge of the mouse spinal region, the nuclei of many cells sit near the base, which widens it. There, contraction of apical actomyosin does not seem to be essential. Neighbouring tissues, such as the expanding surface ectoderm, can also push the folds. The balance differs between head and trunk and between species.

## What the notochord does

The notochord is more than a support. It secretes a signalling protein, **Sonic hedgehog** (Shh), with two well-established consequences:

- It is a source of *pattern*. Shh induces the ventral midline of the tube to become the **floor plate**, which then makes Shh as well. Cells closest to the source take on ventral fates, including motor neurons, whereas signals from the dorsal side favour dorsal fates.
- It influences *bending*. In mouse embryos, formation of the median hinge requires signals from the notochord, although it is not clear that Shh is the one needed. Shh inhibits the dorsolateral hinges.

The tube can close in places without a median hinge, so the notochord is not simply the motor that folds the plate. In most adult vertebrates the vertebral column largely replaces the notochord. In mammals, remnants of it contribute to the soft core of the intervertebral discs.

## The neural crest

Crest cells arise at the plate border and come to lie along the dorsal edge of the tube. They lose their epithelial junctions, detach (an *epithelial–mesenchymal transition*) and migrate along defined routes. What they form depends on their level along the body and on the signals they meet:

| Level | Some derivatives |
|---|---|
| Cranial | bone and cartilage of the face, connective tissue, cranial ganglia |
| Vagal | neurons of the gut wall, part of the outflow tract of the heart |
| Trunk | sensory and sympathetic ganglia, adrenal medulla, pigment cells of the skin |

Because so many tissues share this origin, one fault in the crest can affect organs that seem unrelated. In Hirschsprung disease, for example, crest cells do not colonise the end of the gut, and that segment has no enteric neurons.

## When the tube does not close

The position of a defect records where closure failed. An open cranial region leads to **anencephaly**, an open part of the spinal region to open **spina bifida**, and failure along almost the whole axis to *craniorachischisis*. Together such defects affect roughly one birth in 1000, with large differences between populations. They arise in the first month, often before a pregnancy is recognised. Folic acid taken around conception lowers their frequency, but how it does so is not fully understood, and it does not prevent all cases.

## Common mistakes and limits

- **"The notochord becomes the spinal cord."** They are separate structures, one below the other. The notochord is mesoderm and sends signals; the tube is ectoderm.
- **"The whole nervous system comes from the tube."** Most peripheral neurons and glia come from the crest, and some neurons of the head ganglia from thickenings of the ectoderm called placodes.
- **"All vertebrates fold a plate in the same way."** In teleost fishes such as the zebrafish the plate first sinks as a solid *neural keel*, and the cavity opens later.
- The geometric model has straight, rigid segments and no forces. It tells which shapes close, not what drives them.

## Connections

Neurulation follows directly from [gastrulation](gastrulation.md), which places the notochord under the ectoderm. *Embryonic induction* explains how the plate is specified, and *Morphogenesis* treats the mechanics of bending sheets in general. [Morphogen gradients](../patterning-and-differentiation/morphogen-gradients.md) develops the idea behind the action of Shh. The finished products are described in [spinal cord anatomy](../../anatomy/nervous-and-endocrine-systems/spinal-cord-anatomy.md), and the medical side in [congenital anomalies](../../pathology/genetic-and-developmental-disease/congenital-anomalies.md).
