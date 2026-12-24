---
id: electromagnetism/induction/magnetic-energy
title: Magnetic energy
summary: The energy stored in a current configuration and its representation as an energy density in the magnetic field.
prerequisites:
- electromagnetism/induction/self-and-mutual-inductance
tags: [electromagnetism, induction, magnetic-energy, energy-density, inductance]
aliases: [energia magnetica, energia del campo magnetico, densità di energia magnetica]
references:
- title: Magnetic energy
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Magnetic_energy
  license: CC-BY-SA-4.0
  note: Checked that the energy of steady currents can be written with L, with J and A, or as an integral over all the field, and that these static forms fail for rapidly varying sources.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

It takes work to start a current in a coil, even if the wire has no resistance at all. While the current grows, the magnetic field it makes also grows, the changing flux induces an electromotive force that opposes the growth, and the source has to push against it. When the current is switched off the roles are reversed: the induced electromotive force keeps the current going for a while and gives the work back. In between, the energy has been stored.

Where is it? One answer is "in the coil", as if it belonged to the current. The other, which turns out to be more useful, is "in the magnetic field": every cubic metre of space where there is a field holds a definite amount of energy, proportional to the square of the field. This page derives both descriptions and shows that they give the same total.

## Work needed to build up a current

Take a coil of [self-inductance](self-and-mutual-inductance.md) $L$ (in henries) carrying a current $i$ at some instant. The induced electromotive force is $-L\,\dd i/\dd t$. To drive the current against it, the source supplies the power

$$
P = L\,i\,\frac{\dd i}{\dd t}
$$

in addition to whatever is lost as heat in the resistance. In a time $\dd t$ the work is $\dd W = Li\,\dd i$. Going from zero to the final current $I$,

$$
W = \int_0^I Li\,\dd i = \tfrac12LI^2
$$

in joules, since $\mathrm{H\,A^2} = (\mathrm{V\,s/A})\,\mathrm{A^2} = \mathrm{V\,A\,s} = \mathrm J$. The history of the current does not appear: a slow start needs a small power for a long time, a fast one a large power for a short time. The result depends only on the final state, which is what lets us call $W$ a stored energy. It is the analogue of the kinetic energy $\tfrac12mv^2$, with inductance in the role of mass.

## Several circuits

Let circuits $k = 1, 2, \dots$ carry currents $I_k$ and be linked with fluxes $\Phi_k$, and suppose they are rigid and fixed. Against the electromotive force $-\dd\Phi_k/\dd t$ the source in circuit $k$ supplies the power $I_k\,\dd\Phi_k/\dd t$.

Raise all the currents together, so that at an intermediate stage each has the value $\alpha I_k$, with $\alpha$ growing from 0 to 1. The fluxes are linear in the currents, so they are $\alpha\Phi_k$, and

$$
W = \int_0^1\sum_k(\alpha I_k)(\Phi_k\,\dd\alpha) = \sum_kI_k\Phi_k\int_0^1\alpha\,\dd\alpha = \tfrac12\sum_kI_k\Phi_k
$$

For two circuits, $\Phi_1 = L_1I_1 + MI_2$ and $\Phi_2 = MI_1 + L_2I_2$ give

$$
W = \tfrac12L_1I_1^2 + \tfrac12L_2I_2^2 + MI_1I_2
$$

the same expression found on the page on [inductance](self-and-mutual-inductance.md) for an arbitrary way of raising the currents. The last term is an energy of interaction. It is positive if the two fluxes help each other and negative if they oppose.

## From currents to the field

Now the energy can be moved from the circuits to the field. The magnetic field is the [curl](../../geometry/vector-and-tensor-calculus/curl.md) of the vector potential, $\vec B = \nabla\times\vec A$, a field already used to prove $M_{12} = M_{21}$.

**Step 1: flux as a line integral.** By [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) $\Phi_k = \oint_{C_k}\vec A\cdot\dd\vec\ell$, so

$$
W = \tfrac12\sum_k\oint_{C_k}\vec A\cdot I_k\,\dd\vec\ell
$$

