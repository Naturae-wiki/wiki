---
id: mechanics/newtonian-dynamics/momentum
title: Linear momentum and its conservation
summary: Momentum is mass times velocity; it changes only through external forces, so for an isolated system the total momentum is conserved, a consequence of the third law.
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, momentum, conservation]
aliases: [quantità di moto e sua conservazione, quantità di moto, momento lineare]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Would you rather catch a tennis ball or a cannonball, both at walking pace? Would you rather catch a bullet thrown by hand or one fired from a gun? What makes a moving body hard to stop is neither its mass nor its velocity alone but the product of the two, its **momentum**. The picture to keep is a kind of money: a force is a payment of momentum from one body to another. Whatever one receives, the other has paid out, so the total never changes unless someone outside joins in. This page defines momentum, shows why it is conserved, and follows an exchange between two bodies in detail.

## Definition

The linear momentum of a particle of mass $m$, in $\mathrm{kg}$, and velocity $\vec v$, in $\mathrm{m/s}$, is

$$
\vec p = m\vec v .
$$

It is a vector with the direction of the velocity. Its dimensions are $[M][L][T]^{-1}$ and its unit is $\mathrm{kg\,m/s}$, which is the same as $\mathrm{N\,s}$. For several particles the total momentum is the vector sum $\vec P = \vec p_1 + \vec p_2 + \dots$ Two equal bodies approaching each other at the same speed have zero total momentum, although both are moving.

| Body | Mass | Speed | Momentum |
|---|---|---|---|
| tennis ball, served | $0.058\unit{kg}$ | $50\unit{m/s}$ | $2.9\unit{kg\,m/s}$ |
| person walking | $70\unit{kg}$ | $1.4\unit{m/s}$ | $98\unit{kg\,m/s}$ |
| car in town | $1200\unit{kg}$ | $14\unit{m/s}$ | $1.7\times10^4\unit{kg\,m/s}$ |

## How momentum changes

