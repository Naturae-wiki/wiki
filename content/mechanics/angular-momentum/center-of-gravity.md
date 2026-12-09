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
The **center of gravity** is the point where the whole weight of a body can be considered to act, for the purpose of computing torques. In a uniform gravitational field it coincides with the [center of mass](../newtonian-dynamics/center-of-mass.md).

## Definition

The weight acts on every part of a body. Its total torque about a point $O$ is

$$
\vec\tau_O = \sum_i\vec r_i\times m_i\vec g
$$

If $\vec g$ is the same everywhere, it can be taken out of the sum:

$$
\vec\tau_O = \left(\sum_i m_i\vec r_i\right)\times\vec g = \vec r_\text{cm}\times M\vec g
$$

So the gravitational torque is the same as that of the total weight $M\vec g$ applied at the center of mass. In a uniform field, center of gravity and center of mass are the same point.

## Finding it experimentally

Hang a flat object from a point and draw the vertical through the suspension point: in equilibrium the torque of the weight about it must vanish, so the center of gravity lies on that line. Repeat from another point: the center of gravity is where the two lines cross. It may lie outside the material of the body, as for a ring, a boomerang or a horseshoe.

## Balance and stability

- A body supported at a single point is in equilibrium only if its center of gravity is directly above or below that point; below is stable, above is unstable.
- A body standing on a base does not tip over as long as the vertical through its center of gravity falls inside the base. Wide bases and low centers of gravity make vehicles, buildings and people stable.

**Example.** A uniform plank of length $4.0\unit{m}$ and mass $M$ rests on a table with $1.5\unit{m}$ overhanging. Its center of gravity is at the middle, $0.5\unit{m}$ inside the table edge, so the plank alone is stable. A person of the same mass $M$ walks out along the overhang. The plank starts to tip about the edge when the person's torque about the edge, $Mg\,x$, equals the plank's opposite torque, $Mg\cdot0.5\unit{m}$: the person can go $x = 0.5\unit{m}$ beyond the edge. At that moment the combined center of gravity is exactly above the edge.

## Non-uniform fields

For a large body in a non-uniform field, such as the Moon in the Earth's field, the torque of gravity cannot in general be written as that of a single force at a fixed point, and the center of gravity is not well defined. The difference between the field on the near and far sides produces [tidal](../gravitation-and-central-forces/tides.md) forces and the torque that keeps the same face of the Moon towards the Earth.
