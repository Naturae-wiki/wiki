---
id: electrical-engineering/integrated-and-embedded-electronics/integrated-circuit-fabrication
title: "Integrated circuit fabrication"
summary: "How oxidation, photolithography, etching, doping and metal deposition build a chip layer by layer, and how defects set the yield."
prerequisites: [condensed-matter-physics/semiconductors/doping, electrical-engineering/integrated-and-embedded-electronics/cmos-logic-gates]
tags: [microfabrication, photolithography, silicon, yield, integrated-circuits]
aliases: [fabbricazione dei circuiti integrati, processo planare, fotolitografia]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Semiconductor device fabrication"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Semiconductor_device_fabrication
    license: CC-BY-SA-4.0
    note: "Checked in words: repeated process steps, front and back end of line, copper damascene with barrier, killer defects per area, names of the yield models. Formulas are derived on the page."
---

A chip is not assembled from parts. It is printed. A thin disc of silicon, the **wafer**, is covered with a film, a pattern is projected on it with light, and the film is removed where the pattern says so. Then comes another film and another pattern, aligned with the previous one. After many such rounds the stack of patterned layers forms transistors and the wires between them. Most steps treat the whole wafer at once, and one exposure prints millions of details together, so making a billion transistors takes the same steps as making one. That is why integration is cheap. The weak point is the same: a single speck of dust in the wrong place can ruin a whole circuit, and the circuit cannot be repaired by changing one part.

## The basic operations

Each layer combines a few operations.

- **Oxidation.** In hot oxygen or steam, silicon grows a layer of silicon dioxide, $\mathrm{SiO_2}$, an excellent insulator. The oxygen must diffuse through the oxide already present, so growth slows. When diffusion is the limit, the rate is inversely proportional to the thickness $x$: $\dd x/\dd t = B/(2x)$, hence $x^2 = Bt$, with the constant $B$ in $\mathrm{m^2/s}$. Making a thick oxide twice as thick takes four times the total time.
- **Deposition.** Films that cannot be grown from the silicon itself are deposited, by chemical reaction of gases or by a stream of atoms from a solid source.
- **Photolithography.** The wafer is coated with a light-sensitive polymer, the **resist**. Light passes through a mask and a lens and changes the solubility of the resist, and a developer washes part of it away.
- **Etching.** Where the resist is open, a liquid or a plasma removes the film below. Liquids usually etch in all directions and undercut the resist. A plasma with ions arriving vertically cuts steeper walls, which narrow lines require.
- **Ion implantation.** Ions of a [dopant](../../condensed-matter-physics/semiconductors/doping.md) are accelerated into the silicon. The energy sets the depth, and the number per unit area, the **dose** $\Phi$ in $\mathrm{m^{-2}}$, sets the amount. A dose spread evenly over a depth $d$ gives the concentration $\Phi/d$. Heating afterwards repairs the crystal and makes the dopants active.
- **Polishing.** Mechanical and chemical polishing flattens the surface, so that the next image is in focus everywhere.

The smallest line that can be printed is limited by diffraction, as for the [resolving power](../../optics/wave-optics/resolving-power.md) of any lens:

$$
w_\text{min} = k_1\frac{\lambda}{NA} ,
$$

where $\lambda$ is the wavelength, $NA$ the numerical aperture of the lens and $k_1$ a dimensionless factor set by the process. With $\lambda = 193\unit{nm}$, $NA = 1.35$ and $k_1 = 0.30$ it gives $43\unit{nm}$. With $\lambda = 13.5\unit{nm}$ and $NA = 0.33$ it gives $12\unit{nm}$.

## Building a transistor

The figure shows a simplified sequence for one n-channel transistor.

![Cross-sections of one n-channel transistor at six stages; heights are not to scale. 1: light opens a window in the resist. 2: the oxide is etched in the window. 3: the resist is removed, and a thin gate oxide and a polysilicon gate are formed. 4: donor ions make the two n regions, with the gate as a mask. 5: an insulator is deposited and holes are etched. 6: metal fills the holes.](../../../figures/electrical-engineering/integrated-and-embedded-electronics/transistor-fabrication-steps.svg)

Step 4 contains the best idea of the sequence. The gate is made *before* the source and drain, and it stops the ions. The two n regions therefore begin at the edges of the gate, whatever small error was made in placing it. The transistor is **self-aligned**. If instead the regions were made first, the gate would need a wide overlap to be safe, and the overlap would add capacitance and [slow the gate](cmos-logic-gates.md).

A CMOS circuit also needs p-channel transistors, which must sit in n-type silicon. So an early implant makes an **n-well** in the p-type wafer, and masks protect each type of transistor while the other is being doped.

