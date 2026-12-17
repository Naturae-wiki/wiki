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
aliases: [energia orbitale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For an inverse-square force the total energy of an orbit fixes its size, and together with the angular momentum it fixes its shape.

## Energy and eccentricity

For a body of mass $m$ orbiting a mass $M$ (or with $m$ replaced by the [reduced mass](reduced-mass.md)), with angular momentum $L$ and energy $E$, the orbit is a conic with eccentricity

$$
e = \sqrt{1 + \frac{2EL^2}{G^2M^2m^3}}
$$

| $E$ | $e$ | orbit |
|---|---|---|
| $E = E_\text{min} = -G^2M^2m^3/(2L^2)$ | $0$ | circle |
| $E_\text{min} < E < 0$ | $0 < e < 1$ | ellipse (bound) |
| $E = 0$ | $1$ | parabola |
| $E > 0$ | $e > 1$ | hyperbola (unbound) |

## Energy and semimajor axis

For an elliptic orbit with semimajor axis $a$,

$$
E = -\frac{GMm}{2a}
$$

independent of the eccentricity: all orbits with the same $a$ have the same energy and, by Kepler's third law, the same period.

**Proof.** At perihelion and aphelion, $r_p = a(1 - e)$ and $r_a = a(1 + e)$, $\dot r = 0$, and $E = L^2/(2mr^2) - GMm/r$ at both. These two equations for the same $E$ have $r_p$, $r_a$ as roots of $Er^2 + GMmr - L^2/(2m) = 0$; the sum of the roots is $-GMm/E = r_p + r_a = 2a$.

## Vis-viva equation

Writing $E = \frac12 mv^2 - GMm/r = -GMm/(2a)$ gives the speed at any point of the orbit:

$$
v^2 = GM\left(\frac2r - \frac1a\right)
$$

For a circle ($r = a$) it gives $v^2 = GM/r$; for $a \to \infty$ (parabola) it gives the [escape velocity](escape-velocity.md).

![Orbits with the same perihelion and increasing energy: circle, ellipse, parabola and hyperbola.](../../../figures/mechanics/gravitation-and-central-forces/conic-orbits.svg)

## Transfer orbits

To move a spacecraft from a circular orbit of radius $r_1$ to one of radius $r_2$, the most economical two-burn manoeuvre (the **Hohmann transfer**) uses an ellipse with $2a = r_1 + r_2$. From the vis-viva equation, the first burn raises the speed from $\sqrt{GM/r_1}$ to $\sqrt{GM(2/r_1 - 2/(r_1 + r_2))}$.

**Example.** From low Earth orbit ($r_1 = 6.67\times10^6\unit{m}$) to geostationary orbit ($r_2 = 4.22\times10^7\unit{m}$): the first burn adds about $2.4\unit{km/s}$, the second, at apogee, about $1.5\unit{km/s}$.
