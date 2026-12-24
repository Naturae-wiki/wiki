---
id: mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids
title: "Longitudinal waves"
summary: "Compression waves in rods and fluids, with speeds sqrt(Y/rho) and sqrt(B/rho)."
prerequisites: [mechanics/mechanical-waves/harmonic-waves]
tags: [waves, sound, elasticity]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.1 \"Speed of Sound, Frequency, and Wavelength\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Sound waves\"."
  - title: "Speed of sound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Speed_of_sound"
    license: "CC-BY-SA-4.0"
    note: "Newton and Laplace, values for air and water, rods compared with bulk solids."
aliases: [onde longitudinali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hit the end of a long steel rod with a hammer, and the far end moves a moment later. The rod did not move as a whole: the blow squeezed a thin layer, which pushed the next one, and so on. The squeeze travelled along the rod while each layer shifted only a little and came back. A wave in which the medium moves back and forth along the direction of travel is **longitudinal**. Sound in air and water is of this kind. As in every mechanical wave, its speed is set by a contest between stiffness, which hurries each layer back, and density, which makes it slow to respond. This page derives that speed for rods, fluids and gases.

## Displacement, strain and pressure

Label each layer of the medium by its position $x$ at rest, and let $u(x, t)$, in metres, be its displacement along $x$. A slab between $x$ and $x + \Delta x$ has the new thickness

$$
\Delta x + u(x + \Delta x, t) - u(x, t) \approx \Delta x\left(1 + \frac{\partial u}{\partial x}\right).
$$

The derivative $\partial u/\partial x$ is the fractional change of thickness, the **strain**, a pure number. It is positive where the medium is stretched and negative where it is compressed. A uniform $u$ means that the material has been moved but not deformed, and creates no force. Only *differences* of displacement matter.

![Layers of a medium at rest and displaced by a wave travelling to the right, with the displacements exaggerated, and graphs of the displacement $u$ (solid) and the pressure change $\delta p$ (dashed) at the same instant. Small arrows show the direction of the displacement: layers move towards the compressed regions from both sides. The pressure is highest where $u$ is zero.](../../../figures/mechanics/mechanical-waves/sound-wave-layers.svg)

## Waves in a thin rod

Let the rod have density $\rho$, in $\mathrm{kg/m^3}$, and cross-section $S$, in $\mathrm{m^2}$. For small strains Hooke's law holds: the stress, or force per unit area, is $Y\,\partial u/\partial x$, where $Y$ is **Young's modulus** in pascals. The layers to the right of a cut pull on those to the left with the force $SY\,\partial u/\partial x$.

The net force on the slab is the difference between the forces at its two faces,

$$
SY\left[\left.\frac{\partial u}{\partial x}\right|_{x + \Delta x} - \left.\frac{\partial u}{\partial x}\right|_{x}\right] \approx SY\,\frac{\partial^2u}{\partial x^2}\,\Delta x .
$$

The mass of the slab is $\rho S\Delta x$ and its acceleration $\partial^2u/\partial t^2$. Newton's second law, divided by $S\Delta x$, is

$$
\rho\,\frac{\partial^2 u}{\partial t^2} = Y\,\frac{\partial^2 u}{\partial x^2} .
$$

This is the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) with speed

$$
v = \sqrt{\frac{Y}{\rho}} .
$$

The cross-section has cancelled: a thicker rod is stiffer and heavier in the same proportion.

## Waves in a fluid

A fluid is compressed when the pressure on it rises. Its **bulk modulus** $B$, in pascals, is defined by $\delta p = -B\,\delta V/V$, where $\delta p$ is the pressure change and $\delta V/V$ the fractional change of volume. In a plane wave the layers move only along $x$, so $\delta V/V = \partial u/\partial x$ and

$$
\delta p = -B\,\frac{\partial u}{\partial x} .
$$

The pressure pushes the slab forward on its left face and backward on its right face. The net force is $S[\delta p(x) - \delta p(x + \Delta x)] \approx -S\,\Delta x\,\partial(\delta p)/\partial x = SB\,\Delta x\,\partial^2u/\partial x^2$. Setting this equal to mass times acceleration gives the same equation as before with $B$ in place of $Y$:

$$
v = \sqrt{\frac{B}{\rho}} .
$$

A fluid at rest does not resist being sheared, so inside it there is no elastic force to carry a transverse wave. Sound in a fluid is purely longitudinal.

**Check of units.** A pascal is $\mathrm{N/m^2} = \mathrm{kg/(m\,s^2)}$; divided by $\mathrm{kg/m^3}$ it gives $\mathrm{m^2/s^2}$, the square of a speed.

## The speed of sound in a gas

