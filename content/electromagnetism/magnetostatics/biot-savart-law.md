---
id: electromagnetism/magnetostatics/biot-savart-law
title: Biot-Savart law
summary: The magnetic field produced by a steady current, obtained by summing contributions from current elements.
prerequisites: [electromagnetism/magnetostatics/lorentz-force, electromagnetism/electric-current/current-density]
tags: [electromagnetism, magnetostatics, magnetic-field, steady-currents, vacuum-permeability]
aliases: [legge di Biot-Savart, prima formula di Laplace]
references:
  - title: Biot–Savart law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Biot%E2%80%93Savart_law
    license: CC-BY-SA-4.0
    note: Checked the wire and volume forms, the restriction to steady currents, the 1820 origin, the case of a moving point charge, and the zero divergence of the field.
  - title: Vacuum permeability
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vacuum_permeability
    license: CC-BY-SA-4.0
    note: Checked the value of the constant, its units, and that since 2019 it is measured rather than exact, agreeing with 4 pi e-7 to about one part in 1e10.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A compass needle placed near a wire swings when the current is switched on. Moving charge does not only feel magnetic fields; it creates them. The Biot-Savart law says how much. Cut the wire, in thought, into short pieces. Each piece contributes a little field, which weakens with the square of the distance and points not towards the piece or away from it, but *around* it. The field of the whole circuit is the vector sum of these contributions.

The law does for steady currents what Coulomb's law does for charges at rest: given the sources, it delivers the field by integration. The difference lies in the direction, which comes from a cross product.

## The law for a thin wire

A thin wire carries a steady current $I$. Let $\dd\vec\ell$ be a piece of it, pointing along the current, at position $\vec r\,'$. The point where we want the field is $\vec r$, and

$$
\vec R=\vec r-\vec r\,'
$$

is the vector from the source to the field point, with length $R$ and unit vector $\vers R=\vec R/R$. The field, in teslas, is

$$
\vec B(\vec r)=\frac{\mu_0I}{4\pi}\int\frac{\dd\vec\ell\times\vers R}{R^2}
=\frac{\mu_0I}{4\pi}\int\frac{\dd\vec\ell\times\vec R}{R^3},
$$

where the integral runs along the whole circuit. The constant $\mu_0$ is the **vacuum permeability**,

$$
\mu_0\approx4\pi\times10^{-7}\unit{T\,m/A}=1.2566\times10^{-6}\unit{N/A^2} .
$$

The value $4\pi\times10^{-7}$ was exact before 2019. Now $\mu_0$ is a measured quantity, but it agrees with the old value to about one part in $10^{10}$.

Two features of the [cross product](../../geometry/vector-algebra/cross-product.md) shape every magnetic field. At a given distance, the contribution of an element is largest at right angles to it and zero straight ahead or behind, because $|\dd\vec\ell\times\vers R|=\dd\ell\sin\alpha$, with $\alpha$ the angle between them. And its direction is perpendicular to both: if the thumb of the right hand points along the current, the curled fingers show how the field circles the element.

## Volume currents, and what the elements mean

For current spread through space with [current density](../electric-current/current-density.md) $\vec J$, take a thin tube of flow with cross-section $\dd A$. It carries the current $J\,\dd A$, so $I\,\dd\vec\ell$ becomes $\vec J\,\dd A\,\dd\ell=\vec J\,\dd V'$, and

