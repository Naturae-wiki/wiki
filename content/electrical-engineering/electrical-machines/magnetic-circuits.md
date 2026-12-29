---
id: electrical-engineering/electrical-machines/magnetic-circuits
title: Magnetic circuits
summary: "Magnetomotive force and reluctance, the effect of an air gap, saturation, and hysteresis and eddy-current losses in iron cores."
prerequisites: [electromagnetism/magnetostatics/amperes-law, electromagnetism/fields-in-matter/ferromagnetism]
tags: [magnetic-circuits, reluctance, air-gap, core-losses]
aliases: [circuiti magnetici, riluttanza magnetica, legge di Hopkinson]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Magnetic circuit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnetic_circuit
    license: CC-BY-SA-4.0
    note: "Checked: Hopkinson's law F = Phi R, the variables that set the reluctance, fringing at gaps, and the limits of the electrical analogy."
---

A coil wound on an iron ring produces a much larger magnetic flux than the same coil in air, and almost all of that flux stays inside the iron. Iron guides flux roughly as a copper wire guides current. A **magnetic circuit** uses this likeness as a method of calculation: the coil is a source, each piece of iron or air along the path is a resistance, and the flux is what flows. A field problem in three dimensions becomes simple arithmetic. This is how engineers make a first estimate for transformers, motors, relays and inductors.

## Magnetomotive force and reluctance

