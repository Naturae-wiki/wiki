---
id: geology/minerals/optical-mineralogy
title: "Optical mineralogy and the petrographic microscope"
summary: "Thin sections under polarised light: relief, pleochroism, birefringence, interference colours and extinction angles."
prerequisites: [geology/minerals/crystal-systems-of-minerals, optics/wave-optics/birefringence]
tags: [mineralogy, petrography, thin-section, birefringence, polarised-light]
aliases: ["mineralogia ottica", "microscopio petrografico", "sezione sottile"]
references:
  - title: "Optical mineralogy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Optical_mineralogy
    license: CC-BY-SA-4.0
    note: "Checked: 30 micrometre sections, Nicol, Sorby 1858, relief, Becke line, pleochroic minerals, extinction, sections normal to an optic axis, compensation, interference figures."
  - title: "Petrographic microscope"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Petrographic_microscope
    license: CC-BY-SA-4.0
    note: "Checked: polariser, analyser, rotating stage readable to better than 1 degree, Bertrand lens, slot for plates, Nicol prism 1829, Amici 1830, Fuess 1875."
  - title: "Olivine"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Olivine
    license: CC-BY-SA-4.0
    note: "Checked: refractive indices 1.63 to 1.69, birefringence 0.040, orthorhombic symmetry, poor cleavage."
  - title: "Quartz"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Quartz
    license: CC-BY-SA-4.0
    note: "Checked: refractive indices about 1.544 and 1.553, birefringence 0.009, no pleochroism, no cleavage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A dark lava looks opaque in the hand. Cut a slice of it, glue it to glass and grind it down to $0.03\unit{mm}$, and most of its minerals become transparent. Place the slice between two crossed polarisers and grains that were colourless light up in grey, yellow, blue or pink. Turn the slice and each grain goes dark four times in a full rotation.

None of these colours belong to the minerals. They are produced by [birefringence](../../optics/wave-optics/birefringence.md), and they can be read as measurements. **Optical mineralogy** uses them, with shape and cleavage, to identify minerals too small to test by hand and to see how they fit together in the rock.

## The thin section and the microscope

A **thin section** is a slice of rock mounted on a glass slide and ground to a standard thickness of about $30\unit{\mu m}$. It must be thin enough to transmit light and to keep grains from overlapping, and the thickness must be known because the colours depend on it.

The **petrographic microscope** adds four things to an ordinary one:

1. a **polariser** below the specimen, so that the light entering it vibrates in one direction;
2. a **rotating stage** with a scale in degrees;
3. an **analyser** above the objective, a second polariser at right angles to the first, which can be slid out;
4. a slot for plates of known retardation, and a *Bertrand lens* to view interference figures.

With the polariser alone one observes in **plane-polarised light**; with the analyser inserted, between **crossed polars**. The parts have a long history: William Nicol invented his polarising prism in 1829, and in 1858 Henry Clifton Sorby pointed out the value of thin sections for the study of rocks. Filters have since replaced the prisms.

## Plane-polarised light: relief, colour, pleochroism

**Relief** is how strongly a grain stands out from its surroundings. Its edges and scratches bend light in proportion to the difference in refractive index between the mineral and the mounting medium, whose index is near $1.54$. Quartz ($1.544$ to $1.553$) nearly disappears. Olivine ($1.63$ to $1.69$) looks rough and raised. To learn which side has the higher index, use the **Becke line**, a bright fringe at the boundary: when the objective is raised from focus, it moves towards the higher index.

**Pleochroism** is a change of colour as the stage turns. In a coloured anisotropic crystal, absorption depends on the direction of vibration. Biotite, for example, changes from pale to dark brown, because light vibrating parallel to its sheets is absorbed much more than light vibrating across them. Hornblende and tourmaline also change. Colourless minerals and cubic crystals do not. Small dark *pleochroic haloes* in biotite surround grains such as zircon, whose radioactive decay has damaged the crystal around them.

**Cleavage** appears as fine parallel lines. The angle between two sets, seen end on, separates pyroxene (about $90^\circ$) from amphibole (about $56^\circ$ and $124^\circ$).

## Crossed polars: interference colours

Glass, holes and cubic minerals such as halite and garnet do not change the polarisation. Between crossed polars they stay black at every stage position: they are **isotropic**.

In any other mineral the light splits into two waves vibrating at right angles, along directions fixed in the section, with refractive indices $n_1 < n_2$. After a thickness $d$ the slow wave lags by the **path difference**

$$
R = d\,(n_2 - n_1),
$$

a length, corresponding to the phase $\Gamma = 2\pi R/\lambda$ at wavelength $\lambda$. If $\varphi$ is the angle between the polariser and one vibration direction, the transmitted intensity, derived on the page on [birefringence](../../optics/wave-optics/birefringence.md), is

$$
I = I_0\,\sin^2(2\varphi)\,\sin^2\!\left(\frac{\pi R}{\lambda}\right).
$$

