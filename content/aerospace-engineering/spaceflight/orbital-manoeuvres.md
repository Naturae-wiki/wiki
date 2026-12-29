---
id: aerospace-engineering/spaceflight/orbital-manoeuvres
title: "Orbital manoeuvres"
summary: "Hohmann transfers, plane changes and rendezvous phasing, and the velocity change each costs."
prerequisites: [aerospace-engineering/spaceflight/orbital-elements, mechanics/gravitation-and-central-forces/orbital-energy]
tags: [orbital-mechanics, spaceflight, hohmann-transfer, delta-v, rendezvous]
aliases: [manovre orbitali, trasferimento alla Hohmann, cambio di piano orbitale]
references:
  - title: Hohmann transfer orbit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hohmann_transfer_orbit
    license: CC-BY-SA-4.0
    note: "Checked: speeds and velocity changes of the 6678 km to 42164 km example, radius ratio 11.94 for bi-elliptic transfers, maximum cost near ratio 15.58."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spacecraft in orbit cannot steer like a car. With its engine off it repeats the same ellipse, and to go elsewhere it must change its velocity so that the *new* ellipse passes through the place it wants to reach. A short burn changes the velocity almost at once while the position hardly changes, so the old and new orbits meet at the point of the burn. The art of **orbital manoeuvres** is to choose where and in which direction to burn, so that the total velocity change is small.

## The cost: velocity change

The price of a manoeuvre is $\Delta v = |\vec v_\text{after} - \vec v_\text{before}|$, in $\mathrm{m/s}$, summed over all burns. It measures propellant because, by the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md), a given $\Delta v$ requires a fixed ratio of initial to final mass for a given exhaust speed, whatever the size of the spacecraft.

We use the **impulsive approximation**: each burn is instantaneous. It is good when the burn is much shorter than the orbital period. The speed at distance $r$ on an orbit of semi-major axis $a$ comes from the [orbital energy](../../mechanics/gravitation-and-central-forces/orbital-energy.md), $v^2/2 - \mu/r = -\mu/(2a)$:

$$
v = \sqrt{\mu\left(\frac2r - \frac1a\right)},
$$

where $\mu$ is the gravitational parameter of the central body. On a circle $a = r$ and $v = \sqrt{\mu/r}$. The semi-major axis and the other quantities that describe an orbit are defined in [orbital elements](orbital-elements.md).

## Hohmann transfer

Consider two circular orbits in the same plane, of radii $r_1 < r_2$. The **Hohmann transfer** is the half ellipse that touches both: its periapsis is on the inner circle and its apoapsis on the outer one. Its major axis is $r_1 + r_2$, so $a_t = (r_1+r_2)/2$. At periapsis

$$
v_p^2 = \mu\left(\frac{2}{r_1} - \frac{2}{r_1+r_2}\right) = \frac{\mu}{r_1}\,\frac{2r_2}{r_1+r_2},
$$

and at apoapsis, exchanging the radii, $v_a^2 = (\mu/r_2)\,2r_1/(r_1+r_2)$. At both points the velocity is tangent to the circle, so velocities subtract as plain numbers:

$$
\Delta v_1 = \sqrt{\frac{\mu}{r_1}}\left(\sqrt{\frac{2r_2}{r_1+r_2}} - 1\right), \qquad
\Delta v_2 = \sqrt{\frac{\mu}{r_2}}\left(1 - \sqrt{\frac{2r_1}{r_1+r_2}}\right) .
$$

Both burns are forward. The first stretches the orbit until its far side reaches $r_2$; without the second the spacecraft would fall back to $r_1$. The journey takes half the period of the ellipse:

$$
t_t = \pi\sqrt{\frac{a_t^3}{\mu}} .
$$

To go down, the same burns are made backward in the reverse order, at the same cost.

Tangent burns are efficient because the change in energy per unit mass is $\tfrac12|\vec v+\Delta\vec v|^2 - \tfrac12v^2 = \vec v\cdot\Delta\vec v + \tfrac12\Delta v^2$. For a given size of burn it is largest when $\Delta\vec v$ is parallel to $\vec v$, and larger where the spacecraft moves faster. Among transfers with two impulses between coplanar circles the Hohmann transfer is the cheapest. With three impulses, going out beyond $r_2$ and back, one can do better if $r_2/r_1$ exceeds about $11.94$ and the intermediate point is far enough out, at the price of a much longer flight.

![Left: a Hohmann transfer from a low orbit (radius 6678 km) to geostationary radius (42164 km), to scale. The spacecraft moves anticlockwise along the thick half ellipse. A target on the outer orbit must be ahead by the angle $\alpha$ at departure. Right: the second burn when it also turns the orbital plane by 28.5 degrees. The burn is the vector that closes the triangle.](../../../figures/aerospace-engineering/spaceflight/hohmann-transfer-and-plane-change.svg)

## Plane changes

To rotate the orbital plane by an angle $\delta$ without changing the speed, the velocity must turn by $\delta$. The old and new velocities form an isosceles triangle with sides $v$, and half its base is $v\sin(\delta/2)$, so

$$
\Delta v = 2v\sin\frac{\delta}{2} .
$$

This formula holds for a burn at a point where the velocity is perpendicular to the radius, which includes every point of a circular orbit. The burn must be made where the two planes intersect. To change the inclination and nothing else, that means at a crossing of the equator.

