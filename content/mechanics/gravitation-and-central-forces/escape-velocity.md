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
  - title: "Escape velocity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Escape_velocity"
    license: "CC-BY-SA-4.0"
    note: "Table of escape speeds, independence of direction, effect of the Earth's rotation, powered craft."
aliases: [velocità di fuga]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Throw a ball upwards and it comes back. Throw it faster and it rises higher before it returns. Does every throw come back, if one waits long enough? It would if gravity kept its strength all the way up, because climbing for ever would then cost unlimited energy. But gravity weakens with the square of the distance, so quickly that the climb to infinity has a *finite* price. A body launched with enough kinetic energy to pay it never returns. The **escape velocity** is the launch speed that pays the price exactly.

## Derivation

Launch a body of mass $m$, in kilograms, from a distance $R$ from the centre of a mass $M$, for instance from the surface of a planet of radius $R$, and then let it coast. Ignore air resistance, other bodies and the recoil of the planet. The [potential energy](gravitational-potential.md) at distance $r$ is $-GMm/r$, with $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$, and [mechanical energy is conserved](../work-and-energy/conservation-of-mechanical-energy.md):

$$
\tfrac12mv^2 - \frac{GMm}{r} = \tfrac12mv_0^2 - \frac{GMm}{R},
$$

where $v_0$ is the launch speed and $v$ the speed at $r$. To get arbitrarily far away, $\tfrac12mv^2$ must stay non-negative as $r \to \infty$, where the potential energy vanishes. So the right-hand side, the total energy, must be at least zero. The threshold is

