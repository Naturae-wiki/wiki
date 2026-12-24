---
id: fluid-dynamics/ideal-fluids/euler-equation
title: Euler equation
summary: "The equation of motion of an inviscid fluid, Newton's second law applied to a fluid element."
prerequisites: [fluid-dynamics/ideal-fluids/continuity-equation, fluid-dynamics/fluid-statics/hydrostatic-pressure]
tags: [fluid-dynamics, ideal-fluid, material-derivative, pressure-gradient, equations-of-motion]
aliases: [equazione di Eulero, equazioni di Eulero dei fluidi]
references:
  - title: Euler equations (fluid dynamics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Euler_equations_(fluid_dynamics)
    license: CC-BY-SA-4.0
    note: Checked the history (published 1757, Laplace 1816), the need for an equation of state, the Navier-Stokes limit of zero viscosity, and lower pressure towards the centre of curvature.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water speeds up as it enters a nozzle. The equation of continuity says that it must, because the same amount has to pass through a smaller opening, but it does not say what pushes it. The answer is pressure: it is higher behind each piece of water than in front of it. The Euler equation is Newton's second law written for such a piece of fluid. It relates the acceleration of the fluid at every point to the way the pressure varies around that point.

## The idea in words

Follow a small parcel of fluid. The fluid around it pushes on all its sides. If the pressure were the same everywhere, the pushes would cancel. If the pressure is higher on one side, there is a net force towards the side where it is lower. Gravity acts too. In an **ideal** fluid nothing else does: neighbouring layers slide over each other without friction, so there are no forces *along* the surface of the parcel.

One difficulty is left. We usually describe a flow by the velocity at fixed points, as a set of fixed instruments would record it, while Newton's law speaks of the acceleration of a moving parcel. The two are not the same. In the nozzle, an instrument fixed at any point may show a velocity that never changes, and yet every parcel accelerates as it goes from one instrument to the next.

## Statement

Let $\rho(\vec r, t)$ be the density in $\mathrm{kg/m^3}$, $\vec v(\vec r, t)$ the velocity in $\mathrm{m/s}$, $p(\vec r, t)$ the pressure in pascals, and $\vec g$ the gravitational acceleration in $\mathrm{m/s^2}$. For a fluid without viscosity,

$$
\rho\left[\frac{\partial\vec v}{\partial t} + (\vec v\cdot\nabla)\,\vec v\right] = -\nabla p + \rho\,\vec g .
$$

This is the **Euler equation**. The bracket is the acceleration of a parcel. It is the material derivative $\mathrm{D}\vec v/\mathrm{D}t$, which has two parts: the *local* acceleration $\partial\vec v/\partial t$, due to the change of the flow in time at a fixed point, and the *convective* acceleration $(\vec v\cdot\nabla)\vec v$, due to the parcel's moving to places where the velocity is different. In components, the $x$ equation reads

$$
\rho\left(\frac{\partial v_x}{\partial t} + v_x\frac{\partial v_x}{\partial x} + v_y\frac{\partial v_x}{\partial y} + v_z\frac{\partial v_x}{\partial z}\right) = -\frac{\partial p}{\partial x} + \rho g_x ,
$$

and similarly for $y$ and $z$.

## Derivation

**The acceleration of a parcel.** Let $\vec r(t)$ be the position of a parcel, so that $\dd\vec r/\dd t = \vec v(\vec r(t), t)$. After a time $\dd t$ it has moved by $(v_x\dd t, v_y\dd t, v_z\dd t)$. By the chain rule its velocity has changed by

$$
\dd\vec v = \frac{\partial\vec v}{\partial t}\dd t + \frac{\partial\vec v}{\partial x}v_x\dd t + \frac{\partial\vec v}{\partial y}v_y\dd t + \frac{\partial\vec v}{\partial z}v_z\dd t .
$$

Dividing by $\dd t$ gives the acceleration $\partial\vec v/\partial t + (\vec v\cdot\nabla)\vec v$.

**The pressure force.** Take the parcel as a box with sides $\dd x, \dd y, \dd z$. The force on the face at $x$ is $p(x)\,\dd y\,\dd z$ in the positive $x$ direction. On the face at $x + \dd x$ it is $p(x + \dd x)\,\dd y\,\dd z$ in the negative direction. The resultant is

$$
\left[p(x) - p(x + \dd x)\right]\dd y\,\dd z = -\frac{\partial p}{\partial x}\,\dd x\,\dd y\,\dd z .
$$

The other two pairs of faces give the $y$ and $z$ components, so the pressure force per unit volume is $-\nabla p$, a vector pointing towards lower pressure.

**Newton's second law.** The mass of the box is $\rho\,\dd V$, with $\dd V = \dd x\,\dd y\,\dd z$, and its weight is $\rho\,\vec g\,\dd V$. By [Newton's second law](../../mechanics/newtonian-dynamics/newtons-laws.md),

