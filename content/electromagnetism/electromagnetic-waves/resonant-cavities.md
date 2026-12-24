---
id: electromagnetism/electromagnetic-waves/resonant-cavities
title: Resonant cavities
summary: Standing-wave modes of closed conducting enclosures and their resonant frequencies.
prerequisites:
- electromagnetism/electromagnetic-waves/waveguides
tags: [electromagnetism, resonance, cavity-modes, quality-factor, microwaves, standing-waves]
aliases: [cavità risonanti, cavità risonante, risuonatore a cavità]
references:
  - title: "Cavity basics"
    author: "E. Jensen"
    url: "https://arxiv.org/abs/1201.3202"
    license: "CC-BY-3.0"
    note: "Sections 2.4-3.2: TM010 frequency from the zero 2.405 and independent of height, mode indices as half waves, E and B a quarter period apart, definition of Q."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pluck a guitar string and it gives one note and its overtones, because a wave on it must have a node at each end. Blow across a bottle and the air inside answers at its own pitch. Shut an electromagnetic wave in a metal box and the same happens. The walls reflect it again and again, and only waves that fit the box in all three directions survive the reflections. The box has its own set of frequencies, and at each of them a pattern of field that oscillates in place.

Such a box is a **resonant cavity**. It does at microwave frequencies what a coil and a capacitor do in a radio. It stores energy, passing it back and forth between electric and magnetic field, and it loses very little of it at each oscillation.

## Closing a waveguide

Take the rectangular [waveguide](waveguides.md) with inner sides $a$ along $x$ and $b$ along $y$, and close it with metal plates at $z = 0$ and $z = d$. We assume perfectly conducting walls and vacuum inside, and look for fields that vary in time as $e^{-i\omega t}$, with $\omega$ in $\mathrm{rad/s}$ and the real part understood.

In the guide, a mode with integers $m$ and $n$ can travel both ways, as $e^{ik_zz}$ and $e^{-ik_zz}$. The plates mix the two. On them the tangential electric field, $\mathcal E_x$ and $\mathcal E_y$, must vanish. For a **TE** mode ($\mathcal E_z = 0$) the transverse field is therefore proportional to

$$
e^{ik_zz} - e^{-ik_zz} = 2i\sin k_zz
$$

which is zero at $z = 0$, and at $z = d$ if

$$
k_z = \frac{p\pi}{d},\qquad p = 1, 2, 3, \dots
$$

The value $p = 0$ would give no field at all. For a **TM** mode ($\mathcal B_z = 0$) the transverse components of $\vec{\mathcal E}$ are proportional to $\partial\mathcal E_z/\partial z$, so that $\mathcal E_z$ goes as $\cos k_zz$. The values of $k_z$ are the same, and now $p = 0$ is allowed: the field is purely along $z$ and does not depend on $z$.

In the guide $k_z$ could take any value, and every frequency above cutoff was possible. Here $k_z$ is fixed too. Insert it in the relation of the guide, $\omega^2/c^2 = k_\text{c}^2 + k_z^2$ with $k_\text{c}^2 = (m\pi/a)^2 + (n\pi/b)^2$:

$$
f_{mnp} = \frac c2\sqrt{\left(\frac ma\right)^2 + \left(\frac nb\right)^2 + \left(\frac pd\right)^2}
$$

These are the **resonant frequencies**, in hertz. The integers count the half waves along each side. Allowed are

- TE$_{mnp}$: $p\ge1$ and $m, n$ not both zero;
- TM$_{mnp}$: $m\ge1$ and $n\ge1$.

In both cases at most one of the three integers is zero. If none is, TE and TM have the same frequency: two different modes, or *degenerate* ones. The names depend on which side is called $z$. The set of frequencies doesn't.

## The lowest mode in detail

If $b$ is the shortest side, the lowest frequency belongs to TE$_{101}$. From the TE$_{10}$ mode of the guide,

$$
\mathcal E_y = E_0\sin\frac{\pi x}{a}\sin\frac{\pi z}{d}
$$

with $E_0$ in $\mathrm{V/m}$, and the other components of $\vec{\mathcal E}$ are zero. Faraday's law, $\nabla\times\vec{\mathcal E} = i\omega\vec{\mathcal B}$, gives

$$
\mathcal B_x = \frac{i}{\omega}\frac{\partial\mathcal E_y}{\partial z} = \frac{i\pi E_0}{\omega d}\sin\frac{\pi x}{a}\cos\frac{\pi z}{d},\qquad \mathcal B_z = -\frac i\omega\frac{\partial\mathcal E_y}{\partial x} = -\frac{i\pi E_0}{\omega a}\cos\frac{\pi x}{a}\sin\frac{\pi z}{d}
$$

