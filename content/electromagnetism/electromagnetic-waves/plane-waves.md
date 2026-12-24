---
id: electromagnetism/electromagnetic-waves/plane-waves
title: Electromagnetic plane waves
summary: Transverse wave solutions of Maxwell's equations in vacuum and in simple media, travelling at the speed of light.
prerequisites: [electromagnetism/maxwells-equations/maxwells-equations]
tags: [electromagnetism, electromagnetic-waves, plane-waves, speed-of-light, refractive-index]
aliases: [onde elettromagnetiche piane, onda piana elettromagnetica]
references:
  - title: Electromagnetic wave equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electromagnetic_wave_equation
    license: CC-BY-SA-4.0
    note: Checked the derivation from the two curl equations, c = 299792458 m/s, that vacuum waves are transverse, and Maxwell's 1865 paper with its statement on light.
  - title: Sinusoidal plane-wave solutions of the electromagnetic wave equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sinusoidal_plane-wave_solutions_of_the_electromagnetic_wave_equation
    license: CC-BY-SA-4.0
    note: Checked the role of wavenumber and angular frequency in the sinusoidal solution, and that linear polarization corresponds to equal phases of the two components.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shake one end of a long rope and a wave runs along it, because each piece pulls on the next. In an electromagnetic wave nothing is shaken except the fields. A changing magnetic field comes with an electric field that curls round it, a changing electric field with a magnetic one that curls round it, and the pair moves on through empty space with no charge or current to support it.

The simplest such wave is the plane wave: at each instant the fields are the same at all points of any plane perpendicular to the direction of travel. No real wave is exactly like this, since the planes are infinite. But a small part of any wave far from its source looks like one, as a small part of the Earth looks flat, and every wave in vacuum can be built by adding plane waves.

## The wave equation

Start from [Maxwell's equations](../maxwells-equations/maxwells-equations.md) without charges or currents:

$$
\nabla\cdot\vec E = 0,\quad \nabla\cdot\vec B = 0,\quad \nabla\times\vec E = -\frac{\partial\vec B}{\partial t},\quad \nabla\times\vec B = \mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}
$$

Take the curl of the third equation and exchange the order of the derivatives on the right:

$$
\nabla\times(\nabla\times\vec E) = -\frac{\partial}{\partial t}(\nabla\times\vec B) = -\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}
$$

On the left use $\nabla\times(\nabla\times\vec E) = \nabla(\nabla\cdot\vec E) - \nabla^2\vec E$, where the first term is zero. Then

$$
\nabla^2\vec E = \frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2},\qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 299\,792\,458\unit{m/s}
$$

This is the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), with speed $c$. Starting from the fourth equation instead gives the same for $\vec B$. The wave equation is necessary but not sufficient: it treats the components as six separate waves, while Maxwell's equations also tie them together. For the full picture we return to the first-order equations.

## All plane waves along one direction

Let the fields depend only on $z$ and $t$.

**The components along $z$ do not wave.** The divergence equations reduce to $\partial E_z/\partial z = 0$ and $\partial B_z/\partial z = 0$. The $z$ component of a curl contains only derivatives with respect to $x$ and $y$, which vanish, so the curl equations give $\partial E_z/\partial t = 0$ and $\partial B_z/\partial t = 0$. Both components are constant in space and time: a static uniform field, not part of any wave, which we set to zero. Electromagnetic plane waves in vacuum are **transverse**.

**The other components pair up.** The $y$ component of Faraday's law and the $x$ component of the Ampere-Maxwell law involve only $E_x$ and $B_y$:

$$
\frac{\partial E_x}{\partial z} = -\frac{\partial B_y}{\partial t},\qquad -\frac{\partial B_y}{\partial z} = \frac{1}{c^2}\frac{\partial E_x}{\partial t}
$$

Multiply the first by $c$ and the second by $c^2$, and add or subtract:

