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
A guitar string has no single position. At every moment it has a whole shape, one displacement for each point along its length. The same is true of the pressure in a room or of the electromagnetic potentials: a **field** assigns a value to every point of space at every time, so it has infinitely many degrees of freedom. The [principle of least action](../lagrangian-mechanics/principle-of-least-action.md) still applies. What changes is the bookkeeping. Each small piece of space contributes its own share to the Lagrangian, and that share per unit volume is the **Lagrangian density**. The picture to keep in mind is a row of beads joined by stretched threads: refine it until the beads merge, and the sum over beads becomes an integral over space.

## From beads to a field

Take beads of mass $\mu a$ spaced a distance $a$ apart, joined by light threads under tension $T$ (in newtons); $\mu$ is the mass per unit length, in $\mathrm{kg/m}$. Bead $j$ has transverse displacement $u_j(t)$, in metres. Between neighbours the thread is stretched from $a$ to $\sqrt{a^2 + (u_{j+1} - u_j)^2} \approx a + (u_{j+1} - u_j)^2/2a$, which stores the energy $T$ times the extra length. So

$$
L = \sum_j\left[\tfrac12\mu a\,\dot u_j^2 - \tfrac12\frac{T}{a}(u_{j+1} - u_j)^2\right] = \sum_ja\left[\tfrac12\mu\,\dot u_j^2 - \tfrac12T\left(\frac{u_{j+1} - u_j}{a}\right)^2\right].
$$

Now let $a \to 0$. The label $j$ becomes a position $x$, $u_j(t)$ becomes $u(x, t)$, the difference quotient becomes $\partial_xu$, and $\sum_ja$ becomes $\int\dd x$:

$$
L = \int\mathcal{L}\,\dd x, \qquad \mathcal{L} = \tfrac12\mu\,(\partial_tu)^2 - \tfrac12T\,(\partial_xu)^2 .
$$

The function $\mathcal{L}$ is the Lagrangian density: here kinetic minus potential energy per metre. The position $x$ is not a coordinate of the system, as it would be for a particle. It is a label that replaces $j$, and the dynamical variable is $u$.

![(a) Beads joined by stretched threads, with one displacement for each bead, become a string with a displacement at every point. (b) Three histories of the amplitude $q(t)$ of a vibrating string with the same end values: the true motion (solid, $\varepsilon=0$), a straight line in time (dashed, $\varepsilon=1$) and the opposite deviation (dotted, $\varepsilon=-1$). (c) The action of each history: at the true motion it is flat, and here also least.](../../../figures/mechanics/classical-field-theory/string-field-and-stationary-action.svg)

## The action and the field equations

In three dimensions $\mathcal{L}$ is an energy per unit volume, in $\mathrm{J/m^3}$, and the action, in $\mathrm{J\,s}$, is $S = \int\dd t\int\dd^3x\,\mathcal{L}$. Use spacetime coordinates $x^\mu = (ct, x, y, z)$ with $\mu = 0, 1, 2, 3$, write $\partial_\mu = \partial/\partial x^\mu$, and sum over repeated indices ([index notation](../../geometry/vector-and-tensor-calculus/index-notation.md)). (This $\mu$ is an index; the $\mu$ of the string is a mass per length.) With $\dd^4x = c\,\dd t\,\dd^3x$ the action is $S = \frac1c\int\mathcal{L}\,\dd^4x$.

Let the fields be $\phi_a(x)$, with $a$ numbering them, and let $\mathcal{L}(\phi_a, \partial_\mu\phi_a, x)$ depend on their values and first derivatives at one point. The principle says that $S$ is stationary, for a region $\Omega$ of spacetime, under every small change $\delta\phi_a$ that vanishes on the boundary of $\Omega$. By the chain rule,

$$
\delta S = \frac1c\int_\Omega\left[\frac{\partial\mathcal{L}}{\partial\phi_a}\,\delta\phi_a + \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\mu\delta\phi_a\right]\dd^4x .
$$

The product rule moves the derivative off $\delta\phi_a$ in the second term:

$$
\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\mu\delta\phi_a = \partial_\mu\!\left(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\delta\phi_a\right) - \left(\partial_\mu\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\right)\delta\phi_a .
$$

By the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) in four dimensions the first piece integrates to a boundary term, which is zero because $\delta\phi_a$ is. What remains is a single integral with the common factor $\delta\phi_a$. Since $\delta\phi_a$ is arbitrary inside $\Omega$, its coefficient must vanish at every point, for each $a$:

$$
\partial_\mu\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)} - \frac{\partial\mathcal{L}}{\partial\phi_a} = 0 .
$$

These are the **Euler–Lagrange field equations**, the version of the [Euler–Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md) for functions of several variables. They are local: the field at a point responds only to its immediate neighbourhood.

Two densities that differ by a divergence $\partial_\mu K^\mu$, with $K^\mu$ built from the fields, give the same equations, because the difference integrates to a boundary term. So $\mathcal{L}$ is not unique, and its value at a point is not something one can measure.

## Worked example: the vibrating string

For the string, $\partial\mathcal{L}/\partial(\partial_tu) = \mu\,\partial_tu$, $\partial\mathcal{L}/\partial(\partial_xu) = -T\,\partial_xu$ and $\partial\mathcal{L}/\partial u = 0$. The field equation is

$$
\mu\,\partial_t^2u - T\,\partial_x^2u = 0,
$$

the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) with speed $v = \sqrt{T/\mu}$. For $T = 100\unit{N}$ and $\mu = 0.01\unit{kg/m}$, $v = \sqrt{10^4}\unit{m/s} = 100\unit{m/s}$.

