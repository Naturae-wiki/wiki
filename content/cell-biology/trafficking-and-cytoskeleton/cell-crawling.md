---
id: cell-biology/trafficking-and-cytoskeleton/cell-crawling
title: "Cell crawling"
summary: "The cycle of protrusion, adhesion and contraction that moves a cell over a surface, and how it follows a chemical gradient."
prerequisites: [cell-biology/trafficking-and-cytoskeleton/actin-filaments, cell-biology/cells-in-tissues/cell-adhesion-and-junctions]
tags: [cell-biology, cell-migration, chemotaxis, lamellipodium, cell-polarity, cytoskeleton]
aliases: [migrazione cellulare, movimento ameboide, chemiotassi]
references:
  - title: "Emergence of Large-Scale Cell Morphology and Movement from Local Actin Filament Growth Dynamics"
    author: "C. I. Lacayo, Z. Pincus, M. M. VanDuijn, C. A. Wilson, D. A. Fletcher, F. B. Gertler, A. Mogilner, J. A. Theriot"
    url: "https://doi.org/10.1371/journal.pbio.0050233"
    license: "CC-BY-4.0"
    note: "Protrusion, adhesion and retraction; fish keratocytes among the fastest crawlers, flat lamellipodia against thicker neutrophil pseudopods; smooth-edged cells faster and straighter."
  - title: "Cell migration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cell_migration"
    license: "CC-BY-SA-4.0"
    note: "Speeds of a few micrometres per minute, PIP3, Rac and Cdc42 at the front, Rho and PTEN at the rear, Dictyostelium and cyclic AMP, blebbing motility, movement without adhesion, membrane flow."
  - title: "Biology 2e, The Cytoskeleton"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66454/index.cnxml"
    license: "CC-BY-4.0"
    note: "Microfilaments disassemble and re-form quickly, which lets white blood cells change shape, move to an infection and engulf the pathogen."
  - title: "Spontaneous signal generation by an excitable system for cell migration"
    author: "S. Matsuoka, K. Iwamoto, D. Y. Shin, M. Ueda"
    url: "https://doi.org/10.3389/fcell.2024.1373609"
    license: "CC-BY-4.0"
    note: "Local excitation with global inhibition as the model of gradient sensing; PIP3 and PTEN exclude each other from the membrane; Rac, Cdc42 and Rho unevenly distributed."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A white blood cell has no legs, no cilia and no flagellum, yet it can leave a blood vessel and reach a bacterium in the tissue. It moves by changing shape: it extends its front, takes hold, and pulls the rest of itself along. The picture to keep in mind is a climber who reaches up, grips, pulls, and lets go with the lower hand. On an open flat surface every step is needed, and the grips must be neither too weak nor too strong.

## The cycle

Crawling on a flat surface is usually described as four steps. In a fast cell they overlap and run continuously.

1. **Protrusion.** At the front, [actin filaments](actin-filaments.md) grow with their barbed ends towards the membrane and push it outwards. The result is often a **lamellipodium**, a broad sheet filled with branched actin, or thin **filopodia**. White blood cells make thicker, less regular **pseudopods**.
2. **Adhesion.** Integrins in the new part of the membrane bind the matrix outside, and adaptor proteins such as talin tie them to the actin inside. Some of these small contacts disappear; others grow under tension into [focal adhesions](../cells-in-tissues/cell-adhesion-and-junctions.md).
3. **Contraction.** Myosin II pulls on actin filaments of opposite polarity, mostly behind the sheet and around the cell body. The network is put under tension between the front and rear adhesions.
4. **Release.** The rear adhesions give way, because the force breaks their bonds and because the cell takes them apart. The rear slides forward. Integrins and membrane taken up there can be used again.

Pushing and pulling thus have different engines: polymerisation at the front, myosin further back.

## The clutch: why growing actin is not enough

The actin sheet is pulled backwards by myosin and pushed backwards by the membrane that resists it. If nothing held it, the network would slide rearwards as fast as it grew, and the edge would stay where it was. Such **retrograde flow** is indeed seen in many cells. Adhesions work like the clutch of a car: they connect the moving network to the ground.

