---
id: continuum-mechanics/continuum-kinematics/lagrangian-and-eulerian-descriptions
title: Lagrangian and Eulerian descriptions
summary: Describing a continuum by following material points or by observing fixed points of space, with the material derivative.
prerequisites: []
tags: [continuum-mechanics, kinematics, fluid-dynamics, material-derivative]
aliases: [descrizione lagrangiana ed euleriana]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Lagrangian and Eulerian specification of the flow field"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lagrangian_and_Eulerian_specification_of_the_flow_field"
    license: "CC-BY-SA-4.0"
    note: "Following parcels versus fixed points (boat and riverbank picture); time-independent labels; relation through the velocity; material derivative via the chain rule."
  - title: "Material derivative"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Material_derivative"
    license: "CC-BY-SA-4.0"
    note: "Definition as rate of change following the motion; local and advective (convective) terms; alternative names such as substantial and Lagrangian derivative."
---

A continuum, such as water in a river, air in the atmosphere or a rubber block being squeezed, is made of so many particles that we never track them one by one. We treat the material as a smooth distribution of **material points** instead, each with its own velocity, temperature and density. There are two natural ways to write down how such a body moves.

- In the **Lagrangian description** we label every material point once and for all and follow it. This is like sitting in a boat drifting down the river.
- In the **Eulerian description** we stand at a fixed point of space and record what passes by. This is like sitting on the bank and watching the water go past.

Both describe the same motion, and every result can be translated from one to the other. Solid mechanics mostly uses the Lagrangian description, because a solid has a reference shape that we care about. Fluid mechanics mostly uses the Eulerian one, because a fluid has no preferred shape and measuring instruments sit at fixed places. The bridge between the two is the **material derivative**, the rate of change seen by an observer who moves with the material.

## Material and spatial coordinates

Choose a **reference configuration**, usually the shape of the body at an initial time $t = 0$. Each material point is labelled by its position $\vec X$ in that configuration. The label never changes: $\vec X$ is the name of the point, not where it is now. Its components $X_1, X_2, X_3$ are called **material** (or Lagrangian) coordinates.

The **motion** is the map that tells where each point is at time $t$:

$$
\vec x = \vec\chi(\vec X, t), \qquad \vec\chi(\vec X, 0) = \vec X .
$$

The components $x_1, x_2, x_3$ of $\vec x$ are **spatial** (or Eulerian) coordinates: an ordinary fixed Cartesian frame. For a fixed label $\vec X$, the curve $t \mapsto \vec\chi(\vec X, t)$ is the trajectory of one material point, its **pathline**. Two different points can never occupy the same place at the same time, so for each $t$ the map can be inverted, $\vec X = \vec\chi^{-1}(\vec x, t)$: given a place and a time, we can tell which material point is there.

Any physical quantity can now be written in two ways. A temperature, for instance, is either

- a Lagrangian field $\hat T(\vec X, t)$: the temperature of the material point $\vec X$ at time $t$, or
- an Eulerian field $T(\vec x, t)$: the temperature at the place $\vec x$ at time $t$, whichever point happens to be there.

They are the same numbers with different arguments: $\hat T(\vec X, t) = T(\vec\chi(\vec X, t), t)$.

## Velocity and acceleration

The [velocity](../../mechanics/kinematics/velocity.md) of a material point is the time derivative of its position with its label held fixed:

$$
\hat{\vec v}(\vec X, t) = \frac{\partial \vec\chi(\vec X, t)}{\partial t}, \qquad
\hat{\vec a}(\vec X, t) = \frac{\partial^2 \vec\chi(\vec X, t)}{\partial t^2}.
$$

In the Lagrangian description this is just particle kinematics, applied to infinitely many particles at once. The Eulerian velocity field $\vec v(\vec x, t)$ is the same velocity expressed at the place where the point is: $\vec v(\vec\chi(\vec X, t), t) = \hat{\vec v}(\vec X, t)$. A weather map of wind arrows, or a velocity field computed on a fixed grid, is an Eulerian field.

Going from the Eulerian velocity back to the motion means solving an ordinary differential equation for each point,

