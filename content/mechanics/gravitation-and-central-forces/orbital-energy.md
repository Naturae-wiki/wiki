---
id: mechanics/gravitation-and-central-forces/orbital-energy
title: "Orbital energy"
summary: "Energy and eccentricity of elliptic, parabolic and hyperbolic orbits, with the vis-viva equation."
prerequisites: [mechanics/gravitation-and-central-forces/orbits]
tags: [gravity, orbits, energy]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 7.1 \"Kepler's Laws of Planetary Motion\"."
  - title: "Hohmann transfer orbit"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hohmann_transfer_orbit"
    license: "CC-BY-SA-4.0"
    note: "Speeds and burns of the low-orbit to geostationary transfer, transfer time, threshold 11.94 for three-burn transfers."
aliases: [energia orbitale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two satellites pass the same point at the same speed, one heading along the horizon and the other steeply upwards. Their paths look nothing alike: one is nearly a circle, the other a thin oval. Yet they return to that point after exactly the same time. What they share is their energy, and for an inverse-square force **the energy alone fixes the size of an orbit, and with it the period**. The angular momentum only decides how round or how thin the orbit is. This makes energy the natural currency of space travel, where changing orbit means paying or saving a definite amount.

## Energy and eccentricity

A body of mass $m$, in kilograms, moves around a mass $M \gg m$. Its energy $E$, in joules, taken as zero at rest at infinity, and its angular momentum $L$, in $\mathrm{kg\,m^2/s}$, are constant. By the [orbit equation](orbit-equation.md) the path is a conic,

$$
r = \frac{p}{1 + e\cos\theta}, \qquad p = \frac{L^2}{GMm^2},
$$

where $e$ is the eccentricity. To connect $e$ with $E$, evaluate the energy at the point of closest approach, $r = p/(1 + e)$. There the radial velocity vanishes and the kinetic energy is $L^2/(2mr^2)$, so

$$
E = \frac{L^2(1 + e)^2}{2mp^2} - \frac{GMm(1 + e)}{p} .
$$

Replace $L^2$ by $GMm^2p$ in the first term and collect:

$$
E = \frac{GMm}{2p}\left[(1 + e)^2 - 2(1 + e)\right] = \frac{GMm}{2p}\,(e^2 - 1) .
$$

Solving for $e$, with $p$ written out again,

$$
e = \sqrt{1 + \frac{2EL^2}{G^2M^2m^3}} .
$$

The sign of $E$ decides everything about the type of orbit:

| $E$ | $e$ | Orbit |
|---|---|---|
| $-G^2M^2m^3/(2L^2)$, the lowest for this $L$ | $0$ | circle |
| between that value and $0$ | $0 < e < 1$ | ellipse (bound) |
| $0$ | $1$ | parabola |
| positive | $e > 1$ | hyperbola (unbound) |

![Orbits with the same perihelion and increasing energy: circle, ellipse, parabola and hyperbola.](../../../figures/mechanics/gravitation-and-central-forces/conic-orbits.svg)

If $M$ is not much larger than $m$, replace $m$ by the [reduced mass](reduced-mass.md) and $M$ by the total mass; the product $GMm$ then keeps its value.

## Energy and semi-major axis

For an ellipse, the closest and farthest distances are $p/(1 + e)$ and $p/(1 - e)$. The semi-major axis is half their sum, $a = p/(1 - e^2)$. Insert this in $E = -GMm(1 - e^2)/(2p)$:

$$
E = -\frac{GMm}{2a} .
$$

The eccentricity has gone. All orbits with the same $a$, round or thin, have the same energy, and by the third of [Kepler's laws](keplers-laws.md) the same period $T = 2\pi\sqrt{a^3/(GM)}$. The minus sign expresses that the body is bound: $GMm/(2a)$ is the energy one must supply to set it free. A larger orbit has *more* energy, because its $E$ is closer to zero.

**Dimensions.** $GMm/a$ is a force times a distance squared, divided by a distance: an energy.

## The vis-viva equation

The energy at any point is kinetic plus potential. Setting $\tfrac12mv^2 - GMm/r = -GMm/(2a)$ and solving for the speed gives the **vis-viva equation**,

$$
v^2 = GM\left(\frac2r - \frac1a\right) .
$$

It gives the speed $v$ at distance $r$ without any reference to direction or time. Its limits are familiar results. On a circle, $r = a$ and $v^2 = GM/r$, the [circular speed](circular-orbits.md). For $a \to \infty$ the ellipse opens into a parabola and $v^2 = 2GM/r$, the square of the [escape velocity](escape-velocity.md). For a hyperbola the formula holds with $a$ negative.

**Example.** A comet crosses the Earth's orbit, at $r = 1.496\times10^{11}\unit{m}$ from the Sun, at $40.0\unit{km/s}$. With $GM_\odot = 1.327\times10^{20}\unit{m^3/s^2}$,

$$
\frac ra = 2 - \frac{rv^2}{GM_\odot} = 2 - 1.804 = 0.196 .
$$

So $a = r/0.196 = 5.1$ astronomical units, and the period is $5.1^{3/2} \approx 11.5$ years. One speed at one known distance is enough, whatever the direction of motion. The result is also delicate: only $2.1\unit{km/s}$ more and the comet would escape from the Sun.

## Worked example: a transfer between two circles

A spacecraft is to go from a low circular orbit, $r_1 = 6.67\times10^6\unit{m}$, to the geostationary one, $r_2 = 4.22\times10^7\unit{m}$. The **Hohmann transfer** uses half an ellipse that touches both circles, so its long axis is $2a = r_1 + r_2$ and $a = 2.4435\times10^7\unit{m}$. The engine fires twice, briefly, along the direction of motion: once to leave the inner circle and once to join the outer one. With $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$, the speeds are

| Point | Circular orbit | Transfer ellipse | Change needed |
|---|---|---|---|
| $r_1$ (burn 1) | $7.73\unit{km/s}$ | $10.16\unit{km/s}$ | $+2.43\unit{km/s}$ |
| $r_2$ (burn 2) | $3.07\unit{km/s}$ | $1.61\unit{km/s}$ | $+1.47\unit{km/s}$ |

The total is $3.90\unit{km/s}$, and the trip takes half a period of the ellipse, $\pi\sqrt{a^3/(GM_\oplus)} = 5.28\unit{h}$.

![Left: the Hohmann transfer from a low orbit to the geostationary one, to scale. Right: speed against distance. Burn 1 lifts the craft from the circular-orbit curve (dashed) to the transfer curve (solid); it slows down as it climbs, and burn 2 lifts it back to the circular curve.](../../../figures/mechanics/gravitation-and-central-forces/hohmann-transfer.svg)

**Check with energies.** Per kilogram, $-GM_\oplus/(2a)$ is $-29.88$, $-8.16$ and $-4.72\unit{MJ/kg}$ for the inner circle, the ellipse and the outer circle. The first burn must therefore add $21.72\unit{MJ/kg}$, and indeed $\tfrac12(10.159^2 - 7.730^2) = 21.72$. The second adds $3.43\unit{MJ/kg}$, equal to $\tfrac12(3.073^2 - 1.606^2)$.

Two surprises are hidden here. Both burns speed the craft up, yet it ends up at less than half the initial speed: the climb takes more than the engine gives. And $3.90\unit{km/s}$ is more than the $3.20\unit{km/s}$ that would let it leave the Earth altogether from the low orbit, because staying at $r_2$ requires a second burn.

## Why the first burn is worth more

The first burn changes the speed by $1.7$ times as much as the second, but adds $6.3$ times the energy. For a change $\Delta v$ along the motion,

$$
\Delta\left(\tfrac12v^2\right) = v\,\Delta v + \tfrac12(\Delta v)^2 ,
$$

which grows with the speed $v$ that the craft already has. The same amount of propellant buys more orbital energy where the craft is fast, that is, deep in the gravitational well. This is known as the *Oberth effect*. It breaks no conservation law: the balance is made up by the exhaust gas, which is left with less energy.

## Common mistakes and limits

- **"Higher energy means faster."** On circular orbits it is the opposite: the higher orbit is slower, and the kinetic energy is $-E$.
- **Using $a$ measured from the surface.** All distances are from the centre of the attracting body.
- **Reading $E = -GMm/(2a)$ as valid for any force.** It relies on the inverse square. For other forces the energy and the size are related differently and depend on $L$ too.
- **Assuming that Hohmann is always best.** It is the cheapest way with two burns between circles in the same plane. When the outer radius is more than about $12$ times the inner one, a route with three burns can cost less, and it takes longer.
- **Forgetting what was left out.** Tilting the orbital plane costs extra, real burns take time, and drag and third bodies change the energy slowly.

## Connections

The page combines [orbits](orbits.md) with energy conservation, and the lowest energy for a given $L$ is the minimum of the [effective potential](effective-potential.md). How much propellant a given $\Delta v$ requires is answered by the [rocket equation](../newtonian-dynamics/rocket-equation.md). Positive energies lead to scattering, as in [Rutherford's experiment](rutherford-scattering.md), where the force is repulsive.
