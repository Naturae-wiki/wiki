---
id: cell-biology/trafficking-and-cytoskeleton/microtubules
title: "Microtubules"
summary: "Hollow polymers of tubulin that grow and suddenly shrink, the dynamic instability that explains it, and the centrosome that organises them."
prerequisites: [biophysics/biophysics/molecular-motors]
tags: [microtubules, tubulin, dynamic-instability, centrosome, cytoskeleton]
aliases: [microtubuli, instabilità dinamica]
references:
  - title: "Ectopic A-lattice seams destabilize microtubules"
    author: "Miho Katsuki, Douglas R. Drummond, Robert A. Cross"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3921467/"
    license: "CC-BY-3.0"
    note: "13 protofilaments with one seam, slower minus end, plus-end growth 5.86 and shrinkage 158.5 nm/s, catastrophe 0.25 per minute, dependence on age, GTP cap and peeling."
  - title: "The microtubule GTP-tubulin cap size is modulated during cell division"
    author: "Anna C. Cassidy, Dylan T. Burnette, Marija Zanic"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13322201/"
    license: "CC-BY-4.0"
    note: "EB1 comets as marker of the cap, length rising linearly with growth speed, slope 0.68 to 0.78 s in metaphase, shorter at equal speed in mitosis; hydrolysis after the next dimer binds."
  - title: "Microtubule"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Microtubule"
    license: "CC-BY-SA-4.0"
    note: "Diameters, exposed subunit at each end, gamma-tubulin ring complex, stabilising and destabilising drugs, directions of the motors."
  - title: "Biology 2e, Eukaryotic Cells"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66449/index.cnxml"
    license: "CC-BY-4.0"
    note: "Centrosome with two perpendicular centrioles of nine triplets; division without centrosomes and in plant cells."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A **microtubule** is a stiff, hollow tube of protein that a cell can build in minutes and demolish in seconds. It is a track for motor proteins, a strut, and the working part of the spindle that separates chromosomes. Its strangest property is that it rarely settles at a fixed length. One tube grows steadily while its neighbour, in the same solution, collapses; a moment later the roles may be exchanged. This behaviour is called **dynamic instability**. It costs energy, and it lets a cell explore its interior and rebuild its skeleton quickly.

## A tube with two different ends

The building block is a **dimer** of two similar proteins, α-tubulin and β-tubulin, about $8\unit{nm}$ long. Dimers join head to tail into a **protofilament**, always α to β, and usually 13 protofilaments lie side by side to close a tube about $25\unit{nm}$ wide with a channel of about $15\unit{nm}$. Other numbers of protofilaments occur, but 13 is the common one in cells. In most tubes neighbouring protofilaments touch α to α and β to β, except along one line, the **seam**, where α meets β.

Because every dimer points the same way, the tube is **polar**. β-tubulin is exposed at the **plus end** and α-tubulin at the **minus end**. Both ends can add and lose dimers, but the plus end does so faster. Motors read the same polarity: most kinesins walk towards the plus end, while cytoplasmic dynein walks towards the minus end.

The hollow shape is economical. For the same amount of protein per unit length, a tube of outer radius $R$ and inner radius $r$ is stiffer in bending than a solid rod by the factor

$$
\frac{R^2+r^2}{R^2-r^2} = \frac{12.5^2+7.5^2}{12.5^2-7.5^2} \approx 2.1 .
$$

Over the size of a cell, a microtubule free of load is therefore nearly straight. The bent ones seen in cells are being pushed or pulled.

## The GTP cap

Each subunit binds one molecule of GTP. The one on α-tubulin is buried and stays intact. The one on β-tubulin matters here:

1. A free dimer carrying GTP on its β subunit binds to the end of the tube.
2. Once the next dimer has covered it, the GTP is hydrolysed to GDP, and the phosphate leaves after a delay.
3. Hydrolysis lags behind addition, so a growing end carries a region of recently added dimers that have not finished the reaction. This is the **GTP cap**. Behind it the wall is made of GDP-tubulin.

