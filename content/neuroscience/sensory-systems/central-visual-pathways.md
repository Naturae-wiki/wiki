---
id: neuroscience/sensory-systems/central-visual-pathways
title: "Central visual pathways"
summary: "The route from retina through the lateral geniculate nucleus to the visual cortex, and the processing of form, colour and motion."
prerequisites: [neuroscience/sensory-systems/retina-and-phototransduction, neuroscience/nervous-system-organisation/cerebral-cortex]
tags: [neuroscience, vision, optic-chiasm, lateral-geniculate-nucleus, visual-cortex, retinotopy, dorsal-stream, ventral-stream]
aliases: [vie ottiche centrali, vie visive, corteccia visiva]
references:
  - title: "Visual system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Visual_system"
    license: "CC-BY-SA-4.0"
    note: "Crossing at the chiasm, targets of the optic nerve, layers of the lateral geniculate nucleus, layer 4 of V1, areas V1 to V5, visual field losses."
  - title: "The Evolution of the Pulvinar Complex in Primates and Its Role in the Dorsal and Ventral Streams of Cortical Processing"
    author: "J. H. Kaas, M. K. L. Baldwin"
    url: "https://doi.org/10.3390/vision4010003"
    license: "CC-BY-4.0"
    note: "Two streams and their history, magnocellular and parvocellular inputs, area MT, face domains, route through superior colliculus and pulvinar, blindsight."
  - title: "The Two Visual Systems Hypothesis: New Challenges and Insights from Visual form Agnosic Patient DF"
    author: "R. L. Whitwell, A. D. Milner, M. A. Goodale"
    url: "https://doi.org/10.3389/fneur.2014.00255"
    license: "CC-BY-4.0"
    note: "Loss of form perception with largely preserved grasping, damage in both ventral streams, additional dorsal damage and the resulting caution."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The two eyes look at nearly the same scene, yet the brain does not keep a "left eye picture" and a "right eye picture". It sorts the incoming fibres by *where in the world* they look. Everything to the left of the point you are looking at goes to the right half of the brain, whichever eye saw it, and everything to the right goes to the left half. Once this rule is clear, most of the anatomy follows, and so does the art of finding damage from what a person cannot see. After the sorting comes a second division, by *what the information is used for*. This page takes the two in turn.

## Sorting by side: the optic chiasm

The optics of the eye reverse the image, so an object on the left throws its image on the **right half of both retinas**. In the left eye that half lies on the side of the nose (*nasal*); in the right eye it lies on the side of the temple (*temporal*).

The axons of the [ganglion cells](retina-and-phototransduction.md) leave each eye in an **optic nerve**. The two nerves meet at the **optic chiasm**, below the hypothalamus, and there a simple rule applies:

- fibres from the **nasal** half of each retina **cross**;
- fibres from the **temporal** half **stay** on their own side.

Behind the chiasm the bundles are called **optic tracts**. The right tract contains the crossed fibres of the left eye and the uncrossed fibres of the right eye. Both look at the *left* half of the world, the left **visual hemifield**. The left tract does the same for the right.

![Left, the visual pathway from above, front at the top. Light from the left half of the visual field, solid lines, reaches the right half of both retinas and ends in the right visual cortex; the right half, dashed lines, ends in the left cortex. Fibres from the nasal half of each retina cross at the chiasm. Three cuts are marked: A in the left optic nerve, B in the middle of the chiasm, C in the left optic tract. Right, what each cut removes from the view of each eye: A, everything in the left eye; B, the outer half in each eye; C, the right half in both eyes](../../../figures/neuroscience/sensory-systems/central-visual-pathways.svg)

### Worked example: from a missing field to a place

Follow the fibres in the figure and predict the loss for each cut.

- **A, left optic nerve.** All fibres of the left eye are gone and none of the right eye. The left eye is blind; the right eye still sees both halves.
- **B, middle of the chiasm.** Only crossing fibres pass here, those of both nasal halves. The left eye loses the left half of its field and the right eye loses the right half: the two *outer* halves. This is **bitemporal hemianopia**. The pituitary gland lies just below the chiasm, so an enlarging gland can produce this pattern.
- **C, left optic tract.** The fibres are already sorted. Both eyes lose the *right* half: **homonymous hemianopia**.

**Check.** A loss in one eye only must arise in front of the chiasm; a loss of the same half in both eyes must arise behind it. A person can test the first statement by covering one eye: with cut A closing the *left* eye changes nothing, while with cut C the right half stays missing whichever eye is closed. The rule is a first approximation, since real damage is rarely a clean cut.

## The relay: lateral geniculate nucleus

About $90\,\%$ of optic nerve axons end in the **lateral geniculate nucleus** (LGN) of the thalamus. The rest go elsewhere, for example to the *superior colliculus*, which helps direct gaze, and to centres for the pupil reflex and the daily rhythm.

In humans the LGN has six main layers, and the sorting continues here. Each layer receives from **one eye only**: layers 1, 4 and 6 from the opposite eye, layers 2, 3 and 5 from the eye on the same side. The layers also separate three kinds of input.

| Pathway | Layers | Best at | Poor at |
|---|---|---|---|
| **Magnocellular** (M), large cells | 1 and 2 | low contrast, flicker, fast motion | colour |
| **Parvocellular** (P), smaller cells | 3 to 6 | fine detail, red-green differences | fast flicker |
| **Koniocellular** (K), small cells | between the layers | colour signals from short-wavelength cones, among others | less well known |