The steps that make transistors are called the **front end of line**. The **back end of line** adds the wires: several levels of metal separated by insulator and connected by vertical plugs. In the **damascene** method, used for copper, grooves are etched in the insulator, lined with a barrier that stops copper from diffusing, filled with copper, and polished until metal remains in the grooves alone. Finally the wafer is tested, cut into rectangular **dies**, and the good ones are packaged.

## Yield: deriving the Poisson law

The **yield** $Y$ is the fraction of dies that work. Suppose that defects able to destroy a circuit fall at random on the wafer, independently, with mean density $D_0$ in defects per unit area. A die has a sensitive area $A$. Divide it into $n$ small cells of area $A/n$. For large $n$ the chance that a given cell is hit is $AD_0/n$. The die works if no cell is hit:

$$
Y = \lim_{n\to\infty}\left(1 - \frac{AD_0}{n}\right)^n = e^{-AD_0} .
$$

This is the probability of zero events in a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $AD_0$.

If the process has many steps with their own densities $D_1, D_2, \dots$, the die must survive all of them, and the product of exponentials is again an exponential with $D_0 = D_1 + D_2 + \cdots$. With 40 critical steps, a total of $0.10\unit{cm^{-2}}$ leaves $0.0025\unit{cm^{-2}}$ per step. Then each step must spare $99.75\%$ of dies of $1\unit{cm^2}$.

Real defects cluster. Let the density $D$ vary from place to place, with mean $D_0$. The yield is the average of $e^{-AD}$. If $D$ has an exponential distribution,

$$
Y = \int_0^\infty e^{-AD}\,\frac{e^{-D/D_0}}{D_0}\,\dd D = \frac{1}{1 + AD_0} ,
$$

called Seeds' model. A triangular distribution between $0$ and $2D_0$ gives Murphy's, $Y = \left[(1 - e^{-AD_0})/(AD_0)\right]^2$. Both exceed the Poisson value. For the same number of defects, clustering puts several of them on dies that are already lost and spares others.

![Yield against the mean number of killer defects per die for random defects (Poisson, solid) and for two models of clustered defects (Murphy, dashed; Seeds, dotted). The dots are the two dies of the example.](../../../figures/electrical-engineering/integrated-and-embedded-electronics/die-yield-models.svg)

## Worked example: a large die or four small ones

A wafer has diameter $d = 300\unit{mm}$ and $D_0 = 0.10\unit{cm^{-2}}$. The number of whole square dies is estimated by

$$
n \approx \frac{\pi d^2}{4A} - \frac{\pi d}{\sqrt{2A}} .
$$

The first term is the ratio of areas. The second is an empirical correction for the incomplete dies along the edge: circumference divided by the diagonal of a die.

| Die area | Dies | Poisson yield | Good dies |
|---|---|---|---|
| $1\unit{cm^2}$ | $707 - 67 = 640$ | $e^{-0.1} = 0.905$ | 579 |
| $4\unit{cm^2}$ | $177 - 33 = 143$ | $e^{-0.4} = 0.670$ | 96 |

(The last count uses unrounded values.) The die is 4 times larger, but there are 6.0 times fewer good ones, so each costs 6.0 times as much in wafer processing. If the same system can be split into four dies of $1\unit{cm^2}$, one wafer supplies $579/4 = 145$ systems instead of 96, provided that only tested dies are assembled. The cost of connecting them must be set against this gain.

*A doping step.* An n-well implanted with a dose of $1.0\times10^{17}\unit{m^{-2}}$ and spread over $0.50\unit{\mu m}$ has a mean concentration of $2.0\times10^{23}\unit{m^{-3}}$. It must exceed the acceptor concentration of the wafer, because only the difference makes the silicon n-type.

## Checks, mistakes and limits

- **Dimensions.** $AD_0$ is area times number per area, a pure number, as an exponent must be.
- **Limits.** For $AD_0 \ll 1$ the three models agree: $Y \approx 1 - AD_0$. For $AD_0 = 3$ they give $0.050$, $0.10$ and $0.25$, so the choice matters for large dies.
- **Treating the yield as a constant of the factory.** The defect density belongs to the process; the yield depends on the area too.
- **Reading a process name as a length.** Names such as "5 nm" are labels of a generation, not the measured size of a gate.
- **Oxide sits only on top.** Growing oxide consumes silicon: about $0.44$ of the final thickness lies below the original surface.
- **Every particle kills.** A particle in an empty region, or much smaller than the lines, may do nothing. $D_0$ counts the harmful ones, and it rises when lines become narrower even if the dust is the same.

The yield formula describes random defects. A systematic error, such as a badly aligned mask, can spoil a whole region and needs a separate factor. Memories often include spare rows that replace faulty ones, so some defects are tolerated.

The regions made here are the [p-n junctions](../../condensed-matter-physics/semiconductors/pn-junction.md) and [transistors](../../electromagnetism/electronics/transistors.md) used in circuits. A complete system on one die is the subject of [microcontrollers](microcontrollers.md).
