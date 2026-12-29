---
id: extragalactic-astronomy/interactions-and-mergers/dynamical-friction
title: Dynamical friction
summary: The drag felt by a massive body moving through a sea of stars or dark matter, the Chandrasekhar formula derived from two-body encounters, and the time a satellite takes to sink.
prerequisites: [astrophysics/galaxies/galactic-dynamics]
tags: [extragalactic-astronomy, stellar-dynamics, galaxy-mergers, dark-matter]
aliases: [attrito dinamico, frizione dinamica, formula di Chandrasekhar]
references:
  - title: "Not all cores are equal: Phase-space origins of dynamical friction, stalling and buoyancy"
    author: Dattathri, van den Bosch, Banik et al.
    url: https://arxiv.org/abs/2511.11804
    license: CC-BY-4.0
    note: Checked Chandrasekhar's formula and its 1943 origin, its limits, core stalling and buoyancy, and the role in black hole pairs and nuclear star clusters.
  - title: "Describing the Nonuniversal Galaxy Merger Timescales in IllustrisTNG: Effects of Host Halo Mass, Baryons, and Sample Selection"
    author: Xu, Jing
    url: https://arxiv.org/abs/2504.02930
    license: CC-BY-4.0
    note: Checked the factor 1.17 for circular orbits in an isothermal halo, and how simulated merger times depend on mass ratio, orbit and host mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Drag a magnet through iron filings and it gathers a tail that pulls it back. A heavy body moving through a galaxy does something similar with gravity alone. It attracts the stars and dark matter particles it passes, they swing in behind it, and the slight excess of matter in its wake tugs backwards. Nothing touches anything, yet the body slows as if it were moving through a fluid. This is **dynamical friction**. It lets satellite galaxies spiral into their hosts, brings massive black holes to galactic centres, and is a main reason why two galaxies that meet can end up as one.

## A drag without contact

[Galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) shows that a star in a galaxy hardly notices individual encounters. The kicks it receives point in random directions, and it takes far longer than the age of the universe for them to matter. A body much heavier than the stars is in a different position, because there is a systematic part as well.

Ride along with the body. The stars stream past with speed $V$, and gravity bends their paths. A star that is deflected keeps its speed relative to the body, so some of its forward motion has been turned sideways. Sideways kicks from all around cancel. The loss of forward motion does not cancel, since it has the same sign for every star. Momentum is conserved, so what the stream loses along its direction is given to the body, and pushes it with the stream, that is, backwards along its own motion.

