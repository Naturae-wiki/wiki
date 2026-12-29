---
id: planetary-science/magnetospheres-and-tides/tidal-locking-and-spin-orbit-resonance
title: Tidal locking and spin-orbit resonance
summary: How the torque on a lagging tidal bulge slows a body's spin until it turns once per orbit and keeps one face towards its partner, how long that takes, and why an eccentric orbit can trap a planet such as Mercury in a 3:2 resonance instead.
prerequisites: [planetary-science/magnetospheres-and-tides/tidal-deformation-and-love-numbers]
tags: [planetary-science, tides, celestial-mechanics, rotation]
aliases: [rotazione sincrona, risonanza spin-orbita, blocco mareale]
references:
  - title: "Mercury (Astronomy 2e, 9.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59835/index.cnxml
    license: CC-BY-4.0
    note: Checked Mercury's 59 day rotation, 88 day orbit, three spins per two orbits, the 176 day solar day and the radar measurement.
  - title: "Ocean Tides and the Moon (Astronomy 2e, 4.8)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59789/index.cnxml
    license: CC-BY-4.0
    note: Checked that tidal friction slows the Earth's spin, the Moon recedes, and day and month would end near 47 present days.
  - title: "General Properties of the Moon (Astronomy 2e, 9.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59831/index.cnxml
    license: CC-BY-4.0
    note: Took the Moon's diameter of 3476 km and mass of 0.0123 Earth masses for the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Moon shows the Earth the same face because it turns once on its axis in exactly the time it takes to go once round the Earth. This is no coincidence. Any body raised into a tidal bulge by a neighbour feels a torque whenever it spins at a different rate from its orbit, because friction inside the body carries the bulge slightly away from the line to the neighbour, and the neighbour's gravity pulls the bulge back. The torque always acts to bring the spin towards the orbital rate. Given enough time the spin settles into a state that the torque no longer changes. For a circular orbit that state is **synchronous rotation**, or tidal locking. For an eccentric orbit other end states are possible, and Mercury, which turns three times for every two orbits, sits in one of them.

## The torque on a lagging bulge

The page on [tidal deformation and Love numbers](tidal-deformation-and-love-numbers.md) treated the bulge as instantaneous. A real body dissipates energy, so its bulge reaches its maximum a little after the tidal forcing does. If the body spins faster than it orbits, the rotation carries the bulge ahead of the line to the perturber by a small angle $\delta$; if it spins slower, the bulge lags behind. Either way, the perturber's pull on the near bulge is stronger than on the far one, and the pair of forces makes a torque that opposes the difference between spin and orbital motion.

The size of the torque follows from the induced potential. A body of radius $R$ with Love number $k_2$, raised by a perturber of mass $M$ at distance $a$, has an external potential of degree 2 that at distance $r$ scales as $k_2\,(GM R^5/a^3)/r^3$. Evaluating the force that this potential exerts back on the perturber at $r = a$, and taking the component perpendicular to the line of centres, gives a torque proportional to $\sin 2\delta$. Writing the dissipation as a quality factor $Q$, with $\sin 2\delta \approx 1/Q$ for small lags, the standard result is

$$
N = \frac{3}{2}\,\frac{k_2}{Q}\,\frac{G M^2 R^5}{a^6}.
$$

The units check: $G M^2 R^5/a^6$ has units of $\mathrm{N\,m^2\,kg^{-2}\,kg^2\,m^5\,m^{-6}} = \mathrm{N\,m}$, a torque. The steep dependence $a^{-6}$ comes from two factors of $a^{-3}$: one for the strength of the tide that raises the bulge, and one for the strength with which the perturber grips it.

## How long locking takes

A body with moment of inertia $I$ spinning at angular speed $\omega$ much larger than its orbital rate loses angular momentum at the rate $N$, so the time to remove nearly all of its spin is

$$
\tau \simeq \frac{I\,\omega}{N} = \frac{2}{3}\,\frac{I\,\omega\,Q\,a^6}{k_2\,G M^2 R^5}.
$$

Close satellites lock quickly; distant ones may never do so within the age of the solar system. Because $\tau \propto a^6$, halving the distance shortens the time by a factor of 64.

![Despinning time of a Moon-like satellite orbiting the Earth, in years on a logarithmic scale, against orbital distance in Earth radii, for an assumed initial spin period of 12 hours, Love number 0.03 and quality factor 100. The curve rises steeply, as the sixth power of distance; the dot marks the present lunar distance, near 80 million years, well below the dashed line for the age of the solar system.](../../../figures/planetary-science/magnetospheres-and-tides/despinning-time-moon.svg)

