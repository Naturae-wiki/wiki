---
id: mechanics/newtonian-dynamics/static-friction
title: "Static friction"
summary: "The contact force that prevents sliding, up to a maximum mu_s N, and the angle of repose."
prerequisites: [mechanics/newtonian-dynamics/normal-force]
tags: [dynamics, friction, contact-forces]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Static and kinetic friction\": microscopic model and the laws of friction."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.4 \"Inclined Planes\": coefficients of static friction."
  - title: "Friction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Friction"
    license: "CC-BY-SA-4.0"
    note: "Laws of dry friction, coefficients of static friction, real contact area."
aliases: [attrito statico, attrito radente statico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Lean gently on a heavy wardrobe and nothing happens. Lean harder and still nothing happens, until at some point it jerks loose. While it stood still the floor was pushing back exactly as hard as you were, and then it ran out of grip. **Static friction** is this force: it acts along the contact between two surfaces that are not sliding over each other, and it prevents them from starting to slide. The picture to keep in mind is a silent opponent that matches you force for force, up to a limit. It is what lets you walk, lets a car speed up and turn, and lets a ladder lean against a wall.

## A force with a maximum

Like the [normal force](normal-force.md), static friction is a constraint force: it takes whatever value and direction keeps the surfaces from sliding. Unlike the normal force, it has a ceiling set by how hard the surfaces are pressed together. For dry surfaces, experiment gives

$$
f_s \le \mu_s N ,
$$

where $f_s$ is the magnitude of the friction force and $N$ that of the normal force, both in newtons, and $\mu_s$ is the **coefficient of static friction**, a pure number that depends on the pair of materials and the state of their surfaces. To a good approximation it does not depend on the area of contact.

The law is an inequality, so it has to be used in two steps.

1. Assume the body does not slide, and find the friction $f_s$ that [Newton's second law](newtons-laws.md) then requires.
2. Compare it with $\mu_s N$. If it is smaller or equal, the assumption holds and $f_s$ is the value found, *not* $\mu_s N$. If it is larger, the body slides and [kinetic friction](kinetic-friction.md) takes over.

![The friction force as a function of the applied force: static friction grows to match it up to $\mu_s N$, then the body slips and friction drops to the roughly constant kinetic value $\mu_k N$.](../../../figures/mechanics/newtonian-dynamics/friction-vs-applied-force.svg)

Some indicative values, for dry surfaces:

| Surfaces | $\mu_s$ |
|---|---|
| rubber on concrete | about $1.0$ |
| steel on steel | $0.7$ – $0.8$ |
| wood on wood | $0.25$ – $0.6$ |
| PTFE on PTFE | about $0.04$ |
| steel on ice | about $0.03$ |

They change a lot with roughness, dirt, moisture and oil, so a table gives only the order of magnitude.

## Angle of repose and friction cone

Place a block of mass $m$ on a board and tilt it slowly to an angle $\theta$. Perpendicular to the board, $N = mg\cos\theta$. Along it, equilibrium requires $f_s = mg\sin\theta$. The block stays as long as

$$
mg\sin\theta \le \mu_s\,mg\cos\theta \quad\Longleftrightarrow\quad \tan\theta \le \mu_s .
$$

The largest angle, given by $\tan\theta_\text{max} = \mu_s$, is the **angle of repose**. The mass and $g$ cancel, so tilting a board and measuring one angle is a simple way to find $\mu_s$. The same condition applied to grains on grains explains why a heap of dry sand cannot be steeper than a certain slope.

There is a geometrical way to say this. Friction and normal force together make up the total contact force. Its angle $\varphi$ from the normal satisfies $\tan\varphi = f_s/N \le \mu_s$, so its direction always lies inside a cone around the normal with half-angle $\arctan\mu_s$, the **friction cone**. A body at rest under its weight alone needs a vertical contact force, and it stays put exactly when the vertical is inside the cone.

![The friction cone for $\mu_s = 0.5$ on slopes of 15°, 26.6° and 35°. The cone turns with the surface. While the vertical push needed to balance the weight lies inside it, the block rests; at 26.6° it lies on the edge; at 35° (dashed arrow) the surface cannot supply it and the block slides.](../../../figures/mechanics/newtonian-dynamics/friction-cone.svg)

## Worked example: pushing or pulling a box

A $40\unit{kg}$ box stands on a level floor with $\mu_s = 0.50$. Its weight is $392\unit{N}$, so with a horizontal push $N = 392\unit{N}$ and the maximum friction is $196\unit{N}$.

- **Push horizontally with $150\unit{N}$.** The box stays, and the friction is $150\unit{N}$, not $196\unit{N}$.
- **Push horizontally with $200\unit{N}$.** More than the floor can hold: the box slides.

Now pull with a rope at an angle $\alpha$ above the horizontal, with force $T$. The rope also lifts, so $N = mg - T\sin\alpha$. At the point of slipping, $T\cos\alpha = \mu_s(mg - T\sin\alpha)$, which gives

$$
T = \frac{\mu_s mg}{\cos\alpha + \mu_s\sin\alpha} .
$$

The best angle makes the denominator largest. Its derivative $-\sin\alpha + \mu_s\cos\alpha$ vanishes when $\tan\alpha = \mu_s$, where the denominator equals $\sqrt{1 + \mu_s^2}$. Here $\alpha = 26.6^\circ$ and $T = 196.2/\sqrt{1.25} = 175\unit{N}$, less than the $196\unit{N}$ of a horizontal pull. The best pulling angle equals the angle of repose.

Pushing *down* at an angle $\alpha$ below the horizontal changes the sign of the sine: $T = \mu_s mg/(\cos\alpha - \mu_s\sin\alpha)$. At $30^\circ$ this is $318\unit{N}$, and when $\tan\alpha = 1/\mu_s$, at $63.4^\circ$, it becomes infinite. Beyond that angle no push, however strong, moves the box, because pushing harder increases the grip at least as fast as the thrust.

## Which way it points

Static friction opposes the sliding that would happen without it. It does not have to oppose the motion of the body.

- **Walking.** Your foot pushes backwards on the ground and would slip backwards on ice. Friction on the shoe points forwards, and it is the external force that accelerates you.
- **A car speeding up.** The driven wheels would spin backwards at the contact, so the road pushes them forwards.
- **A crate on a truck.** When the truck accelerates, friction carries the crate along, $f_s = ma$. With $N = mg$ this works up to $a_\text{max} = \mu_s g$, or $4.9\unit{m/s^2}$ for $\mu_s = 0.50$; beyond that the crate is left behind.

To find the direction, imagine the surfaces suddenly frictionless and ask which way the body would slide over the other surface. Friction points the opposite way.

## Why it is proportional to the load

Even polished surfaces are rough on a small scale and touch only at the tips of their bumps, over a tiny fraction of the apparent area. At these spots the pressure is so high that they flatten until they can carry the load, so the *real* contact area grows in proportion to $N$. The spots stick together, and the force needed to shear them is proportional to the real area, hence to $N$. The apparent area drops out: the same block lying on a smaller face has fewer square centimetres of base but the same real contact.

This also shows where the law fails. Soft materials such as tyre rubber, sticky tapes, and very clean metal surfaces that weld to each other do not follow a strict proportionality, and adhesive surfaces can hold even with $N = 0$.

## Common mistakes

- **Writing $f_s = \mu_s N$ always.** That is the maximum, reached only at the point of slipping.
- **"Friction always opposes motion."** It opposes relative sliding; it often drives the motion.
- **Taking $N = mg$.** The example shows how a slanted force changes $N$, and with it the grip.
- **Thinking $\mu_s$ must be less than 1.** Nothing forbids larger values; some tyres and clean metals exceed it.

Two checks: $\mu_s$ is a ratio of forces, so $\tan\theta_\text{max} = \mu_s$ is dimensionally sound; and for $\mu_s \to 0$ the angle of repose goes to zero, since nothing rests on a frictionless slope.

## Connections

This page builds on the [normal force](normal-force.md). Once sliding starts, [kinetic friction](kinetic-friction.md) replaces static friction. The [inclined plane](inclined-plane.md) uses both. Static friction provides the centripetal force for a car on a flat bend in the [dynamics of circular motion](dynamics-of-circular-motion.md), makes [rolling](../rigid-body/rolling-motion.md) without slipping possible, and holds up ladders in [static equilibrium](../angular-momentum/static-equilibrium.md).