About $80\,\%$ of the cells are P and $10\,\%$ are M. The evidence is not only from recordings. In monkeys, damage to the P layers severely impairs fine detail and colour discrimination, while damage to the M layers impairs the detection of rapid flicker. The two overlap widely in the middle of their ranges.

The LGN is more than a relay station: the cortex sends many fibres back to it.

## Primary visual cortex: a distorted map

The LGN sends its axons through the **optic radiation** to **layer 4** of the primary visual cortex, called **V1** or area 17, around the calcarine sulcus of the [occipital lobe](../nervous-system-organisation/cerebral-cortex.md). Two things happen here for the first time.

- **Signals from the two eyes meet.** Many cells beyond the input layer respond to both eyes. The slight difference between the two views is a cue to depth.
- **Cells become selective for features**, above all the *orientation* of an edge. A cell may respond to a bar tilted one way and hardly to the same bar turned by a right angle.

V1 is a **retinotopic map**: neighbours in the field are neighbours in the cortex. But the scale is far from constant.

### Worked example: how much cortex for the centre of gaze?

A widely used formula by Horton and Hoyt gives the area of V1 devoted to one square degree of the field at distance $\rho$ from the centre of gaze:

$$
m(\rho) = \left(\frac{a}{\rho + b}\right)^2,\qquad a = 17.3\unit{mm},\quad b = 0.75^\circ .
$$

At the centre $m = (17.3/0.75)^2 \approx 530\unit{mm^2}$ per square degree; at $10^\circ$ it is $(17.3/10.75)^2 \approx 2.6$. The same small object covers about $200$ times more cortex when looked at directly.

Now add up one hemisphere, which sees half of the field, out to a distance $E$. A thin half-ring has area $\pi\rho\,\dd\rho$, so

$$
A(E) = \pi a^2\int_0^E \frac{\rho\,\dd\rho}{(\rho+b)^2}.
$$

Write $\rho = (\rho + b) - b$, which splits the integrand into $\dfrac{1}{\rho+b} - \dfrac{b}{(\rho+b)^2}$. Each part is elementary:

$$
A(E) = \pi a^2\left[\ln\frac{E+b}{b} + \frac{b}{E+b} - 1\right].
$$

For $E = 10^\circ$ the bracket is $2.663 + 0.070 - 1 = 1.732$, so $A \approx 940\unit{mm^2} \times 1.732 \approx 1630\unit{mm^2}$. For $E = 60^\circ$ it is $3.407$, so $A \approx 3200\unit{mm^2}$. The inner $10^\circ$ make up only $(10/60)^2 \approx 3\,\%$ of the field out to $60^\circ$, but take about **half** of the map.

**Checks.** At $E = 0$ the bracket is $\ln 1 + 1 - 1 = 0$, as it must be. Integrated from $1^\circ$ to $6^\circ$ over a wedge of $\pm10^\circ$ about the horizontal, on both sides, the same formula gives $2.2\unit{cm^2}$, the value quoted by Benson and colleagues, who compared it in 2021 with maps of 163 people. They also found a pattern the formula ignores: more cortex for the horizontal direction than for the vertical, and more for below than for above.

## Beyond V1: form, colour and motion

V1 passes its results to a set of further areas, among them V2, V3, V4 and **V5**, also called MT. Two broad routes are distinguished.

- The **ventral stream** runs towards the lower temporal lobe and serves **recognition**: shape, colour, objects and faces. Its input comes largely from the P pathway.
- The **dorsal stream** runs through V5/MT to the posterior parietal lobe and serves **location, motion and the guidance of action**. Its input comes largely from the M pathway.

A well-known case shows the difference. After carbon monoxide poisoning, a person known in the literature as DF could no longer recognise simple shapes, or say which of two blocks was wider. Yet when she reached out to pick up a block, her hand opened by an appropriate amount. The areas for recognising form in her ventral streams were damaged on both sides. People with damage to the dorsal stream can show the opposite: objects are recognised, but reaching for them is clumsy. Losses that can occur separately suggest two partly separate systems.

The case also teaches caution. DF has some damage in the dorsal stream too, and her grasping is not perfect.

## Common mistakes and limits

- **"The left eye goes to the right brain."** The left *field* does. Each eye sends fibres to both hemispheres.
- **"Hemianopia is a problem of the eyes."** In homonymous hemianopia the eyes may be entirely healthy.
- **"There is a picture in V1."** There is a map of local features. Nobody inside looks at it, and later areas do not simply receive a cleaner copy.
- **"Two streams, two separate brains."** They exchange signals at many levels, and the M and P inputs mix from V1 onwards.
- **"No V1, no vision at all."** People with damage to V1 report blindness in the matching part of the field, but some can still point to or detect moving things there. This *blindsight* is thought to use a route through the superior colliculus or other paths around V1.
- Much of the detail on layers and cell types comes from monkeys. The magnification formula is an average, and the size of V1 differs considerably between people.

## Place in the wiki

[Retina and phototransduction](retina-and-phototransduction.md) supplies the signals sorted here, and [Cerebral cortex](../nervous-system-organisation/cerebral-cortex.md) the plan of layers and areas. *Somatosensation* and *Cochlea and auditory transduction* follow the same scheme, thalamus, primary area, map, for other senses. *Stroke and cerebral ischaemia* uses field losses to locate damage, and *Neural circuits* shows how selectivity can arise from convergence.
