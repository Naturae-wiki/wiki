---
id: mechanics/angular-momentum/angular-momentum
title: "Angular momentum"
summary: "The moment of momentum, L = r x p, of a particle about a point."
prerequisites: [mechanics/newtonian-dynamics/momentum, geometry/vector-algebra/cross-product]
tags: [dynamics, rotation, angular-momentum]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, sections \"Angular momentum\" and \"Restriction to rotation in a plane\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Angular momentum in three dimensions\"."
aliases: [momento angolare, momento della quantità di moto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Angular momentum** measures the amount of rotational motion of a body about a point. It plays for rotation the role that [momentum](../newtonian-dynamics/momentum.md) plays for translation.

## Definition for a particle

The angular momentum of a particle of momentum $\vec p = m\vec v$, at position $\vec r$ relative to a point $O$, is

$$
\vec L_O = \vec r\times\vec p = m\,\vec r\times\vec v
$$

Its unit is $\mathrm{kg\,m^2/s} = \mathrm{J\,s}$. Like torque, it depends on the choice of $O$.

## Magnitude

$$
L = rp\sin\theta = p\,b = m\,r\,v_\perp
$$

where $b$ is the perpendicular distance from $O$ to the line along which the particle moves, and $v_\perp$ the component of the velocity perpendicular to $\vec r$. A particle moving straight towards or away from $O$ has zero angular momentum; one moving in a straight line past $O$ has constant angular momentum $pb$, as the [conservation law](conservation-of-angular-momentum.md) requires for a free particle.

![Angular momentum of a particle about $O$: $L = pb$, with $b$ the perpendicular distance from $O$ to the line of motion.](../../../figures/mechanics/angular-momentum/angular-momentum-particle.svg)

## Circular motion

For a particle on a circle of radius $r$ centred at $O$, $\vec r \perp \vec v$ and

$$
L = m r v = m r^2\omega
$$

with $\vec L$ along the axis, parallel to the [angular velocity vector](../kinematics/angular-velocity-vector.md). The quantity $mr^2$ is the particle's [moment of inertia](../rigid-body/moment-of-inertia.md) about the axis.

## Polar coordinates

In plane motion, using [polar coordinates](../kinematics/kinematics-in-polar-coordinates.md),

$$
L_z = m\,r^2\dot\theta
$$

$L_z/(2m) = \frac12 r^2\dot\theta$ is the rate at which the line from $O$ to the particle sweeps out area. Kepler's second law is the statement that this is constant for planets ([Kepler's laws](../gravitation-and-central-forces/keplers-laws.md)).

**Example.** The Earth orbits the Sun at $r \approx 1.50\times10^{11}\unit{m}$ with $v \approx 2.98\times10^4\unit{m/s}$ and $m \approx 5.97\times10^{24}\unit{kg}$: $L \approx 2.7\times10^{40}\unit{kg\,m^2/s}$.

## In quantum mechanics

Angular momentum keeps its central role in quantum mechanics, where its components are quantized in units of $\hbar \approx 1.05\times10^{-34}\unit{J\,s}$, and where particles also carry an intrinsic angular momentum, the spin.
