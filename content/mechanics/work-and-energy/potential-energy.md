---
id: mechanics/work-and-energy/potential-energy
title: "Potential energy"
summary: "The energy of configuration associated with a conservative force, defined up to a constant."
prerequisites: [mechanics/work-and-energy/conservative-forces]
tags: [dynamics, energy, potential-energy]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Potential Energy: Energy of Distance or Closeness\", \"All Energy is Potential or Kinetic\" and \"Work and Potential Energy\"."
aliases: [energia potenziale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Lift a book onto a shelf and the work you did seems to have vanished: the book is at rest, exactly as before. But let it fall, and the energy comes back as motion. While the book sat on the shelf, the energy was stored in the arrangement of things, in the fact that book and Earth were further apart than before. **Potential energy** is this energy of configuration. A stretched spring has it, and so do two magnets held apart. It works like money in a savings account: it does nothing visible, but its value can be withdrawn in full. Two facts carry the whole idea. Only *changes* of potential energy have physical meaning, and it exists only for [conservative forces](conservative-forces.md).

## Definition

Let $\vec F(\vec r)$ be a conservative force, in newtons, acting on a body at position $\vec r$. The change in its **potential energy** $U$, in joules, when the body moves from $A$ to $B$ is minus the work done by the force:

$$
\Delta U = U_B - U_A = -W_{A\to B} = -\int_A^B\vec F\cdot\dd\vec r .
$$

Because the force is conservative, the integral does not depend on the path, so $\Delta U$ depends only on the two points. For friction the integral would differ from one path to another, and no function of position could reproduce it. That is why there is no potential energy of friction.

**The minus sign** says that what the force gives, the store loses. When a stone falls, gravity does positive work and $U$ goes down. When you lift it slowly, gravity does negative work and $U$ goes up, by exactly the work your hand does if the stone starts and ends at rest.

## The zero is a free choice

The definition fixes only differences. Choose a reference point $O$, give it the value zero, and every other value follows:

$$
U(\vec r) = -\int_O^{\vec r}\vec F\cdot\dd\vec r .
$$

Another reference $O'$ gives another function $U'$. Splitting the path from $O'$ to $\vec r$ at $O$,

$$
U'(\vec r) = -\int_{O'}^{O}\vec F\cdot\dd\vec r - \int_O^{\vec r}\vec F\cdot\dd\vec r = C + U(\vec r) ,
$$

where $C$ is the same number for every $\vec r$. The constant drops out of every difference, and of the force, which is a derivative of $U$. So the choice is made for convenience: the floor or the ground for uniform gravity, the natural length for a spring, infinite separation for forces that fade away with distance.

## Worked example: a book, a table and a shelf

A book of mass $m = 2.0\unit{kg}$ can lie on the floor, on a table $0.80\unit{m}$ high or on a shelf $1.80\unit{m}$ high. The force is its weight, $-mg\,\uJ$, with $y$ measured upwards, so for a move from $y_A$ to $y_B$

$$
\Delta U = -\int_{y_A}^{y_B}(-mg)\,\dd y = mg\,(y_B - y_A) .
$$

![The same book at three heights, with its potential energy listed for three choices of the zero level: floor, table and shelf. Every single value changes with the choice, and some become negative, but the difference between table and shelf is 19.6 J in all three columns.](../../../figures/mechanics/work-and-energy/reference-level-choice.svg)

Moving it from the table to the shelf costs $\Delta U = 2.0\cdot9.81\cdot1.00 = 19.6\unit{J}$. The figure lists the values of $U$ for three choices of zero: on the shelf the book has $35.3$, $19.6$ or $0\unit{J}$, but the step is always the same.

If the book slides off the shelf and lands on the table, the $19.6\unit{J}$ becomes kinetic energy, and $\tfrac12mv^2 = 19.6\unit{J}$ gives $v = \sqrt{2\cdot19.6/2.0} = 4.4\unit{m/s}$, whichever column you use. **Check** with [free fall](../kinematics/free-fall.md) from rest through $1.00\unit{m}$: $v = \sqrt{2gh} = \sqrt{2\cdot9.81\cdot1.00} = 4.4\unit{m/s}$.

