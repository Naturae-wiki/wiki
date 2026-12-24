---
id: mechanics/gravitation-and-central-forces/circular-orbits
title: "Circular orbits"
summary: "Orbital speed and period for circular orbits, with geostationary satellites."
prerequisites: [mechanics/gravitation-and-central-forces/universal-gravitation, mechanics/newtonian-dynamics/dynamics-of-circular-motion]
tags: [gravity, orbits, circular-motion]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Circular orbits\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 7.1 \"Kepler's Laws of Planetary Motion\"."
aliases: [orbite circolari]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Fire a cannonball horizontally from a very high mountain. It curves down and lands. Fire it faster and it lands farther away, partly because the ground itself curves away beneath it. At one particular speed the ground drops away exactly as fast as the ball falls, and the ball never lands: it is in orbit. This thought experiment is Newton's, and it holds the central idea of the page: **a satellite is a body that keeps falling and keeps missing.** Nothing holds it up, and nothing needs to push it along. What is required is the right sideways speed for its distance.

![Newton's cannon, with the mountain exaggerated to a fifth of the Earth's radius. Slow shots hit the ground (crosses). At the circular speed $v_\text{circ}$ the path is a circle; a little faster, it is an ellipse whose lowest point is the launch point.](../../../figures/mechanics/gravitation-and-central-forces/newtons-cannon.svg)

## Speed and period

Take a body of mass $m$ on a circle of radius $r$ around a much heavier body of mass $M$, which we treat as fixed. The radius is measured from the *centre* of $M$. Moving on a circle at constant speed $v$ requires a force $mv^2/r$ towards the centre ([dynamics of circular motion](../newtonian-dynamics/dynamics-of-circular-motion.md)). The only force present is [gravity](universal-gravitation.md), $GMm/r^2$, with $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$. Setting the two equal,

$$
\frac{GMm}{r^2} = \frac{mv^2}{r} \quad\Rightarrow\quad v = \sqrt{\frac{GM}{r}} .
$$

One turn covers the circumference $2\pi r$, so the period is

$$
T = \frac{2\pi r}{v} = 2\pi r\sqrt{\frac{r}{GM}} = 2\pi\sqrt{\frac{r^3}{GM}} .
$$