$$
\frac{\dd \vec x}{\dd t} = \vec v(\vec x, t), \qquad \vec x(0) = \vec X,
$$

whose solution is $\vec x = \vec\chi(\vec X, t)$. Knowing $\vec v$ everywhere therefore determines all pathlines.

## The material derivative

Let $f(\vec x, t)$ be any Eulerian field. How fast does $f$ change for an observer travelling with a material point? Hold $\vec X$ fixed and differentiate $\hat f(\vec X, t) = f(\vec\chi(\vec X, t), t)$ with the chain rule. Each spatial coordinate $x_i = \chi_i(\vec X, t)$ changes at the rate $v_i$, so

$$
\frac{\partial \hat f}{\partial t}\bigg|_{\vec X}
= \frac{\partial f}{\partial t}\bigg|_{\vec x} + \sum_{i=1}^{3} \frac{\partial f}{\partial x_i}\,\frac{\partial \chi_i}{\partial t}
= \frac{\partial f}{\partial t} + \vec v\cdot\nabla f .
$$

This combination is the **material derivative**, written with a capital D:

$$
\frac{Df}{Dt} = \frac{\partial f}{\partial t} + \vec v\cdot\nabla f .
$$

It is also called the substantial, convective or Lagrangian derivative, or the derivative following the motion. The two terms have clear meanings.

- $\partial f/\partial t$ is the **local** rate of change: what a probe fixed at $\vec x$ records.
- $\vec v\cdot\nabla f$ is the **advective** (or convective) rate: the change a moving point sees simply because it is carried into regions where $f$ has different values. It is the [directional derivative](../../geometry/vector-and-tensor-calculus/gradient.md) of $f$ along $\vec v$ times the speed.

The same formula applies to each component of a vector field. Applied to the velocity itself it gives the acceleration of the material point in Eulerian form:

$$
\vec a = \frac{D\vec v}{Dt} = \frac{\partial \vec v}{\partial t} + (\vec v\cdot\nabla)\vec v,
\qquad a_i = \frac{\partial v_i}{\partial t} + \sum_j v_j\,\frac{\partial v_i}{\partial x_j}.
$$

The second term is nonlinear in $\vec v$. It is the origin of most of the difficulty of fluid dynamics, and it means a fluid can accelerate even when the flow is **steady**, that is when $\partial\vec v/\partial t = 0$ everywhere.

## Worked example: flow towards a wall

Consider the plane **stagnation-point flow** $\vec v = (kx,\, -ky)$ with $k = 0.5\unit{s^{-1}}$. Fluid comes down towards the wall $y = 0$ and spreads sideways. The field does not depend on time, so the flow is steady.

**Eulerian acceleration.** The local term vanishes, and the advective term gives

$$
a_x = v_x\frac{\partial v_x}{\partial x} + v_y\frac{\partial v_x}{\partial y} = (kx)(k) + 0 = k^2 x, \qquad
a_y = (kx)(0) + (-ky)(-k) = k^2 y .
$$

At the point $(2, 1)\unit{m}$ the velocity is $(1.0, -0.5)\unit{m/s}$ and the acceleration is $(0.5, 0.25)\unit{m/s^2}$, of magnitude $0.56\unit{m/s^2}$. A fixed probe at that point sees a perfectly constant velocity, yet every fluid particle passing it is accelerating.

**Lagrangian check.** Solving $\dot x = kx$, $\dot y = -ky$ with initial position $(X, Y)$ gives the motion

$$
x = X e^{kt}, \qquad y = Y e^{-kt}.
$$

Differentiating twice with $X, Y$ fixed gives $\ddot x = k^2 X e^{kt} = k^2 x$ and $\ddot y = k^2 y$: the same acceleration, as it must be. Eliminating $t$ gives $xy = XY$, so the pathlines are hyperbolas.

![A square patch of fluid in the stagnation-point flow v = (kx, −ky) with k = 0.5 per second, followed at t = 0, 1 and 2 s. The thin grey curves are streamlines, the hyperbolas xy = constant. The patch is stretched along x and squeezed along y but keeps its area of 0.25 square metres. The cross marks the fixed point (2, 1) m, where an Eulerian probe sees a constant velocity](../../../figures/continuum-mechanics/continuum-kinematics/material-patch-in-stagnation-flow.svg)

