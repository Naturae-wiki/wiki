---
id: mechanics/angular-momentum/center-of-gravity
title: "Center of gravity"
summary: "The point where the weight acts, and when it coincides with the center of mass."
prerequisites: [mechanics/angular-momentum/static-equilibrium, mechanics/newtonian-dynamics/center-of-mass]
tags: [dynamics, statics, gravity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"The torque due to gravity\"."
aliases: [baricentro, centro di gravità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Gravity pulls on every grain of a chair, a crane or a person. Following each of those tiny forces would be hopeless, and it is not needed: as far as balance is concerned, the whole weight can be treated as one force acting at one point, the **center of gravity**. Find that point, draw a vertical line through it, and you can tell whether the body stands, hangs straight or falls over.

## From many weights to one force

Divide the body into small parts of mass $m_i$ (in kilograms) at positions $\vec r_i$ (in meters) from a point $O$. Each part has weight $m_i\vec g$, where $\vec g$ is the gravitational field, in $\mathrm{m/s^2}$. The total weight is $\sum_i m_i\vec g$, and the total [torque](torque.md) about $O$ is

$$
\vec\tau_O = \sum_i\vec r_i\times m_i\vec g .
$$

If $\vec g$ is the same everywhere in the body, the masses can be moved to the first factor of each product and $\vec g$ taken out of the sum:

$$
\vec\tau_O = \left(\sum_i m_i\vec r_i\right)\times\vec g = M\vec r_\text{cm}\times\vec g = \vec r_\text{cm}\times M\vec g .
$$

Here $M = \sum_i m_i$ is the total mass, and $\vec r_\text{cm} = \frac1M\sum_i m_i\vec r_i$ is the position of the [center of mass](../newtonian-dynamics/center-of-mass.md). The right-hand side is the torque of a single force $M\vec g$ applied at the center of mass. **In a uniform field the center of gravity and the center of mass are the same point.**

Is it the only such point? For one orientation of the body it is not: sliding a force along its line of action does not change its torque, so any point on the vertical through the center of mass would do. But when the body is turned, that vertical passes through other parts of it, and the only point that lies on the line in every orientation is the center of mass itself.

One consequence is worth stating separately. About the center of mass, $\vec r_\text{cm} = \vec 0$ and the torque of a uniform field is zero. This is why gravity does not change the spin of a thrown object.

## Finding it by hanging

Hang a flat object freely from a point $A$. Two forces act on it: the support at $A$, which has no torque about $A$, and the weight. At rest the torque of the weight about $A$ must vanish too, so the center of gravity lies on the vertical through $A$. Mark that line, hang the object from a second point and mark the new vertical. The lines cross at the center of gravity. It can lie outside the material, as it does for a ring or a boomerang.

If the pivot is at the center of gravity itself, the body balances in any position. Otherwise, a body free to turn about a fixed pivot can balance with its center of gravity either directly below the pivot or directly above it. Below is stable: any tilt raises the center of gravity, and the weight brings it back. Above is unstable: any tilt lowers it, and the weight carries it further away ([stability of equilibrium](../work-and-energy/stability-of-equilibrium.md)).

## Standing on a base

A body that stands on the ground touches it at several points. **It can stay at rest only if the vertical through its center of gravity meets the ground inside the base**, the smallest convex region that contains all the contact points. For a chair this is the whole area between its legs, not just the four feet.

The proof takes two lines. Let the ground be horizontal and push up with forces $N_i \ge 0$ at contact points with horizontal coordinate $x_i$. Balance of forces and of torques gives

$$
\sum_i N_i = Mg, \qquad \sum_i N_ix_i = Mg\,x_G \quad\Rightarrow\quad x_G = \frac{\sum_i N_ix_i}{\sum_i N_i},
$$

where $x_G$ is the coordinate of the center of gravity, and the same holds for the other horizontal direction. So the point below $G$ is a weighted average of the contact points. Since the ground can push but not pull, no weight is negative, and such an average cannot lie outside the region the points enclose.

The same rule tells when a block on a slope topples. Let the block have a base of width $2a$ and its center of gravity at height $h$ above the base, and suppose friction keeps it from sliding. The vertical through $G$ passes exactly through the lower edge $P$ when the slope angle $\alpha$ satisfies

$$
\tan\alpha_\text{c} = \frac{a}{h}.
$$

A block $0.60\unit{m}$ wide and $1.80\unit{m}$ high, with $a = 0.30\unit{m}$ and $h = 0.90\unit{m}$, topples beyond $\alpha_\text{c} = 18.4^\circ$. If its lower part were loaded so that $h$ dropped to $0.45\unit{m}$, it would stand up to $33.7^\circ$. The angle depends on the shape and the distribution of mass, not on the total mass.

![A uniform block 0.60 m wide and 1.80 m high on a rough slope. At 10 degrees the vertical through its center of gravity $G$ meets the base and the block stands. At 18.4 degrees the vertical passes through the lower edge $P$. At 27 degrees it passes outside the base and the block tips over about $P$.](../../../figures/mechanics/angular-momentum/tilted-block.svg)

## Worked example: a plank over an edge

A uniform plank of length $4.0\unit{m}$ and mass $30\unit{kg}$ lies on a table with $1.5\unit{m}$ sticking out. How far along the overhang can a person of $60\unit{kg}$ walk?

The center of gravity of the plank is at its middle, $2.0\unit{m}$ from the end and therefore $0.5\unit{m}$ inside the edge. When the plank is about to tip, the table touches it only at the edge, so the support force has no torque about the edge. With the person a distance $x$ beyond it, the two weights must balance:

$$
60\,g\,x = 30\,g\times0.5\unit{m} \quad\Rightarrow\quad x = 0.25\unit{m}.
$$

**Check.** At that moment the center of gravity of plank and person together, measured from the edge, is at $(60\times0.25 - 30\times0.5)/90 = 0$: exactly above the edge, as the rule for the base demands. For a very light person $x$ would exceed the $1.5\unit{m}$ available, and the plank would never tip. For a very heavy one $x\to0$.

## When the field is not uniform

Gravity weakens with height, so the lower part of a tall body is pulled slightly harder and its center of gravity lies below its center of mass. For an upright uniform tower of height $H$ the field varies by the factor $1 - 2\zeta/R$, where $\zeta$ is the height above the center of mass and $R$ the radius of the Earth. The weighted average of $\zeta$ is then

$$
\zeta_G \approx -\frac{2}{R}\cdot\frac1M\sum_i m_i\zeta_i^2 = -\frac{2}{R}\cdot\frac{H^2}{12} = -\frac{H^2}{6R}.
$$

For $H = 400\unit{m}$ and $R = 6.37\times10^6\unit{m}$ this is $4\unit{mm}$. The difference is real but irrelevant for anything one builds.

For bodies of astronomical size the idea itself loses its use. The position found depends on how the body is oriented, so there is no longer a point fixed in the body where the weight always acts. Gravity can then have a torque about the center of mass; such a torque, linked to the [tides](../gravitation-and-central-forces/tides.md), keeps the same face of the Moon turned towards the Earth.

## Common mistakes

- **Treating the center of gravity as a place where gravity really acts.** The weight is spread over the whole body. The single force has the same resultant and the same torque, but it does not reproduce the stresses inside: a shelf supported at its ends still bends.
- **Always putting it at the geometric center.** That is right only for a uniform, symmetric body.
- **Thinking that heavy objects are harder to tip by nature.** The critical angle contains no mass. A greater mass needs a greater push, but not a greater angle.

## Connections

This page applies the torque balance of [static equilibrium](static-equilibrium.md) to the weight, and every free-body diagram of an extended body uses the result. A body hung from a point other than its center of gravity and set swinging is a [physical pendulum](../oscillations/physical-pendulum.md), whose restoring torque is the weight acting at the center of gravity.