**Step 2: volume currents.** For a wire of finite section, $I\,\dd\vec\ell$ is replaced by $\vec J\,\dd V$, with $\vec J$ the current density in $\mathrm{A/m^2}$:

$$
W = \tfrac12\int\vec J\cdot\vec A\,\dd V
$$

**Step 3: eliminate the current.** *Ampere's law* in local form says $\nabla\times\vec B = \mu_0\vec J$ for steady currents, where $\mu_0 \approx 4\pi\times10^{-7}\unit{H/m}$. Hence

$$
W = \frac1{2\mu_0}\int\vec A\cdot(\nabla\times\vec B)\,\dd V
$$

**Step 4: product rule.** The identity $\nabla\cdot(\vec A\times\vec B) = \vec B\cdot(\nabla\times\vec A) - \vec A\cdot(\nabla\times\vec B)$ gives $\vec A\cdot(\nabla\times\vec B) = B^2 - \nabla\cdot(\vec A\times\vec B)$. With the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md), over a volume with surface $S$,

$$
W = \frac1{2\mu_0}\int B^2\,\dd V - \frac1{2\mu_0}\oint_S(\vec A\times\vec B)\cdot\vers n\,\dd S
$$

**Step 5: let the volume grow to all space.** Far from a limited set of closed currents, $A$ decreases at least as fast as $1/r^2$ and $B$ as $1/r^3$, while the surface grows as $r^2$. The surface term falls at least as fast as $1/r^3$ and vanishes. What remains is

$$
W = \int u\,\dd V,\qquad u = \frac{B^2}{2\mu_0}
$$

The integral runs over **all** space, not only over the wires. The integrand $u$ is the **energy density** of the magnetic field, in $\mathrm{J/m^3}$.

The formulas with $\tfrac12\vec J\cdot\vec A$ and with $B^2/2\mu_0$ have equal totals but different integrands: the first is zero outside the wires, the second is not. Statics alone cannot tell which one shows where the energy really is. The field version is the one that survives when fields vary quickly and travel away from their sources as waves.

## Worked example: a coaxial cable

A cable has a solid inner wire of radius $a$, with current $I$ spread evenly over its section, and a thin outer shell of radius $b$ in which the current returns. The field circles the axis, and Ampere's law gives

$$
B = \frac{\mu_0Ir}{2\pi a^2}\ (r < a),\qquad B = \frac{\mu_0I}{2\pi r}\ (a < r < b),\qquad B = 0\ (r > b)
$$

Integrate $u$ over rings of area $2\pi r\,\dd r$ to get the energy for each metre of cable:

$$
\frac W\ell = \frac{\mu_0I^2}{4\pi}\left(\int_0^a\frac{r^3}{a^4}\,\dd r + \int_a^b\frac{\dd r}{r}\right) = \frac{\mu_0I^2}{4\pi}\left(\frac14 + \ln\frac ba\right)
$$

Comparing with $\tfrac12LI^2$ gives the inductance without ever computing a flux:

$$
\frac L\ell = \frac{\mu_0}{2\pi}\ln\frac ba + \frac{\mu_0}{8\pi}
$$

This is the cleanest way to deal with a thick wire, where it isn't obvious which flux to count for current flowing inside the conductor. The second term, $5.0\times10^{-8}\unit{H/m}$, does not depend on the thickness of the wire.

For $a = 0.50\unit{mm}$, $b = 2.5\unit{mm}$ and $I = 2.0\unit A$, $L/\ell = 0.32 + 0.05 = 0.37\unit{\mu H/m}$, and the energy is $0.74\unit{\mu J}$ per metre. About $13\%$ of it is inside the metal; the rest fills the gap.

![Left: cross-section of the cable with b = 5a. The current comes out of the page in the wire and returns in the shell; the darker the shading, the larger the energy density, which peaks at the surface of the wire. Right: fraction of the energy contained within the radius r. The wire holds 13 percent, and half of the energy lies within about twice its radius](../../../figures/electromagnetism/induction/coaxial-cable-magnetic-energy.svg)

## Worked example: solenoids, small and large

