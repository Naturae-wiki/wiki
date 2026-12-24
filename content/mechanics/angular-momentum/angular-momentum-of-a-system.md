---
id: mechanics/angular-momentum/angular-momentum-of-a-system
title: "Angular momentum of a system"
summary: "Total angular momentum of a system of particles and the role of internal forces."
prerequisites: [mechanics/angular-momentum/conservation-of-angular-momentum, mechanics/newtonian-dynamics/systems-of-particles]
tags: [dynamics, rotation, angular-momentum, systems]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Two Theorems About Angular Momentum\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Conservation of Angular Momentum\"."
aliases: [momento angolare di un sistema]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A galaxy, a spinning skater and a tumbling wrench all consist of many particles pulling and pushing on one another. To follow each one is hopeless. Yet the *total* angular momentum obeys a law as simple as the one for a single particle, because the forces between the parts, when they act along the lines joining them, cancel out of it. Only torques from outside can change the total. The parts can trade angular momentum among themselves, but the account as a whole changes only through deposits and withdrawals from outside.

## Definition and choice of point

For particles of masses $m_i$, in $\mathrm{kg}$, at positions $\vec r_i$ from a point $O$, in $\mathrm{m}$, with velocities $\vec v_i$, in $\mathrm{m/s}$, the total [angular momentum](angular-momentum.md) about $O$ is

$$
\vec L_O = \sum_i \vec r_i\times m_i\vec v_i ,
$$

in $\mathrm{kg\,m^2/s}$. It is a vector sum, so particles circling in opposite senses can add up to zero.

The value depends on $O$. Let another point $O'$ be at position $\vec d$ from $O$. Positions from it are $\vec r_i - \vec d$, and

