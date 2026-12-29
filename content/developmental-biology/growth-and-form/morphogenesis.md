---
id: developmental-biology/growth-and-form/morphogenesis
title: "Morphogenesis"
summary: "The mechanics of shaping an embryo: cells that contract, slide, fold and sort themselves by adhesion."
prerequisites: [developmental-biology/early-development/gastrulation, cell-biology/trafficking-and-cytoskeleton/actin-filaments]
tags: [developmental-biology, morphogenesis, apical-constriction, convergent-extension, cell-sorting, tissue-mechanics]
aliases: [morfogenesi, movimenti morfogenetici, adesione differenziale]
references:
  - title: "A Biomechanical Analysis of Ventral Furrow Formation in the Drosophila Melanogaster Embryo"
    author: "V. Conte, F. Ulrich, B. Baum, J. Muñoz, J. Veldhuis, W. Brodland, M. Miodownik"
    url: "https://doi.org/10.1371/journal.pone.0034473"
    license: "CC-BY-4.0"
    note: "Mesoderm about 18 cells wide over 88 degrees, constriction over about 60, 20 minutes, cells lengthen up to 1.7 times then shorten, ectoderm helps, robust to perturbation."
  - title: "Unipolar distributions of junctional Myosin II identify cell stripe boundaries that drive cell intercalation throughout Drosophila axis extension"
    author: "R. J. Tetley, G. B. Blanchard, A. G. Fletcher, R. J. Adams, B. Sanson"
    url: "https://doi.org/10.7554/eLife.12094"
    license: "CC-BY-4.0"
    note: "Polarised myosin II shortens junctions in germ-band extension; parasegments go from 3.6 to 7.3 cells along the axis in 60 min; Toll-like receptors; failure and neural tube defects."
  - title: "Computer Simulations of Cell Sorting Due to Differential Adhesion"
    author: "Y. Zhang, G. L. Thomas, M. Swat, A. Shirinifard, J. A. Glazier"
    url: "https://doi.org/10.1371/journal.pone.0024999"
    license: "CC-BY-4.0"
    note: "Steinberg's hypothesis, bond energy as product of cadherin levels, condition for engulfment, cells with more cadherin move to the centre, sorting fails with too little or too much motility."
  - title: "Sorting at embryonic boundaries requires high heterotypic interfacial tension"
    author: "L. Canty, E. Zarour, L. Kashkooli, P. François, F. Fagotto"
    url: "https://doi.org/10.1038/s41467-017-00146-x"
    license: "CC-BY-4.0"
    note: "Frog ectoderm and mesoderm: ephrin-Eph repulsion and tension along the border separate the tissues; differences in adhesion or contractility have little effect."
  - title: "Imaging of dynamic actin remodeling reveals distinct behaviors of head and trunk mesoderm in gastrulating Xenopus laevis"
    author: "V. Komatsu, V. Doddihal, C. Chang"
    url: "https://doi.org/10.17912/micropub.biology.000483"
    license: "CC-BY-4.0"
    note: "Trunk mesoderm cells of the frog lengthen across the axis and intercalate; in this film mainly by changes of shape rather than by crawling."
  - title: "Heterogeneity in Mechanical Properties of Plant Cell Walls"
    author: "H. Zhang, L. Xiao, S. Qin, et al."
    url: "https://doi.org/10.3390/plants13243561"
    license: "CC-BY-4.0"
    note: "Plant organs: cell expansion as a main determinant of final shape and size, directional growth from walls with different stiffness in different directions."
  - title: "Morphogenesis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Morphogenesis"
    license: "CC-BY-SA-4.0"
    note: "Steinberg's differential adhesion; two cell populations with equal levels of the same adhesion molecule can sort through contractility; pulses of contraction."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An embryo starts as a ball, a disc or an ellipsoid of cells, and ends with tubes, folds, limbs and a long axis. No sculptor pushes it from outside. The forces come from the cells, each about ten micrometres wide and able to do only a few things: contract, grow, stick, let go, crawl, divide, die. **Morphogenesis** is the making of shape from these small acts. The picture to keep in mind is a crowd that forms a line or a ring because each person follows a local rule.

The page on [gastrulation](../early-development/gastrulation.md) named the movements of cell layers. This one asks what mechanics lies behind them, and takes three cases: folding a sheet, lengthening it, and sorting a mixture.

## The parts of the machine

Two features of cells do most of the work.