## A zero at infinity

For a force that weakens fast enough with distance (faster than $1/r$), the natural zero is far away. Take the [gravitational force](../gravitation-and-central-forces/universal-gravitation.md) of a mass $M$ on a mass $m$ at distance $r$, whose radial component is $-GMm/r^2$, with $G$ the gravitational constant. Setting $U = 0$ at infinity,

$$
U(r) = -\int_\infty^r\left(-\frac{GMm}{r'^2}\right)\dd r' = GMm\left[-\frac1{r'}\right]_\infty^r = -\frac{GMm}{r} .
$$

The value is negative everywhere. This is not a paradox: it says that the two bodies have less energy than when they are far apart, and that someone must supply $GMm/r$ to separate them. For one kilogram at the Earth's surface this is $6.26\times10^7\unit{J}$, about $63\unit{MJ}$.

The most common cases, each with its own page, are

| Force | $U$ | usual zero |
|---|---|---|
| uniform gravity | [$mgy$](gravitational-potential-energy-near-the-earth.md) | a chosen height |
| spring of constant $k$ | [$\tfrac12kx^2$](elastic-potential-energy.md) | natural length |
| universal gravitation | [$-GMm/r$](../gravitation-and-central-forces/gravitational-potential.md) | infinite distance |
| charges $q_1$, $q_2$ | $q_1q_2/(4\pi\varepsilon_0r)$ | infinite distance |

**Dimensions.** Each is a force times a length, for example $[k][L]^2 = [M][T]^{-2}[L]^2$, which is an energy.

## It belongs to the system

"The stone has potential energy" is shorthand. Two bodies at $\vec r_1$ and $\vec r_2$ exert opposite forces on each other: $\vec F$ on the first, $-\vec F$ on the second. When both move, the total work of the pair is

$$
\vec F\cdot\dd\vec r_1 - \vec F\cdot\dd\vec r_2 = \vec F\cdot\dd(\vec r_1 - \vec r_2) .
$$

Only the change of the *relative* position enters. The potential energy $U$ is therefore one number for the pair, to be counted once and not once for each body. When the stone falls, the Earth also moves towards it, but by so little that practically all the kinetic energy goes to the stone, and the shorthand does no harm. For two bodies of similar mass, such as a double star, it would.

## What is not potential energy

Potential energy is found at the microscopic level too, in the electrical attraction between the particles of a molecule and in the forces that bind a nucleus. But "stored energy" and "potential energy" are not the same thing. The energy of a compressed ideal gas is kinetic energy of its molecules, not potential energy: pushing the piston in makes them move faster, as [internal energy](../../thermodynamics/first-law/internal-energy.md) explains. A stretched rubber band pulls back mostly because its long molecules tend to coil up again as they jostle about, and not because their bonds are stretched. And chemical energy combines the electrical potential energy of electrons and nuclei with the kinetic energy of the electrons.

## Common mistakes

- **"Negative potential energy is impossible."** A negative value only means lower than the chosen zero. Kinetic energy cannot be negative; potential energy can.
- **Changing the zero halfway.** Any choice works, but the same one must be used throughout a calculation.
- **Counting gravity twice.** Either include the work of gravity or include $\Delta U$ in the balance, never both.
- **"Large $U$ means a large force."** The force depends on how fast $U$ changes from place to place, not on its value. This is the subject of [force from potential energy](force-and-potential-energy.md).
- **Giving friction a potential energy.** The work done against friction is not stored and does not come back when the motion is reversed.

## Connections

This page rests on conservative forces. Adding $U$ to the [kinetic energy](kinetic-energy.md) gives the quantity that stays constant in the [conservation of mechanical energy](conservation-of-mechanical-energy.md). The graph of $U$ against position, read as a landscape of hills and valleys, is the idea behind [energy diagrams](energy-diagrams.md) and [stability of equilibrium](stability-of-equilibrium.md).
