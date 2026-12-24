---
id: mechanics/gravitation-and-central-forces/keplers-laws
title: Kepler's laws
summary: "Three empirical laws of planetary motion: elliptical orbits with the Sun at one focus, equal areas swept in equal times, and the period squared proportional to the semi-major axis cubed."
prerequisites: [mechanics/gravitation-and-central-forces/universal-gravitation, mechanics/angular-momentum/conservation-of-angular-momentum]
tags: [gravitation, orbits, kepler]
aliases: [leggi di Keplero]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - author: Benjamin Crowell
    title: Simple Nature
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Chapter 2, Kepler's laws: statement of the three laws, near-circular orbits and period scaling with r^(3/2) checked."
  - title: "Kepler's laws of planetary motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kepler%27s_laws_of_planetary_motion"
    license: "CC-BY-SA-4.0"
    note: "Dates of publication; semi-major axes and periods of the planets used in the table and the figure."
  - title: "Approximate Positions of the Planets"
    author: "Jet Propulsion Laboratory, Solar System Dynamics"
    url: "https://ssd.jpl.nasa.gov/planets/approx_pos.html"
    license: "public-domain"
    note: "Table 1: semi-major axes and mean longitude rates, from which the periods in the table were checked; source of the period of Saturn."
---
Before anyone knew why the planets move, Johannes Kepler found out *how*. Working from the naked-eye observations of Tycho Brahe, he gave up the ancient requirement of circular motion and extracted three regularities: the shape of an orbit, the way the speed varies along it, and the way the period grows from one planet to the next. The first two come from his work on Mars, published in 1609, and the third from 1619. Later in the century Newton showed that all three follow from the [law of universal gravitation](universal-gravitation.md). The picture to keep in mind is a planet on a slightly off-centre track, hurrying when it is near the Sun and dawdling when it is far.

## The three laws

1. **Law of ellipses.** Each planet moves on an ellipse with the Sun at one focus.
2. **Law of areas.** The line from the Sun to the planet sweeps out equal areas in equal times.
3. **Law of periods.** The square of the orbital period $T$ is proportional to the cube of the semi-major axis $a$, with the same constant for all the planets of the Sun.

An ellipse is fixed by two numbers. The **semi-major axis** $a$, a length, is half its longest diameter. The **eccentricity** $e$, a pure number with $0 \le e < 1$, says how far the focus lies from the centre: the distance is $ae$. The semi-minor axis is $b = a\sqrt{1 - e^2}$. The planet is closest to the Sun at **perihelion**, at distance $a(1 - e)$, and farthest at **aphelion**, at $a(1 + e)$. A circle is the case $e = 0$.

![Left: an orbit with $e = 0.5$, more eccentric than that of any planet. The dots are equally spaced in time, one twelfth of a period apart; the three shaded sectors are each swept in one such interval and have equal areas. Right: period against semi-major axis for the eight planets on logarithmic axes; all lie on the line $T = a^{3/2}$, with $T$ in years and $a$ in astronomical units.](../../../figures/mechanics/gravitation-and-central-forces/kepler-areas-and-periods.svg)

## Law of areas from angular momentum

The pull of the Sun points along the line to the Sun, so its [torque](../angular-momentum/torque.md) about the Sun is zero, and the [angular momentum is conserved](../angular-momentum/conservation-of-angular-momentum.md): $\vec L = m\,\vec r\times\vec v = \text{const}$, where $m$ is the planet's mass, $\vec r$ its position from the Sun and $\vec v$ its velocity. The position is always perpendicular to the fixed vector $\vec L$, so the motion stays in one plane.

In a short time $\dd t$ the planet moves by $\vec v\,\dd t$, and the line from the Sun sweeps the thin triangle with sides $\vec r$ and $\vec v\,\dd t$. Its area is half that of the parallelogram on the same sides:

$$
\dd A = \tfrac12\,|\vec r\times\vec v\,\dd t|
\quad\Rightarrow\quad
\frac{\dd A}{\dd t} = \frac{|\vec r\times\vec v|}{2} = \frac{L}{2m} = \text{const}.
$$

Nothing here used the inverse square: the second law holds for *any* [central force](central-forces.md). It is a statement about direction, not strength.

At perihelion and aphelion the velocity is perpendicular to $\vec r$, so $L = m r v$ at both, and

$$
\frac{v_\text{p}}{v_\text{a}} = \frac{r_\text{a}}{r_\text{p}} = \frac{1 + e}{1 - e}.
$$

For the Earth, with $e = 0.0167$, the ratio is $1.034$: $30.3\unit{km/s}$ in early January against $29.3\unit{km/s}$ in early July.

## Law of periods

