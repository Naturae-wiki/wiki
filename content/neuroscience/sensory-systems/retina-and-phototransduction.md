---
id: neuroscience/sensory-systems/retina-and-phototransduction
title: "Retina and phototransduction"
summary: "How rods and cones convert light into electrical signals and how retinal circuits shape them before they reach the brain."
prerequisites: [neuroscience/sensory-systems/sensory-transduction]
tags: [neuroscience, retina, photoreceptors, rods, cones, phototransduction, cyclic-gmp, receptive-field]
aliases: [retina e fototrasduzione, coni e bastoncelli, fototrasduzione]
references:
  - title: "Membrane guanylyl cyclase complexes shape the photoresponses of retinal rods and cones"
    author: "X.-H. Wen, A. M. Dizhoor, C. L. Makino"
    url: "https://doi.org/10.3389/fnmol.2014.00045"
    license: "CC-BY-3.0"
    note: "Dark current, enzyme cascade, fall in calcium and recovery; Table 2: single-photon responses and flash sensitivity of monkey rods and cones."
  - title: "Retinal Cyclic Nucleotide-Gated Channels: From Pathophysiology to Therapy"
    author: "S. Michalakis, E. Becirovic, M. Biel"
    url: "https://doi.org/10.3390/ijms19030749"
    license: "CC-BY-4.0"
    note: "Channels held open by cyclic GMP, transducin and phosphodiesterase, glutamate release, CNGA3 and CNGB3 in achromatopsia."
  - title: "Visual system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Visual_system"
    license: "CC-BY-SA-4.0"
    note: "Higher, often quoted numbers of rods and cones, number of optic nerve axons, change of retinal from cis to trans, three cone types, photosensitive ganglion cells."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A camera records how much light falls on each point and passes the whole list on. The eye does not. By the time a message leaves the retina it no longer says "this much light here". It says something closer to "brighter here than around it" or "darker than a moment ago". The retina is a thin sheet of nervous tissue that does two jobs one after the other: it **detects** light, down to single photons, and it **edits** the result.

## The cells

The basic chain has three neurons, described first because everything else modifies it:

**photoreceptor → bipolar cell → ganglion cell → brain.**

- **Photoreceptors** are the receptor cells. **Rods** work in dim light; **cones** work in daylight and give colour and fine detail. Counts in eight human retinas (C. A. Curcio and colleagues, 1990) averaged 92 million rods and 4.6 million cones. Higher figures, 120 million and 6 to 7 million, are often quoted.
- **Bipolar cells** carry the signal across the retina.
- **Ganglion cells** are the output. Their axons, about 1.2 million per eye with wide differences between people, form the optic nerve.

Two further classes work sideways. **Horizontal cells** connect photoreceptors with their neighbours, and **amacrine cells** act where bipolar cells meet ganglion cells. Both are mainly inhibitory.

The mixture changes across the sheet. At the very centre of the gaze lies the *foveola*, about $0.35\unit{mm}$ wide, which contains only cones. Further out cones thin out and rods take over.

## Phototransduction: light turns a current off

[Sensory transduction](sensory-transduction.md) introduced the surprising feature of photoreceptors: light *reduces* their activity. Here is the sequence.

**In darkness**

1. The outer segment of the cell contains plenty of **cyclic GMP**, a small messenger molecule. It holds open the **cyclic nucleotide-gated channels** of the membrane.
2. $\text{Na}^+$ and some $\text{Ca}^{2+}$ flow in: the **dark current**. It keeps the cell partly depolarised.
3. The depolarised terminal releases **glutamate** steadily.

**When light arrives**

1. A photon is absorbed by a pigment molecule, in rods **rhodopsin**: a protein (opsin) holding *retinal*, a relative of vitamin A. The photon does one thing only. It switches retinal from its bent *cis* form to its straight *trans* form.
2. The altered pigment activates many molecules of a G protein, **transducin**.
3. Transducin stimulates the enzyme **phosphodiesterase**, which destroys cyclic GMP.
4. Channels close and the dark current falls. The cell **hyperpolarises**.
5. The terminal releases **less glutamate**.

**Recovery** is as important as the response, because a detector that stays "on" is blind to the next event. The active molecules are shut off, and a feedback loop helps. With the channels closed, calcium entry stops while export continues, so calcium inside falls. Low calcium speeds up the enzyme that makes new cyclic GMP, and the channels reopen. In mice that lack this calcium control, the response to a photon grows too large and lasts too long.

## Rods and cones compared

Both use the same scheme, with different settings. Recordings from monkey photoreceptors give these typical values.

| | Rod | Cone |
|---|---|---|
| Peak current change for one photon | $0.7\unit{pA}$ | $0.035\unit{pA}$ |
| Time to peak | $190\unit{ms}$ | $48\unit{ms}$ |
| Integration time | $275\unit{ms}$ | $49\unit{ms}$ |
| Flash giving half the maximum response | $16$ photons per $\mathrm{\mu m^2}$ | $1744$ photons per $\mathrm{\mu m^2}$ |

Rods are slow and sensitive, cones fast and insensitive. In bright light rods saturate: nearly all their channels are closed and they have little left to report. The limit is not sharp, and in mice rods recover some of their response during long exposure to daylight levels.

**Colour** needs more than one kind of cone. Humans have three, most sensitive to short, medium and long wavelengths. A single photoreceptor cannot tell a dim light at its favourite wavelength from a bright one at a poorer wavelength, since either can close the same number of channels. Only by *comparing* types can the retina separate colour from brightness. Rods come in one type, and this is why colours fade at night. Faults in the genes for the cone channel, *CNGA3* or *CNGB3*, cause *achromatopsia*: people with this inherited condition have little or no cone function and see little or no colour.