- **Tension.** Under the membrane lies a cortex of [actin filaments](../../cell-biology/trafficking-and-cytoskeleton/actin-filaments.md), and myosin II pulls on them. The cortex behaves like a contractile skin that shrinks its area unless something resists. *Where* myosin gathers decides which face of the cell shrinks.
- **Adhesion.** Cadherins hold neighbours together and are tied inside to the same actin. They pass tension from cell to cell, so that many small pulls add up across a tissue.

Two constraints turn tension into shape. The volume of a cell changes little in minutes, so a cell that narrows in one place must bulge or lengthen in another. And because inertia is negligible at this scale, forces balance at every moment: tissue moves only while something pulls or pushes, and flows like a very viscous fluid when neighbours can be exchanged.

## Folding: apical constriction

In an epithelium the **apical** face is the free one and the **basal** face rests on the matrix. If myosin contracts the apical face, a column becomes a wedge. A row of wedges cannot lie flat.

Consider a cross-section. Each cell has height $h$, apical width $a$, basal width $b$ and area $A$. The area is taken as constant:

$$
A = \frac{a+b}{2}\,h .
$$

If its sides are extended until they meet, they enclose an angle $\theta$. The two faces are arcs with radii that differ by $h$, so $b - a = \theta h$ and

$$
\theta = \frac{b-a}{h} = \frac{2}{h}\left(\frac{A}{h} - a\right).
$$

The second form uses $b = 2A/h - a$. It shows two ways of bending a sheet more: make $a$ smaller, or make $h$ smaller.

**Worked example.** Take cells $7\unit{\mu m}$ wide and $30\unit{\mu m}$ tall, so $A = 210\unit{\mu m^2}$.

1. Halve the apical width: $a = 3.5$, $b = 10.5\unit{\mu m}$. Then $\theta = 7/30 = 0.233\unit{rad} = 13.4^\circ$, and a half-turn of the sheet takes $180/13.4 \approx 13$ cells.
2. Suppose instead that the cells first become narrow and tall, $a = 1.75$ and $h = 51\unit{\mu m}$. Then $b = 6.5\unit{\mu m}$ and $\theta$ is only $5.3^\circ$.
3. Now they shorten back to $30\unit{\mu m}$ with $a$ unchanged. The base swells to $12.25\unit{\mu m}$ and $\theta$ becomes $20^\circ$, almost four times more, with no further constriction.

**Comparison with a real fold.** In the fruit fly *Drosophila melanogaster*, the future mesoderm folds inwards along the belly of the embryo in about 20 minutes. The strip is about 18 cells wide and covers $88^\circ$ of the round cross-section; the part that constricts covers about $60^\circ$, or some 12 cells. These cells must first undo the outward curve of $60^\circ$ and then turn by about $180^\circ$ the other way: $240/12 = 20^\circ$ each, as in step 3. The cells do lengthen, by up to 1.7 times, and then shorten while the apical ends stay narrow. The agreement is rough, since the sizes above were chosen for illustration, but it shows why both changes of shape matter. A mechanical analysis found that without apical constriction the furrow is lost, that shortening does most of the internalising, and that the surrounding ectoderm helps.

![Three pairs of drawings, before above and after below. a, five tall cells in a flat sheet; when their apical faces are halved at constant area they become wedges and the sheet curves. b, four hexagonal cells: the junction between cells 1 and 2 shrinks and a new one grows at right angles between 3 and 4, so the group becomes longer from left to right, the future axis, and narrower from top to bottom. c, computed sorting of 127 cells: from a random mixture, the cells with more cadherin (black) gather inside and those with less (white) cover them](../../../figures/developmental-biology/growth-and-form/fold-intercalate-sort.svg)

## Lengthening: cells that change places

Many animals lengthen their body axis with little growth. Cells move in between one another across the narrow direction, a process called **intercalation**; the tissue narrows and becomes longer. This is **convergent extension**.

The bookkeeping is simple. If a sheet of length $L$ and width $W$ keeps its cells, their size and its thickness, $LW$ is constant. When intercalation turns every two rows into one, $W$ halves and $L$ doubles.

In an epithelium the cells stay attached all the time, so they exchange neighbours in steps (panel b):

1. Myosin II collects on junctions that run *across* the future axis, and shortens them.
2. A junction shrinks to a point, where four cells meet.
3. A new junction grows from the point, along the axis. Cells 1 and 2, once neighbours, are now apart.