$$
\frac{\partial}{\partial t}(E_x + cB_y) = -c\,\frac{\partial}{\partial z}(E_x + cB_y),\qquad \frac{\partial}{\partial t}(E_x - cB_y) = +c\,\frac{\partial}{\partial z}(E_x - cB_y)
$$

The first says that $E_x + cB_y$ is constant along $z = ct + \text{const}$, so it is a function of $z - ct$ alone. Call it $2f(z - ct)$, and call the other combination $2g(z + ct)$. Then

$$
E_x = f(z - ct) + g(z + ct),\qquad cB_y = f(z - ct) - g(z + ct)
$$

The functions $f$ and $g$ are arbitrary: a plane wave can have any shape, and keeps it. One part travels towards $+z$, the other towards $-z$. The pair $E_y$, $B_x$ behaves in the same way, with $cB_x = -E_y$ for a wave towards $+z$.

**One travelling wave.** Keep only the part towards $+z$. Both pairs are summarized by $c\vec B = \uK\times\vec E$. For a general direction of travel $\vers k$,

$$
\vec B = \frac1c\,\vers k\times\vec E,\qquad \vers k\cdot\vec E = 0,\qquad B = \frac Ec
$$

So $\vec E$, $\vec B$ and $\vers k$ are at right angles to each other and form a right-handed set: $\vec E\times\vec B$ points where the wave is going.

![A plane wave at one instant. Left: arrows show the electric field (solid curve, vertical) and the magnetic field (dashed curve, horizontal, drawn obliquely) at points along one line; the two are largest at the same places and vanish at the same places. Right: the directions seen by someone whom the wave approaches, with the electric field up, the magnetic field to the left and the travel out of the page](../../../figures/electromagnetism/electromagnetic-waves/plane-wave-fields.svg)

## Sinusoidal waves

The most useful shape is a [harmonic wave](../../mechanics/mechanical-waves/harmonic-waves.md):

$$
\vec E = \vec E_0\cos(\vec k\cdot\vec r - \omega t + \delta),\qquad \vec B = \frac1c\,\vers k\times\vec E
$$

Here $\vec E_0$ is the amplitude, $\omega$ the angular frequency in $\mathrm{rad/s}$ and $\delta$ a constant phase. The wave vector $\vec k$ points along the travel, with size $k = 2\pi/\lambda$ in $\mathrm{rad/m}$. For the shape to depend on $z - ct$ one needs

$$
\omega = ck,\qquad \lambda f = c
$$

All frequencies $f = \omega/2\pi$ are allowed, from radio to gamma rays, and in vacuum all travel at the same speed. With complex exponentials, $\vec E = \text{Re}\,[\vec{\mathcal E}\,e^{i(\vec k\cdot\vec r - \omega t)}]$, derivatives become multiplications, $\nabla \to i\vec k$ and $\partial/\partial t \to -i\omega$, and Maxwell's equations become algebra:

$$
\vec k\cdot\vec E = 0,\quad \vec k\cdot\vec B = 0,\quad \vec k\times\vec E = \omega\vec B,\quad \vec k\times\vec B = -\frac{\omega}{c^2}\vec E
$$

The direction of $\vec E_0$ in the plane perpendicular to $\vec k$ is free. These two independent choices are the two states of [polarization](../../optics/wave-optics/polarization-of-light.md).

## In a simple medium

In a transparent material that responds in proportion to the field, equally in all directions and without absorption, the bound charges change the constants: $\varepsilon_0$ is replaced by $\varepsilon = \varepsilon_r\varepsilon_0$ and $\mu_0$ by $\mu = \mu_r\mu_0$. The derivation is otherwise the same, and the waves travel at

$$
v = \frac{1}{\sqrt{\varepsilon\mu}} = \frac cn,\qquad n = \sqrt{\varepsilon_r\mu_r},\qquad B = \frac Ev
$$

