---
id: mechanics/newtonian-dynamics/free-body-diagrams
title: "Free-body diagrams"
summary: "How to isolate a body, list the forces on it and turn Newton's second law into equations."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, problem-solving]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 4.1 \"Force\": free-body diagrams."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Analysis of Forces\": listing forces by type, object and partner."
aliases: [diagramma di corpo libero, diagramma delle forze]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A sledge, a rope, a snowy hill, a child, the Earth: a real situation contains many objects, all pushing and pulling on one another. Newton's second law speaks about *one* body and the forces on *it*. A **free-body diagram** makes the selection. Imagine cutting the chosen body out of the picture with scissors. Wherever the cut passes through a contact, a rope or a surface, replace what was there by the force it exerted. What remains is one body floating alone, with arrows on it: everything the rest of the world does to it, and nothing else. This page explains how to draw such a diagram and how to turn it into equations.

## What goes into the diagram

The purpose of the diagram is to write [Newton's second law](newtons-laws.md),

$$
\sum_i \vec F_i = m\vec a ,
$$

where $m$ is the mass of the chosen body in kilograms, $\vec a$ its acceleration in $\mathrm{m/s^2}$, measured in an inertial frame, and the $\vec F_i$, in newtons, are all the forces that *other* objects exert on it. The left side is what the diagram collects. Forces that the body exerts on others do not appear in the sum, and neither do the forces between its own parts, which cancel in pairs by the third law.

Finding the forces is a matter of checking two lists.

- **Forces at a distance.** In ordinary mechanics there is just one, the [weight](weight.md) $m\vec g$, always vertical.
- **Contacts.** Go round the outline of the body and stop at everything that touches it. A surface gives a [normal force](normal-force.md) and possibly friction, [static](static-friction.md) or [kinetic](kinetic-friction.md). A rope gives a [tension](tension.md), a spring an [elastic force](spring-force.md), and a fluid [drag](drag-forces.md) and buoyancy.

A useful test is to complete, for every arrow, the sentence "the force of *this object* on the body". If no object can be named, the force does not exist.

## Drawing it step by step

1. **Choose the body** and draw it alone, as a dot or a simple shape. If two objects move together, the pair may be chosen as one body.
2. **Draw the weight**, then one or two arrows for each contact. Start each arrow on the body and point it the way the force acts. Label it with a symbol.
3. **Draw the acceleration beside the body**, not on it, with a different kind of arrow. It is a result, not a force.
4. **Choose axes.** One axis along the expected acceleration makes the other component of $\vec a$ zero. On a slope this means [tilted axes](inclined-plane.md).
5. **Write one equation per axis**, $\sum F_x = ma_x$ and $\sum F_y = ma_y$, resolving each slanted arrow into components.
6. **Add what is known about the contacts**, such as $f_k = \mu_k N$ for sliding surfaces, and solve.

If the direction of an unknown force is not clear, guess it. A negative answer then means that it points the other way. Kinetic friction is the exception: $f_k = \mu_k N$ gives only its size, so it must be drawn against the sliding from the start.

## Worked example: a block pulled by a slanted rope

A block of mass $m = 20\unit{kg}$ slides on a floor with $\mu_k = 0.25$, pulled by a rope with tension $T = 80\unit{N}$ at an angle $\theta = 30^\circ$ above the horizontal. The outline of the block is crossed in two places, the floor and the rope. With the weight, that makes four forces: two from the floor, one from the rope, one from the Earth.

![Free-body diagram of a block pulled by a rope on a rough horizontal floor: weight $m\vec g$, normal force $\vec N$, tension $\vec T$ and kinetic friction $\vec f_k$. The angle $\theta$ is measured from the horizontal.](../../../figures/mechanics/newtonian-dynamics/free-body-diagram.svg)

Take $x$ along the floor and $y$ upward. The block stays on the floor, so $a_y = 0$:

$$
N + T\sin\theta - mg = 0 \quad\Rightarrow\quad N = mg - T\sin\theta = 196.2 - 40.0 = 156.2\unit{N}.
$$

Along the floor, with $f_k = \mu_k N$,

$$
T\cos\theta - \mu_k N = m a_x \quad\Rightarrow\quad a_x = \frac{T(\cos\theta + \mu_k\sin\theta)}{m} - \mu_k g .
$$

The numbers are $a_x = (69.3 - 39.1)/20 = 1.51\unit{m/s^2}$.

**Checks.** Each term in $a_x$ is a force divided by a mass or a multiple of $g$, hence an acceleration. For $\theta = 0$ and $\mu_k = 0$ the formula reduces to $a_x = T/m$. The equation for $N$ also announces its own limit: when $T\sin\theta = mg$, here at $T = 392\unit{N}$, the normal force vanishes and the block lifts off, so $a_y = 0$ no longer holds.

## Several bodies: one diagram each

Put a block $A$ of $2.0\unit{kg}$ on a block $B$ of $3.0\unit{kg}$, and pull $B$ with a horizontal force $F = 30\unit{N}$. Between $B$ and the floor $\mu_k = 0.20$, and the contact between the blocks is rough enough for $A$ to ride along. How strong is the friction between them?

First take both blocks as one body. The floor carries $5.0\cdot9.81 = 49.1\unit{N}$, so its friction is $9.8\unit{N}$ and

$$
a = \frac{F - \mu_k(m_A + m_B)g}{m_A + m_B} = \frac{30 - 9.81}{5.0} = 4.04\unit{m/s^2}.
$$

The friction between the blocks is an internal force here, and does not show. To find it, cut the blocks apart.

![Two stacked blocks pulled by 30 N, and the diagram of each block alone, with arrows to scale. The contact between the blocks gives two third-law pairs. Pair 1 is the normal force, 19.6 N up on A and down on B. Pair 2 is the friction, 8.1 N forward on A and backward on B.](../../../figures/mechanics/newtonian-dynamics/free-body-stacked-blocks.svg)

On $A$ alone, the only horizontal force is the static friction from $B$. It must point *forward*, because it is what makes $A$ accelerate: $f = m_A a = 8.1\unit{N}$. The normal force on $A$ is $19.6\unit{N}$, so the blocks stay together only if $\mu_s \ge 8.1/19.6 = 0.41$.

Block $B$ carries the partners of both forces, reversed. Its diagram gives an independent check: $30 - 8.1 - 9.8 = 12.1\unit{N}$, which is $m_B a = 3.0\cdot4.04 = 12.1\unit{N}$. Notice also that the floor pushes on $B$ with $49.1\unit{N}$, more than the weight of $B$, because $A$ presses down on it. The weight of $A$ itself does *not* appear in the diagram of $B$: it acts on $A$.

## Common mistakes

- **Drawing $m\vec a$ as a force.** It is the other side of the equation. The same holds for a "force of motion" in the direction of $\vec v$: a sliding puck has no forward force on it.
- **Adding a "centripetal force".** In [circular motion](dynamics-of-circular-motion.md) this is the name of the net radial force, the sum of arrows already drawn.
- **Putting both members of a third-law pair on one body.** They act on different bodies, so they never cancel in one diagram.
- **Drawing components as well as the force itself.** Either the arrow or its components, dashed; counting both doubles the force.
- **Writing $N = mg$ or $f_s = \mu_s N$ out of habit.** Constraint forces come from the equations.

## Limits

A body drawn as a dot can only move as a whole. When it may turn or tip, it matters *where* each force acts, and the arrows have to be placed at their real points of application on an extended shape, as in [static equilibrium](../angular-momentum/static-equilibrium.md). In an accelerating frame such as a braking car, [fictitious forces](../kinematics/fictitious-forces.md) must be added, and these have no partner object. The safest habit is to work in an inertial frame, where every arrow has a source.

## Connections

The method rests on [Newton's laws](newtons-laws.md) and on the catalogue of [forces in mechanics](forces-in-mechanics.md). It is used on nearly every page that follows: slopes in [inclined plane](inclined-plane.md), ropes and pulleys in [connected bodies](connected-bodies.md), bends and loops in the [dynamics of circular motion](dynamics-of-circular-motion.md).
