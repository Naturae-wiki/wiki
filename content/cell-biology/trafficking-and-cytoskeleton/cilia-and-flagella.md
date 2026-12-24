---
id: cell-biology/trafficking-and-cytoskeleton/cilia-and-flagella
title: "Cilia and flagella"
summary: "The nine-plus-two axoneme whose dyneins bend it, the primary cilium as an antenna, and the unrelated flagella of bacteria and archaea."
prerequisites: [cell-biology/trafficking-and-cytoskeleton/microtubules]
tags: [cilia, flagella, axoneme, dynein, primary-cilium, cell-motility]
aliases: [ciglia e flagelli, assonema]
references:
  - title: "Dynamic curvature regulation accounts for the symmetric and asymmetric beats of Chlamydomonas flagella"
    author: "Pablo Sartori, Veikko F. Geyer, Andre Scholich, Frank Jülicher, Jonathon Howard"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4924999/"
    license: "CC-BY-4.0"
    note: "Ring of doublets 192 nm wide, spacing 66 nm, sliding proportional to the angle, unequal dynein activity on the two sides, feedback models, beats at 28 and 68 Hz."
  - title: "Nonlinear amplitude dynamics in flagellar beating"
    author: "David Oriola, Hermes Gadêlha, Jaume Casademunt"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5383814/"
    license: "CC-BY-4.0"
    note: "Axoneme about 200 nm wide, dyneins anchored on the A-tubule and binding the next B-tubule, doublets slide apart if the cross-links are removed."
  - title: "Flagellum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Flagellum"
    license: "CC-BY-SA-4.0"
    note: "Bacterial filament, motor, ion gradients and growth at the tip; archaeal flagellum driven by ATP, growing at the base and related to type IV pili; 9 + 0 primary cilia."
  - title: "Biology 2e, The Cytoskeleton"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66454/index.cnxml"
    license: "CC-BY-4.0"
    note: "Usual differences in length and number between cilia and flagella, shared 9 + 2 array, examples in the airways, uterine tubes, sperm and Paramecium."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many eukaryotic cells carry thin, membrane-covered projections with a skeleton of microtubules. Some beat: they drive a sperm cell or a *Paramecium* through water, or sweep mucus along the airways. Others stand still and collect signals. The moving ones pose a neat mechanical puzzle. Their motors can only walk along a microtubule, yet the whole structure bends in a wave. The solution is that the microtubules slide past one another while being tied together, and a tied bundle that is forced to slide has to bend.

By custom, **cilia** are short and numerous and eukaryotic **flagella** are long and few, but the internal structure is essentially the same. The flagella of bacteria and archaea share only the name.

## The axoneme: nine plus two

The skeleton of a motile cilium is the **axoneme**, a cylinder about $200\unit{nm}$ in diameter and from a few micrometres to more than a millimetre long. Its usual pattern is called **9 + 2**:

- **nine outer doublets** form a ring. Each doublet consists of a complete microtubule, the A-tubule, fused to an incomplete one, the B-tubule;
- **two single microtubules**, the central pair, run along the middle;
- **dynein arms**, an outer and an inner row, are anchored to each A-tubule and reach towards the B-tubule of the next doublet;
- **elastic links** (nexin, part of a regulatory complex) join neighbouring doublets, and **radial spokes** run from the doublets to the central pair.

The plus ends of all these [microtubules](microtubules.md) are at the tip. At its root the axoneme continues into a **basal body**, which has the structure of a centriole, with nine triplets, and acts as the template for the nine doublets.

![Left, a cross-section of a motile cilium seen from the base: nine doublets, each of a complete A-tubule and a partial B-tubule, surround two central microtubules; dynein arms on each A-tubule reach clockwise towards the next B-tubule, except that one outer arm is missing at the bottom. Right, two doublets joined by dyneins. At rest they are level; without links the dyneins push one past the other; when both are held at the base the same push bends the pair towards the doublet that is pushed to the tip](../../../figures/cell-biology/trafficking-and-cytoskeleton/axoneme-and-bending.svg)

## From sliding to bending

1. A dynein, fixed by its tail to the A-tubule of one doublet, binds the B-tubule of the next with its motor domain.
2. Using the energy of ATP it pulls towards the minus end, that is towards the base. Being anchored, it cannot walk away. Instead it pushes the neighbouring doublet towards the tip.
3. At the base the doublets are held and cannot slide. Further up they do slide, so the pair can satisfy both conditions only by curving.
4. If the dyneins all round the ring pulled equally, their bending effects would largely cancel. A bend needs *unequal* activity on the two sides.
5. When activity passes from one side to the other, and this pattern travels along the axoneme, a wave of bending runs along it, usually from base to tip.

A classic experiment supports steps 2 and 3. If the connections of isolated axonemes are partly digested with a protease and ATP is added, the doublets slide out of the bundle instead of bending. The motors work without the links; the bending does not.

How the dyneins are switched on and off so precisely is not settled. Most models use feedback: the bending or sliding itself changes the activity of the motors. The central pair and the spokes take part in the regulation, but they are not indispensable for every kind of beat, since some motile cilia lack a central pair.

## How far do the doublets slide?