The mass $m$ has cancelled: an astronaut outside the space station needs no rope to keep pace with it. The relation $T^2 \propto r^3$ is the third of [Kepler's laws](keplers-laws.md) for circles. Higher orbits are *slower*, and they take longer for two reasons, a longer path and a lower speed.

**Dimensions.** $GM$ has $[L]^3[T]^{-2}$, so $GM/r$ is a speed squared and $r^3/(GM)$ a time squared.

**Check against the falling picture.** Just above the surface of a planet of radius $R$, a body falls $\tfrac12gt^2$ in a short time $t$, where $g = GM/R^2$. Meanwhile it moves sideways by $vt$, and over that distance the ground curves away from the horizontal by about $(vt)^2/(2R)$. The two drops are equal when $v^2 = gR = GM/R$, the same speed as before. For the Earth, in one second, the body moves $7.9\unit{km}$ sideways and falls $4.9\unit{m}$.

## From low orbit to the Moon

For the Earth, $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$ and $R_\oplus = 6.371\times10^6\unit{m}$.

| Orbit | $r$ ($10^6\unit{m}$) | $v$ ($\mathrm{km/s}$) | $T$ |
|---|---|---|---|
| Grazing the surface (no air) | $6.371$ | $7.91$ | $84.3\unit{min}$ |
| Altitude $400\unit{km}$ (space station) | $6.771$ | $7.67$ | $92.4\unit{min}$ |
| Geostationary | $42.16$ | $3.07$ | $23.93\unit{h}$ |
| Moon | $384.4$ | $1.02$ | $27.5\unit{d}$ |

The last row is slightly more than the measured $27.3$ days. The Moon is not negligible: with $M$ replaced by $M + m$, as the [two-body problem](two-body-problem.md) requires, the period comes down to $27.3$ days.

![Speed and period of circular orbits around the Earth as functions of altitude: lower orbits are faster, and the period equals one sidereal day at the geostationary altitude.](../../../figures/mechanics/gravitation-and-central-forces/circular-orbit-speed.svg)

The shortest possible period depends only on the density of the planet. For $r = R$ and $M = \tfrac43\pi R^3\rho$,

$$
T = 2\pi\sqrt{\frac{R^3}{GM}} = \sqrt{\frac{3\pi}{G\rho}} ,
$$

and the Earth's mean density, $5513\unit{kg/m^3}$, gives $84.3\unit{min}$ again. A pebble of the same density would have the same grazing period.

## Worked example: the geostationary orbit

A satellite that turns with the Earth hangs over a fixed point of the equator, so a dish on the ground can point at it without moving. Its period must equal one rotation of the Earth relative to the stars, the *sidereal day* of $86\,164\unit{s}$; the solar day of $86\,400\unit{s}$ is longer because the Earth also travels around the Sun. Solving the period formula for $r$,

$$
r = \left(\frac{GM_\oplus T^2}{4\pi^2}\right)^{1/3} = \left(\frac{3.986\times10^{14}\cdot(86\,164)^2}{4\pi^2}\right)^{1/3} = 4.216\times10^7\unit{m}.
$$

This is $35\,790\unit{km}$ above the surface. The speed there is $2\pi r/T = 3.07\unit{km/s}$. There is only one such radius, and the orbit must lie in the plane of the equator: every orbit has the Earth's centre in its plane, so a satellite with this period on a tilted orbit would swing north and south each day.

## Energy, and the paradox of drag

From $v^2 = GM/r$, and with the [potential energy](gravitational-potential.md) $U = -GMm/r$,

$$
K = \tfrac12 mv^2 = \frac{GMm}{2r}, \qquad E = K + U = -\frac{GMm}{2r} = -K .
$$

The total energy is negative, which means that the satellite is bound. To move to a larger circle one must *add* energy, although the satellite ends up slower: the gain in $U$ is twice the loss in $K$.

The reverse happens to a low satellite rubbing against the thin upper atmosphere. Drag takes energy away, so $E$ becomes more negative, $r$ shrinks, and $K = -E$ *grows*. **Drag makes the satellite speed up.** There is no contradiction with Newton's laws: as the satellite spirals inwards, gravity has a small component along its velocity, and this is twice as large as the drag. For a station of $420$ tonnes at $400\unit{km}$, sinking by $2\unit{km}$ means losing $3.7\times10^9\unit{J}$, while the speed rises by $1.1\unit{m/s}$ and each turn becomes $2.5\unit{s}$ shorter.

## Weighing celestial bodies

Turned around, the period formula gives the mass of the central body from quantities one can observe:

$$
M = \frac{4\pi^2r^3}{GT^2}.
$$

With $r = 3.844\times10^8\unit{m}$ and $T = 27.32\unit{d} = 2.360\times10^6\unit{s}$, the Moon gives $6.03\times10^{24}\unit{kg}$. This is really the mass of Earth *plus* Moon; subtracting the Moon's $0.07\times10^{24}\unit{kg}$ leaves $5.96\times10^{24}\unit{kg}$, within $0.3\,\%$ of the accepted $5.97\times10^{24}\unit{kg}$. The same method weighs the Sun with its planets and, extended to ellipses, the black hole at the centre of the Milky Way with the stars that circle it. The mass of the *satellite* cannot be found this way when it is small, because it cancels.

## Common mistakes and limits

- **"There is no gravity in orbit."** At $400\unit{km}$ gravity is $8.7\unit{m/s^2}$, $89\,\%$ of the surface value. Astronauts float because they and the station fall together.
- **Using the altitude for $r$.** The radius is altitude plus the Earth's radius.
- **Adding an outward force.** In the frame of the stars only gravity acts. The satellite is not in equilibrium; it is accelerating towards the Earth.
- **Assuming the right speed is enough.** The velocity must also be perpendicular to the radius. With the same speed in another direction the orbit is an ellipse.

Real orbits are only approximately circular: the flattening of the Earth, the Moon, the Sun and the atmosphere all disturb them.

## Connections

The circle is the simplest solution of the inverse-square problem; the general [orbits](orbits.md) are conics. Circular motion is also the minimum of the [effective potential](effective-potential.md), which shows that it is stable against small kicks. Multiplying the circular speed by $\sqrt2$ gives the [escape velocity](escape-velocity.md), and moving between two circles is treated under [orbital energy](orbital-energy.md).
