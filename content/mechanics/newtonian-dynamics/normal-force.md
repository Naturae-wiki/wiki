---
id: mechanics/newtonian-dynamics/normal-force
title: "Normal force"
summary: "The contact force perpendicular to a surface, fixed by the constraint rather than by a force law."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, contact-forces, constraints]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Normal forces\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Forces between solids\"."
aliases: [reazione vincolare, forza normale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a body presses on a surface, the surface pushes back perpendicular to itself. This contact force is the **normal force** $\vec N$ ("normal" means perpendicular).

## A force set by a constraint

There is no formula like $N = mg$ for the normal force. It takes whatever value is needed to stop the body from moving into the surface: it is a **constraint force**. Microscopically, the surface deforms very slightly and the atoms push back, like a stiff spring; the deformation adjusts itself until the force is right.

Consequences:

- $N$ is found from Newton's second law along the direction perpendicular to the surface, after the other forces are known.
- $N$ can only push, never pull: $N \ge 0$. If the equations give $N < 0$, the body loses contact.

## Examples

- **Book on a table:** $N - mg = 0$, so $N = mg$.
- **Book on a table, pressed down by a hand with force $F$:** $N = mg + F$.
- **Block on an [inclined plane](inclined-plane.md) of angle $\theta$:** perpendicular to the plane, $N = mg\cos\theta$.
- **Elevator accelerating upward with $a$:** $N = m(g + a)$, the [apparent weight](weight.md).
- **Car over the top of a hill of radius $r$ at speed $v$:** the net force must point down to the centre, $mg - N = mv^2/r$, so $N = m(g - v^2/r)$. Above $v = \sqrt{gr}$ the formula gives $N < 0$: the car leaves the road.

![The normal force on a block depends on the situation: on a level surface it balances the weight, on an incline it balances only the perpendicular component $mg\cos\theta$.](../../../figures/mechanics/newtonian-dynamics/normal-force-cases.svg)

## Normal force and friction

The normal force sets the scale of friction between dry surfaces: the maximum [static friction](static-friction.md) and the [kinetic friction](kinetic-friction.md) are both proportional to $N$. Pressing two surfaces harder together increases friction.

## Not a reaction to weight

The weight of a book and the normal force on it are equal and opposite when the book is at rest, but they are **not** a third-law pair: they are different types of force (gravitational and contact) exerted by different bodies (the Earth and the table). The third-law partner of the normal force on the book is the force of the book on the table; the partner of the book's weight is the gravitational pull of the book on the Earth.
