---
id: mechanics/work-and-energy/energy-diagrams
title: "Energy diagrams"
summary: "Reading one-dimensional motion from a potential-energy curve: turning points and allowed regions."
prerequisites: [mechanics/work-and-energy/force-and-potential-energy, mechanics/work-and-energy/conservation-of-mechanical-energy]
tags: [dynamics, energy, one-dimensional-motion]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, sections \"Equilibrium and stability\" and \"Predicting the direction of motion\"."
aliases: ["diagrammi dell'energia", "diagrammi dell'energia potenziale"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
To predict how a body moves one usually solves an equation of motion. For motion along a line under a conservative force, a drawing is often enough. Plot the potential energy $U(x)$, draw a horizontal line at the height of the total energy $E$, and read off where the body can go, where it turns back, where it is fastest and which way it is pushed. The picture to keep in mind is a ball rolling without friction on a track that has the shape of the graph: it speeds up in the valleys, slows down on the slopes and cannot climb higher than it started. This page explains how to read such a diagram and works through one with real numbers.

## Four rules for reading the diagram

A body of mass $m$, in kilograms, moves along $x$ under a force with [potential energy](potential-energy.md) $U(x)$, in joules. [Conservation of mechanical energy](conservation-of-mechanical-energy.md) says that $\tfrac12mv^2 + U(x) = E$ is constant, so

$$
\tfrac12mv^2 = E - U(x) .
$$

On the drawing, the kinetic energy is the vertical gap between the line $E$ and the curve $U$. Everything else follows.

1. **Allowed regions.** The left side cannot be negative, so the body can be only where $U(x) \le E$. Elsewhere is *forbidden*.
2. **Speed.** Solving for $v$, $|v| = \sqrt{2\,(E - U(x))/m}$. Within its region the body is fastest where $U$ is lowest.
3. **Turning points.** Where $U(x) = E$ the speed is zero. If the curve is sloping there, the body reverses.
4. **Force.** $F = -\dd U/\dd x$: the body is always pushed downhill on the curve, and more strongly where the curve is steeper. See [force from potential energy](force-and-potential-energy.md).

Why does the body reverse at a turning point, and not simply stop? The slope of $U$ is not zero there, so by rule 4 a force still acts, and it points back into the allowed region. A ball thrown upwards has zero speed at the top but not zero acceleration.

![A potential-energy curve with two energy levels: at $E_1$ the body is trapped in the well between two turning points; at $E_2$ it can escape to the right.](../../../figures/mechanics/work-and-energy/energy-diagram.svg)

## Bound and unbound motion

If the allowed region lies between two turning points, the motion is **bound**: the body goes back and forth for ever. The energy $E_1$ in the figure is of this kind. If the region stretches to infinity, the motion is **unbound**. With energy $E_2$ the body comes in from the right, turns around once at the steep wall, and leaves for good. The same curve allows both, and the energy decides.

**How long does one oscillation take?** From rule 2, a small step $\dd x$ takes the time $\dd t = \dd x/|v|$. The trip from the left turning point $x_1$ to the right one $x_2$ and the trip back take equal times, since the speed at each point is the same both ways. Hence the period is

$$
T = 2\int_{x_1}^{x_2}\frac{\dd x}{\sqrt{2\,(E - U(x))/m}} .
$$

The integrand becomes infinite at the ends, where the body is slow, but the area under it stays finite as long as the curve crosses the line $E$ at an angle. For the parabola $U = \tfrac12kx^2$ the integral gives $T = 2\pi\sqrt{m/k}$, the same for every energy. For other wells the period changes with $E$.

## Worked example: a well next to a hill

A body of mass $m = 2.0\unit{kg}$ has the potential energy

$$
U(x) = 3x - x^3 ,
$$

in joules, with $x$ in metres. The slope $\dd U/\dd x = 3 - 3x^2$ vanishes at $x = -1\unit{m}$, the bottom of a well with $U = -2\unit{J}$, and at $x = +1\unit{m}$, the top of a hill with $U = +2\unit{J}$. Beyond the hill the curve falls without end.

![Top: the potential energy and two total energies, 0 (solid) and 3 J (dashed). For zero energy the body can be in the shaded regions only: in the well, or beyond the hill. Bottom: the velocity at each position for the same energies. In the well the motion is a closed loop; beyond the hill it is an open curve; at 3 J the body comes in from the right, crosses hill and well, turns back at −2.1 m and leaves again.](../../../figures/mechanics/work-and-energy/well-barrier-and-speed.svg)

**Energy $E = 0$.** The turning points solve $3x - x^3 = x(3 - x^2) = 0$, so $x = -\sqrt3$, $0$ and $+\sqrt3$. There are two separate allowed regions: the well, from $-1.73\unit{m}$ to $0$, and everything beyond $+1.73\unit{m}$. The strip between them is forbidden. A body that starts in one region never reaches the other, although both have the same energy.

In the well, the greatest kinetic energy is $0 - (-2) = 2\unit{J}$, at $x = -1\unit{m}$, where $|v| = \sqrt{2\cdot2/2.0} = 1.4\unit{m/s}$. At the turning point $x = 0$ the force is $-3\unit{N}$ and at $x = -\sqrt3$ it is $+6\unit{N}$: both point back into the well. Computing the integral numerically, the period is $T = 3.98\unit{s}$.

**Energy $E = 3\unit{J}$.** Now the line lies above the hill, and only one turning point is left, at $x = -2.10\unit{m}$. A body coming from the right slows down to $1.0\unit{m/s}$ over the hilltop, speeds up to $2.2\unit{m/s}$ over the well, turns, and goes back the way it came.

**Escape.** To leave the well a body resting at its bottom needs more than the height of the hill above it, $2 - (-2) = 4\unit{J}$, that is a kick to more than $\sqrt{2\cdot4/2.0} = 2.0\unit{m/s}$. The lower panel of the figure shows the same facts in another way: closed loops for bound motion, open curves for unbound motion.

## Two limiting cases

**Near the bottom.** For small energies above the minimum the well is nearly a parabola, with stiffness $U''(-1) = 6\unit{N/m}$. The period tends to $2\pi\sqrt{m/U''} = 2\pi\sqrt{2.0/6} = 3.63\unit{s}$, the value for [small oscillations](../oscillations/small-oscillations.md). At $E = 0$ it was already $10\,\%$ longer.

**Near the hilltop.** For $E = 1.9\unit{J}$ the period is $5.6\unit{s}$, and for $1.99\unit{J}$ it is $7.0\unit{s}$. As $E$ approaches the height of the hill it grows without limit. At exactly $E = 2\unit{J}$ the body creeps towards the top ever more slowly and never arrives. Here the line $E$ only touches the curve: the force vanishes there together with the speed. This is the exception to the rule that the body reverses.

## The same picture elsewhere

- **Molecules.** The potential energy of two atoms, as a function of their distance, looks like the first figure: steep repulsion when close, a minimum at the bond length, a flat curve far away. Below the flat level the atoms vibrate and form a molecule; above it they fly apart. For two hydrogen atoms the energy needed to separate them is about $4.5\unit{eV}$.
- **Orbits.** The distance of a planet from the Sun obeys the same rules if $U$ is replaced by an [effective potential](../gravitation-and-central-forces/effective-potential.md), which includes the kinetic energy of the motion around the Sun. Bound orbits are ellipses; unbound ones are hyperbolas or, at exactly zero energy, parabolas.
- **Equilibrium.** Where the curve is flat the force vanishes. Valleys are stable and hilltops unstable, as explained in [stability of equilibrium](stability-of-equilibrium.md).

## Common mistakes and limits

- **Taking the curve for the path.** The ball on a track is only an analogy. The body moves along the $x$ axis; the height in the diagram is an energy.
- **Thinking that the force is zero at a turning point.** The speed is zero there, not the force.
- **Reading meaning into $U = 0$.** Shifting $U$ and $E$ by the same constant changes nothing. Only the gap counts.
- **Letting the body jump.** Enough energy on the other side of a hill is no help if the hill itself is higher than $E$.
- **Friction.** With friction $E$ is not constant. The line sinks as the body moves, and a trapped body ends up at rest, usually at or near the bottom of a well.
- **More dimensions.** In a plane or in space, $U \le E$ still marks the allowed region. But the body need not reach the boundary and stop there: it can turn sideways first.
- **Quantum mechanics.** For very light particles the edges are not sharp. An electron can be found a little way inside a forbidden region and can pass through a thin hill, an effect called *tunnelling*, which the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md) estimates.

## Connections

The page combines [force from potential energy](force-and-potential-energy.md) with [energy conservation](conservation-of-mechanical-energy.md). The bound case leads to [anharmonic oscillations](../oscillations/anharmonic-oscillations.md), where the period depends on the energy, and the loops in the lower panel are the first example of motion in phase space, the setting of [Hamiltonian mechanics](../hamiltonian-mechanics/hamiltons-equations.md).