Direction is the key. If myosin shortened junctions at random, cells would shuffle and the tissue would keep its shape. This difference between directions in the plane of the sheet is **planar polarity**. In the fly germ band it comes from the striped genes that also divide the body into segments, partly through receptors of the Toll family that differ from stripe to stripe. Many vertebrate tissues use another set of proteins, the planar cell polarity pathway.

**Check.** In the fly, one body unit (a parasegment) was measured to be on average 3.6 cells long when extension starts and 7.3 after an hour. The ratio is 2.0, as expected if each row of cells has intercalated about once.

Shrinking junctions are not the only way. In the mesoderm of frogs, cells grow long across the axis and wedge themselves between one another. How much of this is crawling, and how much a change of shape and of contacts, is still being studied. In vertebrates, when the movement fails, the neural folds may stay too far apart to close.

## Sorting: adhesion as a surface tension

Take two embryonic tissues apart into single cells and mix them. In many cases the cells separate again, and one kind ends up wrapped in the other, like oil and water. Malcolm Steinberg explained this by **differential adhesion**: cells that wander at random settle where their total adhesion is greatest.

Let $W_{AA}$, $W_{BB}$ and $W_{AB}$ be the energy released per unit area of contact between two A cells, two B cells, or one of each. Turning one A–A contact and one B–B contact into two A–B contacts costs

$$
W_{AA} + W_{BB} - 2W_{AB} .
$$

If this is positive, mixing costs energy and the cells sort. What does the final arrangement look like? Separating an A tissue along a plane creates two free surfaces, so its **surface tension** is $\gamma_A = W_{AA}/2$; likewise $\gamma_B = W_{BB}/2$. The boundary between the tissues has tension $\gamma_{AB} = (W_{AA}+W_{BB})/2 - W_{AB}$. Layer B spreads over A if a covered surface costs less than a bare one:

$$
\gamma_B + \gamma_{AB} \le \gamma_A
\quad\Longleftrightarrow\quad
W_{AB} \ge W_{BB} .
$$

**One molecule is enough.** Let both kinds carry the *same* cadherin, in amounts $n_A > n_B$, and let the bonds be proportional to the product: $W_{ij} = c\,n_in_j$. The cost of mixing is $c\,(n_A - n_B)^2$, which is positive whenever the amounts differ. Also $W_{AB} = c\,n_An_B > c\,n_B^2 = W_{BB}$. So the cells sort, and those with *less* cadherin cover those with more. Panel c shows a computation with $n_A = 2n_B$: contacts between unlike cells fall from 176 to 68 out of 342. Experiments with cells that differ in cadherin level gave the same order, with the more adhesive cells inside.

**Limiting case.** If $n_A = n_B$ the cost vanishes and the cells stay mixed. Random movement is needed too: with too little the cells are stuck in small clumps, and with too much the mixture stays partly mixed.

## Common mistakes and limits

- **"Genes determine shape directly."** Genes set where myosin, cadherins and polarity proteins act; shape follows from forces, geometry and neighbours.
- **"Sorting is only about adhesion."** Cortical tension counts as well. Cells with equal adhesion but different contractility can sort. At some embryonic boundaries, such as that between ectoderm and mesoderm in the frog, repulsion and high tension along the border separate the tissues far better than differences in adhesion do.
- **"Growth makes the axis longer."** Often it contributes, but rearrangement alone can double a length.
- **"One force, one movement."** Mechanisms overlap. In models of the fly furrow, weakening one force usually delays or deforms the fold rather than abolishing it; loss of apical constriction is the exception.
- **The models are flat and static.** Real tissues are three-dimensional, contract in pulses, and are held by matrix and by neighbouring tissues. Plant cells, fixed by their walls, neither crawl nor intercalate like this: plants are shaped mainly by how much, and in which direction, each region grows.

## Connections

This page gives the mechanics of the movements described in [gastrulation](../early-development/gastrulation.md), driven by the [actin](../../cell-biology/trafficking-and-cytoskeleton/actin-filaments.md) network and passed on by [cell adhesion](../../cell-biology/cells-in-tissues/cell-adhesion-and-junctions.md). *Neurulation* combines folding and convergent extension in one organ. *Cell crawling* treats cells that move on their own. *Morphogen gradients* and *Turing patterns* explain how cells learn *where* to contract or adhere, the question that this page left open.