![(a) Computed paths of stars passing a massive body, seen from the body, which moves to the left. The paths bend and converge behind it, where the extra matter forms a wake that pulls it back. (b) Strength of the drag against the body's speed, for background stars with a Maxwellian spread σ in each direction. The drag grows in proportion to speed when the body is slow, peaks near 1.4 σ and falls as the inverse square when it is fast.](../../../figures/extragalactic-astronomy/interactions-and-mergers/dynamical-friction-wake.svg)

## Adding up the encounters

Let the body have mass $M$, and let the background consist of stars of mass $m$, with $n$ of them per unit volume, all at rest for the moment. In one encounter the relative velocity turns by an angle $\theta$. For the hyperbolic orbit of two attracting bodies, as in [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md),

$$
\tan\frac\theta2 = \frac{b_{90}}{b},\qquad b_{90} = \frac{G(M+m)}{V^2},
$$

where $G$ is the gravitational constant, $b$ is the **impact parameter**, the distance by which the bodies would miss each other without gravity, and $b_{90}$ is the value that gives a deflection of $90^\circ$. As a check, for $b\gg b_{90}$ the sideways kick is $V\theta\approx2G(M+m)/(bV)$, the result of the simple estimate in galactic dynamics.

The relative velocity along the original direction falls by

$$
V(1-\cos\theta) = 2V\sin^2\frac\theta2 = \frac{2V}{1+b^2/b_{90}^2},
$$

using $\sin^2 = \tan^2/(1+\tan^2)$. Conservation of momentum gives the body the fraction $m/(M+m)$ of this change. In unit time the body meets $nV\,2\pi b\,\dd b$ stars with impact parameters between $b$ and $b+\dd b$. Summing up to some largest distance $b_\text{max}$,

$$
\frac{\dd V}{\dd t} = -\frac{4\pi nmV^2}{M+m}\int_0^{b_\text{max}}\frac{b\,\dd b}{1+b^2/b_{90}^2}
= -\frac{2\pi nmV^2b_{90}^2}{M+m}\,\ln\!\left(1+\frac{b_\text{max}^2}{b_{90}^2}\right).
$$

Write $\Lambda = b_\text{max}/b_{90}\gg1$, so that the logarithm is close to $2\ln\Lambda$, and $\rho = nm$ for the background density. With $M\gg m$,

$$
\frac{\dd V}{\dd t} = -\frac{4\pi G^2M\rho\ln\Lambda}{V^2} .
$$

The number $\ln\Lambda$ is the **Coulomb logarithm**. The upper limit $b_\text{max}$ is roughly the size of the orbit, since the background is not uniform beyond that. If the body is a galaxy larger than $b_{90}$, stars passing through it are deflected less, and its radius takes the place of $b_{90}$. Neither limit is sharp, but a factor of two in $\Lambda$ changes the logarithm by only $0.7$.

## The Chandrasekhar formula

Real background stars move. For stars of velocity $\vec u$ the deceleration points along $\vec v-\vec u$ with a strength proportional to $1/|\vec v-\vec u|^2$. That is the law of gravity, with velocities in place of positions. The [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) therefore applies: if the velocities are spread equally in all directions, stars faster than the body contribute nothing, and slower ones act as if they were all at rest (treating $\ln\Lambda$ as a constant). The result, published by Subrahmanyan Chandrasekhar in 1943, is

$$
\frac{\dd\vec v}{\dd t} = -4\pi G^2M\ln\Lambda\;\rho(<v)\,\frac{\vec v}{v^3},
$$

where $\rho(<v)$ is the density of background matter moving slower than $v$. For a Maxwellian distribution with dispersion $\sigma$ in each direction, and $X = v/(\sqrt2\,\sigma)$,

$$
\rho(<v) = \rho\,B(X),\qquad B(X) = \operatorname{erf}X-\frac{2X}{\sqrt\pi}\,e^{-X^2} .
$$

Three features deserve attention.

- **The force grows as $M^2$.** The deceleration is proportional to $M$, because a heavier body raises a heavier wake. A single star has almost no wake, and a satellite galaxy has a large one.
- **The mass of the background particles drops out.** Only their density counts, so dark matter brakes a satellite whatever its particles weigh, provided they are much lighter than the satellite.
- **Speed helps the body escape.** When $v\gg\sigma$, $B\to1$ and the drag falls as $1/v^2$, because a fast body leaves the stars too little time to respond. When $v\ll\sigma$, $\rho(<v)\propto v^3$ and the drag is proportional to $v$, like viscosity in a liquid.

## How long a satellite takes to sink

Take a galaxy with a flat rotation curve of speed $v_\text{c}$. The density of a spherical halo is then $\rho = v_\text{c}^2/(4\pi Gr^2)$ and its dispersion is $\sigma = v_\text{c}/\sqrt2$. A satellite on a circular orbit has $X = 1$ and $B = 0.428$, so the force on it is

$$
F = \frac{4\pi G^2M^2\ln\Lambda}{v_\text{c}^2}\,\frac{v_\text{c}^2}{4\pi Gr^2}\,B = 0.428\,\ln\Lambda\,\frac{GM^2}{r^2} .
$$

The torque $-Fr$ reduces the angular momentum $Mrv_\text{c}$. Since $v_\text{c}$ is the same at all radii, $Mv_\text{c}\,\dd r/\dd t = -Fr$, or

$$
r\,\frac{\dd r}{\dd t} = -0.428\,\ln\Lambda\,\frac{GM}{v_\text{c}} .
$$

Integrating from the initial radius $r_\text{i}$ to the centre,

$$
t_\text{sink} = \frac{1.17}{\ln\Lambda}\,\frac{r_\text{i}^2v_\text{c}}{GM} .
$$

**Worked example.** Let a satellite of $10^{10}\,M_\odot$ and radius $5\unit{kpc}$ circle at $50\unit{kpc}$ in a halo with $v_\text{c} = 220\unit{km/s}$. Here $b_{90} = GM/v_\text{c}^2 = 0.9\unit{kpc}$ is smaller than the satellite, so $\Lambda\approx50/5 = 10$ and $\ln\Lambda = 2.3$. In SI units $r_\text{i} = 1.54\times10^{21}\unit m$ and $GM = 1.33\times10^{30}\unit{m^3/s^2}$, and

$$
t_\text{sink} = \frac{1.17}{2.3}\times\frac{(1.54\times10^{21})^2\times2.2\times10^5}{1.33\times10^{30}} = 2.0\times10^{17}\unit s = 6.3\unit{Gyr}.
$$

At the start one orbit takes $1.4\unit{Gyr}$, so the satellite goes round several times. The friction is only 2% of the gravity that keeps it in orbit, which justifies treating the orbit as a slowly shrinking circle.

The same formula applied to other bodies, with $v_\text{c} = 220\unit{km/s}$ throughout, shows how much mass and distance matter. For the clusters the smallest distance in $\Lambda$ is a radius of $5\unit{pc}$, for the black hole it is $b_{90}$.

| Body | Mass ($M_\odot$) | Start (kpc) | $\Lambda$ | Sinking time (Gyr) |
|---|---|---|---|---|
| Satellite galaxy | $10^{10}$ | 50 | 10 | 6.3 |
| Globular cluster | $5\times10^5$ | 5 | 1000 | 420 |
| Globular cluster | $5\times10^5$ | 1 | 200 | 22 |
| Massive black hole | $10^8$ | 1 | 110 | 0.12 |

Most globular clusters are safe where they are. A large black hole delivered to the inner kiloparsec of a galaxy is not, which is how black holes from two merging galaxies come to form a pair.

## A numerical check

The formula assumed an orbit that stays circular. The program below drops that assumption and follows the satellite step by step under gravity and Chandrasekhar's drag, until it is $5\unit{kpc}$ from the centre.

```python
import math

KMS = 1.0227e-3                            # 1 km/s in kpc per million years
G, VC, LN = 4.301e-6, 220.0, math.log(10)  # kpc (km/s)^2 per solar mass; km/s

def sink(M, r0, r_end=5.0, h=0.05):
    x, y, vx, vy, t = r0, 0.0, 0.0, VC, 0.0
    while math.hypot(x, y) > r_end:
        r, v = math.hypot(x, y), math.hypot(vx, vy)
        X = v / VC                         # sqrt(2) sigma equals VC here
        B = math.erf(X) - 2 * X * math.exp(-X * X) / math.sqrt(math.pi)
        drag = G * M * LN * B * VC**2 / (r**2 * v**3)
        vx += (-VC**2 * x / r**2 - drag * vx) * h * KMS
        vy += (-VC**2 * y / r**2 - drag * vy) * h * KMS
        x += vx * h * KMS
        y += vy * h * KMS
        t += h
    return t / 1000

for M in (1e10, 2e10):
    print(f"{M:.0e} solar masses: {sink(M, 50):.1f} Gyr")
```

```output
1e+10 solar masses: 6.3 Gyr
2e+10 solar masses: 3.2 Gyr
```

Doubling the mass halves the time, as the formula says.

## Where the formula fails

Chandrasekhar assumed an infinite uniform background, and a galaxy is neither. The formula nevertheless predicts many simulated orbits fairly well. Three departures are important.

**Mass loss.** Tides strip a satellite as it sinks. With less mass it feels less friction, so the true time is longer than the estimate made with the initial mass.

**Orbits and hosts.** Real satellites arrive on elongated orbits, and those that come closer to the centre usually merge sooner. A 2025 study of the IllustrisTNG simulations found that this dependence is strong in small haloes and weak in massive ones, and that merger times, even apart from the Coulomb logarithm, grow a little more slowly than in proportion to the mass ratio of host to satellite.

**Flat cores.** In a central region of nearly constant density the inspiral can stop short of the centre, although the formula predicts that it should go on. This is called *core stalling*. In some simulated galaxies the body is even pushed outwards. It happens because the drag depends on how the stars' orbits are populated, and not only on the local density.

## Common misconceptions

- **"It is friction with gas."** Collisionless stars and dark matter are enough. A gas also produces a gravitational wake, but the formula there is different.
- **"The body must hit stars."** Every factor of ten in distance, between $b_{90}$ and $b_\text{max}$, contributes equally to the logarithm. Passages far outside the body count as much as close ones.
- **"The satellite slows down as it falls."** With a flat rotation curve it keeps the speed $v_\text{c}$ all the way in. What it loses is angular momentum and energy, which pass to the stars and dark matter of the host.
- **"Dynamical friction is relaxation."** Both come from encounters. Relaxation is the random part of the kicks and friction the systematic part, which wins for bodies much heavier than the background particles.

## Connections

The page extends the encounters of [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) from equal stars to a heavy intruder. Tides, the other effect of a close passage, are the subject of [galaxy interactions and tidal tails](galaxy-interactions-and-tidal-tails.md). The page on *galaxy mergers* uses the sinking time to estimate which pairs of galaxies become one, and *satellite galaxies* are the survivors: those too light, too distant or too recently arrived to have sunk.