[Newton's second law](newtons-laws.md) says that the net force on a particle is the rate of change of its momentum,

$$
\vec F = \frac{\dd\vec p}{\dd t} .
$$

A force of $1\unit{N}$ delivers $1\unit{kg\,m/s}$ of momentum every second. Integrated over time, the law says that the change of momentum equals the [impulse](impulse.md) of the force. If $\vec F = 0$ the momentum is constant, which is the first law again.

Because the law is a vector equation, **each component stands alone**. If the net force has no $x$ component, $p_x$ is constant even while $p_y$ changes. A projectile without air resistance keeps its horizontal momentum all the way, while gravity steadily changes the vertical one.

## Two bodies: why the total is conserved

Let two particles act only on each other. Call $\vec F_{12}$ the force on particle 1 due to particle 2, and $\vec F_{21}$ the force on 2 due to 1. The second law for each gives

$$
\frac{\dd\vec p_1}{\dd t} = \vec F_{12}, \qquad \frac{\dd\vec p_2}{\dd t} = \vec F_{21} .
$$

By the third law $\vec F_{21} = -\vec F_{12}$ at every instant. Adding the two equations,

$$
\frac{\dd}{\dd t}\left(\vec p_1 + \vec p_2\right) = \vec F_{12} + \vec F_{21} = 0 .
$$

The total momentum $\vec P = \vec p_1 + \vec p_2$ is constant. The argument uses nothing about the nature of the force, which may be a spring, a collision, an explosion or gravity. If forces from outside act as well, only they survive in the sum, and $\dd\vec P/\dd t = \vec F^\text{ext}$. The extension to any number of bodies is in [systems of particles](systems-of-particles.md), and the ways of using the law are in [conservation of momentum](conservation-of-momentum.md).

## Worked example: watching the exchange

On a smooth track, cart 1 of mass $1.0\unit{kg}$ runs at $2.0\unit{m/s}$ into cart 2 of mass $3.0\unit{kg}$, which is at rest. A light spring bumper between them makes the contact last $0.10\unit{s}$. While it lasts, the force on cart 2 is $F(t) = F_0\sin(\pi t/\tau)$ with $\tau = 0.10\unit{s}$ and $F_0 = 47.1\unit{N}$; the force on cart 1 is $-F(t)$. What are the final velocities?

Cart 2 gains the momentum

$$
\Delta p_2 = \int_0^\tau F_0\sin\frac{\pi t}{\tau}\,\dd t = \frac{2F_0\tau}{\pi} = \frac{2\times47.1\times0.10}{\pi} = 3.0\unit{kg\,m/s} ,
$$

and cart 1 loses the same amount.

- Cart 1: $p_1 = 1.0\times2.0 - 3.0 = -1.0\unit{kg\,m/s}$, so $v_1 = -1.0\unit{m/s}$: it bounces back.
- Cart 2: $p_2 = 3.0\unit{kg\,m/s}$, so $v_2 = +1.0\unit{m/s}$.
- Total: $-1.0 + 3.0 = 2.0\unit{kg\,m/s}$, as before the contact.

The figure shows that the sum is constant not only before and after but at every moment in between, because the two force curves are mirror images. The kinetic energy is also the same at the end, $\tfrac12 + \tfrac32 = 2.0\unit{J}$, as it was at the start, because the spring returns what it stored. During the contact it is not: part of it is in the spring.

![Two carts meet through a spring bumper. Left: the forces on the two carts are mirror images at every instant. Right: cart 1 loses exactly the momentum that cart 2 gains, going from 2 to −1 kg m/s while cart 2 goes from 0 to 3, and the total stays at 2 throughout.](../../../figures/mechanics/newtonian-dynamics/momentum-exchange.svg)

## Momentum and kinetic energy

Both grow with speed, but they answer different questions. Momentum measures how much force has acted for how much *time*; kinetic energy how much force has acted over how much *distance*. With $v = p/m$,

$$
K = \tfrac12mv^2 = \frac{p^2}{2m} .
$$

For equal momenta the lighter body has the larger kinetic energy.

**Example.** A $60\unit{kg}$ person at rest on smooth ice throws a $2.0\unit{kg}$ ball horizontally, so that it leaves at $5.0\unit{m/s}$ relative to the ice. The total momentum was zero and stays zero: $0 = 2.0\times5.0 + 60\,v$, so $v = -0.167\unit{m/s}$. The two momenta are $+10$ and $-10\unit{kg\,m/s}$. The kinetic energies are $10^2/(2\times2.0) = 25\unit{J}$ for the ball and $10^2/(2\times60) = 0.83\unit{J}$ for the person. Momentum was conserved; mechanical energy was not, since $25.8\unit{J}$ came from the person's muscles.

**Limit of a very heavy partner.** If the partner has mass $M \to \infty$, such as a wall fixed to the Earth, it can take up any momentum $p$ with speed $p/M \to 0$ and energy $p^2/2M \to 0$. A perfectly elastic ball bouncing straight off a wall reverses its momentum while keeping its kinetic energy: the wall takes momentum and practically no energy.

## Momentum in another frame

Seen from a frame moving at constant velocity $\vec u$, each velocity is reduced by $\vec u$, so the total momentum of bodies with total mass $M$ is

$$
\vec P' = \vec P - M\vec u .
$$

The value depends on the observer, but since $M\vec u$ is constant, conservation in one [inertial frame](../kinematics/reference-frames.md) means conservation in all of them. Choosing $\vec u = \vec P/M$ makes the total zero. This is the [centre-of-mass frame](center-of-mass-frame.md), in which collisions look simplest.

## Common mistakes

- **Adding magnitudes.** Momenta are vectors; opposite directions subtract.
- **Conserving the momentum of one body.** A falling stone gains momentum. What is conserved is the total for stone and Earth: the Earth gains as much, upwards, at a speed far too small to notice.
- **"Kinetic energy was lost, so momentum was too."** Internal forces cancel in pairs in the momentum balance, but their works do not.
- **Mixing frames.** All velocities in one balance must be measured in the same inertial frame. A ball thrown at $5.0\unit{m/s}$ *relative to the thrower* has a smaller speed over the ice.

The formula $\vec p = m\vec v$ holds for speeds far below that of light. Close to it the expression changes, and light itself carries momentum without having mass, yet the total is still conserved.

## Connections

This page rests on [Newton's laws](newtons-laws.md). Momentum is the tool for [collisions](collisions.md) and for the [rocket equation](rocket-equation.md), where a craft moves forward by throwing matter backward. Its conservation survives where Newtonian forces lose their meaning, because it has a deeper root: the laws of physics are the same at every place. That link between symmetry and conservation is [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md).