$$
\rho\,\dd V\,\frac{\mathrm{D}\vec v}{\mathrm{D}t} = -\nabla p\,\dd V + \rho\,\vec g\,\dd V .
$$

Dividing by $\dd V$ gives the Euler equation. The mass of the parcel is constant because we follow the same matter, so no term with $\mathrm{D}\rho/\mathrm{D}t$ appears, even in a compressible fluid.

![Left: a box of fluid is pushed by the pressure on opposite faces and pulled by its weight; the longer arrow on the side of high pressure wins. Right: water in a horizontal nozzle where the speed rises evenly from 2 to 8 m/s. A parcel drawn at equal time intervals covers longer and longer distances. Below, the pressure falls by 30 kPa, more and more steeply as the water gets faster](../../../figures/fluid-dynamics/ideal-fluids/pressure-gradient-in-a-nozzle.svg)

## Closing the system

The Euler equation has three components, and continuity adds a fourth equation. The unknowns are five: $\rho$, $p$ and the three components of $\vec v$. One more relation is needed.

- For an **incompressible** fluid of uniform density, $\rho$ is a known constant and continuity becomes $\nabla\cdot\vec v = 0$. Four equations determine $\vec v$ and $p$.
- For a gas one needs a relation between $p$ and $\rho$. If no heat is exchanged between parcels and there are no shock waves, each keeps its entropy, and for an ideal gas $p/\rho^{\gamma}$ stays constant for each parcel, with $\gamma$ the ratio of the heat capacities.

**Boundary condition.** At a solid wall at rest fluid cannot pass through, so $\vec v\cdot\vers n = 0$, with $\vers n$ the normal to the wall. Without friction nothing restrains the component *along* the wall: an ideal fluid slips freely.

## Forms worth knowing

**Along and across a streamline.** A streamline is a line everywhere tangent to $\vec v$. In a steady flow, a parcel of speed $v$ follows a streamline and has the acceleration of any point on a curved path: $v\,\partial v/\partial s$ along it, where $s$ is the arc length, and $v^2/R$ towards the centre of curvature, with $R$ the radius of curvature. Leaving gravity aside,

$$
\rho\,v\frac{\partial v}{\partial s} = -\frac{\partial p}{\partial s},\qquad \frac{\partial p}{\partial n} = \frac{\rho v^2}{R},
$$

where $n$ increases *away* from the centre of curvature. The first says that fluid speeds up where pressure falls. The second says that pressure is higher on the outside of a bend. If the streamlines are straight and parallel, the pressure does not change across them.

**With the curl.** The vector identity $(\vec v\cdot\nabla)\vec v = \nabla\left(\tfrac12v^2\right) - \vec v\times(\nabla\times\vec v)$ turns the equation into

$$
\frac{\partial\vec v}{\partial t} + \nabla\left(\frac{v^2}{2}\right) - \vec v\times(\nabla\times\vec v) = -\frac{1}{\rho}\nabla p + \vec g .
$$

To verify the identity, take the $x$ component of the right side. The gradient gives $v_x\partial_xv_x + v_y\partial_xv_y + v_z\partial_xv_z$. The other term gives $-v_y(\partial_xv_y - \partial_yv_x) + v_z(\partial_zv_x - \partial_xv_z)$. In the sum the terms with $\partial_xv_y$ and $\partial_xv_z$ cancel, and $v_x\partial_xv_x + v_y\partial_yv_x + v_z\partial_zv_x$ remains. The [curl](../../geometry/vector-and-tensor-calculus/curl.md) of the velocity is called *vorticity*.

## Worked examples