GDP-tubulin protofilaments tend to curve outwards. Inside the wall they are held straight by their neighbours, and part of the energy of hydrolysis is stored there as strain. The cap acts as a clasp. While it is present, the end is stable and grows. If it is lost, the protofilaments peel apart and curl, and the strain is released as rapid shortening. The switch from growth to shrinkage is a **catastrophe**; the opposite switch, when an end begins to grow again before the tube has vanished, is a **rescue**.

![Top left, the growing end of a microtubule: a wall of pale GDP dimers ends in a cap of dark GTP dimers, and more GTP-tubulin arrives. Top right, a shrinking end: without the cap the protofilaments curl outwards and GDP-tubulin leaves. Bottom, simulated length of one microtubule over 20 minutes, with growth of 12 and shrinkage of 18 micrometres per minute, 1.5 catastrophes per minute of growth and 0.6 rescues per minute of shrinkage; the saw-tooth trace repeatedly returns to zero, and the dashed line marks the mean length of the model, 10.9 micrometres](../../../figures/cell-biology/trafficking-and-cytoskeleton/microtubule-dynamic-instability.svg)

How long is the cap? It is studied through proteins of the EB family, which bind to it and form a bright "comet" at each growing end. The faster an end grows, the longer its comet, as expected if hydrolysis runs at its own pace. In pig kidney cells in metaphase, the length over which the comet fades rose by about $0.7\unit{nm}$ for each extra $1\unit{nm/s}$ of growth. An end that grows $100\unit{nm/s}$ faster thus has a cap about $70\unit{nm}$ longer: some 9 layers of dimers, or 110 dimers in all. The slope, $0.7\unit{s}$, is roughly the time for which a dimer stays in the state that EB proteins recognise. At equal speed, caps were longer between divisions than during mitosis. These are orders of magnitude, since the comet marks the cap indirectly and the structure of the cap is still debated.

## How long does a microtubule become?

Four numbers describe an end in the simplest model: the speeds of growth $v_\text{g}$ and shrinkage $v_\text{s}$, the rate of catastrophe $f_\text{c}$ (per unit time spent growing) and the rate of rescue $f_\text{r}$ (per unit time spent shrinking).

Consider many microtubules that start from fixed sites and regrow as soon as they have vanished. In a steady state let $g(L)$ and $s(L)$ be the numbers per unit length that are growing and shrinking at length $L$. Growing tubes pass a given length upwards at the rate $v_\text{g}g$ and shrinking ones pass it downwards at the rate $v_\text{s}s$. The number longer than $L$ is constant, so the two flows cancel:

$$
v_\text{g}\,g = v_\text{s}\,s .
$$

The flow of growing tubes changes with $L$ only because some switch:

$$
v_\text{g}\frac{\dd g}{\dd L} = -f_\text{c}\,g + f_\text{r}\,s .
$$

Substituting $s = (v_\text{g}/v_\text{s})\,g$ and dividing by $v_\text{g}$,

$$
\frac{\dd g}{\dd L} = -\left(\frac{f_\text{c}}{v_\text{g}} - \frac{f_\text{r}}{v_\text{s}}\right) g .
$$

The solution is an exponential, $g \propto e^{-L/\bar L}$, whose mean length is

$$
\bar L = \frac{v_\text{g}v_\text{s}}{v_\text{s}f_\text{c} - v_\text{g}f_\text{r}} .
$$

*Dimensions:* speed squared over speed times rate is a length. *Limits:* without rescue, $\bar L = v_\text{g}/f_\text{c}$, the distance covered in one episode of growth. If $v_\text{g}f_\text{r} \ge v_\text{s}f_\text{c}$ there is no steady state: on average the tubes lengthen until something else, such as the cell edge or a shortage of tubulin, stops them.