For a circular orbit of radius $r$ around a mass $M \gg m$, gravity supplies the centripetal force: $GMm/r^2 = m(2\pi/T)^2 r$, where $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$. Solving, $T^2 = 4\pi^2r^3/(GM)$.

The ellipse takes one more ingredient. For an inverse-square force the [orbit equation](orbit-equation.md) gives a conic whose *semi-latus rectum* $p$, the distance from the focus to the curve measured at right angles to the long axis, is

$$
p = \frac{L^2}{GMm^2}, \qquad\text{and for an ellipse}\qquad p = a(1 - e^2) = \frac{b^2}{a}.
$$

That a bounded orbit is an ellipse with the attracting body at a focus is the first law. Now use the area law over a whole period. The full area $\pi ab$ is swept at the rate $L/(2m)$, so

$$
T = \frac{\pi ab}{L/(2m)} = \frac{2\pi m\,ab}{L}
\quad\Rightarrow\quad
T^2 = \frac{4\pi^2m^2a^2b^2}{L^2}.
$$

Replace $b^2 = ap$ and $L^2 = GMm^2p$. The factors $m^2$ and $p$ cancel:

$$
T^2 = \frac{4\pi^2}{GM}\,a^3 .
$$

The eccentricity has dropped out. A circle and a long thin ellipse with the same $a$ have the same period. The constant contains only the central mass, which is why it is common to all the planets. If $m$ is not negligible, $M$ is replaced by $M + m$ (see the [two-body problem](two-body-problem.md)); even for Jupiter this changes the period by only $0.05\,\%$.

**Dimensions.** $a^3/(GM)$ has $[L]^3/([L]^3[T]^{-2}) = [T]^2$.

## Worked examples

**The year.** With $a = 1.496\times 10^{11}\unit{m}$ and $M_\odot = 1.989\times 10^{30}\unit{kg}$,

$$
T = 2\pi\sqrt{\frac{a^3}{GM_\odot}} = 3.155\times 10^7\unit{s} = 365.2\ \text{days}.
$$

**Mars.** For bodies orbiting the Sun it is easier to compare with the Earth: with $T$ in years and $a$ in astronomical units ($1\unit{AU}$ is about the mean Earth–Sun distance), the law is just $T^2 = a^3$. For $a = 1.524\unit{AU}$, $T = 1.524^{3/2} = 1.881$ years, or $687$ days, as observed.

**Halley's comet.** Take $a = 17.8\unit{AU}$ and $e = 0.967$. The period is $17.8^{3/2} = 75$ years. The perihelion is at $17.8\cdot0.033 = 0.59\unit{AU}$, inside the orbit of Venus, and the aphelion at $17.8\cdot1.967 = 35.0\unit{AU}$, beyond Neptune. The ratio of the speeds there is $1.967/0.033 = 60$, so the comet spends most of its life far away and slow.

**Testing the law.** The ratio $a^3/T^2$, which should be $1$ in these units, can be checked on the measured orbits:

| Planet | $a$ (AU) | $T$ (years) | $a^3/T^2$ |
|---|---|---|---|
| Mercury | $0.3871$ | $0.2408$ | $1.000$ |
| Earth | $1.0000$ | $1.0000$ | $1.000$ |
| Jupiter | $5.203$ | $11.863$ | $1.001$ |
| Saturn | $9.537$ | $29.448$ | $1.000$ |
| Neptune | $30.07$ | $164.79$ | $1.001$ |

The periods range over a factor of almost $700$, and the ratio stays constant to about one part in a thousand.

## Limits of the laws

Kepler's laws are exact for the relative motion of two bound point masses under Newtonian gravity, with $M + m$ in the third law. Real planets also pull on one another, so their ellipses slowly turn and change shape; this is the domain of the [three-body problem](three-body-problem.md) and its generalizations. General relativity adds a small extra advance of the perihelion, noticeable for Mercury. And the third law compares bodies circling the *same* centre: the moons of Jupiter obey it among themselves, with Jupiter's mass in the constant.

## Common mistakes

- **Putting the Sun at the centre of the ellipse.** It is at a focus; nothing sits at the other focus.
- **Imagining strongly elongated planetary orbits.** For Mercury, the most eccentric planet ($e = 0.206$), $b/a = 0.979$: the orbit looks like a circle, but the Sun is visibly off-centre.
- **Reading "equal areas" as "equal distances".** Near the Sun the sector is short and wide, so the planet covers more distance in the same time.
- **Blaming the seasons on the distance from the Sun.** The Earth is at perihelion in the northern winter; seasons come from the tilt of its axis.

## Connections

The [circular orbits](circular-orbits.md) page develops the simplest case for satellites, and [orbits](orbits.md) derives and classifies the conics. The size $a$ that sets the period also sets the [orbital energy](orbital-energy.md). Used backwards, the third law weighs the Sun, planets with moons, and double stars.