The figure follows a square patch of material with $0.5 \le X \le 1\unit{m}$ and $1.5 \le Y \le 2\unit{m}$. At $t = 2\unit{s}$ its width has grown by $e^{1} \approx 2.72$ and its height has shrunk by the same factor, so its area stays $0.25\unit{m^2}$. This matches the fact that the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of the velocity, $\partial_x(kx) + \partial_y(-ky) = 0$, is zero: the flow is incompressible. Shapes change, areas do not.

## Worked example: a cold wind

A forecaster's map is Eulerian. Suppose the air temperature falls by $3\unit{K}$ for every $100\unit{km}$ towards the north, and a $10\unit{m/s}$ wind blows from the north. Take $y$ pointing north. Then $\nabla T = (0,\, -3\times10^{-5})\unit{K/m}$ and $\vec v = (0,\, -10)\unit{m/s}$, so

$$
\vec v\cdot\nabla T = (-10)(-3\times10^{-5}) = 3\times10^{-4}\unit{K/s}.
$$

If each parcel of air kept its own temperature, $DT/Dt = 0$, a thermometer on the ground would read

$$
\frac{\partial T}{\partial t} = \frac{DT}{Dt} - \vec v\cdot\nabla T = -3\times10^{-4}\unit{K/s} \approx -1.1\unit{K}\text{ per hour}.
$$

The station cools although no air is losing heat: colder air is simply replacing warmer air. If sunshine also warms each parcel by $0.5\unit{K}$ per hour, then $DT/Dt = +0.5\unit{K/h}$ and the station sees about $-0.6\unit{K/h}$. Keeping the local and advective parts apart is what lets the forecaster separate heating from transport.

## Pathlines, streamlines and streaklines

Three families of curves are used to picture a flow.

- A **pathline** is the trajectory of one material point, $\vec\chi(\vec X, t)$ for fixed $\vec X$. It is a Lagrangian object.
- A **streamline** is, at one instant, a curve everywhere tangent to $\vec v(\vec x, t)$. It is an Eulerian snapshot and satisfies $\dd\vec x \times \vec v = \vec 0$.
- A **streakline** joins all the material points that have passed through one fixed place, like a line of dye released from a nozzle or smoke from a chimney.

In a **steady** flow the three coincide, as in the stagnation example, where pathlines and streamlines are both the hyperbolas $xy = \text{const}$. In an unsteady flow they generally differ. Smoke from a chimney in a wind that changes direction shows a curved streakline, while the streamlines at any instant can be straight.

## Common mistakes

- **Steady does not mean unaccelerated.** $\partial\vec v/\partial t = 0$ says the field at each place is constant, not that each particle moves at constant velocity. The stagnation-point flow is the standard counterexample.
- **Mixing up the arguments.** $\partial/\partial t$ at fixed $\vec x$ and $\partial/\partial t$ at fixed $\vec X$ are different operations. Writing $\vec a = \partial\vec v/\partial t$ for an Eulerian field drops the advective term.
- **Reading streamlines as trajectories in unsteady flow.** A streamline is a snapshot. Particles follow pathlines, and a smoke trail shows a streakline.
- **Forgetting the label is fixed.** In the Lagrangian description $\vec X$ does not change with time. Only $\vec x$ moves.

## Towards deformation

The Lagrangian description also tells how a small neighbourhood of a point is stretched and rotated. The matrix of derivatives of the motion with respect to the labels, $F_{iJ} = \partial x_i/\partial X_J$ (written compactly in [index notation](../../geometry/vector-and-tensor-calculus/index-notation.md)), maps a small material segment $\dd\vec X$ to its current form $\dd\vec x = F\,\dd\vec X$. For the stagnation-point flow it is $F = \operatorname{diag}(e^{kt}, e^{-kt})$, with determinant $1$: the area-preserving stretch seen in the figure. This matrix, the *deformation gradient*, is the starting point for strain and for the kinematics of solids.