$$
\tfrac12 m v_\text{esc}^2 - \frac{GMm}{R} = 0 \quad\Rightarrow\quad v_\text{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{2gR},
$$

where the last form uses the surface gravity $g = GM/R^2$.

The mass $m$ has cancelled: a molecule and a spacecraft need the same speed, though not the same energy. The direction does not appear either, because kinetic energy depends only on the speed: any launch direction works, as long as the path does not run into the planet. For this reason *escape speed* would be the better name.

**Dimensions.** $GM/R$ has $[L]^3[T]^{-2}/[L] = [L]^2[T]^{-2}$, a speed squared.

## What happens at other launch speeds

Dividing the energy equation by $\tfrac12m$ and using $v_\text{esc}^2 = 2GM/R$ gives a compact form,

$$
v^2 = v_0^2 - v_\text{esc}^2\left(1 - \frac Rr\right).
$$

**Below the threshold**, a body launched straight up stops where $v = 0$:

$$
r_\text{max} = \frac{R}{1 - (v_0/v_\text{esc})^2} .
$$

For small $v_0$ this must agree with the schoolbook result. Indeed $r_\text{max} - R \approx R\,v_0^2/v_\text{esc}^2 = v_0^2/(2g)$, the height reached in uniform gravity. As $v_0 \to v_\text{esc}$ the height grows without limit.

**Above the threshold**, some speed is left at infinity: letting $r \to \infty$,

$$
v_\infty = \sqrt{v_0^2 - v_\text{esc}^2} .
$$

**Exactly at the threshold**, $v = v_\text{esc}\sqrt{R/r}$: the body slows down for ever without stopping.

![Speed against distance for bodies launched straight up from the Earth, without air. At 8 and 10 km/s they stop, at the marked points, and fall back. At 11.19 km/s the speed tends to zero but never reaches it. At 12 km/s it tends to 4.34 km/s, the horizontal dotted line.](../../../figures/mechanics/gravitation-and-central-forces/escape-speed-curves.svg)

## Worked example: leaving the Earth

With $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$ and $R_\oplus = 6.371\times10^6\unit{m}$,

$$
v_\text{esc} = \sqrt{\frac{2\cdot3.986\times10^{14}}{6.371\times10^6}} = 1.119\times10^4\unit{m/s} = 11.19\unit{km/s}.
$$

Now compare the launches in the figure:

- At $10\unit{km/s}$, $(10/11.19)^2 = 0.799$, so $r_\text{max} = R/0.201 = 4.98\,R$, about $25\,000\unit{km}$ above the ground. The uniform-gravity formula $v_0^2/(2g)$ would have given only $5100\unit{km}$.
- At $12\unit{km/s}$ the body escapes with $v_\infty = \sqrt{12^2 - 11.19^2} = 4.34\unit{km/s}$. An excess of only $0.8\unit{km/s}$ at launch leaves more than $4\unit{km/s}$ at infinity, because it is the *squares* of the speeds that subtract.

The energy needed is $\tfrac12v_\text{esc}^2 = 6.26\times10^7\unit{J}$ for each kilogram.

## Values, and stacking two escapes

| Launched from | $v_\text{esc}$ ($\mathrm{km/s}$) |
|---|---|
| Surface of the Moon | $2.38$ |
| Surface of Mars | $5.03$ |
| Surface of the Earth | $11.19$ |
| Jupiter (at its mean radius) | $60.2$ |
| Surface of the Sun | $618$ |
| The Sun's gravity, starting at the Earth's distance | $42.1$ |

The last row uses the Sun's mass with $R$ replaced by the distance from the Sun, $1.496\times10^{11}\unit{m}$. The Earth already moves at $29.8\unit{km/s}$, so a probe sent off in the same direction needs only $42.12 - 29.78 = 12.34\unit{km/s}$ relative to the Earth, *after* it has left the Earth's gravity behind. Taking this as $v_\infty$, the launch speed from the surface is $\sqrt{11.19^2 + 12.34^2} = 16.7\unit{km/s}$, not $11.2 + 12.3$.

## Relation to orbits

The speed of a [circular orbit](circular-orbits.md) at the same distance is $v_\text{circ} = \sqrt{GM/R}$, so

$$
v_\text{esc} = \sqrt2\,v_\text{circ}.
$$

A satellite is therefore already well on its way. At $400\unit{km}$ altitude the circular speed is $7.67\unit{km/s}$ and the local escape speed $10.85\unit{km/s}$: a further $3.18\unit{km/s}$ frees it.

If the launch is not radial, the path is an ellipse for $v_0 < v_\text{esc}$, a parabola at $v_\text{esc}$ and a hyperbola above it, as shown in [orbital energy](orbital-energy.md). An ellipse that starts at the surface returns to it, which is why a single shot from the ground cannot put anything into a lasting orbit.

## Atmospheres and black holes

**Atmospheres.** Gas escapes from the thin top layer of an atmosphere, where a fast molecule can leave without hitting another. For the Earth this layer is at about $1000\unit{K}$, and the root-mean-square speed $\sqrt{3k_\text{B}T/m}$ is $5.0\unit{km/s}$ for hydrogen atoms and $0.9\unit{km/s}$ for nitrogen molecules. Both are below the escape speed, but the [distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md) has a tail: a small fraction of the hydrogen atoms is fast enough and steadily leaks away, while the fraction for nitrogen is negligible. The Moon, with its low escape speed, has almost no atmosphere; Jupiter has kept even its hydrogen.

**Black holes.** Setting $v_\text{esc}$ equal to the speed of light $c$ gives the radius $R_\text{s} = 2GM/c^2$: $2.95\unit{km}$ for the mass of the Sun, $8.9\unit{mm}$ for that of the Earth. General relativity gives the same expression for the horizon of a non-rotating black hole, but this Newtonian argument does not prove it. In the Newtonian picture light would climb out and fall back; in the relativistic one it cannot move outwards at all.

## Common mistakes

- **"A rocket must reach $11.2\unit{km/s}$ to leave the Earth."** That is the speed for a body that coasts from the surface. A rocket that keeps its engine running could leave at walking pace, at an enormous cost in fuel, and the escape speed falls with distance: at $10\,R$ it is $3.5\unit{km/s}$.
- **"Beyond a certain height gravity stops."** It never does. The body escapes because gravity's pull weakens fast enough, not because it ends.
- **Forgetting the rotation of the planet.** The formula refers to a non-rotating frame. The equator moves at $0.47\unit{km/s}$, which helps a launch towards the east.
- **Mixing up escaping and orbiting.** Staying in low orbit takes $7.9\unit{km/s}$; leaving takes $\sqrt2$ times as much.

## Connections

The result is energy conservation applied to the [gravitational potential](gravitational-potential.md), and $v_\text{esc}^2/2$ is simply the depth of the potential well. How a rocket builds up such speeds is the subject of the [rocket equation](../newtonian-dynamics/rocket-equation.md).
