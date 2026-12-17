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
A satellite moves in a circular orbit when gravity provides exactly the centripetal force needed for circular motion at its speed.

## Orbital speed and period

For a body of mass $m$ orbiting a much larger mass $M$ at radius $r$, [universal gravitation](universal-gravitation.md) and the condition for [circular motion](../newtonian-dynamics/dynamics-of-circular-motion.md) give

$$
\frac{GMm}{r^2} = \frac{mv^2}{r} \quad\Rightarrow\quad v = \sqrt{\frac{GM}{r}}, \qquad T = \frac{2\pi r}{v} = 2\pi\sqrt{\frac{r^3}{GM}}
$$

The mass of the satellite cancels. The relation $T^2 \propto r^3$ is Kepler's third law for circular orbits.

![Speed and period of circular orbits around the Earth as functions of altitude: lower orbits are faster, and the period equals one sidereal day at the geostationary radius.](../../../figures/mechanics/gravitation-and-central-forces/circular-orbit-speed.svg)

## Low orbit

Just above the atmosphere, $r \approx R_\oplus$:

$$
v = \sqrt{gR_\oplus} \approx 7.9\unit{km/s}, \qquad T \approx 84\unit{min}
$$

The International Space Station, at about $400\unit{km}$, circles the Earth in about $92\unit{min}$.

## Geostationary orbit

A satellite above the equator whose period equals one sidereal day ($86164\unit{s}$) stays above the same point of the ground. Solving for $r$,

$$
r = \left(\frac{GM_\oplus T^2}{4\pi^2}\right)^{1/3} \approx 4.22\times10^7\unit{m}
$$

about $35\,800\unit{km}$ above the surface, with $v \approx 3.07\unit{km/s}$. Communications and weather satellites use it.

## Energy

$$
K = \tfrac12 mv^2 = \frac{GMm}{2r}, \qquad U = -\frac{GMm}{r}, \qquad E = K + U = -\frac{GMm}{2r} = -K
$$

The total energy is negative (the orbit is bound). Counter-intuitively, a satellite that loses energy to atmospheric drag moves to a **lower** orbit and **speeds up**: $E$ decreases, so $r$ decreases and $K = -E$ increases.

## Weighing celestial bodies

Measuring $r$ and $T$ of a satellite gives the mass of the central body: $M = 4\pi^2 r^3/(GT^2)$. **Example.** The Moon ($r = 3.84\times10^8\unit{m}$, $T = 27.3\unit{d}$) gives $M_\oplus \approx 6.0\times10^{24}\unit{kg}$. The same method weighs the Sun with the planets, and the black hole at the centre of the Milky Way with stars orbiting it.
