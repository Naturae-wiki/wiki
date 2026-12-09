---
id: mechanics/gravitation-and-central-forces/escape-velocity
title: "Escape velocity"
summary: "The minimum speed needed to escape a body's gravity, from energy conservation."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-potential]
tags: [gravity, energy]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Gravitational energy in general\"."
aliases: [velocità di fuga]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **escape velocity** is the minimum launch speed for a body to move away from a planet or star forever, ignoring air resistance and other bodies.

## Derivation

A body of mass $m$ launched from distance $R$ from the centre of a mass $M$ escapes if it can reach infinity with non-negative kinetic energy. With the [gravitational potential energy](gravitational-potential.md) $-GMm/r$, energy conservation at the threshold reads

$$
\tfrac12 m v_\text{esc}^2 - \frac{GMm}{R} = 0 \quad\Rightarrow\quad v_\text{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{2gR}
$$

with $g = GM/R^2$ the surface gravity. It does not depend on the mass of the body or, surprisingly, on the direction of launch (as long as the path does not hit the planet).

## Values

| Body | $v_\text{esc}$ |
|---|---|
| Moon | $2.4\unit{km/s}$ |
| Earth | $11.2\unit{km/s}$ |
| Jupiter | $59.5\unit{km/s}$ |
| Sun (from its surface) | $618\unit{km/s}$ |
| escape from the Solar System at the Earth's orbit | $42.1\unit{km/s}$ |

**Check.** For the Earth, $\sqrt{2\cdot9.81\cdot6.37\times10^6} \approx 1.12\times10^4\unit{m/s}$.

## Relation to orbital speed

The speed of a [circular orbit](circular-orbits.md) at radius $R$ is $\sqrt{GM/R}$, so

$$
v_\text{esc} = \sqrt2\,v_\text{circ}
$$

A body moving at $v_\text{esc}$ follows a parabola; faster bodies follow hyperbolas; slower ones ellipses ([orbital energy](orbital-energy.md)).

## Atmospheres

A gas molecule escapes if its thermal speed is a sizeable fraction of $v_\text{esc}$. The root-mean-square speed of hydrogen at $300\unit{K}$ is about $1.9\unit{km/s}$, of nitrogen $0.5\unit{km/s}$. Over billions of years the faster molecules in the tail of the speed distribution leak away: the Moon, with low $v_\text{esc}$, has lost any atmosphere; the Earth has lost most of its hydrogen and helium but kept nitrogen and oxygen; Jupiter keeps everything.

## Black holes

If $2GM/R$ reached $c^2$, not even light could escape. In Newtonian terms this suggests the radius $R_\text{s} = 2GM/c^2$; general relativity gives the same expression for the Schwarzschild radius of a black hole: about $3\unit{km}$ for one solar mass.