Take a core with a coil of $N$ turns carrying a current $I$. [Ampère's law](../../electromagnetism/magnetostatics/amperes-law.md), written for the [field $\vec H$](../../electromagnetism/fields-in-matter/h-field.md) (in $\mathrm{A/m}$), says that along any closed path linking all the turns, in quasi-static conditions,

$$
\oint \vec H\cdot\dd\vec\ell = NI \equiv \mathcal F .
$$

The quantity $\mathcal F$ is the **magnetomotive force**. Its SI unit is the ampere, and it is often quoted in ampere-turns. Despite the name, it is not a force.

Now make three assumptions. The flux $\Phi$ (in $\mathrm{Wb}$) stays inside the core, so it is the same through every cross-section of a single loop. The flux density is uniform over each cross-section of area $A$, so $B = \Phi/A$. Each piece has a constant relative permeability $\mu_r$, so $H = B/(\mu_0\mu_r)$. Split the path into pieces $k$ of length $\ell_k$. The integral becomes a sum:

$$
NI = \sum_k H_k\ell_k = \sum_k \frac{B_k}{\mu_0\mu_{r,k}}\,\ell_k = \Phi\sum_k\frac{\ell_k}{\mu_0\mu_{r,k}A_k} .
$$

The flux comes out of the sum because it is common to all pieces. Each remaining factor is the **reluctance** of a piece:

$$
\mathcal R_k = \frac{\ell_k}{\mu_0\mu_{r,k}A_k}, \qquad \mathcal F = \Phi\sum_k \mathcal R_k .
$$

This is **Hopkinson's law**, which has the form of Ohm's law. Reluctance is measured in $\mathrm{A/Wb}$, which equals $\mathrm{H^{-1}}$. Pieces in series add their reluctances. Where a core branches, the fluxes entering and leaving the junction balance, because $\vec B$ has no sources, so parallel branches combine as parallel resistors do.

![Left: a core with a coil on one leg and a cut in the opposite leg; the dashed line is the mean flux path. The core is to scale for the worked example, but the gap is drawn five times too long. Right: the equivalent circuit, a source $NI$ driving the flux through two reluctances in series.](../../../figures/electrical-engineering/electrical-machines/gapped-core-and-equivalent-circuit.svg)

The flux linked by the coil is $N\Phi$. In the linear range the [inductance](../../electromagnetism/induction/self-and-mutual-inductance.md) follows at once:

$$
L = \frac{N\Phi}{I} = \frac{N^2}{\sum_k\mathcal R_k} .
$$

## The effect of an air gap

Cut a gap of length $g$ in a core of iron length $\ell_c$ and uniform area $A$. Neglecting the spreading of the field at the gap, the ratio of the two reluctances is

$$
\frac{\mathcal R_g}{\mathcal R_c} = \frac{g/(\mu_0A)}{\ell_c/(\mu_0\mu_rA)} = \frac{\mu_r\,g}{\ell_c} .
$$

A gap therefore counts as much as a length $\mu_r g$ of iron. With $\mu_r$ in the thousands, a millimetre of air is equivalent to metres of iron.

**Worked example.** A square core has $\ell_c = 0.40\unit{m}$, $A = 4.0\unit{cm^2}$ and $\mu_r = 4000$. The coil has $N = 500$ turns and carries $I = 2.0\unit{A}$. The gap is $g = 1.0\unit{mm}$, small enough for the iron length to stay almost unchanged.

- Iron: $\mathcal R_c = 0.40/(4\pi\times10^{-7}\cdot4000\cdot4.0\times10^{-4}) = 1.99\times10^5\unit{A/Wb}$.
- Gap: $\mathcal R_g = 1.0\times10^{-3}/(4\pi\times10^{-7}\cdot4.0\times10^{-4}) = 1.99\times10^6\unit{A/Wb}$, ten times as much.
- Flux: $\Phi = 1000/(2.19\times10^6) = 4.57\times10^{-4}\unit{Wb}$, so $B = \Phi/A = 1.14\unit{T}$.
- Inductance: $L = 500^2/(2.19\times10^6) = 0.114\unit{H}$.

Of the $1000\unit{A}$ of magnetomotive force, $909\unit{A}$ is spent on one millimetre of air and $91\unit{A}$ on $40\unit{cm}$ of iron. The closed core would reach the same flux density with only $0.18\unit{A}$ in the coil.

Why accept a gap, then? In motors it is unavoidable, since the rotor must turn. In inductors it is useful. If $\mu_r$ halves, $\mathcal R_c$ doubles, but the total rises only from $2.19\times10^6$ to $2.39\times10^6\unit{A/Wb}$, and $L$ falls by about 8%. Without a gap $L$ would halve. The gap makes the inductance smaller but far less dependent on the iron. It also stores most of the [magnetic energy](../../electromagnetism/induction/magnetic-energy.md): the density $B^2/(2\mu_0\mu_r)$ is $\mu_r$ times larger in air at the same $B$.

## Saturation

For the closed core at $2.0\unit{A}$, Hopkinson's law with $\mu_r = 4000$ gives $B = 12.6\unit{T}$. No iron core does this. In a [ferromagnet](../../electromagnetism/fields-in-matter/ferromagnetism.md) the magnetisation cannot exceed the value at which all the atomic moments are aligned. Beyond the knee of the curve, at roughly $1.5$ to $2\unit{T}$ for common electrical steels, extra current adds little flux.

The method survives if $\mu_r$ is not used. Choose $B$, read $H$ from the measured curve of the material, and compute the current needed:

$$
NI = H(B)\,\ell_c + \frac{B}{\mu_0}\,g .
$$

![Flux density against magnetomotive force for the core of the example, without a gap and with gaps of 0.5 mm and 1.0 mm. The iron follows a model curve with initial relative permeability 4000 and saturation near 1.8 T. A longer gap gives a lower and straighter line, and saturation arrives at a larger current.](../../../figures/electrical-engineering/electrical-machines/air-gap-magnetisation-curves.svg)

The gap does not raise the flux density at which the iron saturates. It raises the current needed to get there.

## Losses in the iron

With alternating flux the core heats up, for two reasons.

**Hysteresis.** With winding resistance ignored, the source supplies the power $vi = Ni\,\dd\Phi/\dd t$. In a uniform closed core $Ni = H\ell_c$ and $\Phi = BA$, so the energy supplied in a time $\dd t$ is $A\ell_c\,H\,\dd B$. When the material follows a slow closed loop in the $B$-$H$ plane, the energy lost per unit volume in each cycle is

$$
w_h = \oint H\,\dd B ,
$$

which is the area of the loop, in $\mathrm{J/m^3}$. The power per unit volume is $f\,w_h$, proportional to the frequency $f$ if the loop keeps its shape.

**Eddy currents.** By [Faraday's law](../../electromagnetism/induction/faradays-law.md) a changing flux also drives currents in the iron itself. Cores are therefore made of thin insulated sheets parallel to the flux. In a wide sheet of thickness $d$, take a long thin loop of length $s$ whose sides lie at $\pm x$ from the middle plane. Faraday's law gives $2sE = 2xs\,|\dd B/\dd t|$, so $E = x\,|\dd B/\dd t|$. The power density is $E^2/\rho$, with $\rho$ the resistivity. The average of $x^2$ from $-d/2$ to $d/2$ is $d^2/12$. For $B = \hat B\sin 2\pi ft$, the time average of $(\dd B/\dd t)^2$ is $2\pi^2f^2\hat B^2$. Multiplying,

$$
p_e = \frac{d^2}{12\rho}\,2\pi^2f^2\hat B^2 = \frac{\pi^2f^2\hat B^2d^2}{6\rho} .
$$

For $d = 0.35\unit{mm}$, $\rho = 4.7\times10^{-7}\unit{\Omega\,m}$, $f = 50\unit{Hz}$ and a peak $\hat B = 1.14\unit{T}$, this is $1.4\times10^3\unit{W/m^3}$. Halving the thickness divides it by four. The derivation assumes that $B$ is uniform across the sheet, which requires $d$ to be small compared with the [skin depth](../../electromagnetism/electromagnetic-waves/waves-in-conductors.md), here about $0.8\unit{mm}$. Measured losses are usually higher than the sum of these two terms, because moving domain walls create additional local eddy currents.

## Checks, limits and common mistakes

- **Dimensions.** $\mathcal R\,\Phi$ has units $\mathrm{(A/Wb)\cdot Wb = A}$, as $NI$ must.
- **Limiting cases.** For $g\to0$ the total reluctance returns to $\mathcal R_c$. For $\mu_r\to\infty$ only the gap matters, and $B\to\mu_0NI/g$. In the example this limit is $1.26\unit{T}$, 10% above the full result.
- **The analogy is formal.** A resistance carrying current dissipates power. A reluctance carrying constant flux does not: energy is stored, and iron losses need a changing flux.
- **Leakage and fringing.** Air is a poor magnetic insulator compared with the insulation of a wire, so some flux bypasses the intended path. At a gap the field bulges outwards, which enlarges the effective area and lowers $\mathcal R_g$. The simple formula needs $g$ to be small compared with the width of the core.
- **Confusing $B$ and $H$ in the gap.** With equal areas, $B$ is the same in iron and gap. $H$ is $\mu_r$ times larger in the gap.

## Connections

[Power transformers](power-transformers.md) are closed magnetic circuits with two windings, in which reluctance fixes the magnetising current and iron losses set the no-load power. [Synchronous machines](synchronous-machines.md) and [induction motors](induction-motors.md) have an air gap that takes much of the magnetomotive force. Gapped inductors store energy in converters such as the [buck converter](../power-electronics/buck-converter.md).