## Worked example: despinning the Moon

Take the Moon's diameter of $3476\unit{km}$, so $R = 1.738\times10^6\unit{m}$, and its mass of $0.0123$ Earth masses, $m = 7.34\times10^{22}\unit{kg}$, with the Earth's mass $M = 5.97\times10^{24}\unit{kg}$ and the present distance $a = 3.844\times10^8\unit{m}$. For the interior we assume, for illustration, a uniform sphere, $I = 0.4\,mR^2$, a Love number $k_2 = 0.03$, a quality factor $Q = 100$ and an initial spin period of $12\unit{h}$.

```python
import numpy as np
G, M = 6.674e-11, 5.97e24
m, R, a = 0.0123 * M, 3476e3 / 2, 3.844e8
I, w, k2, Q = 0.4 * m * R**2, 2 * np.pi / (12 * 3600), 0.03, 100
N = 1.5 * k2 / Q * G * M**2 * R**5 / a**6
tau = I * w / N / 3.156e7
print(f"torque {N:.2e} N m, despinning time {tau:.1e} yr")
print(f"at half the distance: {tau / 2**6:.1e} yr")
```

```output
torque 5.26e+15 N m, despinning time 7.8e+07 yr
at half the distance: 1.2e+06 yr
```

Even at today's distance the Moon would lock in under a hundred million years, about one per cent of the age of the solar system, and the Moon was much closer to the Earth in the past, so it locked far sooner. The illustrative values of $k_2$, $Q$ and the initial spin each change the answer by factors of a few, but not enough to alter the conclusion.

## Spin-orbit resonance in eccentric orbits

On a circular orbit the tidal torque vanishes only at synchronous rotation. On an eccentric orbit the tide is much stronger near pericentre, where the distance is smallest, and the averaged torque vanishes at a spin faster than the mean orbital rate but slower than the angular speed at pericentre. This alone would leave a body spinning steadily but not in an exact ratio.

What turns this into a resonance is a permanent asymmetry of the body's shape, a frozen-in elongation with moments of inertia $B > A$ about two axes in the equatorial plane. The gravity of the perturber exerts a torque proportional to $(B - A)$ on that elongation, and at pericentre it tends to align the long axis with the perturber. If the spin is such that the long axis points at the perturber at every pericentre passage, the torques average to a restoring torque about that orientation and the spin can be captured. A ratio of $p$ spins per orbit allows this when $p$ is a whole or half-whole number, $1$, $3/2$, $2$ and so on; the higher the eccentricity, the stronger the higher resonances.

Mercury is the clear example. It orbits the Sun in $88$ days and rotates in $59$ days, two-thirds of its year, so it turns three times for each two orbits. Each time it passes perihelion, one of two opposite meridians faces the Sun. Its solar day, from noon to noon, lasts $176$ days, two Mercury years. Planetary radar measured the rotation from the Doppler broadening of echoes, overturning the earlier belief, based on faint surface markings, that Mercury kept one face to the Sun.

## Checks and limiting cases

For a perfectly elastic body, $Q \to \infty$, the bulge points straight at the perturber, the torque vanishes and $\tau \to \infty$: no dissipation, no locking. For a rigid body, $k_2 \to 0$, there is no bulge to grip, with the same result. Checking Mercury's numbers: $88 \times 2/3 = 58.7$ days, consistent with $59$. For the solar day, the Sun's apparent angular rate is the spin rate minus the orbital rate, $1/58.7 - 1/88 = 1/176$ per day, giving $176$ days.

## Where the angular momentum goes

The spin angular momentum lost by the body is not destroyed; it goes into the orbit. The Moon also raises tides on the Earth, and the friction of those tides is slowing the Earth's rotation while the Moon recedes. If nothing else intervened, the Earth too would end up locked, with the day equal to the month at about 47 of our present days.

## Common misconceptions

A locked moon does rotate: it turns once per orbit, which is why one face stays towards the planet while the far side faces the stars in turn. Locking also does not mean a body keeps one face to the Sun; the Moon has a day and night lasting about two weeks each. And a slowly rotating planet is not necessarily locked, as Mercury shows. Finally, the despinning time depends on the poorly known $Q$, so ages derived from it are rough.

## Connections

The page builds on [tidal deformation and Love numbers](tidal-deformation-and-love-numbers.md), and the [Roche limit](roche-limit.md) marks the inner edge of where a locked satellite can survive. The page *Tidal heating of moons* follows the energy dissipated by the lagging bulge, and *Mean-motion resonances among satellites* treats the orbital resonances that tidal evolution can create among several moons.
