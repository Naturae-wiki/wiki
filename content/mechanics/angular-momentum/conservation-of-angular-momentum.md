---
id: mechanics/angular-momentum/conservation-of-angular-momentum
title: "Conservation of angular momentum"
summary: "Angular momentum is constant when the net torque vanishes, as for central forces."
prerequisites: [mechanics/angular-momentum/angular-momentum-theorem]
tags: [dynamics, rotation, angular-momentum, conservation-laws]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Conservation of Angular Momentum\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Application to planetary motion\"."
  - title: "Halley's Comet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/1P/Halley"
    license: "CC-BY-SA-4.0"
    note: "Perihelion and aphelion distances of the example, and the speed of 0.91 km/s at aphelion."
aliases: [conservazione del momento angolare]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pull a whirling ball in on its string and it goes round faster. A comet races past the Sun and then crawls through the far end of its orbit. A skater folds their arms and the spin quickens. One rule explains all three: **if nothing exerts a torque about a point, the angular momentum about that point stays the same**. When the distance shrinks, the speed around the center must grow to compensate. Like the conservation of momentum and of energy, this is one of the basic conservation laws of physics.

## Statement

Let $\vec L_O = \vec r\times m\vec v$ be the [angular momentum](angular-momentum.md) of a particle about a point $O$ fixed in an inertial frame, in $\mathrm{kg\,m^2/s}$, and $\vec\tau_O$ the net [torque](torque.md) about the same point, in $\mathrm{N\,m}$. The [angular momentum theorem](angular-momentum-theorem.md) says $\dd\vec L_O/\dd t = \vec\tau_O$. Therefore

$$
\vec\tau_O = \vec 0 \ \text{ at all times} \quad\Rightarrow\quad \vec L_O = \text{const},
$$

in magnitude and in direction.

A weaker condition gives a weaker law. If only the component of the torque along a fixed direction $\vers{u}$ vanishes, then

$$
\frac{\dd}{\dd t}\left(\vers{u}\cdot\vec L_O\right) = \vers{u}\cdot\vec\tau_O = 0 ,
$$

and only that component of $\vec L_O$ is conserved. This is the usual case on Earth. The weight is vertical, so it has no torque about a vertical axis. A bob swinging around in a cone keeps its vertical component even though gravity does exert a torque about the suspension point; the tension passes through that point and has no torque about it at all.

For a system of particles the same law holds with the *external* torque, because the internal torques cancel ([angular momentum of a system](angular-momentum-of-a-system.md)).

## Central forces and equal areas

The torque vanishes when there is no force, but also when the force always points towards or away from $O$, since then $\vec r\times\vec F = \vec 0$. So the angular momentum about the center is conserved for every [central force](../gravitation-and-central-forces/central-forces.md): gravity from a fixed star, the pull of a string through a hole, a spring attached to a point. Two things follow.

**The motion is plane.** By its definition as a cross product, $\vec L$ is perpendicular to $\vec r$, so $\vec r\cdot\vec L = 0$ at every instant. If $\vec L$ is a constant nonzero vector, this is the equation of a fixed plane through $O$. If $\vec L = \vec 0$, the velocity is always along $\vec r$ and the particle moves on a straight line through $O$.

**Areas are swept at a constant rate.** In a time $\dd t$ the line from $O$ to the particle sweeps a triangle with sides $\vec r$ and $\vec v\,\dd t$, whose area is $\dd A = \frac12|\vec r\times\vec v|\,\dd t$. Hence

$$
\frac{\dd A}{\dd t} = \frac{L}{2m} = \text{const}.
$$

