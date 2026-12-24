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
Push a door near the handle and it swings open; push equally hard close to the hinges and it barely moves; push straight towards the hinges and it does not move at all. The force is the same each time, so force alone does not tell how strongly something is made to turn. **Torque** does. It combines a force with where the force is applied and in which direction, and the picture to keep in mind is the *lever arm*: how far the line along which the force acts passes from the turning point.

## Torque about a point

Choose a point $O$. A force $\vec F$ (in newtons) acts at a point whose position relative to $O$ is $\vec r$ (in meters). The **torque**, or *moment*, of the force about $O$ is the [cross product](../../geometry/vector-algebra/cross-product.md)

$$
\vec\tau_O = \vec r\times\vec F .
$$

It is a vector perpendicular to the plane of $\vec r$ and $\vec F$, pointing by the right-hand rule along the axis about which the force tends to turn things. Its unit is the newton meter, $\mathrm{N\,m}$. In a plane problem, with $x$ and $y$ in the page, only the component out of the page survives,

$$
\tau_z = x F_y - y F_x ,
$$

positive for a force that tends to turn counterclockwise.

Torque belongs to a force *and* a point. Measured from another point $O'$, displaced by $\vec d$ from $O$, the position becomes $\vec r - \vec d$ and so $\vec\tau_{O'} = \vec\tau_O - \vec d\times\vec F$. A torque quoted without its reference point is incomplete.

## Why the cross product

The definition is not arbitrary: it is what the work done in a rotation requires. Turn a rigid body by a small angle $\delta\theta$ about an axis through $O$ with unit vector $\vers{u}$. The point at $\vec r$ moves by $\delta\vec r = \delta\theta\,\vers{u}\times\vec r$, and the force does the work

$$
\delta W = \vec F\cdot(\vers{u}\times\vec r)\,\delta\theta = \vers{u}\cdot(\vec r\times\vec F)\,\delta\theta .
$$

The second step uses the cyclic property of the [scalar triple product](../../geometry/vector-algebra/triple-products.md). So the quantity that multiplies an angle to give work, just as force multiplies a distance, is the component of $\vec r\times\vec F$ along the axis. This also settles the units. A torque times an angle in radians, a pure number, is an energy, so $\mathrm{N\,m}$ and $\mathrm{J}$ have the same dimensions, $[M][L]^2[T]^{-2}$. Torque is still not an energy, and the joule is not used for it.

## Magnitude and lever arm

If $\theta$ is the angle between $\vec r$ and $\vec F$, the magnitude can be read in two ways, by attaching $\sin\theta$ to either factor:

$$
\tau = rF\sin\theta = F\,(r\sin\theta) = F\,b, \qquad \tau = r\,(F\sin\theta) = r\,F_\perp .
$$

Here $b = r\sin\theta$ is the **lever arm**, the perpendicular distance from $O$ to the line of action of the force, and $F_\perp$ is the component of the force perpendicular to $\vec r$. The figure shows the first reading.

![Torque about a point $O$: the force $\vec F$ acts at $\vec r$. The lever arm $b$ is the perpendicular distance from $O$ to the dotted line of action, and the torque has magnitude $Fb$.](../../../figures/mechanics/angular-momentum/torque-lever-arm.svg)

Two consequences are used all the time:

- A force whose line of action passes through $O$ has $b = 0$ and no torque about $O$, however large it is.
- Sliding a force along its line of action leaves $b$, and hence the torque, unchanged. Moving it sideways does change the torque.

## Worked example

A $40\unit{N}$ push perpendicular to a door, $0.80\unit{m}$ from the hinges, has torque $40\times0.80 = 32\unit{N\,m}$. The same push $0.20\unit{m}$ from the hinges gives $8\unit{N\,m}$: four times the force would be needed there for the same effect.

When the force is oblique, components are the safest route. A bracket is fixed at $O$, and a force $\vec F = (20, -50)\unit{N}$ acts at $\vec r = (0.30, 0.10)\unit{m}$. Then

$$
\tau_z = 0.30\times(-50) - 0.10\times20 = -17\unit{N\,m},
$$

which is clockwise. As a check with the lever arm: $F = \sqrt{20^2 + 50^2} = 53.85\unit{N}$, so the line of action must pass at $b = 17/53.85 = 0.3157\unit{m}$ from $O$. This is just under $r = 0.3162\unit{m}$, as it should be, because the angle between $\vec r$ and $\vec F$ is $86.6^\circ$, almost a right angle.

About a different point, $(0.10, 0.20)\unit{m}$, the relative position is $(0.20, -0.10)\unit{m}$ and the same force has torque $0.20\times(-50) + 0.10\times20 = -8\unit{N\,m}$. Nothing about the force has changed, only the reference point.

## Torque about an axis

A door can turn only about its hinges, so what matters is the component of the torque along that axis,

$$
\tau_u = \vers{u}\cdot(\vec r\times\vec F).
$$

Unlike $\vec\tau_O$, this number is the same for every point $O$ on the axis. Replacing $O$ by a point a distance $\lambda$ along the axis changes $\vec r$ to $\vec r - \lambda\vers{u}$, and the extra term $-\lambda\,\vers{u}\cdot(\vers{u}\times\vec F)$ is zero, since $\vers{u}\times\vec F$ is perpendicular to $\vers{u}$.

Only part of the force counts. Split $\vec F$ into a component parallel to the axis, one pointing radially away from it, and one tangential to circles around it. The first two have no torque about the axis: lifting a door or pulling it straight away from its hinges does not turn it. With $\rho$ the distance from the axis, what remains is $\tau_u = \rho F_\text{tangential}$.

## Couples

Two forces $\vec F$ and $-\vec F$ acting at $\vec r_1$ and $\vec r_2$, along different parallel lines, form a **couple**. Their total force is zero, and their total torque is

$$
\vec\tau = \vec r_1\times\vec F - \vec r_2\times\vec F = (\vec r_1 - \vec r_2)\times\vec F .
$$

Only the difference of the positions appears, so the torque of a couple is the same about *every* point. Its magnitude is $Fd$, with $d$ the distance between the two lines. Two hands pulling opposite ways on a steering wheel $0.38\unit{m}$ across, with $15\unit{N}$ each, exert $5.7\unit{N\,m}$. A couple turns a body without accelerating its [center of mass](../newtonian-dynamics/center-of-mass.md), and no single force can replace it, because a single force would have a nonzero resultant.

## Common mistakes

- **Using the distance to the point of application as the lever arm.** That is right only when the force is perpendicular to $\vec r$; otherwise use $r\sin\theta$.
- **Adding torques taken about different points.** Every term in a sum must refer to the same $O$.
- **Treating a torque as a force.** The two have different dimensions and cannot be added. A torque can exist with no net force, as in a couple, and a net force can have no torque about a chosen point.
- **Thinking that torque needs motion.** A stuck bolt feels the full torque of the wrench; friction supplies an opposite one.

## Connections

Torque is to rotation what force is to translation. It changes the [angular momentum](angular-momentum.md) of a body, as the [angular momentum theorem](angular-momentum-theorem.md) states, and for a rigid body turning about a fixed axis it produces an angular acceleration, $\tau = I\alpha$ ([rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md)). When all the torques balance, the subject is [static equilibrium](static-equilibrium.md), and the lever arm is the whole secret of the lever and other [simple machines](../work-and-energy/simple-machines.md).
