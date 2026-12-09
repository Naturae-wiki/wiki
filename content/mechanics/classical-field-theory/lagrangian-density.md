---
id: mechanics/classical-field-theory/lagrangian-density
title: Lagrangian density
summary: The function of fields and their derivatives whose integral over space and time is the action of a field theory; its stationarity gives the Euler-Lagrange field equations.
prerequisites: [mechanics/lagrangian-mechanics/principle-of-least-action]
tags: [field-theory, lagrangian-mechanics, variational-principles]
aliases: [densità lagrangiana, densità di lagrangiana]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: Simple Nature
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: Ch. 6, waves on a string; checked the wave speed v = sqrt(T/mu).
---

A field assigns a value to every point of space at every time: the displacement of a string, the pressure in a gas, the electromagnetic potentials. A field has infinitely many degrees of freedom, one or more per point, and the [principle of least action](../lagrangian-mechanics/principle-of-least-action.md) extends to it by replacing the Lagrangian with a Lagrangian density integrated over space.

## From particles to fields

Consider a string of tension $T$ and mass per unit length $\mu$, modelled first as beads of mass $\mu a$ spaced a distance $a$ apart, with transverse displacements $u_j(t)$. For small displacements the Lagrangian is

$$
L = \sum_j\left[\tfrac12\mu a\,\dot u_j^2 - \tfrac12\frac{T}{a}(u_{j+1} - u_j)^2\right],
$$

the second term being the stretching energy of each segment. Letting $a\to 0$ with $u_j(t)\to u(x,t)$, $(u_{j+1} - u_j)/a\to\partial_x u$ and $\sum_j a\to\int\dd x$, we obtain

$$
L = \int\mathcal{L}\,\dd x, \qquad \mathcal{L} = \tfrac12\mu\,(\partial_t u)^2 - \tfrac12 T\,(\partial_x u)^2 .
$$

The function $\mathcal{L}$ is the **Lagrangian density**: kinetic minus potential energy per unit length. In three dimensions $\mathcal{L}$ is an energy per unit volume, with SI unit $\mathrm{J/m^3}$, and the action is $S = \int\dd t\int\dd^3x\,\mathcal{L}$.

## Euler–Lagrange field equations

Let fields $\phi_a(x)$, labelled by $a$, depend on spacetime coordinates $x^\mu = (ct, x, y, z)$, $\mu = 0,1,2,3$, and write $\partial_\mu = \partial/\partial x^\mu$, with summation over repeated indices ([index notation](../../geometry/vector-and-tensor-calculus/index-notation.md)). Take a local density $\mathcal{L}(\phi_a, \partial_\mu\phi_a, x)$ and the action $S = \frac1c\int\mathcal{L}\,\dd^4x$ over a region $\Omega$, where $\dd^4x = \dd x^0\,\dd^3x$. For a variation $\delta\phi_a$ that vanishes on the boundary of $\Omega$,

$$
\delta S = \frac1c\int_\Omega\left[\frac{\partial\mathcal{L}}{\partial\phi_a}\delta\phi_a + \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\partial_\mu\delta\phi_a\right]\dd^4x .
$$

Integrating the second term by parts with the divergence theorem, the boundary term drops out, and $\delta S = 0$ for every such variation requires, for each $a$,

$$
\partial_\mu\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)} - \frac{\partial\mathcal{L}}{\partial\phi_a} = 0 .
$$

These are the field equations, the analogue of the [Euler–Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md) for a function of several variables. Two densities that differ by a total divergence $\partial_\mu K^\mu$ give the same equations, because the difference integrates to a boundary term. The canonical momentum density is $\pi_a = \partial\mathcal{L}/\partial(\partial_t\phi_a)$, and the Hamiltonian density $\mathcal{H} = \pi_a\partial_t\phi_a - \mathcal{L}$ follows by a Legendre transform at each point.

## Worked example: the string and the wave equation

For the string density, $\partial\mathcal{L}/\partial(\partial_t u) = \mu\,\partial_t u$, $\partial\mathcal{L}/\partial(\partial_x u) = -T\,\partial_x u$ and $\partial\mathcal{L}/\partial u = 0$, so the field equation is

$$
\mu\,\partial_t^2 u - T\,\partial_x^2 u = 0,
$$

the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) with speed $v = \sqrt{T/\mu}$. For $T = 100\unit{N}$ and $\mu = 0.01\unit{kg/m}$, $v = \sqrt{10^4}\unit{m/s} = 100\unit{m/s}$. **Dimensional check:** $T/\mu$ has units $\mathrm{N\,m/kg} = \mathrm{m^2/s^2}$. **Limiting case:** as $T\to 0$ the speed vanishes and each point of the string moves independently, as the beads would with no springs between them.

## Relativistic fields

If $\mathcal{L}$ is a Lorentz scalar, the action is the same in every inertial frame and the field equations are automatically covariant. With the metric $\eta_{\mu\nu} = \operatorname{diag}(1,-1,-1,-1)$ and natural units $\hbar = c = 1$, the simplest example is the real Klein–Gordon field of mass parameter $m$:

$$
\mathcal{L} = \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12 m^2\phi^2 \quad\Longrightarrow\quad \partial_\mu\partial^\mu\phi + m^2\phi = 0 .
$$

For $m = 0$ it reduces to the wave equation with speed $c$. The electromagnetic field is described in the same framework by $\mathcal{L} = -\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu} - J^\mu A_\mu$, whose field equations are the inhomogeneous Maxwell equations; the homogeneous ones follow from writing $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$. Symmetries of $\mathcal{L}$ lead to conserved currents through [Noether's theorem for fields](noethers-theorem-for-fields.md).