Let $v_\text{p}$ be the speed at which polymerisation adds network at the front, and $v_\text{flow}$ the speed at which the network slides back over the ground. The edge advances at

$$
v_\text{front} = v_\text{p} - v_\text{flow} .
$$

Suppose that adhesions act like friction. An adhesion patch that slides at speed $v$ over the ground resists with force $\zeta v$, where $\zeta$ is its friction coefficient. Bonds that keep opening and closing behave in roughly this way at low speed. Let $T$ be the myosin tension, $s$ the overall strength of adhesion (for instance, how sticky the surface is), and $s\zeta_\text{f}$, $s\zeta_\text{r}$ the friction of the front and rear patches. The tension pulls the front network backwards and the rear forwards:

$$
v_\text{front} = v_\text{p} - \frac{T}{s\zeta_\text{f}}, \qquad
v_\text{rear} = \frac{T}{s\zeta_\text{r}} .
$$

Over a long time the cell can move no faster than its slower end. If the front is faster, the cell stretches and waits for its tail; if the rear could go faster, it catches up and must wait for the front. The speed is therefore the smaller of the two.

- **Weak adhesion:** the front limits. Below $s = T/(\zeta_\text{f}v_\text{p})$ the network slips back as fast as it grows, and there is no advance.
- **Strong adhesion:** the rear limits, and the speed falls as $1/s$.
- **Best adhesion:** the two are equal. Setting $v_\text{front} = v_\text{rear}$ gives

$$
s^* = \frac{T}{v_\text{p}}\left(\frac{1}{\zeta_\text{f}}+\frac{1}{\zeta_\text{r}}\right),
\qquad
v_\text{max} = v_\text{p}\,\frac{\zeta_\text{f}}{\zeta_\text{f}+\zeta_\text{r}} .
$$

The second formula follows by putting $s^*$ into $v_\text{rear}$. The tension has dropped out of it: in this model the greatest speed depends on how fast actin grows and on how *unequal* the two grips are. A cell needs a front that holds and a rear that does not.

![Left, a crawling cell from the side at three moments. In step 1 a thin sheet is pushed forward to the right; in step 2 a new adhesion, an open square, forms under it; in step 3 the rear adhesion is gone and the tail has moved up, while a dotted line shows that the middle grip never moved. Right, computed speed against adhesion strength. Both curves rise steeply, peak at a dot and fall. With a firm front and loose rear (solid) the peak is 8 micrometres per minute; with equal grips (dashed) it is 5](../../../figures/cell-biology/trafficking-and-cytoskeleton/cell-crawling-cycle-and-speed.svg)

## Worked example

Take illustrative values $v_\text{p} = 10\unit{\mu m/min}$, $T = 5\unit{nN}$, $\zeta_\text{f} = 1$ and $\zeta_\text{r} = 0.25$, both in $\mathrm{nN\,min/\mu m}$.

- At $s = 1$: $v_\text{front} = 10 - 5 = 5\unit{\mu m/min}$, while the rear could do $5/0.25 = 20\unit{\mu m/min}$. The cell moves at 5, with half of its new actin lost to slipping.
- At $s = 5$: $v_\text{front} = 10 - 1 = 9$, but $v_\text{rear} = 5/1.25 = 4\unit{\mu m/min}$. The tail holds the cell back.
- The best value is $s^* = 0.5\,(1+4) = 2.5$, where both ends move at $8\unit{\mu m/min}$.

With the same total friction shared equally, $\zeta_\text{f} = \zeta_\text{r} = 0.625$, the peak falls to $5\unit{\mu m/min}$.

**Check on the actin.** Growth at $10\unit{\mu m/min}$, or $167\unit{nm/s}$, with $2.74\unit{nm}$ per subunit, needs about 61 subunits per second on each filament that points straight ahead. With the muscle-actin constants of the page on actin filaments this takes about $5.4\unit{\mu M}$ of free ATP-actin, which is plausible for a cell that keeps a large reserve.

