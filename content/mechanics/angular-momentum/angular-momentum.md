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
A planet circling the Sun, a ball on a string and a skater in a spin all have motion *around* something, and momentum alone does not describe it: over one turn of a circle the momentum keeps changing direction. **Angular momentum** is the quantity that captures motion around a point. It plays for rotation the role that [momentum](../newtonian-dynamics/momentum.md) plays for translation. The picture to keep in mind is a line of motion and a point beside it: the angular momentum is large when the momentum is large and when the line passes far from the point. No circle is needed.

## Definition for a particle

Take a particle of mass $m$ (in kilograms) and velocity $\vec v$ (in meters per second), so that its momentum is $\vec p = m\vec v$. Let $\vec r$ be its position relative to a chosen point $O$, in meters. Its **angular momentum** about $O$ is the [cross product](../../geometry/vector-algebra/cross-product.md)

$$
\vec L_O = \vec r\times\vec p = m\,\vec r\times\vec v .
$$

It is the *moment* of the momentum, built from $\vec p$ exactly as [torque](torque.md) is built from a force. The vector is perpendicular to the plane containing $\vec r$ and $\vec v$, in the direction given by the right-hand rule. For motion in the $xy$ plane only one component is left,

$$
L_z = m\,(x v_y - y v_x),
$$

positive when the particle goes counterclockwise around $O$. The unit is $\mathrm{kg\,m^2/s}$, which is the same as $\mathrm{J\,s}$.

## Magnitude and straight-line motion

With $\theta$ the angle between $\vec r$ and $\vec p$,

$$
L = rp\sin\theta = p\,b = m\,r\,v_\perp ,
$$

where $b = r\sin\theta$ is the perpendicular distance from $O$ to the line along which the particle moves, and $v_\perp$ is the component of the velocity perpendicular to $\vec r$. A particle heading straight towards $O$ or away from it has $b = 0$ and no angular momentum about $O$.

A particle in uniform straight-line motion that misses $O$ does have angular momentum, and it is constant. As the figure shows, $r$ and $\theta$ both change along the way, but $r\sin\theta$ is always the same distance $b$.

![Angular momentum of a free particle about $O$. The position $\vec r$ changes, but the momentum $\vec p$ and the perpendicular distance $b$ from $O$ to the line of motion do not, so $L = pb$ is the same at every point.](../../../figures/mechanics/angular-momentum/angular-momentum-particle.svg)

**Example.** A ball of mass $0.15\unit{kg}$ passes the point $(6, 4)\unit{m}$ with velocity $(-20, 0)\unit{m/s}$. About the origin,

$$
L_z = 0.15\,\bigl(6\times0 - 4\times(-20)\bigr) = 12\unit{kg\,m^2/s}.
$$

Half a second later, ignoring gravity, it is at $(-4, 4)\unit{m}$, and $L_z = 0.15\,(0 + 80) = 12\unit{kg\,m^2/s}$ again. The short form agrees: $p = 3.0\unit{kg\,m/s}$ and $b = 4\unit{m}$ give $pb = 12\unit{kg\,m^2/s}$.

## The choice of reference point

About a point $O'$ displaced by $\vec d$ from $O$, and at rest with respect to it, the position of the particle is $\vec r - \vec d$, so

$$
\vec L_{O'} = \vec L_O - \vec d\times\vec p .
$$

For the ball above, taking $O'$ on its line of motion, at $(0, 4)\unit{m}$, gives $\vec d\times\vec p = 12\unit{kg\,m^2/s}$ along $z$, and hence $\vec L_{O'} = \vec 0$. The same ball, with the same motion, has an angular momentum of $12$ about one point and of zero about another. Angular momentum is therefore not a property of the particle alone, and a calculation has to keep to one reference point from beginning to end.

The formula also shows when the choice does not matter: if $\vec p = \vec 0$, or if $\vec d$ is parallel to $\vec p$. The second case says that $O$ can slide along a line parallel to the motion without changing $\vec L$, which is clear from the picture, because the distance $b$ stays the same. The first case matters more for systems. When the *total* momentum is zero, the total angular momentum is the same about every point, and it is then a genuine property of the system. The spin of a wheel turning on a fixed axle is an example.