The normal component of $\vec{\mathcal B}$ vanishes on every wall, as it must: $\mathcal B_x$ at $x = 0, a$ and $\mathcal B_z$ at $z = 0, d$. The electric field runs from floor to ceiling and is strongest in the middle. The magnetic field circles round it, and is strongest near the side walls.

![Left: the lowest mode of a rectangular cavity seen along its short side. The electric field is perpendicular to the page and strongest in the centre (larger dots); the magnetic field lines are closed loops around it. Right: number of modes of a metal box of 33 by 21 by 34 cm below a given frequency, counted one by one (steps) and estimated from the volume alone (dashed)](../../../figures/electromagnetism/electromagnetic-waves/cavity-mode-and-mode-count.svg)

**Energy in turns.** The factor $i$ means that $\vec B$ is a quarter period out of phase with $\vec E$. When one is greatest the other is zero, everywhere at once. The energy with $\vec E$ at its peak is

$$
U = \frac{\varepsilon_0}{2}\int\mathcal E_y^2\,\dd V = \frac{\varepsilon_0E_0^2}{2}\cdot\frac a2\cdot b\cdot\frac d2 = \frac{\varepsilon_0E_0^2\,abd}{8}
$$

A quarter period later it is all magnetic:

$$
\frac{1}{2\mu_0}\cdot\frac{\pi^2E_0^2}{\omega^2}\left(\frac{1}{d^2} + \frac{1}{a^2}\right)\frac{abd}{4} = \frac{E_0^2}{2\mu_0c^2}\cdot\frac{abd}{4} = U
$$

because $\omega^2 = c^2\pi^2(1/a^2 + 1/d^2)$. Unlike a travelling wave, a mode carries no energy anywhere on average.

## Losses and quality factor

Real walls are not perfect. The oscillating magnetic field at the wall drives a current in a layer of thickness $\delta = \sqrt{2/(\mu_0\sigma\omega)}$, the *skin depth*, where $\sigma$ is the conductivity in $\mathrm{S/m}$. If $\delta$ is much smaller than the box and the fields are nearly those of perfect walls, the power lost per unit area is

$$
\frac{R_\text s}{2}\,\frac{|\mathcal B_\parallel|^2}{\mu_0^2},\qquad R_\text s = \frac{1}{\sigma\delta}
$$

with $\mathcal B_\parallel$ the amplitude of the tangential field and $R_\text s$ the *surface resistance* in ohms. The [quality factor](../../mechanics/oscillations/quality-factor.md) compares what is stored with what is lost:

$$
\mathcal Q = \omega\,\frac{\text{energy stored}}{\text{power lost}} = \frac{\omega U}{P}
$$

**Example of the calculation.** Let the box be a cube, $a = b = d$, in the mode TE$_{101}$. Then $\omega = \sqrt2\,\pi c/a$, and both components of $\vec{\mathcal B}$ have the amplitude $B_0 = \pi E_0/\omega a = E_0/(\sqrt2\,c)$. Integrate $|\mathcal B_\parallel|^2$ over the walls. The four side walls have one component each, with the average of $\sin^2$, $\tfrac12$: together $4\times\tfrac12B_0^2a^2$. Floor and ceiling have both components, each averaging $\tfrac14B_0^2$: together $2\times2\times\tfrac14B_0^2a^2$. The sum is $3B_0^2a^2$, so

$$
P = \frac{3R_\text sB_0^2a^2}{2\mu_0^2},\qquad U = \frac{\varepsilon_0(2c^2B_0^2)a^3}{8} = \frac{B_0^2a^3}{4\mu_0}
$$

and, with $R_\text s = 1/(\sigma\delta)$ and $\mu_0\omega = 2/(\sigma\delta^2)$,

$$
\mathcal Q = \frac{\omega U}{P} = \frac{\omega\mu_0a}{6R_\text s} = \frac{a}{3\delta}
$$

Apart from a number, this is the ratio between the volume of the box and the volume of the layer in which the current flows, $6a^2\delta$. The result is general: energy lives in the volume, loss on the surface, so $\mathcal Q\sim\text{volume}/(\text{area}\times\delta)$.

If the source is removed, the energy decays as $e^{-\omega t/\mathcal Q}$. If the source is kept on and its frequency varied, the stored energy is at least half its maximum over a band of width $\Delta f = f/\mathcal Q$ (for $\mathcal Q\gg1$), as in a resonant circuit.

## Worked examples

