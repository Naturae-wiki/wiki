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
aliases: [attrito statico, attrito radente statico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Static friction** is the contact force, parallel to the surface, that prevents two surfaces at rest relative to each other from starting to slide. It is why you can walk, why a car can accelerate, and why a ladder can lean against a wall.

## A force with a maximum

Like the [normal force](normal-force.md), static friction is a constraint force: it takes whatever value and direction is needed to prevent sliding, but only up to a maximum. Experimentally (Amontons–Coulomb laws), for dry surfaces

$$
f_s \le \mu_s N
$$

where $\mu_s$ is the dimensionless **coefficient of static friction**, which depends on the two materials and on the state of the surfaces but, to a good approximation, not on the area of contact.

Pushing a heavy box with an increasing force $F$: the friction grows to match, $f_s = F$, and the box stays still. When $F$ exceeds $\mu_s N$ the box starts moving and [kinetic friction](kinetic-friction.md) takes over.

![The friction force as a function of the applied force: static friction grows to match it up to $\mu_s N$, then the body slips and friction drops to the roughly constant kinetic value $\mu_k N$.](../../../figures/mechanics/newtonian-dynamics/friction-vs-applied-force.svg)

## Typical values

| Surfaces | $\mu_s$ |
|---|---|
| rubber on dry concrete | about $1.0$ |
| wood on wood | $0.3$ – $0.5$ |
| steel on steel (dry) | about $0.7$ |
| steel on ice | about $0.03$ |

These are indicative: friction coefficients vary a lot with surface condition.

## Angle of repose

A block on an incline whose angle is slowly increased starts to slide when the component of its weight along the incline equals the maximum friction: $mg\sin\theta = \mu_s\,mg\cos\theta$, so

$$
\tan\theta_\text{max} = \mu_s
$$

This gives a simple way to measure $\mu_s$, and sets the steepest stable slope of a pile of sand or gravel.

## Direction

Static friction points in whatever direction opposes the **tendency** to slide. It need not oppose the motion of the body: when you walk, the ground pushes your shoe **forward**; when a car accelerates, static friction on the driven wheels points forward. It is the external force that accelerates the car.

## Microscopic picture

Real surfaces touch only at a small fraction of their apparent area, at microscopic asperities. The real contact area grows in proportion to the load, which explains why friction is proportional to $N$ and independent of apparent area. Adhesion (chemical bonding) at the contacts is a large part of the force, which is why very clean flat metal surfaces can stick strongly.