### Worked example

Take round numbers of the order found in animal cells, chosen for illustration: $v_\text{g} = 12\unit{\mu m/min}$, $v_\text{s} = 18\unit{\mu m/min}$, $f_\text{c} = 1.5\unit{min^{-1}}$ and $f_\text{r} = 0.6\unit{min^{-1}}$. Then

$$
\bar L = \frac{12\times18}{18\times1.5 - 12\times0.6}\unit{\mu m} = \frac{216}{19.8}\unit{\mu m} = 10.9\unit{\mu m}.
$$

Now raise only the catastrophe rate, to $4\unit{min^{-1}}$. The mean falls to $216/64.8 = 3.3\unit{\mu m}$. A cell can thus replace a few long microtubules by many short ones without changing how fast they grow. Animal cells do something similar when they enter mitosis. Lowering $f_\text{c}$ to $0.3\unit{min^{-1}}$ instead makes $v_\text{g}f_\text{r} = 7.2$ exceed $v_\text{s}f_\text{c} = 5.4$, and growth becomes unbounded.

The pace is impressive: $12\unit{\mu m/min}$ is $200\unit{nm/s}$, or about 320 dimers added each second.

### Check against measurements

For fission yeast tubulin growing from stable seeds, one experiment measured a plus-end growth of $5.86\unit{nm/s}$, a shrinkage of $158.5\unit{nm/s}$ and $0.25$ catastrophes per minute. Two features of the picture are visible. Shrinkage is 27 times faster than growth, as expected if strain is released. And, neglecting rescue, the predicted mean is $5.86\times60/0.25 \approx 1400\unit{nm}$, only $1.4\unit{\mu m}$. Microtubules in cells are often much longer, partly because other proteins alter all four numbers. The protein XMAP215, for example, speeds up growth, whereas the kinesin MCAK does not walk along the tube but promotes catastrophe at its ends.

## The centrosome decides where they start

Starting a new tube from free dimers is slow, because the first small clusters fall apart more easily than they grow. Cells bypass this step with a template, the **γ-tubulin ring complex**, a ring of a third kind of tubulin that imitates the end of a microtubule. It stays at the minus end and caps it, while the plus end grows away.

In many animal cells most of these templates sit in the **centrosome**, near the nucleus. It contains two **centrioles** at right angles, each a cylinder of nine triplets of microtubules, surrounded by a protein matrix that holds the ring complexes. The new microtubules therefore start from the matrix and not from the centrioles themselves. The result is a star with minus ends at the centre and plus ends near the cell edge. The polarity becomes a map: dynein carries cargo inwards and most kinesins carry it outwards.

Dynamic instability makes the star a searching device. Tubes that meet nothing collapse, and their dimers are used again. Those whose plus end is captured, for instance by a chromosome, are stabilised.

## Common mistakes and limits

- **"All microtubules come from the centrosome."** The cells of flowering plants have none, and many animal cells also use other sites. Cells whose centrosome has been removed can still divide.
- **"GTP hydrolysis powers assembly."** Assembly proceeds even with GTP analogues that are hardly hydrolysed. Hydrolysis is what makes *disassembly* possible afterwards.
- **"A drug that stabilises microtubules should help cells divide."** Paclitaxel stabilises them and colchicine blocks their assembly, yet both arrest division, because the spindle needs microtubules that change.
- **The four-number model is simplified.** It treats catastrophe as a random event with a constant rate. Measurements indicate that it becomes more likely as a microtubule ages, which suggests several steps.

## Connections

This page builds on [molecular motors](../../biophysics/biophysics/molecular-motors.md), which walk on these tracks. *Actin filaments* are the other dynamic polymer of the cytoskeleton, and *intermediate filaments* the tough, non-polar one. *Cilia and flagella* use very stable microtubules, arranged in doublets, as a bending machine. In *mitosis* the searching and capturing described here builds the spindle.
