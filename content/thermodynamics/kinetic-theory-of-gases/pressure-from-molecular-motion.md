---
id: thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion
title: "Pressure from molecular motion"
summary: "Derivation of p = (1/3) n m <v^2> from momentum transfer to the walls."
prerequisites: [thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas, mechanics/newtonian-dynamics/impulse]
tags: [kinetic-theory, pressure, ideal-gas]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Pressure, volume, and temperature\": derivation of pressure from collisions with the walls."
aliases: [pressione e moto molecolare, interpretazione cinetica della pressione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The steady pressure of a gas on its container is the average effect of an enormous number of molecular impacts. Kinetic theory derives it from the momentum the molecules transfer to the walls.

## One molecule

A molecule of mass $m$ in a cubic box of side $L$ has velocity component $v_x$ towards a wall perpendicular to $x$. In an elastic collision $v_x$ reverses, so the wall receives momentum $2mv_x$. The molecule returns to the same wall after travelling $2L$ in $x$, i.e. after a time $2L/v_x$. The average force it exerts is

$$
\bar F = \frac{2mv_x}{2L/v_x} = \frac{mv_x^2}{L}
$$

Collisions with the other walls do not change $v_x$, and collisions between molecules only exchange momentum among them, without changing the totals.

## All molecules

Summing over $N$ molecules and dividing by the area $L^2$:

$$
p = \frac{\sum_i mv_{x,i}^2}{L^3} = \frac{Nm\langle v_x^2\rangle}{V}
$$

By isotropy, $\langle v_x^2\rangle = \langle v_y^2\rangle = \langle v_z^2\rangle = \frac13\langle v^2\rangle$. Hence

$$
p = \frac13\,\frac NV\,m\langle v^2\rangle = \frac23\,\frac NV\,\langle\tfrac12 mv^2\rangle
$$

**Pressure is two thirds of the translational kinetic energy per unit volume.** The result does not depend on the shape of the container.

![A molecule bouncing between two walls: each impact transfers momentum $2mv_x$, repeated every $2L/v_x$.](../../../figures/thermodynamics/kinetic-theory-of-gases/molecule-in-box.svg)

## In terms of density

With mass density $\rho = Nm/V$,

$$
p = \tfrac13\rho\langle v^2\rangle \quad\Rightarrow\quad v_\text{rms} = \sqrt{\langle v^2\rangle} = \sqrt{\frac{3p}{\rho}}
$$

**Example.** Air at $p = 1.01\times10^5\unit{Pa}$ and $\rho = 1.20\unit{kg/m^3}$: $v_\text{rms} = \sqrt{3\cdot1.01\times10^5/1.20} \approx 503\unit{m/s}$, faster than sound ($343\unit{m/s}$), as expected since sound is carried by the molecular motion.

## Comparison with the ideal gas law

Comparing $pV = \frac23N\langle\frac12mv^2\rangle$ with the [ideal gas law](../temperature-and-heat/ideal-gas-law.md) $pV = Nk_\text{B}T$ gives the kinetic interpretation of temperature: see [temperature and molecular kinetic energy](temperature-and-molecular-kinetic-energy.md).

## Assumptions revisited

The derivation does not actually require elastic collisions with smooth walls. A rough wall in equilibrium with the gas re-emits molecules with the same distribution as they arrive, so the average momentum transfer is the same. What matters is equilibrium and isotropy.
