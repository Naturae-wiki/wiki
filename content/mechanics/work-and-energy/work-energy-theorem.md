---
id: mechanics/work-and-energy/work-energy-theorem
title: "Work-energy theorem"
summary: "The total work on a particle equals the change in its kinetic energy."
prerequisites: [mechanics/work-and-energy/kinetic-energy, mechanics/work-and-energy/work-of-a-variable-force]
tags: [dynamics, energy, work]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.1 \"Work, Power, and the Work–Energy Theorem\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Energy transferred to a particle\"."
aliases: ["teorema dell'energia cinetica", teorema delle forze vive]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Newton's second law tells you how the velocity changes from one instant to the next. Often that is more than you want to know. If the question is "how fast is the sled at the bottom of the hill?", the time it takes and the direction it faces along the way are of no interest. The **work-energy theorem** gives a shortcut: add up the work done by all the forces along the path, and the total is exactly the change in kinetic energy. Think of kinetic energy as an account balance and of work as the deposits and withdrawals; the final balance depends only on their sum.

## Statement

Let a particle of constant mass $m$, in kilograms, move from $A$ to $B$ along any path, in an inertial frame. Let $\vec F_\text{net}$ be the sum of all the forces on it, in newtons, and $v_A$, $v_B$ its speeds at the two ends, in metres per second. Then

$$
W_\text{net} = \int_A^B\vec F_\text{net}\cdot\dd\vec r = K_B - K_A = \tfrac12mv_B^2 - \tfrac12mv_A^2 ,
$$

where $K$ is the [kinetic energy](kinetic-energy.md) and the integral is the [work of a variable force](work-of-a-variable-force.md) along the path actually followed. Both sides are in joules. Nothing is assumed about the forces: they may be constant or not, and conservative or not.

## Proof

Start from Newton's second law, $\vec F_\text{net} = m\,\dd\vec v/\dd t$. During a time $\dd t$ the particle moves by $\dd\vec r = \vec v\,\dd t$, so the integral along the path becomes an integral over time:

$$
W_\text{net} = \int_{t_A}^{t_B}m\,\frac{\dd\vec v}{\dd t}\cdot\vec v\,\dd t .
$$

The product rule applied to $\vec v\cdot\vec v = v^2$ gives

$$
\frac{\dd}{\dd t}(\vec v\cdot\vec v) = \frac{\dd\vec v}{\dd t}\cdot\vec v + \vec v\cdot\frac{\dd\vec v}{\dd t} = 2\,\frac{\dd\vec v}{\dd t}\cdot\vec v .
$$

Since $m$ is constant, the integrand is therefore the derivative of $\tfrac12mv^2$, and the integral of a derivative is the difference between the end values:

$$
W_\text{net} = \int_{t_A}^{t_B}\frac{\dd}{\dd t}\left(\tfrac12mv^2\right)\dd t = \tfrac12mv_B^2 - \tfrac12mv_A^2 .
$$

Read before integrating, the same calculation says $\dd K/\dd t = \vec F_\text{net}\cdot\vec v$: the rate of change of kinetic energy is the [power](power.md) of the net force. Only the component of the force along the velocity contributes. A perpendicular force bends the path and leaves the speed alone, which is why a satellite on a circular orbit keeps its speed although gravity pulls on it all the time.

## Reading it on a graph

For motion along a line the theorem has a picture. The net work is the signed area under the graph of $F(x)$, and that area is the change in $K$. Take a cart of mass $2.0\unit{kg}$ that passes $x = 0$ at $1.0\unit{m/s}$, moving towards positive $x$, under a net force $F = 12 - 4x$, with $F$ in newtons and $x$ in metres.

![Top: the net force on the cart against position. The area above the axis is positive work, +18 J, and the area below is negative work, −8 J. Bottom: the kinetic energy. It starts at 1 J, rises to 19 J where the force changes sign, and falls to 11 J at x = 5 m; its slope at each point is the force above.](../../../figures/mechanics/work-and-energy/force-area-and-kinetic-energy.svg)