**The nozzle.** Water flows steadily in a horizontal nozzle $0.30\unit{m}$ long. Its speed grows evenly from $2.0$ to $8.0\unit{m/s}$, so $\dd v/\dd x = 20\unit{s^{-1}}$. We take the velocity as uniform over each section. The convective acceleration is $v\,\dd v/\dd x$: $40\unit{m/s^2}$ at the inlet and $160\unit{m/s^2}$ at the outlet, about four and sixteen times $g$, in a flow that is perfectly steady. The pressure gradient is $-\rho v\,\dd v/\dd x$, that is $-40\unit{kPa/m}$ and $-160\unit{kPa/m}$. Integrating,

$$
p_2 - p_1 = -\rho\int_{v_1}^{v_2} v\,\dd v = -\tfrac12\rho\left(v_2^2 - v_1^2\right) = -500\times(64 - 4)\unit{Pa} = -30\unit{kPa}.
$$

**The rotating bucket.** A bucket of water turns about its vertical axis at angular speed $\omega$ until the water turns with it like a solid. Viscosity brought the water to this state, but now no layer slides over another, so there is no friction and the Euler equation holds exactly. A parcel at distance $r$ from the axis has acceleration $\omega^2r$ towards the axis. With $z$ upwards, the Euler equation gives

$$
\frac{\partial p}{\partial r} = \rho\,\omega^2 r,\qquad \frac{\partial p}{\partial z} = -\rho g .
$$

Both are satisfied by $p = p_\text{c} + \tfrac12\rho\,\omega^2r^2 - \rho g z$, where $p_\text{c}$ is a constant. On the free surface $p$ equals the atmospheric pressure everywhere, so its height is $z = z_0 + \omega^2r^2/2g$, a paraboloid. At two turns per second, $\omega = 12.6\unit{rad/s}$, and in a bucket of radius $0.10\unit{m}$ the water at the wall stands $\omega^2r^2/2g = 8.0\unit{cm}$ higher than at the centre.

## Checks and limiting cases

- **Dimensions.** $\rho v\,\partial v/\partial x$ is in $\mathrm{(kg\,m^{-3})(m\,s^{-1})(s^{-1}) = kg\,m^{-2}\,s^{-2}}$, and $\nabla p$ in $\mathrm{Pa/m}$, the same.
- **Fluid at rest.** $\vec v = 0$ gives $\nabla p = \rho\,\vec g$, the [hydrostatic law](../fluid-statics/hydrostatic-pressure.md).
- **Uniform motion.** If $\vec v$ is constant in space and time the acceleration is zero, and the pressure is again hydrostatic, as the [Galilean](../../mechanics/kinematics/galilean-transformations.md) principle of relativity requires.
- **Free fall.** If the whole fluid falls with acceleration $\vec g$, then $\nabla p = 0$: there is no pressure difference inside a falling drop, apart from that due to surface tension.

## Common mistakes and limits

- **Dropping the convective term in steady flow.** Steady means $\partial\vec v/\partial t = 0$, not zero acceleration.
- **Thinking that pressure itself pushes the fluid.** Only its *differences* do. High uniform pressure accelerates nothing.
- **Reading it as "speed causes low pressure".** The force that accelerates a parcel is the pressure difference, but the pressure field itself is not given in advance. Velocity and pressure adjust together, so as to satisfy the equation, continuity and the boundary conditions.
- **Forgetting that the equation is nonlinear.** The term $(\vec v\cdot\nabla)\vec v$ contains $\vec v$ twice, so the sum of two solutions is not in general a solution.
- **Using it near walls.** Real fluids stick to walls. Viscosity is negligible where the *Reynolds number* $\rho vL/\eta$ is large ($L$ is the size of the flow and $\eta$ the viscosity), but not in the thin *boundary layer* next to a surface. An unbounded, incompressible ideal fluid that starts from rest exerts no drag on a body moving steadily through it, contrary to experience.

## Connections

Euler published the equation, together with continuity, in 1757. The system was complete only for incompressible fluids; Laplace supplied the adiabatic condition for gases in 1816.

The equation joins the [continuity equation](continuity-equation.md) as the second pillar of ideal flow. Integrated along a streamline it gives *Bernoulli's principle*, and its curl gives the laws of *vorticity*. For flows with zero curl it leads to *potential flow*. Small disturbances of a fluid at rest obey a wave equation, whose solutions are *sound waves*. Adding viscous friction gives the *Navier-Stokes equations*, and in a rotating frame the centrifugal force and the *Coriolis effect* appear as extra forces.