Compressing a gas warms it, and warm gas pushes back harder. In sound the heat has to flow over about half a wavelength to even out the temperature. In one period it cannot: at $1000\unit{Hz}$ it spreads through air over roughly a tenth of a millimetre, against a half wavelength of $17\unit{cm}$. The compression is therefore [adiabatic](../../thermodynamics/first-law/adiabatic-process.md), with $pV^\gamma$ constant, where $\gamma$ is the ratio of the heat capacities. Differentiating, $\dd p/\dd V = -\gamma p/V$, so $B = -V\,\dd p/\dd V = \gamma p$.

For an [ideal gas](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) of molar mass $M$ at absolute temperature $T$, $p/\rho = RT/M$, where $R = 8.314\unit{J/(mol\,K)}$. Hence

$$
v = \sqrt{\frac{\gamma p}{\rho}} = \sqrt{\frac{\gamma RT}{M}} .
$$

At a given temperature the pressure does not matter: doubling it doubles both the stiffness and the density. Newton assumed a constant temperature, for which $B = p$, and found a value too low by the factor $1/\sqrt{\gamma} = 0.845$. Laplace supplied the missing $\gamma$.

## Worked examples

**Air at $20^\circ\mathrm C$.** With $\gamma = 1.40$, $M = 0.02896\unit{kg/mol}$ and $T = 293.15\unit{K}$,

$$
v = \sqrt{\frac{1.40\times8.314\times293.15}{0.02896}} = 343\unit{m/s} .
$$

Newton's formula would give $290\unit{m/s}$. Near room temperature the speed grows by about $0.59\unit{m/s}$ per degree. In helium, with $\gamma = 5/3$ and $M = 0.0040\unit{kg/mol}$, it is $1008\unit{m/s}$, almost three times as much. Breathing helium raises the resonances of the vocal tract, not the frequency of the vocal folds, and this changes the colour of the voice.

**Steel and water.** For a steel rod with $Y = 2.0\times10^{11}\unit{Pa}$ and $\rho = 7850\unit{kg/m^3}$, $v = 5050\unit{m/s}$. For water with $B = 2.19\times10^9\unit{Pa}$ and $\rho = 998\unit{kg/m^3}$, $v = 1480\unit{m/s}$. Both are denser than air by far, but stiffer by a much larger factor.

**How far does the air move?** In ordinary conversation the pressure amplitude is about $\delta p_0 = 0.028\unit{Pa}$. For the wave $u = u_0\cos(kx - \omega t)$,

$$
\delta p = -B\,\frac{\partial u}{\partial x} = Bk\,u_0\sin(kx - \omega t), \qquad\text{so}\qquad \delta p_0 = Bk\,u_0 .
$$

At $1000\unit{Hz}$, $k = 2\pi f/v = 18.3\unit{rad/m}$, and at atmospheric pressure $B = 1.40\times1.013\times10^5 = 1.42\times10^5\unit{Pa}$. Then $u_0 = 0.028/(1.42\times10^5\times18.3) \approx 1.1\times10^{-8}\unit{m}$, some eleven nanometres.

## Pressure and displacement are out of step

The displacement follows a cosine and the pressure a sine: they differ by a quarter of a cycle. Where $u$ is largest, neighbouring layers have moved equally, so nothing is squeezed and $\delta p = 0$. Where $u = 0$ and the layers on both sides have moved inwards, the pressure is highest. Microphones and ears respond mainly to pressure, so in a [standing sound wave](standing-waves.md) the loudest places are the *nodes* of displacement.

## Limits and common mistakes

- **Rod or bulk?** The formula with $Y$ needs a rod much thinner than the wavelength, whose sides are free to bulge. Inside a large solid the material cannot move sideways and is stiffer. The speed is then $\sqrt{(B + \frac43G)/\rho}$, with $G$ the shear modulus: about $5800\unit{m/s}$ in steel. This is the P wave of [seismology](../../geophysics/solid-earth/seismic-waves.md). Solids also carry transverse waves.
- **"Denser means faster."** At equal stiffness, higher density makes waves *slower*.
- **Confusing the wave speed with the speed of the layers.** In the conversation above, $u_0\omega$ is only $0.07\unit{mm/s}$.
- **Loud sounds.** The derivation needs $\delta p \ll B$. In very strong waves the crests outrun the troughs and [shocks form](../../acoustics/acoustics/nonlinear-acoustics.md).

## Connections

The reasoning is the same as for [waves on a string](waves-on-a-string.md), with an elastic modulus in place of the tension and $\rho$ in place of the mass per unit length. The solutions are the [harmonic waves](harmonic-waves.md) of the previous pages. The [acoustic wave equation](../../acoustics/acoustics/acoustic-wave-equation.md) extends the fluid case to three dimensions.