$$
\vec L_{O'} = \sum_i(\vec r_i - \vec d)\times m_i\vec v_i = \vec L_O - \vec d\times\vec P ,
$$

where $\vec P = \sum_i m_i\vec v_i$ is the total momentum. When $\vec P = \vec 0$ the correction vanishes: **a system with zero total momentum has the same angular momentum about every point**.

## The theorem for systems

Split the force on particle $i$ into the external part $\vec F_i^\text{ext}$ and the internal forces $\vec F_{ij}$, each exerted on $i$ by another particle $j$. If $O$ is fixed in an inertial frame, the [theorem for one particle](angular-momentum-theorem.md), summed over all of them, gives

$$
\frac{\dd\vec L_O}{\dd t} = \sum_i\vec r_i\times\vec F_i^\text{ext} + \sum_i\sum_{j\neq i}\vec r_i\times\vec F_{ij} .
$$

In the double sum take together the two terms of each pair. By the [third law](../newtonian-dynamics/newtons-laws.md) $\vec F_{ji} = -\vec F_{ij}$, so

$$
\vec r_i\times\vec F_{ij} + \vec r_j\times\vec F_{ji} = (\vec r_i - \vec r_j)\times\vec F_{ij} .
$$

The vector $\vec r_i - \vec r_j$ lies along the line joining the particles. If the force does too, the product is zero. The left half of the figure shows why. Both forces of the pair lie on the same line, so both have the same lever arm $d$ from $O$, and their torques are equal and opposite. What remains is

$$
\frac{\dd\vec L_O}{\dd t} = \sum_i\vec r_i\times\vec F_i^\text{ext} = \vec\tau_O^\text{ext} .
$$

**The rate of change of the total angular momentum equals the total external torque**, in $\mathrm{N\,m}$, about the same point.

![Left: the two forces of an internal pair act along the same line, so they have the same lever arm $d$ about $O$ and opposite torques. Right: two skaters pass on parallel lines 1.0 m apart and grab a light pole. Before and after, the angular momentum is the same, although each skater's velocity now keeps changing.](../../../figures/mechanics/angular-momentum/internal-torques-and-skaters.svg)

The proof uses more than the third law in its simplest form. Equal and opposite forces that do *not* lie on the joining line would form a couple, and an isolated system could start to spin by itself. The extra condition, that the forces are central, is sometimes called the strong form of the third law. Gravity and electrostatic forces satisfy it. Magnetic forces between moving charges need not, and there the electromagnetic field carries the missing angular momentum.

## About the center of mass

The theorem was derived for a fixed point. Remarkably, it also holds about the [center of mass](../newtonian-dynamics/center-of-mass.md), even when that point accelerates. Let $\vec r_\text{cm}$ and $\vec v_\text{cm}$ be its position and velocity, $M$ the total mass, and write $\vec r_i = \vec r_\text{cm} + \vec r_i^{\,*}$ and likewise for the velocities. By definition of the center of mass, $\sum_im_i\vec r_i^{\,*} = \vec 0$ and $\sum_im_i\vec v_i^{\,*} = \vec 0$. Let

$$
\vec L_\text{cm} = \sum_i\vec r_i^{\,*}\times m_i\vec v_i^{\,*} .
$$

Differentiate. The term $\vec v_i^{\,*}\times m_i\vec v_i^{\,*}$ is zero, and $\dot{\vec v}_i^{\,*} = \vec a_i - \vec a_\text{cm}$, so

$$
\frac{\dd\vec L_\text{cm}}{\dd t} = \sum_i\vec r_i^{\,*}\times m_i\vec a_i - \Big(\sum_im_i\vec r_i^{\,*}\Big)\times\vec a_\text{cm} = \vec\tau_\text{cm}^\text{ext} .
$$

The second sum is zero by definition. In the first one $m_i\vec a_i$ is the force on particle $i$, and the internal forces cancel in pairs as before. This is why a thrown wrench can be treated as two separate problems: the motion of its center of mass under the net force, and the rotation about it under the net torque. Near the ground gravity has no torque about the center of mass, so without air the wrench keeps its $\vec L_\text{cm}$ while flying along a parabola.

## Orbital and spin parts

The two angular momenta are related by the second of [Koenig's theorems](koenigs-theorems.md):

$$
\vec L_O = \vec r_\text{cm}\times M\vec v_\text{cm} + \vec L_\text{cm} .
$$

The first term is the **orbital** part, that of the whole mass moving with the center of mass. The second is the **spin**, which does not depend on $O$. For the Earth going around the Sun the orbital part is $5.97\times10^{24}\times1.496\times10^{11}\times2.98\times10^4 = 2.7\times10^{40}\unit{kg\,m^2/s}$. With a moment of inertia of about $8.0\times10^{37}\unit{kg\,m^2}$ and one turn per sidereal day, the spin is $5.8\times10^{33}\unit{kg\,m^2/s}$, more than four million times smaller.

## Worked example: two skaters and a pole

Two skaters glide on smooth ice in opposite directions, on parallel lines $1.0\unit{m}$ apart. One has $50\unit{kg}$ and $3.0\unit{m/s}$, the other $75\unit{kg}$ and $2.0\unit{m/s}$. As they pass, both grab the ends of a light pole $1.0\unit{m}$ long. What happens?

1. *Total momentum.* $50\times3.0 - 75\times2.0 = 0$, so the center of mass is at rest. It lies on the pole, $0.60\unit{m}$ from the lighter skater and $0.40\unit{m}$ from the heavier.
2. *Angular momentum before.* About the center of mass, $50\times3.0\times0.60 + 75\times2.0\times0.40 = 150\unit{kg\,m^2/s}$, both contributions in the same sense.
3. *After.* The ice exerts no torque about a vertical axis, and the forces along the pole are internal. The pair rotates with [moment of inertia](../rigid-body/moment-of-inertia.md) $I = 50\times0.60^2 + 75\times0.40^2 = 30\unit{kg\,m^2}$, so $\omega = L/I = 5.0\unit{rad/s}$.
4. *Pulling in.* If they now shorten the distance to $0.80\unit{m}$, $I$ falls by the factor $0.80^2$ to $19.2\unit{kg\,m^2}$ and $\omega$ rises to $7.8\unit{rad/s}$.

**Check.** Since $\vec P = \vec 0$, any other point must give the same $L$. About a point on the path of the lighter skater only the heavier one counts: $75\times2.0\times1.0 = 150\unit{kg\,m^2/s}$. The kinetic energy is not protected in this way. It is $375\unit{J}$ before and just after the grab, and $586\unit{J}$ after pulling in. The difference of $211\unit{J}$ is work done by the skaters' arms, which are internal.

## Consequences

- **A falling cat** can land on its feet starting upside down with no rotation at all. Its total angular momentum stays zero. It bends and turns its front and rear halves so that their contributions cancel, and ends up with a new orientation, not with a spin.
- **A helicopter's** engine drives the main rotor one way, and the reaction would turn the body the other way. The tail rotor pushes on the air, which supplies an external torque.
- **A collapsing gas cloud** that keeps its angular momentum must turn faster as it shrinks, and flattens into a disc. To form a star, the gas at the centre has to pass most of its angular momentum outwards.

## Common mistakes

- **"Internal forces cancel, so they do nothing."** They cancel in the total. Each part can gain angular momentum at the expense of the others, and the kinetic energy can change.
- **Using any moving point.** The simple theorem holds for a fixed point and for the center of mass. An accelerating pivot needs an extra term.
- **Forgetting the orbital part.** A body that does not rotate still has angular momentum about a point off its line of motion.
- **Thinking that zero net force means constant $\vec L$.** Two opposite external forces on different lines have a net torque.

## Connections

This page combines [systems of particles](../newtonian-dynamics/systems-of-particles.md) with the law for one particle, and extends the [conservation of angular momentum](conservation-of-angular-momentum.md) to any isolated system. For a rigid body it leads to [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md) and to [Euler's equations](../rigid-body/eulers-equations.md); with both $\vec P$ and $\vec L$ constant and zero it gives the conditions of [static equilibrium](static-equilibrium.md).