$$
\vec B(\vec r)=\frac{\mu_0}{4\pi}\int\frac{\vec J(\vec r\,')\times\vec R}{R^3}\,\dd V' .
$$

The law was found by experiment, and here it is the starting point, as Coulomb's law is for electrostatics. The microscopic picture helps, though. With $\vec J=nq\vec v$, the volume $\dd V'$ holds $n\,\dd V'$ carriers, so the formula reads as if each contributed

$$
\vec B_q=\frac{\mu_0}{4\pi}\,\frac{q\,\vec v\times\vec R}{R^3} .
$$

For a single charge this is a good approximation when it moves uniformly and much more slowly than light. It is not the Biot-Savart law itself, because one moving charge is not a steady current. The law requires $\nabla\cdot\vec J=0$: the current must flow in closed circuits. A single element $I\,\dd\vec\ell$ can't exist on its own, so only the integral over the full circuit can be tested.

## The magnetic field has no sources

One general consequence can be read off at once. Take the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) with respect to $\vec r$ under the integral. For any two fields, $\nabla\cdot(\vec a\times\vec b)=\vec b\cdot(\nabla\times\vec a)-\vec a\cdot(\nabla\times\vec b)$. Put $\vec a=\vec J(\vec r\,')$, which does not depend on $\vec r$, and $\vec b=\vec R/R^3$:

$$
\nabla\cdot\left(\vec J\times\frac{\vec R}{R^3}\right)=-\vec J\cdot\left(\nabla\times\frac{\vec R}{R^3}\right)=0 .
$$

The last step holds because $\vec R/R^3=-\nabla(1/R)$ is a gradient, and the [curl](../../geometry/vector-and-tensor-calculus/curl.md) of a gradient is zero. Therefore

$$
\nabla\cdot\vec B=0 .
$$

By the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) the flux of $\vec B$ through any closed surface vanishes. There are no magnetic charges at which field lines begin or end. This is *Gauss's law for magnetism*.

## Worked example: a straight wire

A wire along a line carries current $I$, and $P$ is at perpendicular distance $d$, as on the left of the figure. At $P$ every element gives a field in the same direction, into the page, so magnitudes add. Let $\alpha$ be the angle at the element between the current and $\vec R$. An element a distance $s$ below the foot of the perpendicular has

$$
R=\frac{d}{\sin\alpha},\qquad s=d\cot\alpha,\qquad \dd\ell=|\dd s|=\frac{d}{\sin^2\alpha}\,\dd\alpha .
$$

Substituting,

$$
\dd B=\frac{\mu_0I}{4\pi}\,\frac{\sin\alpha\,\dd\ell}{R^2}
=\frac{\mu_0I}{4\pi}\,\sin\alpha\,\frac{\sin^2\alpha}{d^2}\,\frac{d}{\sin^2\alpha}\,\dd\alpha
=\frac{\mu_0I}{4\pi d}\sin\alpha\,\dd\alpha .
$$

For a straight piece seen between the angles $\alpha_1$ and $\alpha_2$,

$$
B=\frac{\mu_0I}{4\pi d}\left(\cos\alpha_1-\cos\alpha_2\right).
$$

A very long wire runs from $\alpha_1=0$ to $\alpha_2=\pi$, so

$$
B=\frac{\mu_0I}{2\pi d} .
$$

The field lines are circles round the wire. For $I=10\unit{A}$ and $d=5.0\unit{cm}$, $B=4.0\times10^{-5}\unit{T}$. A straight piece only $1.0\unit{m}$ long gives $99.5\%$ of this opposite its middle, so "very long" is not a demanding condition close to the wire.

**Force between parallel wires.** A second long wire with current $I_2$, parallel to the first, sits in this field at a right angle to it. By the [Lorentz force](lorentz-force.md) on a current, the force per unit length is

$$
\frac{F}{\ell}=I_2B=\frac{\mu_0I_1I_2}{2\pi d} .
$$

Currents in the same direction attract and opposite currents repel. Two wires $1.0\unit{cm}$ apart, each with $10\unit{A}$, feel $2.0\times10^{-3}\unit{N/m}$.

![Left: an element of a straight wire, the vector R from it to the field point P, and its contribution to the field, which points into the page. Right: field on the axis of a circular loop divided by the field at its centre (solid), with the inverse-cube form that it approaches far away (dashed).](../../../figures/electromagnetism/magnetostatics/current-element-and-loop-axis.svg)

## Worked example: on the axis of a loop

A circular loop of radius $a$ lies in the plane $z=0$, centred on the $z$ axis. From any element to the point $(0,0,z)$ the distance is $R=\sqrt{a^2+z^2}$, and $\dd\vec\ell$ is perpendicular to $\vec R$, so each contribution has magnitude $\mu_0I\,\dd\ell/(4\pi R^2)$. The parts perpendicular to the axis cancel between opposite elements. The part along the axis is a fraction $a/R$ of the whole. Summing over the circumference $2\pi a$,

$$
B_z=\frac{\mu_0I}{4\pi R^2}\,\frac{a}{R}\,2\pi a=\frac{\mu_0Ia^2}{2\left(a^2+z^2\right)^{3/2}} .
$$

At the centre $B=\mu_0I/(2a)$. A flat coil with $100$ turns, radius $5.0\unit{cm}$ and current $1.0\unit{A}$ gives $1.26\unit{mT}$ there. On the axis at $z=a$ the field has dropped by the factor $2^{-3/2}=0.354$, to $0.44\unit{mT}$.

## Checks and limiting cases

**Dimensions.** $\mu_0I/d$ has units $\mathrm{(T\,m/A)\cdot A/m=T}$.

**Far from the loop.** For $z\gg a$ the axial field tends to $\mu_0Ia^2/(2z^3)$. It falls as the inverse cube, not the inverse square, because opposite sides of the loop carry opposite currents and nearly cancel. The dependence on the product of current and area is the mark of a *magnetic dipole*.

**Far from a short piece.** For a straight piece of length $\ell$ at distance $d\gg\ell$, the formula gives $B\approx\mu_0I\ell/(4\pi d^2)$, the field of one element, as it should.

**On the line of the wire.** Beyond the end of a straight piece, $\dd\vec\ell$ and $\vec R$ are parallel and the field is zero.

## Common mistakes and limits

- **Reversing $\vec R$.** It goes from the source to the field point. Swapping it flips the sign of $\vec B$.
- **Adding magnitudes.** Contributions are vectors. On the axis of the loop only the axial parts survive; adding the full magnitudes would give too large a field at every point of the axis except the centre.
- **Using it for changing currents.** The law assumes a steady state. It remains a good approximation when the currents change slowly compared with the time light takes to cross the apparatus. Fast changes require *retarded potentials*.
- **Using it inside iron.** Magnetized matter contributes currents of its own, which must be included in $\vec J$.
- **Letting $d\to0$.** The result for a thin wire diverges at the wire. A real wire has a thickness, and inside it the volume form applies and gives a finite field.

Jean-Baptiste Biot and Félix Savart found the relation in 1820.

## Connections

This page supplies the field that the [Lorentz force](lorentz-force.md) acts with, from the steady currents described by [current density](../electric-current/current-density.md). *Ampere's law* is derived from it and gives the same fields faster when the symmetry is high. The gradient used above leads to the *magnetic vector potential*, and the far field of the loop to the *magnetic dipole*.
