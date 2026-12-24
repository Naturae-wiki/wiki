---
id: mechanics/work-and-energy/conservation-of-mechanical-energy
title: "Conservation of mechanical energy"
summary: "With only conservative forces doing work, kinetic plus potential energy is constant."
prerequisites: [mechanics/work-and-energy/potential-energy, mechanics/work-and-energy/work-energy-theorem]
tags: [dynamics, energy, conservation-laws]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.2 \"Mechanical Energy and Conservation of Energy\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Work and Potential Energy\"."
aliases: ["conservazione dell'energia meccanica"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A roller-coaster car needs an engine only once, to climb the first hill, if friction is small. After that it rises and falls, slows down and speeds up, and at each moment its speed is fixed by its height alone. What it loses in one form of energy it gains in the other: height turns into speed and speed back into height, while the total stays the same. This is **conservation of mechanical energy**. It is a "before and after" tool: it links the speeds and positions at two points without asking what happened in between.

## Statement

The **mechanical energy** of a body of mass $m$ is the sum of its [kinetic energy](kinetic-energy.md) $K$ and its [potential energy](potential-energy.md) $U$, all in joules. If the only forces that do work on the body are [conservative](conservative-forces.md), with a potential energy that does not depend explicitly on time, then

$$
E = K + U = \tfrac12mv^2 + U(\vec r) = \text{const} ,
$$

or, between any two points $A$ and $B$ of the motion,

$$
\tfrac12mv_A^2 + U_A = \tfrac12mv_B^2 + U_B .
$$

Here $v$ is the speed and $U$ the sum of the potential energies of all the conservative forces, for example gravity and a spring. Other forces may act, provided that they do no work: the [normal force](../newtonian-dynamics/normal-force.md) of a fixed track or the tension of a pendulum string is perpendicular to the motion and changes nothing in the balance.

## Two proofs

**From work.** By the [work-energy theorem](work-energy-theorem.md) the total work equals $\Delta K$. By the definition of potential energy, the work of the conservative forces equals $-\Delta U$. If no other force does work, $\Delta K = -\Delta U$, so $\Delta(K + U) = 0$.

**From Newton's law.** Differentiate $E$ along the motion, using the chain rule for $U(\vec r(t))$:

$$
\frac{\dd E}{\dd t} = m\vec v\cdot\vec a + \nabla U\cdot\vec v = \vec v\cdot\left(m\vec a + \nabla U\right) .
$$

The net force is $m\vec a = -\nabla U + \vec N$, where $\vec N$ stands for the forces that do no work, so the bracket equals $\vec N$ and $\dd E/\dd t = \vec v\cdot\vec N = 0$.

The second proof shows where the condition on time enters. If $U$ also depended on $t$, as for a spring whose stiffness is being changed, the chain rule would add a term and $\dd E/\dd t = \partial U/\partial t$, which is not zero. Energy is conserved because the forces are the same today as yesterday, an idea that [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md) makes general.

## Worked example: a track with a loop

A car of mass $500\unit{kg}$ starts from rest at a height of $20\unit{m}$ and runs without friction through a loop of radius $R = 7.0\unit{m}$ and over a hill of $12\unit{m}$. Treat the car as a point, and put $U = mgh = 0$ at the bottom. The total energy is fixed by the start:

$$
E = mgh_0 = 500\cdot9.81\cdot20 = 98.1\unit{kJ} .
$$

At any height $h$, $\tfrac12mv^2 = mg(h_0 - h)$, so

$$
v = \sqrt{2g(h_0 - h)} .
$$

![Top: the track, to scale, with four positions of the car. Bottom: how the same total energy, 98.1 kJ, is split between potential energy U (light) and kinetic energy K (dark) at each position. The bars always reach the same height.](../../../figures/mechanics/work-and-energy/energy-bars-along-a-track.svg)

At the bottom, $v = \sqrt{2\cdot9.81\cdot20} = 19.8\unit{m/s}$. At the top of the loop, $h = 2R = 14\unit{m}$, the potential energy is $68.7\unit{kJ}$, the kinetic energy $29.4\unit{kJ}$ and the speed $10.8\unit{m/s}$. On the last hill the speed is $12.5\unit{m/s}$. Neither the mass nor the shape of the track enters the speeds.

**Does the car stay on the loop?** Energy alone cannot say; Newton's law is also needed. At the top both the weight and the normal force $N$ of the track point down, towards the centre, so $mg + N = mv^2/R$. The track can only push, so $N \ge 0$ requires $v^2 \ge gR$. With $v^2 = 2g(h_0 - 2R)$ this becomes

$$
2g(h_0 - 2R) \ge gR \quad\Longrightarrow\quad h_0 \ge \tfrac52R .
$$

Here $\tfrac52R = 17.5\unit{m}$, and the car starts at $20\unit{m}$, so it passes. The slowest speed allowed at the top is $\sqrt{gR} = 8.3\unit{m/s}$. Starting level with the top of the loop, at $2R$, would not be enough: the car would need to arrive there with zero speed, and it would leave the track before that.

## The pendulum, and a check

A bob on a string of length $L$ is released from rest at an angle $\theta_0$ from the vertical. At the start it is higher than the lowest point by $L - L\cos\theta_0$, so at the bottom

$$
v = \sqrt{2gL(1 - \cos\theta_0)} .
$$

With $L = 1.0\unit{m}$ and $\theta_0 = 30^\circ$ this is $1.62\unit{m/s}$. **Limits:** for $\theta_0 \to 0$ the speed goes to zero, as it must. For small angles $1 - \cos\theta_0 \approx \theta_0^2/2$, so $v \approx \theta_0\sqrt{gL}$, the maximum speed of the [simple pendulum](../oscillations/simple-pendulum.md) in harmonic motion. **Dimensions:** $gL$ is $[L]^2[T]^{-2}$, a speed squared.

The tension changes all the time and would make a direct use of Newton's law laborious. Here it never appears, because it does no work.

## Reading it from a potential curve

For motion along a line, plot $U(x)$ and draw a horizontal line at the height $E$. The gap between them is the kinetic energy.

![Energy of a body moving in a potential well: the total energy $E$ is constant, kinetic energy is the gap between $E$ and $U(x)$.](../../../figures/mechanics/work-and-energy/energy-exchange.svg)

The body is fastest where the curve is lowest. Where the curve meets the line, $K = 0$ and the body turns back. It cannot go further, because $K$ cannot be negative. [Energy diagrams](energy-diagrams.md) develop this into a full method.

## When it fails, and common mistakes

- **Friction, drag and inelastic impacts.** They turn mechanical energy into internal energy, and the change of $E$ equals the work of the [non-conservative forces](work-of-non-conservative-forces.md). Total energy is still conserved: that is the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md). A real car would pass the last hill more slowly than the figure says.
- **"No external force, so $E$ is conserved."** That is the condition for momentum. A sticky collision of two isolated bodies conserves momentum and loses mechanical energy, while a falling stone conserves mechanical energy and gains momentum.
- **Forgetting a store.** With a spring and gravity together, $U$ must contain both terms.
- **Forgetting that $E$ belongs to a frame and a zero.** Its value depends on both choices, and only its constancy is physical. In a frame where the track moves, the normal force does work, and the balance must include it.
- **Asking it for times or directions.** One scalar equation gives a speed. For *when*, return to the equation of motion.

## Connections

The law combines the work-energy theorem with potential energy. For a system of particles it holds in the same form, with $K$ summed over the particles and $U$ including the interaction of every pair, counted once. It is used throughout mechanics, from the [energy of the harmonic oscillator](../oscillations/energy-of-the-harmonic-oscillator.md) to [escape velocity](../gravitation-and-central-forces/escape-velocity.md) and [orbital energy](../gravitation-and-central-forces/orbital-energy.md).