**Check on the forces.** Is $T$ spent on pushing through water? For a sphere of radius $R = 10\unit{\mu m}$ at $10\unit{\mu m/min}$ in water at body temperature, the viscous drag $6\pi\eta Rv$ is about $0.02\unit{pN}$, some two hundred thousand times less than $5\unit{nN}$. The cell is pulling against its own adhesions. At the front the ground is pushed backwards, at the rear it is dragged forwards, and the two forces are almost equal and opposite. A crawling cell pinches the surface beneath it.

**Check on the speed.** Typical crawling cells cover a few micrometres per minute. Fish keratocytes, skin cells with a wide, smooth sheet, are among the fastest.

## Which end is the front?

A cell must keep one front. Small switch proteins of the Rho family, active when bound to GTP, divide the work. **Rac** and **Cdc42** are active at the front, where they turn on the Arp2/3 complex and so branched actin. **RhoA** is typically most active at the sides and rear, where it turns on myosin II. In many cells the two programmes inhibit each other, so each region settles into one of them. In several cell types the membrane lipid $\mathrm{PIP_3}$ also collects at the front, while PTEN, the enzyme that removes it, stays at the rear.

Many cells polarise and crawl without any outside signal, in a direction that slowly wanders. A signal then biases a machine that is already running.

## Following a gradient

**Chemotaxis** is movement guided by a gradient of a substance. The amoeba *Dictyostelium* moves towards cyclic AMP released by its neighbours; neutrophils move towards substances released by bacteria and damaged tissue. The receptors are spread over the surface, and the cell compares the signal on its two sides.

How hard is this? Suppose a cell has $N = 50\,000$ receptors, half of them occupied, and the concentration differs by 2 per cent between its ends.

1. The average concentrations over the front and back halves differ by about 1 per cent.
2. With occupancy $\theta = C/(C+K)$, a small relative change of $C$ gives $\Delta\theta = \theta(1-\theta)\,\Delta C/C = 0.25\times0.01 = 0.0025$.
3. Each half has 25 000 receptors, so the front has about $62$ more occupied ones than the back.
4. Binding is random. The number occupied in each half fluctuates by $\sqrt{25\,000\times0.25} = 79$, and the difference between halves by $79\sqrt2 = 112$.

In one snapshot the signal is about half the noise. Averaging $n$ independent snapshots improves the ratio by $\sqrt n$, so about 13 of them make the signal twice the noise. If a receptor needs $2\unit{s}$ to forget its state, that is 26 seconds, during which the cell above moves less than $4\unit{\mu m}$. A crawling cell is slow enough to average.

A weak difference must then become a clear front. One widely used explanation combines a *local* activator, which follows the receptors nearby, with an inhibitor that *spreads* through the cell and follows the average. Only the side above average is switched on, whatever the general level, and positive feedback amplifies it.

## Common mistakes and limits

- **"Stickier is better."** Too much adhesion holds the cell still, as the right-hand graph shows.
- **"Myosin pushes the front out."** On flat surfaces actin growth usually does. There is a second way, however: in a **bleb**, contraction raises the internal pressure and the membrane bulges where it is detached from the cortex.
- **"Crawling requires integrins."** Confined in a narrow space, many cells advance with little specific adhesion, apparently by pushing against the walls. *Dictyostelium* and neutrophils can even move while suspended in a fluid, and a rearward flow of the membrane has been proposed as a drive.
- **"Bacteria do the same."** Swimming bacteria such as *Escherichia coli* compare concentrations over *time* and adjust how often they turn.
- **The friction model is a sketch.** It ignores the stretching of the cell, the stiffness of the surface and bonds that strengthen under load. In real cells $T$, $v_\text{p}$ and adhesion influence one another.

## Connections

This page joins the pushing networks of [actin filaments](actin-filaments.md) with the grips described in [cell adhesion and junctions](../cells-in-tissues/cell-adhesion-and-junctions.md). *Extracellular matrix* describes the ground on which cells crawl. In the embryo, crawling is one of the movements behind *gastrulation* and *morphogenesis*, often by groups of cells that stay attached to one another. In disease, tumour cells use it in [invasion and metastasis](../../pathology/neoplasia/invasion-and-metastasis.md).