## Circular motion and polar coordinates

For any motion in a plane, use [polar coordinates](../kinematics/kinematics-in-polar-coordinates.md) $(r, \theta)$ centered at $O$; here $\theta$ is the polar angle of the particle, not the angle between $\vec r$ and $\vec p$. The position is $\vec r = r\,\vers{r}$ and the velocity $\vec v = \dot r\,\vers{r} + r\dot\theta\,\vers{\theta}$. In the cross product the radial part drops out, because $\vers{r}\times\vers{r} = \vec 0$, and $\vers{r}\times\vers{\theta} = \uK$ is the unit vector normal to the plane:

$$
\vec L = m\,r\,\vers{r}\times\left(\dot r\,\vers{r} + r\dot\theta\,\vers{\theta}\right) = m r^2\dot\theta\;\uK .
$$

Only the turning part of the motion contributes. On a circle of radius $r$ traveled at angular speed $\omega = \dot\theta$, where $v = r\omega$, this becomes $L = mr^2\omega = mrv$. The factor $mr^2$ is the particle's [moment of inertia](../rigid-body/moment-of-inertia.md) about the axis.

There is also a geometrical reading. In a time $\dd t$ the line from $O$ to the particle sweeps a thin triangle of base $r\,\dd\theta$ and height $r$, whose area is $\dd A = \frac12 r^2\,\dd\theta$. Hence

$$
\frac{\dd A}{\dd t} = \tfrac12 r^2\dot\theta = \frac{L_z}{2m}.
$$

Constant angular momentum means equal areas swept in equal times, which is the second of [Kepler's laws](../gravitation-and-central-forces/keplers-laws.md).

## Worked example: the Earth

The Earth, with $m = 5.97\times10^{24}\unit{kg}$, moves around the Sun at $r = 1.50\times10^{11}\unit{m}$ with speed $v = 2.98\times10^4\unit{m/s}$, on an orbit that is nearly a circle. Its orbital angular momentum about the Sun is

$$
L = mrv \approx 2.7\times10^{40}\unit{kg\,m^2/s}.
$$

The daily rotation of the Earth adds an angular momentum $I\omega$ about its own axis. With the measured $I = 8.0\times10^{37}\unit{kg\,m^2}$ and $\omega = 7.29\times10^{-5}\unit{rad/s}$ it is $5.8\times10^{33}\unit{kg\,m^2/s}$, almost five million times smaller. The distance to the Sun is so much greater than the size of the Earth that the orbit dominates completely.

As a check of the area rule, $L/(2m) = \frac12 rv \approx 2.2\times10^{15}\unit{m^2/s}$. Multiplied by one year, $3.16\times10^7\unit{s}$, it gives $7.1\times10^{22}\unit{m^2}$, the area $\pi r^2$ of the orbit.

## Common mistakes

- **"Only things that go in circles have angular momentum."** A particle on a straight line has it about every point off that line.
- **Using $L = mrv$ everywhere.** It needs $\vec v\perp\vec r$. In general it is $mrv\sin\theta$.
- **Assuming that $\vec L$ is always parallel to the [angular velocity](../kinematics/angular-velocity-vector.md).** Let a particle circle the $z$ axis at distance $\rho$, and take $O$ on the axis but a height $h$ below the plane of the circle. Then $\vec L_O = m\rho^2\omega\,\uK - m h\rho\,\omega\,\vers{\rho}$: a second component points towards the axis and turns with the particle. Only $L_z = m\rho^2\omega$ is the same for every $O$ on the axis.
- **Confusing it with momentum.** The dimensions, $[M][L]^2[T]^{-1}$, differ from those of momentum by a length.

## Connections

What changes angular momentum is torque, by the [angular momentum theorem](angular-momentum-theorem.md); when there is none, it is [conserved](conservation-of-angular-momentum.md). For many particles the contributions are added as vectors, all about the same point ([angular momentum of a system](angular-momentum-of-a-system.md)). In quantum mechanics it takes only discrete values: a component of the orbital angular momentum is a whole multiple of $\hbar \approx 1.05\times10^{-34}\unit{J\,s}$, and particles can also carry an intrinsic angular momentum, the spin, whose components can be half-integer multiples.