Take two doublets separated by a distance $d$ in the plane of the bend. Let the first follow an arc of radius $\rho$ and turn through the angle $\theta$. Its length is $\rho\theta$. The second lies on the inside, on an arc of radius $\rho - d$, which over the same angle needs only $(\rho-d)\theta$. The doublets have equal lengths and hardly stretch, so the inner one projects beyond the outer by

$$
\Delta = \rho\theta - (\rho-d)\theta = d\,\theta .
$$

The radius cancels: the displacement depends only on the total angle.

**Example.** The centres of neighbouring doublets are about $66\unit{nm}$ apart. For a bend of $1\unit{rad}$ ($57^\circ$) the displacement between them is at most

$$
\Delta = 66\unit{nm}\times 1 = 66\unit{nm},
$$

only about eight steps of the tubulin lattice, $8.2\unit{nm}$ each.

Now suppose that the bend swings between $+1$ and $-1\unit{rad}$ fifty times a second, within the range measured for the flagella of the green alga *Chlamydomonas*. For $\Delta(t) = \Delta_0\sin 2\pi\nu t$ the greatest sliding speed is

$$
v_\text{max} = 2\pi\nu\Delta_0 = 2\pi\times50\unit{s^{-1}}\times66\unit{nm} \approx 21\unit{\mu m/s}.
$$

This is some 25 times the speed of a kinesin carrying cargo. No single motor has to supply it by walking step after step. Outer arms are spaced every $24\unit{nm}$, so a $10\unit{\mu m}$ axoneme holds about 420 along each doublet, and with eight of the nine doublets carrying them, over 3000 in all. Each acts briefly and lets go.

**Check: could the doublets stretch instead?** Nine doublets $66\unit{nm}$ apart lie on a ring of radius $66/(2\sin20^\circ) = 96\unit{nm}$. In a bend with radius of curvature $5\unit{\mu m}$, unable to slide, a doublet on the outside would be stretched by $96/5000 = 1.9\,\%$. Microtubules are too stiff for dyneins to do that easily. Sliding is the cheap way to bend.

## Why the beat has the shape it has

At this scale viscosity dominates and coasting is negligible. A stiff oar moved back and forth along the same path would return the fluid, and the cell, to where they were. A useful beat must therefore look different when played backwards.

A sperm tail satisfies this with a **travelling wave**. Many cilia do it with a **power stroke**, in which the cilium is extended and sweeps the fluid, followed by a **recovery stroke**, in which it is curved and moves back close to the cell surface. On an epithelium neighbouring cilia beat slightly out of step, in waves, and together drive a layer of fluid.

## The primary cilium: an antenna

Most cell types of vertebrates can grow a single, usually motionless **primary cilium**. Typically it has nine doublets but no central pair (**9 + 0**) and lacks the dynein arms that produce beating. A barrier at the base, the transition zone, limits which proteins enter, so that receptors can be concentrated in a tiny volume. Signals of the Hedgehog family, which guide development, are processed there in vertebrates, and the light-sensitive part of a rod or cone cell is a highly modified cilium.

There are exceptions. In the early embryo of the mouse, for example, cilia that mostly lack a central pair do move: they rotate, and the flow they create helps to distinguish left from right.

A cilium has no ribosomes, and it grows at its far end. Its components are carried there along the doublets by **intraflagellar transport**: kinesin-2 brings trains of proteins to the tip and cytoplasmic dynein-2 brings material back. Without this traffic, cilia usually fail to form.

Defects of cilia (**ciliopathies**) follow this division of labour. If the dynein arms are missing, as in many forms of primary ciliary dyskinesia, mucus is poorly cleared, sperm may not swim, and the arrangement of the internal organs may be reversed. Defects of primary cilia affect signalling instead, and can involve the kidneys, the retina and the skeleton.

## Bacteria and archaea: same name, other machines

| | eukaryotic | bacterial | archaeal |
|---|---|---|---|
| main protein | tubulin, dynein | flagellin | archaellins |
| motion | bends along its length | rotates at the base | rotates at the base |
| energy | ATP | flow of $\mathrm{H^+}$ or $\mathrm{Na^+}$ | ATP |
| grows at | the tip | the tip | the base |
| membrane around it | yes | usually not | no |

The bacterial filament is a helix about $20\unit{nm}$ thick, a tenth of the width of an axoneme, turned like a propeller by a rotary motor in the cell envelope. New flagellin travels through its hollow core to the tip. The archaeal flagellum, or **archaellum**, looks similar but is thinner, and its proteins resemble those of bacterial type IV pili. The three structures are not versions of one ancestral flagellum: swimming with a long filament arose independently in the three groups.

## Common mistakes and limits

- **"Dyneins contract the cilium."** Nothing shortens. The doublets keep their length and shift.
- **"Every eukaryotic cilium is 9 + 2 and beats."** Both parts have exceptions, as shown above.
- **"The central pair is a tenth doublet."** It is two separate microtubules.
- **The model is flat.** Real beats are often three-dimensional, some bases yield a little, and the formula $\Delta = d\theta$ gives the geometry but not the forces.

## Connections

The page builds on the polarity and the motors introduced in [microtubules](microtubules.md) and [molecular motors](../../biophysics/biophysics/molecular-motors.md). *Cell crawling* is the other common way in which animal cells move, driven by actin instead.