The second factor depends on wavelength, and so white light emerges coloured. Wavelengths with $R/\lambda$ a whole number are removed. As $R$ grows from zero, the colour passes through black, grey, white, yellow and red, then violet, blue, green, yellow and red again, paler with each repetition. These are **Newton's colours**. They are divided into *orders*, each about $550\unit{nm}$ wide, since the eye is most sensitive to light near that wavelength.

![Interference colour chart, calculated from the transmission formula for white light and shown approximately as a screen can reproduce it. Each line from the origin is one birefringence. It meets the standard thickness of 30 micrometres (dashed) at the path difference seen in a thin section: 270 nm for quartz, 540 nm for a birefringence of 0.018, 1200 nm for olivine; calcite is far off the chart to the right](../../../figures/geology/minerals/interference-colour-chart.svg)

**Worked example.** At $d = 30\unit{\mu m}$:

- Quartz, with $\Delta n = 0.009$, gives at most $R = 30\,000\unit{nm}\times0.009 = 270\unit{nm}$: grey to white, first order.
- Olivine, with $\Delta n = 0.040$, gives up to $1200\unit{nm}$: bright blue-green of the third order.
- Calcite, with $\Delta n = 0.172$, gives up to $5160\unit{nm}$. Dark bands fall at $5160/m$, that is, at $645$, $573$, $516$, $469$ and $430\unit{nm}$ for $m = 8$ to $12$. Five narrow gaps spread over the visible spectrum leave a pale, almost white light, called *high-order white*.

The chart works in both directions. Because quartz is common and its birefringence is known, it serves as a gauge. If the quartz grains reach a clear yellow, near $350\unit{nm}$, the section is about $350/0.009 = 39\,000\unit{nm} = 39\unit{\mu m}$ thick, and all its colours are too high.

**The cut matters.** The value $n_2 - n_1$ belongs to the section, not only to the mineral. It is largest for one orientation and falls to zero for a slice perpendicular to an optic axis, which stays dark throughout. Grains of one mineral therefore show a range of colours, and only the *highest* is compared with the tables.

## Extinction and extinction angles

The first factor of the formula vanishes when $\varphi = 0^\circ$ or $90^\circ$: the grain is **extinct** each time a vibration direction lines up with the polariser, every $90^\circ$ of rotation. It is brightest halfway between.

The **extinction angle** is the angle between a visible direction in the crystal, such as a cleavage trace or a long edge, and the nearest extinction position. Symmetry restricts it, as described in [crystal systems of minerals](crystal-systems-of-minerals.md):

- in *orthorhombic* crystals the vibration directions follow the crystal axes, and sections containing an axis show **parallel** (straight) extinction. Orthopyroxene is an example;
- in *monoclinic* crystals only one axis is fixed by symmetry, and most sections show **inclined** extinction. Clinopyroxenes reach about $45^\circ$, while common hornblende stays below about $30^\circ$;
- in *triclinic* crystals such as plagioclase inclined extinction is the rule. The largest angle between twin bands is used to estimate the calcium content.

**How accurate is it?** Near extinction $I/I_\text{max} = \sin^2(2\varphi)$. A rotation of $1^\circ$ gives only 0.12% of the maximum, and 1% is reached at $2.9^\circ$. The minimum is flat, so judging darkness by eye is uncertain by a degree or so even on a stage that can be read more finely. Averaging the positions of equal brightness on either side does better.

## Fast, slow and interference figures

To find which vibration direction is slow, turn the grain $45^\circ$ from extinction and insert a plate of known $R_p$. If the slow directions coincide, the path differences add and the colour rises. If they are crossed, the result is the difference $|R - R_p|$, always lower than the larger of the two. When $R = R_p$ the grain goes black. This **compensation** measures $R$ directly.

Strongly converging light, viewed through the Bertrand lens, sends rays through the crystal in many directions at once. The *interference figure* tells uniaxial crystals, which show a dark cross that stays whole, from biaxial ones, whose cross opens into two curved bars when the stage is turned.

## Common mistakes and limits

- **Confusing pleochroism with interference colour.** Pleochroism is absorption, seen with the analyser *out*. Interference colours need both polarisers.
- **Calling a grain isotropic after one look.** It may be cut across an optic axis. Check other grains or the interference figure.
- **Reading first-order white as high-order white.** Insert a plate: the first changes strongly, the second hardly at all.
- **Trusting colours at grain edges,** where the slice is thinner.
- **Using transmitted light for opaque minerals.** Magnetite and pyrite stay black at $30\unit{\mu m}$ and need polished surfaces and reflected light.

Solid solution adds real scatter, since indices vary with composition, and the finest clays are too small to resolve. X-ray diffraction or electron beams then take over.

## Connections

The underlying physics is in [birefringence](../../optics/wave-optics/birefringence.md) and, for two optic axes, in [crystal optics](../../optics/optics-of-media/crystal-optics.md). Thin sections are the everyday evidence behind [igneous textures](../igneous-rocks-and-volcanism/igneous-textures.md) and [metamorphic textures and foliation](../metamorphism/metamorphic-textures-and-foliation.md).