The cost is proportional to the speed, so plane changes are cheaper far from the Earth. In low orbit they are very expensive: turning by $60^\circ$ costs $\Delta v = v$, over $7\unit{km/s}$.

If a burn must change both the speed, from $v_a$ to $v_2$, and the direction, by $\delta$, the law of cosines gives

$$
\Delta v = \sqrt{v_a^2 + v_2^2 - 2v_av_2\cos\delta} .
$$

One side of a triangle is shorter than the sum of the other two, so a combined burn costs less than turning first and accelerating afterwards.

## Rendezvous phasing

Reaching the orbit of a space station is not enough: one must arrive when the station is there. For a transfer from $r_1$ to $r_2$, the spacecraft sweeps an angle $\pi$ while a target on the outer orbit, with angular speed $\omega_2 = \sqrt{\mu/r_2^3}$, sweeps $\omega_2t_t$. They meet if at departure the target is ahead by

$$
\alpha = \pi - \omega_2t_t .
$$

If the angle is not right, the spacecraft waits. The angle between the two changes at the rate $\omega_1 - \omega_2$, so a good moment returns every $2\pi/(\omega_1-\omega_2)$, the synodic period.

If both are already on the same circular orbit, of period $T$, with the target ahead by an angle $\phi$ (in radians), the chaser enters a **phasing orbit** through the same point with a slightly different period $T_p$. After $k$ turns it is back at that point. The target reaches the point after $k$ turns less $\phi$, so we need

$$
kT_p = kT - \frac{\phi}{2\pi}T \quad\Rightarrow\quad T_p = T\left(1 - \frac{\phi}{2\pi k}\right) .
$$

The chaser needs a *shorter* period, hence a smaller orbit, hence a **backward** burn. To catch up with something ahead, one brakes. A second, equal and forward burn restores the circle.

## Worked example

**Low orbit to geostationary radius.** Take $\mu = 398\,600\unit{km^3/s^2}$, $r_1 = 6678\unit{km}$, $r_2 = 42\,164\unit{km}$, so $a_t = 24\,421\unit{km}$.

| Point | Circular speed | Speed on the ellipse | $\Delta v$ |
|---|---|---|---|
| perigee | $7.726\unit{km/s}$ | $10.152\unit{km/s}$ | $2.426\unit{km/s}$ |
| apogee | $3.075\unit{km/s}$ | $1.608\unit{km/s}$ | $1.467\unit{km/s}$ |

The total is $3.89\unit{km/s}$ and the transfer lasts $t_t = 18\,990\unit{s} = 5.28\unit{h}$. For a rendezvous the target must be ahead by $\alpha = 100.7^\circ$, and the opportunity returns every $1.61\unit{h}$.

**With a plane change.** Suppose the low orbit is inclined by $28.5^\circ$, and the final one must lie in the equator. Turning in low orbit would cost $2(7.726)\sin14.25^\circ = 3.80\unit{km/s}$, nearly as much as the whole transfer. Turning after arrival costs $1.51\unit{km/s}$. Combining the turn with the apogee burn costs $1.830\unit{km/s}$ instead of $1.467$, only $0.36\unit{km/s}$ extra, for a total of $4.26\unit{km/s}$. For this, perigee and apogee must be placed at the equator crossings.

**Phasing.** A chaser at altitude $400\unit{km}$ ($T = 92.56\unit{min}$) is $10^\circ$ behind a station. Catching up in one turn needs $T_p = 89.99\unit{min}$ and costs $146\unit{m/s}$ in total, but its perigee would be at about $148\unit{km}$, where drag is strong. With $k = 10$ turns, $T_p = 92.30\unit{min}$, the perigee is at $375\unit{km}$ and the cost drops to $14\unit{m/s}$, in $15.4\unit{h}$. Patience saves propellant.

## Checks, mistakes and connections

- **Equal radii.** For $r_2 = r_1$ both brackets of the Hohmann formulas vanish, as they must.
- **Very distant target.** For $r_2\to\infty$, $\Delta v_2\to0$ and $\Delta v_1\to(\sqrt2-1)\sqrt{\mu/r_1}$, the extra speed needed to escape: $3.20\unit{km/s}$ from the low orbit above. This is less than the $3.89\unit{km/s}$ to geostationary orbit, because a craft that escapes does not have to circularise.
- **Subtracting circular speeds.** The difference $7.726 - 3.075 = 4.65\unit{km/s}$ is not the cost. The spacecraft ends slower although both burns accelerate it, because it loses speed while climbing.
- **Pointing at the target and thrusting.** Over a sizeable fraction of an orbit this fails: a forward burn raises the orbit, lengthens the period and in the end leaves the chaser further behind. Only in the last, short approach does motion look nearly straight.
- **Adding burns as numbers.** Speeds may be subtracted only when the velocities are parallel. Otherwise use the triangle.

The impulsive model fails for electric thrusters, whose weak push lasts for days or months: the path is then a slow spiral and the total $\Delta v$ is usually larger, though less propellant may be needed because the exhaust is faster. The model also leaves out [orbital perturbations](orbital-perturbations.md), which matter during long waits. The same half ellipse, drawn around the Sun, is the starting point for [interplanetary trajectories](interplanetary-trajectories.md).
