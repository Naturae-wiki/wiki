---
id: relativity/solutions/gravitational-redshift
title: Gravitational redshift
summary: The change in frequency of light climbing out of a gravitational potential.
prerequisites: [relativity/solutions/schwarzschild-solution]
tags: [general-relativity, redshift, gravitational-time-dilation, schwarzschild-metric, clocks]
aliases: [redshift gravitazionale, spostamento verso il rosso gravitazionale, dilatazione gravitazionale del tempo]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Sections 15.2-15.3: redshift between static observers, weak-field form, GPS clock shifts of +45.7, -7.2 and +38.5 microseconds a day."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An atom on the surface of a star emits yellow light. A distant astronomer receives it slightly redder. Nothing happened to the light on the way: no crest was lost and none was added. What differs is the clock used to count the crests. Clocks deep in a gravitational field run slow compared with clocks far from it, so crests that leave once per tick of the lower clock arrive less than once per tick of the higher one. Gravitational redshift and the slowing of clocks by gravity are one fact, seen first with light and then with clocks.

## Statement

A source at rest at radius $r_\text e$ sends light to a receiver at rest at $r_\text r$, both outside a spherical non-rotating mass $M$. Let $\nu_\text e$ be the frequency measured by the source and $\nu_\text r$ the one measured by the receiver, each with its own clock, in hertz. Then

$$
\frac{\nu_\text r}{\nu_\text e} = \sqrt{\frac{1-r_\text s/r_\text e}{1-r_\text s/r_\text r}},\qquad r_\text s = \frac{2GM}{c^2} .
$$

The **redshift** is $z = \nu_\text e/\nu_\text r-1$, which equals the relative increase $\Delta\lambda/\lambda_\text e$ of the wavelength. It is positive when the light climbs, $r_\text r>r_\text e$. For a receiver very far away,

$$
1+z = \frac{1}{\sqrt{1-r_\text s/r_\text e}} .
$$

"At rest" means at fixed $r$, $\theta$, $\varphi$ in the [Schwarzschild](schwarzschild-solution.md) coordinates. Something must hold the observers there, such as the ground or a rocket. If they move, a Doppler shift is added.

## Derivation by counting crests

The metric outside the mass, with signature $(-,+,+,+)$, is

$$
\dd s^2 = -\left(1-\frac{r_\text s}{r}\right)c^2\dd t^2+\frac{\dd r^2}{1-r_\text s/r}+r^2\,\dd\Omega^2 ,
$$

where $\dd\Omega^2 = \dd\theta^2+\sin^2\theta\,\dd\varphi^2$.

**Step 1: the coordinate interval does not change.** Take a radial ray. Light has $\dd s = 0$, so going outwards

$$
c\,\dd t = \frac{\dd r}{1-r_\text s/r},\qquad
c\,(t_\text r-t_\text e) = \int_{r_\text e}^{r_\text r}\frac{\dd r}{1-r_\text s/r} .
$$

The right-hand side contains only the two fixed positions. The next crest leaves at $t_\text e+\Delta t$ and takes the same coordinate time to arrive, so it arrives at $t_\text r+\Delta t$. The two crests are separated by the same $\Delta t$ at both ends. The result does not depend on the ray being radial: since no coefficient of the metric contains $t$, the history of the second crest is that of the first, moved forward in $t$ as a whole.

**Step 2: convert to local clocks.** A clock at rest has $\dd r = \dd\theta = \dd\varphi = 0$, and $\dd s^2 = -c^2\dd\tau^2$ gives

$$
\Delta\tau = \sqrt{1-\frac{r_\text s}{r}}\;\Delta t .
$$

If the wave has period $\Delta\tau_\text e = 1/\nu_\text e$ for the source and $\Delta\tau_\text r = 1/\nu_\text r$ for the receiver, then $\nu_\text r/\nu_\text e = \Delta\tau_\text e/\Delta\tau_\text r$. The common $\Delta t$ cancels, and the formula of the previous section follows.

The argument works for any repeated signal. Replace "crest" by "tick of a clock": an observer far away who watches a clock at rest at $r$ sees it run slow by the factor $\sqrt{1-r_\text s/r}$. Two such observers agree about who is slow. This is unlike the time dilation between two inertial frames, where each finds the other's clock slow.

![Left: two successive wave crests (red, solid and dashed) travel from a source at rest at r = 1.3 to a receiver at rest at r = 4, in units of the Schwarzschild radius. The curves are identical, so the coordinate interval is the same at both ends, but the lower clock counts less time in it. Right: daily gain of a clock on a circular orbit over a clock at rest on the ground. Height speeds it up (dashed), orbital speed slows it down (dotted), and the total (solid) changes sign at an orbit radius of 1.5 Earth radii](../../../figures/relativity/solutions/redshift-crests-and-satellite-clocks.svg)

## Weak fields and the Newtonian potential

Let $\Phi = -GM/r$ be the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md), in $\mathrm{J/kg}$. Then $1-r_\text s/r = 1+2\Phi/c^2$. For $|\Phi|\ll c^2$, use $\sqrt{1+x}\approx1+x/2$ in numerator and denominator:

$$
\frac{\nu_\text r}{\nu_\text e}\approx\left(1+\frac{\Phi_\text e}{c^2}\right)\left(1-\frac{\Phi_\text r}{c^2}\right)\approx1-\frac{\Phi_\text r-\Phi_\text e}{c^2},
\qquad z\approx\frac{\Phi_\text r-\Phi_\text e}{c^2} .
$$

Over a small height $h$ near the ground, $\Phi_\text r-\Phi_\text e = gh$ and $z\approx gh/c^2$. This is the result of the [equivalence principle](../foundations-of-general-relativity/equivalence-principle.md), obtained there with an accelerated box and no field equations. So a weak-field redshift tests that principle, not the full theory. Pound and Rebka measured it in 1960 over $22.5\unit m$, where $z = 2.5\times10^{-15}$.

A mnemonic gives the same formula. A photon of energy $h_\text P\nu$, with $h_\text P$ Planck's constant, "loses" the potential energy of a mass $h_\text P\nu/c^2$ as it climbs. It works to first order, but it is not a second effect to be added. In the static metric the energy that belongs to $t$ is constant along the ray; what changes from place to place is the local observer's unit of time.

## Worked examples

**The Sun.** With $GM = 1.327\times10^{20}\unit{m^3/s^2}$ and $R = 6.957\times10^8\unit m$,

$$
z = \frac{GM}{Rc^2} = 2.12\times10^{-6}.
$$

A line at $500\unit{nm}$ moves by $1.06\unit{pm}$. The same shift would come from a source receding at $cz = 636\unit{m/s}$. Motions of gas in the solar atmosphere produce Doppler shifts of similar size, which is what makes the measurement difficult.

**A white dwarf.** Sirius B has $M = 1.018\,M_\odot$ and $R = 5634\unit{km}$. Then $z = 2.67\times10^{-4}$, equivalent to $80\unit{km/s}$. The Hubble Space Telescope has measured $80.65\pm0.77\unit{km/s}$ from a hydrogen line. For [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md) in binaries, where the companion reveals the true motion, the shift measures $M/R$.

**A neutron star.** For $1.4\,M_\odot$ and $12\unit{km}$, $r_\text s/R = 0.345$ and $1+z = 1/\sqrt{0.655} = 1.235$. A photon that leaves with $1.00\unit{keV}$ arrives with $0.81\unit{keV}$. The weak-field formula would give $z = 0.172$: it is no longer good enough.

**Navigation satellites.** A clock on a circular orbit both sits higher and moves. On such an orbit $v^2 = GM/r$. To first order the special-relativistic slowing by $v^2/2c^2$ simply adds, so relative to a clock at rest on the ground, at $R = 6371\unit{km}$,

$$
\frac{\Delta\nu}{\nu} = \frac{GM}{c^2}\left(\frac1R-\frac1r\right)-\frac{GM}{2rc^2} .
$$

With $GM = 3.986\times10^{14}\unit{m^3/s^2}$ and $r = 26\,562\unit{km}$ (GPS), the first term gives $+45.7$ microseconds a day and the second $-7.2$. The satellite clock gains $38.5$ microseconds a day. Light travels $11.5\unit{km}$ in that time, so the correction cannot be ignored. The Earth's rotation and flattening, neglected here, change the figure only slightly.

## Checks and limiting cases

- **Dimensions.** $\Phi/c^2$ is $\mathrm{(J/kg)/(m^2/s^2)}$, a pure number.
- **Equal heights.** $r_\text e = r_\text r$ gives $z = 0$, whatever path the light takes between them.
- **Downwards.** Exchanging source and receiver inverts the ratio. Falling light is blueshifted, and a round trip gives no net shift.
- **Chains.** With an intermediate station the factors $1+z$ multiply, and the station cancels.
- **Horizon.** As $r_\text e\to r_\text s$, $z\to\infty$: signals from a source held ever closer to $r_\text s$ arrive with ever lower frequency. At or inside $r_\text s$ nothing can be at rest, and the formula does not apply.

## Common mistakes

- **Counting it twice.** The redshift *is* the difference of clock rates. Do not add "the photon's energy loss" to it.
- **Thinking crests are lost on the way.** In a static field the number of crests in flight stays constant.
- **Saying that a low clock "feels" slow.** Every local experiment there is normal. Only a comparison between two heights shows the effect.
- **Blaming the strength of gravity.** The potential difference matters, not the local acceleration. Inside a hollow shell there is no pull, yet clocks run slower than far away.
- **Confusing three redshifts.** The [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) comes from motion, the *cosmological redshift* from the expansion of space, this one from a static field. In a real spectrum the factors $1+z$ combine.

## Connections

The page uses only the time coefficient of the [Schwarzschild solution](schwarzschild-solution.md). The limit of infinite redshift announces *event horizons*. The space coefficient, which plays no part here, is what doubles the *gravitational deflection of light* and contributes to the *Shapiro delay*.