**A cavity for 10 GHz.** Cut a piece of the standard guide with $a = 22.86\unit{mm}$, $b = 10.16\unit{mm}$. For TE$_{101}$ at $10.0\unit{GHz}$ the length must be

$$
d = \left[\left(\frac{2f}{c}\right)^2 - \frac{1}{a^2}\right]^{-1/2} = 19.9\unit{mm}
$$

This is half the guide wavelength, $39.7\unit{mm}$. For copper walls ($\sigma = 5.96\times10^7\unit{S/m}$) $\delta = 0.65\unit{\mu m}$ and $R_\text s = 0.026\unit\Omega$. Repeating the calculation for unequal sides gives $\mathcal Q = 7.9\times10^3$. The resonance is $1.3\unit{MHz}$ wide, and the energy falls by a factor $e$ in $0.13\unit{\mu s}$, more than a thousand oscillations. A real cavity, with rough walls and openings, has less. A cube with the same frequency has $a = 21.2\unit{mm}$ and $\mathcal Q = a/3\delta = 1.08\times10^4$.

**A round box.** For a cylinder of radius $R$ and height $h$ there is a TM mode with $\vec E$ along the axis and no dependence on $z$. The [Helmholtz equation](../../differential-equations/partial-differential-equations/helmholtz-equation.md) gives $\mathcal E_z = E_0J_0(\omega r/c)$, with $J_0$ a [Bessel function](../../differential-equations/special-functions/bessel-functions.md). It must vanish at $r = R$, and the first zero of $J_0$ is $2.405$:

$$
f = \frac{2.405\,c}{2\pi R}
$$

whatever the height. For $1.30\unit{GHz}$, $R = 8.83\unit{cm}$. The strong field along the axis is what is needed to push charged particles, and accelerator cavities use modes of this type.

**An oven.** A metal box of $33\times21\times34\unit{cm}$ has its lowest resonance at $633\unit{MHz}$. Below $2.45\unit{GHz}$, the frequency of microwave ovens, it has 105 modes, and between $2.4$ and $2.5\unit{GHz}$ alone there are 11. Several are excited together, and food changes them all. Each has maxima and minima, about $6\unit{cm}$ (half a wavelength) apart or more. This is why the food is made to turn.

## How many modes

For a box large compared with the wavelength, count the points $(m, n, p)$ with positive coordinates inside the ellipsoid $f_{mnp} < f$. The octant has volume $\frac18\cdot\frac{4\pi}{3}\cdot\frac{2af}{c}\cdot\frac{2bf}{c}\cdot\frac{2df}{c}$, there is one point per unit volume and two modes per point:

$$
N(f)\approx\frac{8\pi V}{3}\left(\frac fc\right)^3,\qquad V = abd
$$

For the oven this gives 108 against the true 105. Shape has dropped out. This count is the first step in the theory of *black-body radiation*. Combined with classical physics it gives a wrong spectrum, and the way out led to the quantum.

## Checks and limiting cases

- **Dimensions.** $c/a$ is in $\mathrm{s^{-1}}$. $\omega\mu_0a/R_\text s$ is in $\mathrm{s^{-1}(\Omega\,s/m)\,m/\Omega}$, a pure number.
- **Long box.** For $d\to\infty$ the frequencies with given $m, n$ crowd together from the cutoff $f_{mn}$ upwards: the continuous spectrum of the guide returns.
- **Scaling.** All sides doubled, all frequencies halved.
- **Perfect walls.** $\sigma\to\infty$ gives $\delta\to0$ and $\mathcal Q\to\infty$.

## Common mistakes and limits

- **Fitting half a free wavelength along the length.** What fits is half the wavelength *in the guide*, which is longer.
- **Taking all three integers from 1.** The lowest modes have one zero.
- **Expecting $\vec E$ and $\vec B$ in phase**, as in a travelling wave. In a standing wave they alternate.
- **Trusting $\delta = \sqrt{2/(\mu_0\sigma\omega)}$ always.** It assumes Ohm's law at each point. In very pure cold metals and in superconductors the loss must be found in another way.
- **Forgetting the opening.** A cavity must be coupled to the outside to be used, and energy that leaves by the coupling lowers $\mathcal Q$ as wall losses do.

## Connections

The page closes the [waveguide](waveguides.md) and obtains the electromagnetic form of [standing waves](../../mechanics/mechanical-waves/standing-waves.md). The energy exchange and the width of the response are those of *resonance in circuits*. *Optical resonators* do the same for light with two mirrors and no side walls, and lasers are built around them. Treating each mode as a harmonic oscillator is the way to the quantum theory of the field.