**A laboratory coil.** The long solenoid of the inductance page has $N = 500$ turns, length $\ell = 25\unit{cm}$, section $S = 1.26\times10^{-3}\unit{m^2}$ and $L = \mu_0N^2S/\ell = 1.58\unit{mH}$. With $I = 2.0\unit A$, $W = \tfrac12LI^2 = 3.2\unit{mJ}$. The field route gives $B = \mu_0NI/\ell = 5.03\unit{mT}$, $u = 10.1\unit{J/m^3}$ and, over the volume $S\ell = 3.14\times10^{-4}\unit{m^3}$, again $3.2\unit{mJ}$. The agreement is exact in symbols:

$$
\frac{B^2}{2\mu_0}\,S\ell = \frac{1}{2\mu_0}\,\frac{\mu_0^2N^2I^2}{\ell^2}\,S\ell = \frac12\,\frac{\mu_0N^2S}{\ell}\,I^2
$$

**A large magnet.** Take a uniform field of $1.5\unit T$ in a cylinder $0.70\unit m$ across and $1.5\unit m$ long, about the size of the bore of a hospital scanner. The density is $8.95\times10^5\unit{J/m^3}$ and the volume $0.577\unit{m^3}$, so $W = 5.2\times10^5\unit J$: enough to lift a tonne by $53\unit m$. The field outside the bore adds more. If a superconducting winding suddenly becomes resistive, all this turns into heat, which is why such magnets need a safe way to discharge.

**Compared with electric fields.** The corresponding electric density is $\tfrac12\varepsilon_0E^2$, derived on the page on *electrostatic energy*. Air breaks down at about $3\times10^6\unit{V/m}$, where this is $40\unit{J/m^3}$. A field of $1\unit T$, common in motors, holds $4.0\times10^5\unit{J/m^3}$, ten thousand times more. This is one reason why motors and generators are magnetic machines.

## Checks

- **Units of $u$.** $\mathrm{T^2/(H/m)}$ with $1\unit T = 1\unit{N/(A\,m)}$ and $1\unit{H/m} = 1\unit{N/A^2}$ gives $\mathrm{N/m^2} = \mathrm{J/m^3}$. An energy density is also a pressure.
- **Sign.** $u \ge 0$ everywhere, so $W \ge 0$ for any set of currents. This is the fact that forces $|M| \le \sqrt{L_1L_2}$.
- **Reversal.** Changing the sign of all the currents changes $\vec B$ into $-\vec B$ and leaves $W$ unchanged.
- **Thin wire.** In the cable, $a \to 0$ at fixed $I$ makes $W$ grow without limit, as $\ln(b/a)$: an infinitely thin wire would have infinite inductance.

## Common mistakes and limits

- **Adding energies of separate fields.** Energy is quadratic. For two currents $B^2 = B_1^2 + B_2^2 + 2\vec B_1\cdot\vec B_2$, and the last term is the interaction energy $MI_1I_2$.
- **Asking how a magnetic force can store energy, since it does no work.** The work is done against the *electric* field induced while $\vec B$ changes.
- **Integrating only over the conductors.** In the cable most of the energy lies outside the metal.
- **Taking the force as $-\partial W/\partial x$ at constant current.** When a coil moves at fixed current the sources also supply energy. They supply twice the change of $W$, so the force is $+\partial W/\partial x$. At fixed flux it is $-\partial W/\partial x$.
- **Using $B^2/2\mu_0$ inside iron.** With magnetic materials part of the work goes into the material, and the relation between flux and current may not be linear or even single-valued. The formula $\tfrac12LI^2$ then fails as well.

The derivation assumed currents that change slowly. In a fast process some energy leaves as radiation; the density $B^2/2\mu_0$ remains valid, but it must be combined with the electric one.

## Connections

This page builds on [self- and mutual inductance](self-and-mutual-inductance.md) and on [Faraday's law](faradays-law.md), which supplies the opposing electromotive force. In *RLC circuits* the energy $\tfrac12LI^2$ of the coil is exchanged with that of a capacitor. The density $B^2/2\mu_0$ becomes part of the energy balance of the whole electromagnetic field in *Poynting's theorem*, and in conducting fluids it acts as *magnetic pressure*.
