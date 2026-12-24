---
id: relativity/gravitational-waves/quadrupole-formula
title: Quadrupole formula
summary: The gravitational-wave power emitted by a system in terms of the third time derivative of its mass quadrupole.
prerequisites: [relativity/gravitational-waves/linearized-gravity]
tags: [general-relativity, gravitational-waves, quadrupole-moment, binary-systems, chirp-mass, orbital-decay]
aliases: [formula di quadrupolo, formula del quadrupolo di Einstein]
references:
  - title: Observation of Gravitational Waves from a Binary Black Hole Merger
    author: LIGO Scientific Collaboration and Virgo Collaboration
    url: https://arxiv.org/abs/1602.03837
    license: CC-BY-4.0
    note: Source of the GW150914 masses, distance, redshift, peak strain and radiated energy; checked the chirp-mass relation and the 350 km separation at 75 Hz orbital frequency.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An accelerated charge radiates electromagnetic waves. Does an accelerated mass radiate gravitational ones? Yes, but nature makes it difficult. The strongest kinds of radiation are forbidden by conservation laws, and what remains is weakened by an enormous factor. Two stars circling each other radiate; so do your arms when you wave them, in principle. A sphere that pulsates or a perfectly round spinning star does not.

The **quadrupole formula** tells how much. It involves one property of the source, its mass quadrupole moment, which measures how the mass distribution departs from a sphere. If that departure changes with time in a suitable way, energy leaves as gravitational waves. For a double star this means that the orbit must slowly shrink, and that is how the waves were first confirmed.

## Statement

Consider a source of mass density $\rho$ in $\mathrm{kg/m^3}$ that satisfies three conditions: its parts move slowly ($v\ll c$), its own gravity is weak, and it is observed from a distance $r$ much larger than the wavelength. Define the second moment of the mass and its traceless part, both in $\mathrm{kg\,m^2}$:

$$
I_{ij}(t) = \int\rho\,x^ix^j\,\dd^3x,\qquad Q_{ij} = I_{ij} - \tfrac13\delta_{ij}I_{kk} .
$$

Repeated Latin indices are summed. $Q_{ij}$ is the **mass quadrupole moment**. (Many books, and the usual electric quadrupole, include a further factor 3.) The wave far away and the total power radiated are

$$
\bar h_{ij}(t,r) = \frac{2G}{c^4r}\,\ddot I_{ij}\!\left(t - \frac rc\right),\qquad
P = \frac{G}{5c^5}\left\langle\dddot Q_{ij}\,\dddot Q_{ij}\right\rangle .
$$

The brackets are an average over several wave periods. The constant is $G/(5c^5) = 5.5\times10^{-54}\unit{W^{-1}}$. This explains why nobody has measured waves made in a laboratory.

## The wave

We use the signature $(-,+,+,+)$ and start from the retarded solution of [linearized gravity](linearized-gravity.md). For a slow source far away, $|\vec r - \vec r'|$ may be replaced by $r$, both in the denominator and in the delay, because the source hardly changes while light crosses it:

$$
\bar h_{ij} = \frac{4G}{c^4r}\int T^{ij}(t - r/c,\vec r')\,\dd^3r' .
$$

The stresses $T^{ij}$ are awkward to know. Conservation, $\partial_\mu T^{\mu\nu} = 0$, relates them to the mass density. Its time and space components are

$$
\partial_0T^{00} + \partial_kT^{k0} = 0,\qquad \partial_0T^{0k} + \partial_lT^{lk} = 0 .
$$

Differentiate the first with respect to $x^0$ and insert the second: $\partial_0^2T^{00} = \partial_k\partial_lT^{kl}$. Multiply by $x^ix^j$ and integrate over a volume that contains the source. Integrating by parts twice, with no terms at the boundary, where $T^{kl} = 0$,

$$
\partial_0^2\int T^{00}x^ix^j\,\dd^3x = \int T^{kl}\,\partial_k\partial_l(x^ix^j)\,\dd^3x = 2\int T^{ij}\,\dd^3x .
$$

For slow matter $T^{00} = \rho c^2$, and $\partial_0 = c^{-1}\partial_t$, so $\int T^{ij}\,\dd^3x = \frac12\ddot I_{ij}$. This gives the wave stated above.

**Why not a dipole?** The mass monopole $\int\rho\,\dd^3x$ is constant because mass is conserved. The mass dipole $\int\rho\,x^i\dd^3x$ has the total momentum as its derivative, which is constant too. Neither can radiate. In electromagnetism the charge dipole is under no such constraint.

## The power

Only the transverse-traceless part of $\bar h_{ij}$ carries energy. For a wave in the direction of the unit vector $\vers n$, choose axes $1, 2$ perpendicular to it. The two polarizations are $h_+ = \frac12(\bar h_{11} - \bar h_{22})$ and $h_\times = \bar h_{12}$. The part $\frac13\delta_{ij}I_{kk}$ cancels, so $I$ may be replaced by $Q$. Write $S_{ij} = \dddot Q_{ij}$. The energy flux of linearized gravity gives, for the power per unit solid angle,

$$
\frac{\dd P}{\dd\Omega} = r^2\,\frac{c^3}{16\pi G}\left\langle\dot h_+^2 + \dot h_\times^2\right\rangle = \frac{G}{4\pi c^5}\left\langle\tfrac14(S_{11} - S_{22})^2 + S_{12}^2\right\rangle .
$$

To integrate over directions, write the bracket without special axes. First

$$
\tfrac14(S_{11} - S_{22})^2 + S_{12}^2 = \tfrac12\left(S_{11}^2 + S_{22}^2 + 2S_{12}^2\right) - \tfrac14(S_{11} + S_{22})^2 .
$$

The sum of squares over the transverse axes is $S_{ij}S_{ij} - 2n_iS_{ij}S_{jk}n_k + (n_iS_{ij}n_j)^2$, and $S_{11} + S_{22} = -n_iS_{ij}n_j$ because $S$ has no trace. So the bracket equals

$$
\tfrac12S_{ij}S_{ij} - n_iS_{ij}S_{jk}n_k + \tfrac14(n_iS_{ij}n_j)^2 .
$$

The averages over all directions are $\overline{n_in_k} = \frac13\delta_{ik}$ and $\overline{n_in_jn_kn_l} = \frac1{15}(\delta_{ij}\delta_{kl} + \delta_{ik}\delta_{jl} + \delta_{il}\delta_{jk})$, by symmetry and by taking traces. The three terms give

$$
\left(\tfrac12 - \tfrac13 + \tfrac14\cdot\tfrac2{15}\right)S_{ij}S_{ij} = \tfrac15S_{ij}S_{ij} .
$$

Multiplying by $4\pi\cdot G/(4\pi c^5)$ yields $P = \frac{G}{5c^5}\langle S_{ij}S_{ij}\rangle$.

## Two bodies in a circular orbit

Let masses $m_1$ and $m_2$ be at separation $a$, with $M = m_1 + m_2$ and [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) $\mu = m_1m_2/M$. The orbit lies in the $xy$ plane, with $\omega^2 = GM/a^3$. Relative to the centre of mass,

$$
I_{xx} = \tfrac12\mu a^2(1 + \cos2\omega t),\quad I_{yy} = \tfrac12\mu a^2(1 - \cos2\omega t),\quad I_{xy} = \tfrac12\mu a^2\sin2\omega t .
$$

The trace is constant. The waves have the frequency $f = 2\omega/(2\pi)$, *twice* that of the orbit, because after half a turn the distribution of mass looks the same to $I_{ij}$. The third derivatives have amplitude $\frac12\mu a^2(2\omega)^3 = 4\mu a^2\omega^3$, and

$$
\dddot Q_{ij}\dddot Q_{ij} = 16\mu^2a^4\omega^6\left(2\sin^22\omega t + 2\cos^22\omega t\right) = 32\mu^2a^4\omega^6 ,
$$

$$
P = \frac{32G}{5c^5}\,\mu^2a^4\omega^6 = \frac{32G^4\mu^2M^3}{5c^5a^5} .
$$

**The orbit shrinks.** The energy of the orbit is $E = -GM\mu/(2a)$. Assume that $\dd E/\dd t = -P$ and that $a$ changes little in one turn. Then

$$
\frac{\dd a}{\dd t} = -\frac{64G^3\mu M^2}{5c^5a^3}
\quad\Longrightarrow\quad
t_\text{merge} = \frac{5c^5a^4}{256G^3\mu M^2} ,
$$

by integrating $a^3\dd a$ from $a$ to zero. As $a$ falls the frequency rises, a **chirp**. From $\omega = \pi f$ and $\dot f/f = -\frac32\dot a/a$,

$$
\dot f = \frac{96}{5}\pi^{8/3}\left(\frac{G\mathcal M}{c^3}\right)^{5/3}f^{11/3},\qquad \mathcal M = \mu^{3/5}M^{2/5} .
$$

Only the combination $\mathcal M$, the **chirp mass**, enters. An observer who measures $f$ and $\dot f$ obtains this mass directly from the signal. An observer on the axis of the orbit sees both polarizations with amplitude

$$
h = \frac{4G\mu\omega^2a^2}{c^4r} = \frac{4(G\mathcal M)^{5/3}(\pi f)^{2/3}}{c^4r} .
$$

At an angle $\iota$ from the axis the plus amplitude is multiplied by $\frac12(1 + \cos^2\iota)$ and the cross amplitude by $\cos\iota$. In the plane of the orbit only the plus wave is left, with half the amplitude.

![Left: power per unit solid angle radiated by a circular binary, seen from the side; it is 8 times stronger along the axis than in the plane of the orbit. Right: strain computed from the quadrupole formula for two black holes with the chirp mass of GW150914, seen along the axis at 410 Mpc. Amplitude and frequency rise together. The curve stops where the separation equals the sum of the two Schwarzschild radii; the last cycles are only indicative, because the speeds there are no longer small](../../../figures/relativity/gravitational-waves/binary-pattern-and-chirp.svg)

## Worked examples

**The Earth and the Sun.** With $\mu\approx5.97\times10^{24}\unit{kg}$ and $a = 1.496\times10^{11}\unit{m}$, $P\approx200\unit{W}$, the consumption of a few light bulbs. The orbit would last $10^{23}$ years.

**The binary pulsar.** PSR B1913+16 is a pulsar and another neutron star of $1.438$ and $1.390$ solar masses, with a period $P_b = 0.3230$ days. Kepler's third law gives $a = 1.95\times10^9\unit{m}$. For a circle the period would change by $\dot P_b = \frac32P_b\,\dot a/a = -2.03\times10^{-13}$. But the orbit has eccentricity $e = 0.617$, and most of the power is emitted near closest approach. The average over an ellipse, which we quote, multiplies the result by

$$
\frac{1 + \frac{73}{24}e^2 + \frac{37}{96}e^4}{(1 - e^2)^{7/2}} = 11.86 ,
$$

so $\dot P_b = -2.40\times10^{-12}$, or $-76\unit{\mu s}$ a year. More than thirty years of timing give, after correction for the motion of the system in the Galaxy, $(-2.398\pm0.004)\times10^{-12}$. The ratio to the prediction is $0.998\pm0.002$.

**GW150914.** The first signal detected directly, in September 2015, came from black holes of about $36$ and $29$ solar masses, so $\mathcal M = 28$. The expansion of the universe, with redshift $0.09$, makes it appear $9\%$ larger, $31$. The formulas give $t_\text{merge} = 0.16\unit{s}$ from $f = 35\unit{Hz}$, and at $410\unit{Mpc}$ a strain of $1.5\times10^{-21}$ at $75\unit{Hz}$, seen along the axis. The peak recorded, at about $150\unit{Hz}$, was $1.0\times10^{-21}$, where the formula gives $2.5\times10^{-21}$. Part of the difference is geometry: neither the orbit nor the detectors need face the line of sight. The order of magnitude is right, although at the end the bodies move at about half the speed of light and the formula is being used beyond its range.

## Checks and limiting cases

- **Dimensions.** $\dddot Q$ is in $\mathrm{kg\,m^2/s^3} = \mathrm{W}$ and $G/c^5$ in $\mathrm{W^{-1}}$, so $P$ is in watts.
- **Spheres.** For any spherical motion $Q_{ij} = 0$, and $P = 0$.
- **Test mass.** For $\mu\to0$ the power vanishes as $\mu^2$, and the orbit no longer decays.
- **A natural scale.** With $v = \omega a$, $P = \frac{32}5\left(\frac\mu M\right)^2\left(\frac vc\right)^{10}\frac{c^5}{G}$, where $c^5/G = 3.6\times10^{52}\unit{W}$. The tenth power explains why the strong sources are compact, fast binaries.

## Common mistakes and limits

- **Applying the derivation to binaries without a warning.** It used $\partial_\mu T^{\mu\nu} = 0$ in flat spacetime, which describes bodies that ignore each other's gravity. For orbits held together by gravity, the field itself contributes to the stresses. A more careful treatment gives the same leading formula; the binary pulsar supports it.
- **Taking the orbital frequency as that of the wave.** For a circular orbit $f = 2f_\text{orbit}$. An eccentric orbit emits other harmonics too.
- **Expecting $1/r^2$.** The energy flux falls as $1/r^2$, but detectors measure $h$, which falls as $1/r$.
- **Omitting the trace.** $\dddot I_{ij}\dddot I_{ij}$ gives the right power only if $\dddot I_{kk} = 0$, as in a circular orbit.

## Connections

The page evaluates the source integral of [linearized gravity](linearized-gravity.md). It plays the part that the *Larmor formula* and the radiation of an *oscillating dipole* play in electromagnetism. *Interferometric gravitational-wave detectors* record the chirp computed here. *Pulsars* and *neutron stars* describe the bodies in the systems used as tests.