### Worked example: what one photon achieves

The integration time in the table is the total charge of the response divided by its peak. The charge kept out by one photon is therefore peak times integration time. For a rod:

$$
q = 0.7\times10^{-12}\unit{A} \times 0.275\unit{s} \approx 1.9\times10^{-13}\unit{C}.
$$

Dividing by the elementary charge, $1.6\times10^{-19}\unit{C}$, gives about **1.2 million** charges that did not enter the cell because one photon was absorbed. For a cone the same sum gives $1.7\times10^{-15}\unit{C}$, about $11\,000$ charges.

**Check.** The ratio of the two charges is about $110$, of which a factor $20$ comes from the height of the response and $5.6$ from its duration. The energy for this does not come from the photon. Pumps that maintain the ion gradients supply it; the photon only operates the switch. That is what the enzyme chain buys: gain, paid for with time.

## One signal becomes two: ON and OFF

All photoreceptors do the same thing in light: they release less glutamate. Bipolar cells read that single message in two opposite ways, because they carry different receptors.

- **OFF bipolar cells** have ordinary channel-type glutamate receptors. Glutamate excites them, so they are active in the dark and hyperpolarise in light.
- **ON bipolar cells** have a G-protein-coupled receptor, *mGluR6*. When glutamate binds, it *closes* a cation channel (*TRPM1*). Less glutamate means more open channels, so light depolarises them.

Each passes its version to matching ganglion cells. Darkening is thus reported by *more* impulses in the OFF line, not merely by silence in the ON line.

![Left, voltage traces for a period of light: the photoreceptor goes down and releases less glutamate; the ON bipolar cell, whose synapse inverts the sign, goes up; the OFF bipolar cell, whose synapse keeps the sign, goes down. Right, six neighbouring points with light 1, 1, 1, 2, 2, 2 and the computed output of a cell that subtracts 0.8 times the mean of its two neighbours: 0.2, 0.2, minus 0.2, 0.8, 0.4, 0.4. The step between the two sides of the edge is 1.0, while the two uniform regions differ by only 0.2](../../../figures/neuroscience/sensory-systems/retina-and-phototransduction.svg)

## Centre and surround: reporting contrast

The [receptive field](sensory-transduction.md) of a typical ganglion cell is a small **centre** with a ring, the **surround**, that has the opposite effect. An ON-centre cell is excited by light on the centre and inhibited by light on the ring. The centre comes through the direct chain; the opposing surround is built by horizontal and amacrine cells.

### Worked example: an edge

Take a row of points and let a cell report the light at its own point minus $0.8$ times the mean of its two neighbours. The number is chosen for illustration. Light is $1$ on the left and $2$ on the right.

- Deep in the dim region: $1 - 0.8\times1 = 0.2$.
- Last dim point: $1 - 0.8\times1.5 = -0.2$.
- First bright point: $2 - 0.8\times1.5 = 0.8$.
- Deep in the bright region: $2 - 0.8\times2 = 0.4$.

The light itself steps by $1$ at the edge, and so does the output; but the two uniform regions, which also differ by $1$ in light, now differ by only $0.2$. Uniform areas are nearly silenced and the border stands out, as in the right half of the figure.

**Check.** With surround weight $0$ the output simply copies the light. With weight $1$ every uniform region gives exactly zero, whatever its brightness: a pure edge detector.

## Convergence: sensitivity against detail

With the counts above, about $97$ million photoreceptors share $1.2$ million axons, about $80$ to one (the higher figures would give about $105$). The average hides two extremes.

- **At the fovea** a cone can have a private line: one cone, one *midget* bipolar cell, one midget ganglion cell, with separate lines for ON and OFF. Detail is preserved.
- **In the periphery** many receptors feed one ganglion cell. Weak signals add up, at the cost of position.

Rods also take a different route: their own type of bipolar cell passes the signal to an amacrine cell (*AII*), which hands it to the cone bipolar cells. Night vision thus borrows the day circuits. The price is familiar: a faint star is easier to notice slightly to one side of the gaze, where there are rods.

A small population of ganglion cells contains its own pigment, *melanopsin*, and responds to light directly. It serves the pupil reflex and the daily clock more than the image.

## Common mistakes and limits

- **"Light excites photoreceptors."** It hyperpolarises them and cuts their transmitter release. Excitation starts at the ON bipolar cells.
- **"Photoreceptors fire impulses."** Photoreceptors and most bipolar cells work with graded voltages; the long axons of ganglion cells need impulses.
- **"Rods are for the edge of the image, cones for the centre."** That describes where they are common. What differs in function is sensitivity and speed.
- **"The three cones see blue, green and red."** Each responds to a broad band. The names mark the most effective wavelengths, not the only ones.
- **"The retina is a passive film."** There are many types of ganglion cell, each reporting a different feature, such as contrast, colour or motion.
- The photocurrent values come from monkeys and vary between cells and methods. The edge model has one dimension, one weight and no time course.

## Place in the wiki

This page applies [Sensory transduction](sensory-transduction.md) to one sense, and [Action potential](../neurons-and-synapses/action-potential.md) explains the impulses that ganglion cells send. *Central visual pathways* follows them to the cortex. *Neural circuits* treats lateral inhibition and convergence in general, and *Cochlea and auditory transduction* offers a contrast: a receptor that chose speed instead of enzymatic gain.
