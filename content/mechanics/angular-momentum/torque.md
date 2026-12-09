---
id: mechanics/angular-momentum/torque
title: "Torque"
summary: "The moment of a force about a point, tau = r x F, and its component about an axis."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws, geometry/vector-algebra/cross-product]
tags: [dynamics, rotation, torque]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, sections \"Torque\", \"Torque distinguished from force\" and \"Relationship between force and torque\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The vector cross product\"."
aliases: [momento torcente, momento di una forza, momento meccanico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Torque** measures the ability of a force to make a body rotate about a point or an axis. The same force can turn a door easily or not at all depending on where and in which direction it is applied.

## Torque about a point

The torque of a force $\vec F$ applied at a point with position $\vec r$ relative to a chosen point $O$ is

$$
\vec\tau_O = \vec r\times\vec F
$$

a vector perpendicular to the plane of $\vec r$ and $\vec F$ ([cross product](../../geometry/vector-algebra/cross-product.md)). Its unit is the newton metre, $\mathrm{N\,m}$ (not called a joule, to avoid confusion with energy). Torque depends on the choice of $O$.

## Magnitude and lever arm

$$
\tau = rF\sin\theta = F\,b = r\,F_\perp
$$

where $\theta$ is the angle between $\vec r$ and $\vec F$, $b = r\sin\theta$ the **lever arm** (the perpendicular distance from $O$ to the line of action of the force), and $F_\perp$ the component of the force perpendicular to $\vec r$.

- A force whose line of action passes through $O$ has zero torque about $O$.
- Sliding a force along its line of action does not change its torque.

![Torque about a point: only the component of the force perpendicular to $\vec r$ contributes, or equivalently the force times the lever arm $b$.](../../../figures/mechanics/angular-momentum/torque-lever-arm.svg)

**Example.** A $40\unit{N}$ force applied perpendicular to a door at $0.80\unit{m}$ from the hinges gives a torque of $32\unit{N\,m}$. The same force applied at $0.20\unit{m}$ gives only $8\unit{N\,m}$, and pushing towards the hinges gives none.

## Torque about an axis

The torque about an axis through $O$ with direction $\vers{u}$ is the component $\tau_u = \vers{u}\cdot(\vec r\times\vec F)$. It does not depend on which point $O$ of the axis is chosen. Only the component of the force perpendicular to the axis, at a distance from it, contributes. For rotation in a plane it is a signed number, positive for counterclockwise rotation by convention.

## Couples

Two equal and opposite forces with parallel but distinct lines of action form a **couple**. Their net force is zero, but their total torque, $Fd$ with $d$ the distance between the lines, is the same about every point. A couple turns a body without pushing its center of mass, like hands on a steering wheel.

## Torque and Newton's laws

Torque is to rotation what force is to translation: it changes [angular momentum](angular-momentum.md) according to the [angular momentum theorem](angular-momentum-theorem.md), and for rotation about a fixed axis it produces angular acceleration, $\tau = I\alpha$ ([rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md)).