The initial kinetic energy is $\tfrac12\cdot2.0\cdot1.0^2 = 1\unit{J}$. Up to $x = 3\unit{m}$ the area is a triangle, $\tfrac12\cdot3\cdot12 = 18\unit{J}$, so $K = 19\unit{J}$ and $v = \sqrt{2\cdot19/2.0} = 4.4\unit{m/s}$. From there to $x = 5\unit{m}$ the force is negative and the area is $-\tfrac12\cdot2\cdot8 = -8\unit{J}$, so $K = 11\unit{J}$ and $v = 3.3\unit{m/s}$. The cart is fastest where the force vanishes, not where the force is largest: as long as the force points forward, the cart is still gaining. Finding the same speeds from $F = ma$ would mean solving a differential equation for $x(t)$ first.

## Worked example: a sled with friction

A sled slides down a slope of length $L = 12\unit{m}$ inclined at $25^\circ$. It starts at $v_A = 2.0\unit{m/s}$, and the coefficient of kinetic friction is $\mu_k = 0.10$. How fast is it at the bottom?

Three forces act. Dividing each work by the mass $m$, which is not given:

- weight: $gL\sin25^\circ = 9.81\cdot12\cdot0.4226 = 49.8\unit{J/kg}$;
- friction, of magnitude $\mu_kmg\cos25^\circ$ and opposite to the motion: $-\mu_kgL\cos25^\circ = -10.7\unit{J/kg}$;
- normal force: zero, since it is perpendicular to the motion.

The theorem gives $\tfrac12v_B^2 = \tfrac12\cdot2.0^2 + 49.8 - 10.7 = 41.1\unit{J/kg}$, so $v_B = \sqrt{2\cdot41.1} = 9.1\unit{m/s}$. The mass has cancelled.

**Check.** The acceleration along this [inclined plane](../newtonian-dynamics/inclined-plane.md) is constant, $g(\sin25^\circ - \mu_k\cos25^\circ) = 3.26\unit{m/s^2}$, and $v_B^2 = v_A^2 + 2aL = 4.0 + 2\cdot3.26\cdot12 = 82.2\unit{m^2/s^2}$ gives the same $9.1\unit{m/s}$. Without friction the speed would be $10.2\unit{m/s}$, higher, as it should be.

## Systems of particles

For a system, write the theorem for each particle and add. The total then contains the work of **all** forces, internal as well as external:

$$
\sum_iW_i^\text{ext} + \sum_iW_i^\text{int} = \Delta K .
$$

Internal forces come in opposite pairs, so they cancel from the total momentum. They need not cancel from the energy, because the two particles of a pair may undergo different displacements. Two skaters of $60\unit{kg}$ and $40\unit{kg}$, at rest, push each other apart; they leave at $0.80\unit{m/s}$ and $1.2\unit{m/s}$. The total momentum is still zero, since $60\cdot0.80 = 40\cdot1.2$, but the kinetic energy has grown from zero to $19 + 29 = 48\unit{J}$, all of it from internal forces. In a rigid body the distances between particles are fixed, and there the internal works do add up to zero.

## Limits and common mistakes

- **Leaving out a force.** The theorem needs the *net* work. The work of one force alone is not $\Delta K$, unless the others do none.
- **Confusing it with energy conservation.** The theorem holds with friction, motors and pushing hands. [Conservation of mechanical energy](conservation-of-mechanical-energy.md) is a special case that needs conservative forces.
- **Applying it to a deformable body as if it were a particle.** When you jump, the floor does no work on you, because the soles of your feet do not move while it pushes. Yet your centre of mass gains speed. The relation $\int\vec F^\text{ext}\cdot\dd\vec r_\text{cm} = \Delta\left(\tfrac12Mv_\text{cm}^2\right)$ is true, as it follows from $\vec F^\text{ext} = M\vec a_\text{cm}$, but its left side is not the work done on you. The energy comes from your muscles.
- **Accelerating frames and changing mass.** In a non-inertial frame the work of the [fictitious forces](../kinematics/fictitious-forces.md) must be included. For [variable-mass systems](../newtonian-dynamics/variable-mass-systems.md), such as rockets, the proof above fails because $m$ cannot be taken inside the derivative.
- **Expecting a direction or a time.** The theorem is one scalar equation. It gives the speed, and nothing else.

## Connections

The theorem ties together [work](work.md), its extension to variable forces, and kinetic energy. When the work of some forces can be written as the drop of a [potential energy](potential-energy.md), it turns into a conservation law. When it cannot, it gives the balance for [non-conservative forces](work-of-non-conservative-forces.md).
