---
id: fluid-dynamics/ideal-fluids/potential-flow
title: Potential flow
summary: "Irrotational, incompressible flow described by a velocity potential satisfying Laplace's equation."
prerequisites: [fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, ideal-fluid, laplace-equation, velocity-potential, irrotational-flow]
aliases: [flusso potenziale, moto irrotazionale, flusso a potenziale]
references:
  - title: "Potential flow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Potential_flow"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the d'Alembert paradox, the failure of the model in wakes and boundary layers, and that circulation can be non-zero in a multiply connected region."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Euler equation is hard to solve because the velocity appears in it twice, multiplied by itself. There is one large family of flows for which the difficulty disappears. If no element of the fluid rotates about itself, the three components of the velocity can all be obtained from one function, the *velocity potential*. If the fluid is also incompressible, that function obeys Laplace's equation, which is linear and has been studied for more than two centuries. The pressure then follows from a formula. The motion of water waves, the flow around the front of a ship and the air around a wing outside a thin layer are all first treated in this way.

## The idea in words

A conservative force can be written as the gradient of a potential energy, because its work around any closed loop is zero. The same can be done with a velocity field when the *circulation*, the sum of $\vec v\cdot\dd\vec\ell$ around a loop, is zero for every loop. The condition holds in particular for an ideal fluid that starts from rest: at the start there is no circulation, and pressure and gravity alone cannot create any in a fluid of uniform density.

In the resulting picture there are surfaces of equal potential, and the fluid crosses them at right angles, going faster where they lie closer together.

## Statement

Let $\vec v(\vec r, t)$ be the velocity of the fluid. Assume that

1. the flow is **irrotational**, $\nabla\times\vec v = 0$;
2. the flow is **incompressible**, $\nabla\cdot\vec v = 0$.

In a region without holes (simply connected), the first condition guarantees that there is a function $\phi(\vec r, t)$, the **velocity potential**, in $\mathrm{m^2/s}$, with

$$
\vec v = \nabla\phi .
$$

Some books put a minus sign here. Inserting this in the second condition,

$$
\nabla\cdot\nabla\phi = \nabla^2\phi = 0,
$$