where $n$ is the **refractive index**. In most transparent materials $\mu_r \approx 1$ and $n \approx \sqrt{\varepsilon_r}$. The frequency is set by the source and stays the same on entering the medium, so the wavelength shrinks to $\lambda/n$. Since the response depends on frequency, so does $n$. The value of $\varepsilon_r$ must be taken at the frequency of the wave: for water the static value is about 80, whose square root is about 9, while for visible light $n = 1.33$.

## Worked examples

**A radio wave.** An FM station transmits at $f = 100\unit{MHz}$. The wavelength is $\lambda = c/f = 3.00\unit{m}$, the wavenumber $k = 2.10\unit{rad/m}$ and $\omega = 6.28\times10^8\unit{rad/s}$. Where the electric amplitude is $E_0 = 1.0\unit{V/m}$, the magnetic amplitude is

$$
B_0 = \frac{E_0}{c} = \frac{1.0}{2.998\times10^8}\unit{T} = 3.3\unit{nT}
$$

Let it travel along $+x$ with $\vec E$ along $+z$ at some instant. Then $\vec B$ is along $\uI\times\uK = -\uJ$.

**Which field pushes harder?** On a charge $q$ of speed $v$ the electric force is $qE$ and the magnetic at most $qvB = qE\,v/c$. For an electron at $10^6\unit{m/s}$ the ratio is $0.0033$. For slow charges the force is almost entirely electric. The work is done by the electric field alone at any speed, since the magnetic force is perpendicular to the velocity.

**Light in glass.** Green light of $500\unit{nm}$ in vacuum has $f = 6.00\times10^{14}\unit{Hz}$. In glass with $n = 1.50$ it travels at $2.00\times10^8\unit{m/s}$ with wavelength $333\unit{nm}$ and unchanged frequency.

## Checks

- **Dimensions.** $1/\sqrt{\mu_0\varepsilon_0}$: $\mathrm{(N/A^2)(C^2/(N\,m^2))} = \mathrm{s^2/m^2}$, so the inverse root is a speed. $E/c$ has units $\mathrm{(V/m)/(m/s)} = \mathrm{V\,s/m^2} = \mathrm T$.
- **Energy densities.** $\dfrac{B^2}{2\mu_0} = \dfrac{E^2}{2\mu_0c^2} = \dfrac{\varepsilon_0E^2}{2}$: the electric and magnetic parts carry equal energy.
- **Two opposite waves.** With $f = g$ both a cosine, $E_x = 2E_0\cos kz\cos\omega t$ and $cB_y = 2E_0\sin kz\sin\omega t$. This is a [standing wave](../../mechanics/mechanical-waves/standing-waves.md), whose fields are *not* in phase.
- **Very long waves.** As $\omega \to 0$ also $k \to 0$, and the fields become uniform and constant.

## Common mistakes and limits

- **Thinking that $\vec E$ and $\vec B$ take turns.** In a travelling wave in vacuum they peak at the same place and time. The quarter-period shift belongs to standing waves.
- **Reading the drawing as a snake in space.** The curves are graphs of field strength along one line. The arrows show fields *at* points of the axis, and nothing moves sideways.
- **Judging $\vec B$ unimportant because $B_0$ is a small number.** Teslas and volts per metre are different units; the energies are equal.
- **Using $B = E/c$ everywhere.** It holds for one travelling plane wave in vacuum, not for a sum of waves in different directions, nor close to an antenna.
- **Expecting transversality always.** It relies on the fields depending on a single coordinate and on empty space or a simple medium. In a hollow metal pipe at least one of the fields must have a component along the axis.

In 1865 Maxwell derived these waves, and from the agreement of their speed with the measured speed of light he concluded that light is one of them.

## Connections

The page turns [Maxwell's equations](../maxwells-equations/maxwells-equations.md) into their simplest solution. *Polarization of waves* studies the direction of $\vec E_0$, and *Poynting's theorem* the energy carried. At a boundary between media, plane waves are partly reflected, as the *Fresnel equations* describe. Absorption appears for *waves in conductors*, and the dependence of $n$ on frequency under *dispersion*.
