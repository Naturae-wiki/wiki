---
id: mechanics/work-and-energy/stability-of-equilibrium
title: "Stability of equilibrium"
summary: "Stable, unstable and neutral equilibrium from the curvature of the potential energy."
prerequisites: [mechanics/work-and-energy/energy-diagrams]
tags: [dynamics, energy, equilibrium]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Equilibrium and stability\": stable, unstable and neutral equilibria from U(x)."
aliases: ["stabilità dell'equilibrio"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A marble can rest at the bottom of a bowl, on top of an upturned bowl, or on a flat table. In all three places the forces cancel, but the three rests are not alike. Nudge the marble and in the first case it comes back, in the second it runs away, in the third it simply stays at its new place. No real body is ever perfectly undisturbed, so this difference decides which positions of rest are actually seen. The shape of the potential energy around the point gives the answer: valleys are stable and hilltops are not.

## Equilibrium points

A body moves along $x$, in metres, under a conservative force with potential energy $U(x)$, in joules. An **equilibrium** is a position $x_0$ where the force is zero, so that a body placed there at rest stays there. Since [the force is minus the slope](force-and-potential-energy.md) of $U$,

$$
F(x_0) = -\frac{\dd U}{\dd x}(x_0) = 0 .
$$

On the graph these are the points with a horizontal tangent. The equilibrium is **stable** if the body, displaced a little and released, or given a small push, stays close to $x_0$. How close can be made as small as one likes by making the disturbance small. Otherwise it is **unstable**. A special case is **neutral** equilibrium, where all the neighbouring points are equilibria too: a displaced body stays at its new place, but one that is pushed drifts away at constant speed.

![Stable, unstable and neutral equilibrium: a minimum, a maximum and a flat stretch of the potential energy.](../../../figures/mechanics/work-and-energy/equilibrium-types.svg)

## The curvature test

Near $x_0$ expand $U$ in a Taylor series with $q = x - x_0$. The linear term is missing because $U'(x_0) = 0$:

$$
U \approx U(x_0) + \tfrac12U''(x_0)\,q^2, \qquad F = -\frac{\dd U}{\dd q} \approx -U''(x_0)\,q .
$$

For a body of mass $m$, in kilograms, Newton's law is $m\ddot q = -U''(x_0)\,q$. The sign of the curvature $U''(x_0)$, in $\mathrm{J/m^2} = \mathrm{N/m}$, decides.

- **$U'' > 0$, a minimum.** The force points back to $x_0$. The solutions are oscillations with angular frequency $\omega = \sqrt{U''(x_0)/m}$, the [small oscillations](../oscillations/small-oscillations.md) about the point. The equilibrium is stable.
- **$U'' < 0$, a maximum.** The force points away. With $\lambda = \sqrt{-U''(x_0)/m}$, a body released from rest at $q_0$ follows $q = q_0\cosh\lambda t$: substituting, $\ddot q = \lambda^2q$. After a time of a few $1/\lambda$ the displacement grows as $e^{\lambda t}$, until the approximation fails. The equilibrium is unstable.
- **$U'' = 0$.** The test is silent and higher terms decide. The point $x = 0$ is stable for $U = cx^4$ with $c > 0$, and unstable for $U = cx^3$, where the body escapes to one side.

## Why a minimum is stable

The curvature test uses an approximation. A direct argument from energy does not, and it covers the case $U'' = 0$ as well.

Suppose $U$ is continuous and has a strict local minimum at $x_0$. Choose a small distance $\delta$, as small as you like, such that $U(x) > U(x_0)$ for every other $x$ within $\delta$ of $x_0$. Let $U_1$ be the smaller of the two values $U(x_0 - \delta)$ and $U(x_0 + \delta)$; then $U_1 > U(x_0)$. Start the body inside this interval with total energy $E < U_1$. To leave, it would have to pass an end of the interval, where $U \ge U_1 > E$ would make its kinetic energy negative. So it never leaves. A small enough disturbance always gives $E < U_1$, and that is stability.

Friction against surroundings at rest does not spoil the argument, since it only lowers $E$. It improves the result: with viscous friction, and no other equilibrium nearby, the oscillations die out and the body settles at $x_0$.

## Worked example: a rod held up by a spring

A mass $m$ sits at the top of a light rod of length $L = 0.50\unit{m}$. The foot of the rod is hinged to the ground, and a torsion spring of constant $\kappa = 4.0\unit{N\,m/rad}$ pulls it back to the vertical. Gravity tries to tip the rod and the spring to right it. With $\theta$ the tilt in radians,

$$
U(\theta) = \tfrac12\kappa\theta^2 + mgL\cos\theta .
$$

Setting the derivative to zero gives the equilibria, and the second derivative tests them:

$$
\frac{\dd U}{\dd\theta} = \kappa\theta - mgL\sin\theta = 0, \qquad \frac{\dd^2U}{\dd\theta^2} = \kappa - mgL\cos\theta .
$$

The upright position $\theta = 0$ is always an equilibrium. Its curvature is $\kappa - mgL$, so the test finds it stable for masses below the critical value

$$
m_\text{c} = \frac{\kappa}{gL} = \frac{4.0}{9.81\cdot0.50} = 0.815\unit{kg} .
$$

![Left: the rod with its mass and torsion spring. Right: potential energy against tilt for three masses. At 0.60 kg the upright position is a minimum. At 0.815 kg the curve is flat at the bottom. At 1.0 kg the upright position is a maximum, marked by an open circle, and two new minima have appeared at 62° on either side.](../../../figures/mechanics/work-and-energy/spring-held-pendulum.svg)

- **$m = 0.60\unit{kg}$.** The curvature is $4.0 - 2.94 = 1.06\unit{J/rad^2}$, positive. For an angle, the moment of inertia $mL^2 = 0.15\unit{kg\,m^2}$ takes the place of the mass, so $\omega = \sqrt{1.057/0.15} = 2.65\unit{rad/s}$: the rod sways with a period of $2.4\unit{s}$. Without gravity it would be $1.2\unit{s}$; approaching the critical mass makes it slower and slower.
- **$m = 1.0\unit{kg}$.** The curvature is $4.0 - 4.905 = -0.905\unit{J/rad^2}$, and $\lambda = \sqrt{0.905/0.25} = 1.90\unit{s^{-1}}$. A tilt of $1^\circ$ becomes $10^\circ$ when $\cosh\lambda t = 10$, after $1.6\unit{s}$. The equation $\sin\theta/\theta = \kappa/(mgL) = 0.815$ has the solutions $\theta = \pm62^\circ$, where the curvature is $+1.70\unit{J/rad^2}$: with some friction the rod ends up leaning on one side.
- **$m = m_\text{c}$.** Now $U'' = 0$, but $\cos\theta \approx 1 - \theta^2/2 + \theta^4/24$ leaves $U - U(0) \approx \kappa\theta^4/24$, a minimum. The upright rod is still stable, though only just.

As the mass grows, one stable position turns into an unstable one with two stable ones beside it. This is a [bifurcation](../nonlinear-dynamics-and-chaos/bifurcations.md), and a thin column that buckles under too large a load behaves in a similar way.

## More than one direction

In a plane or in space, equilibrium requires $\nabla U = 0$, and the curvature becomes the matrix of second derivatives, the *Hessian*. If all its eigenvalues are positive, the point is a minimum and stable. If at least one is negative, $U$ falls along some direction and the equilibrium is unstable. With eigenvalues of both signs the point is a **saddle**, like a mountain pass. If the smallest eigenvalue is zero, the test is again silent: $x^2 + y^4$ has a minimum at the origin all the same.

One direction is enough to lose stability. A marble in a gutter that is bent downwards at both ends is held sideways, yet it runs away lengthways.

## Common mistakes and limits

- **"In equilibrium, so it stays."** A pencil balanced on its point is in equilibrium. It is just never seen.
- **"Stable means it cannot be moved out."** Stability concerns small disturbances. A push that supplies more energy than the height of the nearest barrier takes the body out of its valley, as [energy diagrams](energy-diagrams.md) show.
- **Taking rest as a proof of a minimum.** With static friction a block can rest on a slope, where $U$ has no minimum at all.
- **Extending the rule to moving frames.** The test holds for conservative forces in an inertial frame. In a rotating frame the Coriolis force can keep a body near a *maximum*, as at two of the [Lagrange points](../gravitation-and-central-forces/lagrange-points.md).

## Connections

The page builds on energy diagrams. For systems with friction or driving, where there may be no potential energy, stability is studied from the equations of motion near [fixed points](../nonlinear-dynamics-and-chaos/fixed-points.md). For an extended body under gravity the rule becomes a statement about the height of its [centre of gravity](../angular-momentum/center-of-gravity.md).