which is [Laplace's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). At a solid wall that moves with velocity $\vec v_\text{wall}$ the fluid cannot pass through, so

$$
\frac{\partial\phi}{\partial n} = \vec v_\text{wall}\cdot\vers n,
$$

with $\vers n$ the normal to the wall. Nothing can be imposed on the tangential component: the ideal fluid slips.

## Why an ideal fluid can be irrotational, and its pressure

Take the [Euler equation](euler-equation.md) for a fluid of uniform density $\rho$, with $\vec g = -\nabla(gz)$, in the form containing the curl:

$$
\frac{\partial\vec v}{\partial t} + \nabla\left(\frac{v^2}{2}\right) - \vec v\times(\nabla\times\vec v) = -\nabla\left(\frac p\rho + gz\right).
$$

Suppose that $\nabla\times\vec v = 0$ at some instant. Then $\partial\vec v/\partial t$ is equal to a sum of gradients, and its curl is zero. So the curl of the velocity does not begin to grow, and an irrotational flow is consistent with the equation at all later times. (The complete proof follows each parcel and belongs to the study of *vorticity*.)

Now put $\vec v = \nabla\phi$. The time derivative becomes $\nabla(\partial\phi/\partial t)$ and every term is a gradient:

$$
\nabla\left(\frac{\partial\phi}{\partial t} + \frac{v^2}{2} + \frac p\rho + gz\right) = 0 .
$$

A function whose gradient is zero depends on time only. Hence

$$
\frac{\partial\phi}{\partial t} + \frac{v^2}{2} + \frac p\rho + gz = f(t).
$$

This is *Bernoulli's equation* for potential flow. The same $f(t)$ holds in the *whole* fluid, not just along one streamline. It can even be set to zero by adding to $\phi$ a function of time alone, which does not change $\vec v$. The work is thus split into two steps: first solve a linear equation for $\phi$, then read the pressure off this formula.

**Only one solution.** Let $\phi_1$ and $\phi_2$ satisfy Laplace's equation in a closed vessel without holes, with the same normal velocity on the walls, and let $\chi = \phi_1 - \phi_2$. Then $\nabla\cdot(\chi\nabla\chi) = |\nabla\chi|^2 + \chi\nabla^2\chi = |\nabla\chi|^2$. By the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md),

$$
\int_V|\nabla\chi|^2\,\dd V = \oint_S\chi\,\frac{\partial\chi}{\partial n}\,\dd A = 0 .
$$

So $\nabla\chi = 0$, and the two velocity fields are the same. The flow at each instant is fixed by the motion of the walls at that instant. If they stop, it stops everywhere at once.

## Simple solutions

Since Laplace's equation is linear, solutions can be added. The building blocks are:

- **uniform stream** along $x$: $\phi = Ux$;
- **point source** in space, giving out the volume $Q$ per second: $\phi = -Q/(4\pi r)$, so that $v_r = Q/(4\pi r^2)$ and the flux through any sphere around it is $Q$;
- **free vortex** in the plane: $\phi = \Gamma\theta/2\pi$, so that $v_\theta = \Gamma/(2\pi r)$. After a full turn $\phi$ has grown by $\Gamma$. This is allowed only because the region has a hole at the axis. The velocity still has a single value everywhere.

In a plane flow there is a second useful function, the **stream function** $\psi$, with $v_x = \partial\psi/\partial y$ and $v_y = -\partial\psi/\partial x$. It satisfies $\nabla\cdot\vec v = 0$ by construction and is constant along streamlines, since $\vec v\cdot\nabla\psi = v_xv_y(-1 + 1) = 0$. In terms of $\phi$ and $\psi$ we have $\partial_x\phi = \partial_y\psi$ and $\partial_y\phi = -\partial_x\psi$. These are the [Cauchy-Riemann equations](../../analysis/complex-analysis/cauchy-riemann-equations.md), so $\phi + i\psi$ is a [holomorphic function](../../analysis/complex-analysis/holomorphic-functions.md) of $x + iy$. Every such function describes a plane potential flow.

## Flow past a cylinder

A long cylinder of radius $a$ stands across a stream that far away has velocity $U$ along $x$. Use polar coordinates in the plane, with $\theta$ measured from the downstream direction.

**Finding the potential.** Far away $\phi \to Ur\cos\theta$, so we try $\phi = f(r)\cos\theta$. The Laplacian in polar coordinates gives

$$
\frac{\dd^2f}{\dd r^2} + \frac1r\frac{\dd f}{\dd r} - \frac{f}{r^2} = 0 .
$$

Trying $f = r^n$ gives $n(n-1) + n - 1 = n^2 - 1 = 0$, so $n = \pm1$ and $f = C_1r + C_2/r$. The condition far away gives $C_1 = U$. On the cylinder $v_r = f'(a)\cos\theta = (U - C_2/a^2)\cos\theta$ must vanish, so $C_2 = Ua^2$. Hence

$$
\phi = U\left(r + \frac{a^2}{r}\right)\cos\theta,\qquad
v_r = U\left(1 - \frac{a^2}{r^2}\right)\cos\theta,\qquad
v_\theta = -U\left(1 + \frac{a^2}{r^2}\right)\sin\theta .
$$

**Speed and pressure on the surface.** At $r = a$ the speed is $2U|\sin\theta|$: zero at the front and the back, and *twice* the speed of the stream at the sides. Leaving gravity aside, Bernoulli's equation gives

$$
p - p_\infty = \tfrac12\rho U^2\left(1 - 4\sin^2\theta\right).
$$

![Left: streamlines of ideal flow past a cylinder, with the stagnation points marked; the pattern is the same in front and behind. Centre: with a clockwise circulation added, the fluid is faster above and slower below, and there is an upward force. Right: pressure on the surface without circulation, which is high at the front and at the back and lowest at the sides](../../../figures/fluid-dynamics/ideal-fluids/cylinder-potential-flow.svg)

**Example.** Wind at $20\unit{m/s}$ blows on a tall round chimney, with $\rho = 1.2\unit{kg/m^3}$. The dynamic pressure is $\tfrac12\rho U^2 = 240\unit{Pa}$. In this model the pressure at the front exceeds that of the free air by $240\unit{Pa}$. At the sides, where the air moves at $40\unit{m/s}$, it is $720\unit{Pa}$ lower: the wind *sucks* on the sides more strongly than it pushes on the front.

**No drag.** The pressure is the same at $\theta$ and at $\pi - \theta$, so the push on the front half is exactly balanced by the push on the back half. The total force is zero. The result is not special to the cylinder: a body moving steadily through an unbounded ideal fluid at rest, in potential flow without circulation, feels no force along its motion. This is **d'Alembert's paradox**.

**Lift.** The region outside a cylinder has a hole, so we may add a free vortex. Let its circulation $\Gamma$ be *clockwise*, so that on the surface $v_\theta = -2U\sin\theta - \Gamma/2\pi a$. The normal velocity is still zero. In $p = \text{const} - \tfrac12\rho v_\theta^2$, the squares of the two terms are the same above and below and give no vertical force. The product gives $-\rho U\Gamma\sin\theta/(\pi a)$. The upward force per unit length is

$$
F_y = -\int_0^{2\pi}p\sin\theta\,a\,\dd\theta = \frac{\rho U\Gamma}{\pi}\int_0^{2\pi}\sin^2\theta\,\dd\theta = \rho U\Gamma .
$$

For $a = 0.10\unit{m}$, $U = 10\unit{m/s}$ and $\Gamma = 2\pi aU = 6.3\unit{m^2/s}$ in air, the force is $75\unit{N}$ per metre. Potential theory alone does not say what $\Gamma$ is. That is decided by viscosity near the surface.

## Checks

- **Dimensions.** $\phi$ is a velocity times a length, and $\partial\phi/\partial t$ is in $\mathrm{m^2/s^2}$, like $v^2$ and $p/\rho$.
- **Far away.** At $r = 3a$ above the cylinder the speed is $U(1 + 1/9)$: the disturbance falls as $1/r^2$.
- **No cylinder.** As $a \to 0$, $\phi \to Ux$.
- **Fluid at rest.** $\phi = 0$ gives $p + \rho gz$ constant.

## Common mistakes and limits

- **Adding pressures.** Potentials and velocities of two flows can be added, but pressures cannot, because they contain $v^2$.
- **Expecting the flow behind a real cylinder to look like the figure.** Except in very slow or carefully arranged flows, real fluid leaves the surface near the widest part and forms a wake of low pressure. Most of the drag comes from this. The model is good in front of the body and around slender shapes, and it fails in *boundary layers* and wakes.
- **Taking irrotational to mean "without curved paths".** In the free vortex the parcels go round in circles.
- **Using Laplace's equation for fast gas flow.** When the speed is not small compared with that of sound, the density changes and $\nabla\cdot\vec v \neq 0$.
- **Confusing $\phi$ with a potential energy.** It has no direct energetic meaning; only its derivatives matter.

## Connections

The page rests on the [Euler equation](euler-equation.md). Laplace's equation also rules electrostatics in empty space, and many solutions pass from one subject to the other. With a free surface, where the pressure must equal that of the air, the equation for $p$ becomes a boundary condition for $\phi$, and the solutions are *surface gravity waves*. The irrotational condition is explained by *vorticity* and by *Kelvin's theorem*. Joined to the theory of the *boundary layer*, potential flow gives the first good estimate of *lift*.