**Testing stationarity with numbers.** Fix the ends of this string, $\ell = 1\unit{m}$ apart, and consider only shapes $u = q(t)\sin(\pi x/\ell)$. The integrals of $\sin^2$ and $\cos^2$ over the string are both $\ell/2$, so

$$
S = \frac{\mu\ell}{4}\int_0^\tau\left(\dot q^2 - \omega^2q^2\right)\dd t, \qquad \omega = \frac{\pi v}{\ell} = 314.2\unit{rad/s}.
$$

The true motion, released from $A = 1\unit{cm}$, is $q = A\cos\omega t$. It reaches zero after a quarter period, $\tau = \pi/2\omega = 5.00\unit{ms}$. Compare it with the straight line $q = A(1 - t/\tau)$, which has the same end values.

- True motion: the two terms average to the same value over a quarter period, so $S = 0$.
- Straight line: $\int\dot q^2\,\dd t = A^2/\tau$ and $\int q^2\,\dd t = A^2\tau/3$, so $S = \frac{\mu\ell A^2\omega}{4}\left(\frac2\pi - \frac\pi6\right) = 8.88\unit{\mu J\,s}$.

Go only a fraction $\varepsilon$ of the way from one to the other and the action is exactly $8.88\,\varepsilon^2\unit{\mu J\,s}$, the parabola in panel (c) of the figure. There is no term linear in $\varepsilon$, which is what $\delta S = 0$ means. A tenth of the deviation costs only a hundredth of the action.

**Checks.** $T/\mu$ has units $\mathrm{N\,m/kg} = \mathrm{m^2/s^2}$, a speed squared. The beads provide another test: ten segments oscillate in their lowest mode at $0.9959\,\omega$ and a hundred at $0.99996\,\omega$, so the continuum is reached quickly when the shape is smooth on the scale $a$.

## Momentum and energy densities

As a coordinate has a momentum, a field has a **canonical momentum density** $\pi_a = \partial\mathcal{L}/\partial(\partial_t\phi_a)$. The **Hamiltonian density** follows by the [Legendre transform](../hamiltonian-mechanics/legendre-transform.md) at each point:

$$
\mathcal{H} = \pi_a\,\partial_t\phi_a - \mathcal{L} .
$$

For the string $\pi = \mu\,\partial_tu$, the transverse momentum per metre, and $\mathcal{H} = \tfrac12\mu(\partial_tu)^2 + \tfrac12T(\partial_xu)^2$. The sign of the gradient term has changed: $\mathcal{L}$ is a difference of energies and $\mathcal{H}$ is their sum.

## Relativistic fields

If $\mathcal{L}$ is a Lorentz scalar, the action has the same value in every inertial frame, since $\dd^4x$ is invariant too, and the field equations keep their form. This turns the search for relativistic laws into a search for scalars. The metric in these pages is $\eta_{\mu\nu} = \operatorname{diag}(1,-1,-1,-1)$, so $\partial^0 = \partial_0$ and $\partial^i = -\partial_i$. In natural units $\hbar = c = 1$ the simplest example is the real Klein–Gordon field of mass parameter $m$:

$$
\mathcal{L} = \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2 .
$$

Here $\partial\mathcal{L}/\partial(\partial_\mu\phi) = \partial^\mu\phi$; the factor $\tfrac12$ goes because $\partial_\mu\phi$ appears twice. The field equation is $\partial_\mu\partial^\mu\phi + m^2\phi = 0$. For $m = 0$ it is the wave equation with speed $c$. With the opposite signature the first term would need a minus sign.

The electromagnetic field, in SI units, has

$$
\mathcal{L} = -\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu} - J^\mu A_\mu = \tfrac12\varepsilon_0|\vec E|^2 - \frac{1}{2\mu_0}|\vec B|^2 - \rho\,\varphi + \vec J\cdot\vec A,
$$

where the fields to vary are the potentials $A_\mu = (\varphi/c, -\vec A)$, $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$, and $J^\mu = (c\rho, \vec J)$ is the charge and current density. Its field equations, $\partial_\mu F^{\mu\nu} = \mu_0J^\nu$, are the two Maxwell equations with sources. The other two follow from the definition of $F_{\mu\nu}$.

## Common mistakes, limits and connections

- **Treating $x$ as a dynamical variable.** It is an integration label. To find the field equations one varies $\phi$, not $x$.
- **Forgetting the divergence.** Every derivative has its own term: $\partial_\mu$ acts on the sum over time and space, not only on time.
- **Varying the kinetic term carelessly.** $\partial(\partial_\nu\phi\,\partial^\nu\phi)/\partial(\partial_\mu\phi) = 2\,\partial^\mu\phi$, not $\partial^\mu\phi$.
- **"Least" action.** Only stationarity is required. In the example the action is a minimum among shapes of the form $q(t)\sin(\pi x/\ell)$, because $\tau$ is less than half a period. Among all shapes it is not: adding a little of the third mode, $\sin(3\pi x/\ell)\sin(\pi t/\tau)$, lowers it.
- **Friction.** A string losing energy to the air is not described by a density like these, which do not depend on time explicitly. For the simplest drag, proportional to velocity, the equation of motion does follow if the string density is multiplied by $e^{\gamma t}$, but then $\mathcal{H}$ is no longer the energy.

The string density is also a small-slope approximation: large displacements change the tension and add nonlinear terms.

Symmetries of $\mathcal{L}$ give conserved currents, by [Noether's theorem for fields](noethers-theorem-for-fields.md), and symmetry under translations gives the [energy-momentum tensor](energy-momentum-tensor.md). The [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) quantizes the Klein–Gordon density above, and replacing its mass term by a potential with two minima gives [solitons](../../quantum-field-theory/non-perturbative-solutions/solitons.md).