This is the second of [Kepler's laws](../gravitation-and-central-forces/keplers-laws.md). It holds for any central force, not only for gravity.

![An elliptical orbit around a center of force $O$. The two shaded sectors are swept in equal times and have equal areas. At the nearest and farthest points the velocity is perpendicular to the radius, so $r_\text{p}v_\text{p} = r_\text{a}v_\text{a}$; here the farthest point is four times as far away and the speed there is four times smaller.](../../../figures/mechanics/angular-momentum/equal-areas.svg)

At the nearest point (index p, periapsis) and the farthest point (index a, apoapsis) the velocity is perpendicular to the radius, and $L = mrv$ gives $r_\text{p}v_\text{p} = r_\text{a}v_\text{a}$. **Example.** Halley's comet passes $0.59$ astronomical units from the Sun at $54.4\unit{km/s}$, and its farthest point is at $35.1$ astronomical units. Its speed there is $54.4\times0.59/35.1 = 0.91\unit{km/s}$, sixty times smaller. The law of gravity was not needed for this step.

## Worked example: pulling in a puck

A puck of mass $m = 0.20\unit{kg}$ slides without friction on a table, held by a string that passes through a small hole at $O$. It circles at $r_1 = 0.50\unit{m}$ with speed $v_1 = 2.0\unit{m/s}$, so $L = mr_1v_1 = 0.20\unit{kg\,m^2/s}$. The string is now pulled from below until the puck circles at $r_2 = 0.25\unit{m}$. The string always pulls towards $O$, so $L$ is conserved, and

$$
v_2 = \frac{L}{mr_2} = \frac{r_1}{r_2}\,v_1 = 4.0\unit{m/s}.
$$

The speed has doubled, and the angular speed $v/r$ has grown four times, from $4$ to $16\unit{rad/s}$. The kinetic energy went from $\frac12mv_1^2 = 0.40\unit{J}$ to $1.60\unit{J}$, so it is *not* conserved.

**Check: where the energy comes from.** At radius $r$ the speed is $v = L/(mr)$. If the string is pulled slowly, its tension is the centripetal force $mv^2/r = L^2/(mr^3)$. The work it does as the puck is drawn in is

$$
W = \int_{r_2}^{r_1}\frac{L^2}{mr^3}\,\dd r = \frac{L^2}{2m}\left(\frac{1}{r_2^2} - \frac{1}{r_1^2}\right) = 0.10\,(16 - 4) = 1.2\unit{J},
$$

exactly the gain in kinetic energy. A force with no torque can still do work, because the puck spirals inward, along the force.

## Changing the moment of inertia

For a body turning about a fixed axis with angular speed $\omega$, the angular momentum along the axis is $I\omega$, where $I$ is the [moment of inertia](../rigid-body/moment-of-inertia.md), in $\mathrm{kg\,m^2}$. If internal forces rearrange the mass while the external torque along the axis is negligible,

$$
I_1\omega_1 = I_2\omega_2 .
$$

A skater spinning at $2.0\unit{rev/s}$ with $I_1 = 3.0\unit{kg\,m^2}$ who pulls in their arms to reach $I_2 = 1.0\unit{kg\,m^2}$ ends up at $6.0\unit{rev/s}$. The kinetic energy $\frac12I\omega^2 = L^2/(2I)$ triples, from $237$ to $711\unit{J}$. As with the puck, the difference is work done in pulling the mass inward, here by the skater's muscles.

Divers use the same effect in both directions, tucking to turn quickly and stretching out to slow the rotation before entering the water. When the core of a massive star collapses to a neutron star, its moment of inertia drops enormously, and it is born spinning many times per second. The fastest pulsars, with hundreds of turns per second, are thought to have been sped up later by gas falling on them from a companion, which supplies an external torque.

## Common mistakes

- **"Angular momentum is conserved, so kinetic energy is too."** Both examples above show the opposite.
- **Forgetting the reference point.** A planet's angular momentum is conserved about the Sun, not about an arbitrary point, where gravity does have a torque.
- **Assuming that zero net force is enough.** For an extended body a couple has zero net force and still changes the angular momentum. Conversely, a large force aimed at $O$ leaves $\vec L_O$ alone.
- **Applying $I_1\omega_1 = I_2\omega_2$ with a significant external torque.** Friction on the ice slows a real skater; the law is accurate only when the change is quick.

## Connections

The law follows here from Newton's second law, but it reaches further. By [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md), it is the consequence of a symmetry: the laws of physics do not single out any direction in space. That is why it survives in quantum mechanics and relativity, where Newton's laws do not. In mechanics it reduces orbital motion to a one-dimensional problem through the [effective potential](../gravitation-and-central-forces/effective-potential.md), and in rigid-body dynamics it governs the [torque-free rotation](../rigid-body/torque-free-rigid-body.md) of a tumbling body.
