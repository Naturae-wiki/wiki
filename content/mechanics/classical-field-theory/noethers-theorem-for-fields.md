---
id: mechanics/classical-field-theory/noethers-theorem-for-fields
title: Noether's theorem for fields
summary: Every continuous global symmetry of a field theory's action gives a current with zero divergence on solutions, and hence a conserved charge; translations give the energy-momentum tensor, phase rotations a charge.
prerequisites: [mechanics/classical-field-theory/lagrangian-density]
tags: [field-theory, symmetries, conservation-laws]
aliases: [teorema di Noether per i campi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Electric charge cannot vanish in one laboratory and appear at the same moment in another. If the charge in a room decreases, a current must have passed through the walls. This is a stronger statement than "the total charge is constant": it is a balance that holds at every point. Noether's theorem for fields explains where such laws come from. For particles, a [continuous symmetry](../lagrangian-mechanics/noethers-theorem.md) gives one constant number. For a field it gives a density and a flow, a **current** $j^\mu$ with zero divergence, and the conserved number is what one obtains by adding up the density over space.

## Statement

Let fields $\phi_a(x)$, numbered by $a$, have the [Lagrangian density](lagrangian-density.md) $\mathcal{L}(\phi_a, \partial_\mu\phi_a, x)$, in $\mathrm{J/m^3}$. The coordinates are $x^\mu = (ct, x, y, z)$, $\partial_\mu = \partial/\partial x^\mu$, repeated indices are summed, and the metric is $\eta = \operatorname{diag}(1,-1,-1,-1)$. Consider a family of changes of the fields

$$
\phi_a(x) \to \phi_a(x) + \epsilon\,\Delta\phi_a(x),
$$

to first order in a small number $\epsilon$ that is the same everywhere (a **global** transformation). The given functions $\Delta\phi_a$ are built from the fields, their derivatives and possibly $x$. The change is a **symmetry** if, for every field configuration and not only for solutions, the density changes at most by a divergence,

$$
\delta\mathcal{L} = \epsilon\,\partial_\mu K^\mu ,
$$

for some $K^\mu$ built from the same ingredients. Such a change adds only a boundary term to the action.

**Noether's theorem.** For each such symmetry the current

$$
j^\mu = \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\Delta\phi_a - K^\mu
$$

satisfies $\partial_\mu j^\mu = 0$ whenever the fields obey the Euler–Lagrange equations.

## Proof

Compute $\delta\mathcal{L}$ by the chain rule, for any fields:

$$
\delta\mathcal{L} = \epsilon\left[\frac{\partial\mathcal{L}}{\partial\phi_a}\,\Delta\phi_a + \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\mu\Delta\phi_a\right].
$$

Rewrite the second term with the product rule:

$$
\delta\mathcal{L} = \epsilon\left[\frac{\partial\mathcal{L}}{\partial\phi_a} - \partial_\mu\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\right]\Delta\phi_a + \epsilon\,\partial_\mu\!\left(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\Delta\phi_a\right).
$$

On a solution the bracket is zero. The symmetry says that the same $\delta\mathcal{L}$ equals $\epsilon\,\partial_\mu K^\mu$. Subtracting the two expressions gives $\partial_\mu j^\mu = 0$. $\blacksquare$

The two ingredients enter separately. The symmetry is a property of $\mathcal{L}$ that can be checked without solving anything; the field equations are used once.

## From current to charge

Split $j^\mu = (j^0, \vec\jmath\,)$. Since $x^0 = ct$, the law reads $\frac1c\partial_tj^0 + \nabla\cdot\vec\jmath = 0$, a continuity equation. Integrate it over a fixed volume $V$ and use the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md):

$$
\frac{\dd}{\dd t}\int_Vj^0\,\dd^3x = -c\oint_{\partial V}\vec\jmath\cdot\dd\vec A .
$$

The content of $V$ changes only by what crosses its surface. If the fields fall off fast enough at large distance, the surface term vanishes when $V$ grows to all of space, and the **charge** $Q = \int j^0\,\dd^3x$ is constant.

The current is not unique. One may add $\partial_\lambda B^{\lambda\mu}$ with $B^{\lambda\mu} = -B^{\mu\lambda}$: its divergence is zero because $\partial_\mu\partial_\lambda$ is symmetric, and its contribution to $Q$ is a surface term that vanishes for localized fields. One may also multiply $j^\mu$ by a constant, which rescales $Q$. This is how electric charge gets its units.

## Three symmetries

**Shifting a string.** For $\mathcal{L} = \tfrac12\mu(\partial_tu)^2 - \tfrac12T(\partial_xu)^2$ the change $u \to u + \epsilon$ alters nothing, so $\Delta u = 1$ and $K = 0$. The conserved density is $\mu\,\partial_tu$, the transverse momentum per metre, and the flow is $-T\,\partial_xu$, the transverse force exerted by the string to the left of a point on the string to its right. Their conservation law, $\partial_t(\mu\,\partial_tu) + \partial_x(-T\,\partial_xu) = 0$, is the wave equation itself.

**Spacetime translations.** Move the whole field by a constant $\epsilon a^\nu$: the new field at $x$ is the old one at $x - \epsilon a$, so $\Delta\phi_a = -a^\nu\partial_\nu\phi_a$. If $\mathcal{L}$ does not depend explicitly on $x$, it is carried along in the same way, $\delta\mathcal{L} = -\epsilon a^\nu\partial_\nu\mathcal{L}$, so $K^\mu = -a^\mu\mathcal{L}$ and

$$
j^\mu = -a^\nu\left[\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\nu\phi_a - \delta^\mu{}_\nu\mathcal{L}\right] = -a^\nu\,T^\mu{}_\nu .
$$

The four independent $a^\nu$ give four currents, collected in the [energy-momentum tensor](energy-momentum-tensor.md): time translation gives energy and space translations give momentum. Here $K^\mu \neq 0$, and leaving it out would give the wrong energy.

**Phase rotations.** In natural units ($\hbar = c = 1$) the complex Klein–Gordon field has $\mathcal{L} = \partial_\mu\phi^*\partial^\mu\phi - m^2\phi^*\phi$, unchanged by $\phi \to e^{-i\epsilon}\phi$. Treat $\phi$ and $\phi^*$ as independent, so that $\Delta\phi = -i\phi$, $\Delta\phi^* = i\phi^*$ and $K^\mu = 0$. With $\partial\mathcal{L}/\partial(\partial_\mu\phi) = \partial^\mu\phi^*$ and $\partial\mathcal{L}/\partial(\partial_\mu\phi^*) = \partial^\mu\phi$,

$$
j^\mu = i\left(\phi^*\,\partial^\mu\phi - \phi\,\partial^\mu\phi^*\right).
$$

For a field of electric charge $q$, $q\,j^\mu$ is the electric current, up to a term that appears when $\phi$ is coupled to the electromagnetic potential.

## Worked examples

**A plane wave.** Take $\phi = A\,e^{-i(\omega t - kx)}$ with real $A$ and $\omega^2 = k^2 + m^2$. Then $\partial^0\phi = \partial_t\phi = -i\omega\phi$ and $\partial^1\phi = -\partial_x\phi = -ik\phi$, so

$$
j^0 = 2\omega A^2, \qquad j^1 = 2kA^2 .
$$

With $A = 0.5$, $\omega = 2$ and $k = \sqrt3$ (so $m = 1$) these are $1$ and $0.866$. Their ratio $k/\omega = 0.866$ is the speed at which charge moves, equal to the [group velocity](../mechanical-waves/phase-and-group-velocity.md) $\dd\omega/\dd k$ and to the speed $p/E$ of a particle with momentum $k$ and energy $\omega$. **Limiting cases:** for $k \to 0$ the charge is at rest; for $m \to 0$ it moves at the speed of light. The conjugate wave $A\,e^{+i(\omega t - kx)}$ gives $j^0 = -2\omega A^2$. In quantum theory the two signs describe a particle and its antiparticle.

**A pulse crossing a region.** For $m = 0$ in one space dimension, $\phi = A\,e^{-(x-t)^2/2}\,e^{ik(x-t)}$ is a solution, a pulse moving right at speed $1$. The formula gives $j^0 = j^1 = 2kA^2e^{-(x-t)^2}$. Choose $2kA^2 = 1/\sqrt\pi$, so that $Q = 1$, and watch the region from $x = 2$ to $x = 5$.

![(a) The charge density of a pulse at three times; the shaded band is the region from $x=2$ to $x=5$. (b) The charge that has entered through the left edge (dashed), minus the charge that has left through the right edge (dotted), adds up at every moment to the charge inside (solid).](../../../figures/mechanics/classical-field-theory/charge-through-a-region.svg)

At $t = 2$ the centre of the pulse is on the left edge and half of the charge is inside. It is then entering at the rate $j^1(2) = 1/\sqrt\pi = 0.564$ per unit time. At $t = 3.5$ the region holds $0.966$; at $t = 5$ half of the pulse has left again. In panel (b) the solid curve is computed from the two currents alone, and it agrees with the integral of the density.

## Common mistakes and limits

- **Checking the symmetry only on solutions.** There $\delta\mathcal{L}$ is a divergence for *any* $\Delta\phi_a$, by the proof, and the resulting "current" is trivially zero.
- **Believing that $j^0$ must be positive.** The charge density of the complex field has either sign, so it cannot be a probability density.
- **Taking a constant $Q$ for the whole content.** The local law is stronger: it forbids charge from jumping between distant places.
- **A real field.** It has no phase to rotate, hence no such charge.
- **Local symmetries.** If $\epsilon$ may depend on $x$ (a *gauge* symmetry), *Noether's second theorem* applies. It gives identities among the field equations, and the charge becomes a surface integral, as in Gauss's law.
- **Broken or non-Noether laws.** If $\delta\mathcal{L}$ is not a divergence, the same proof gives $\partial_\mu j^\mu = \delta\mathcal{L}/\epsilon$ for $j^\mu$ defined without $K^\mu$, a measure of the violation. And some conserved numbers, such as the topological charge of a [soliton](../../quantum-field-theory/non-perturbative-solutions/solitons.md), come from no symmetry.

A classical symmetry can also fail in the quantum theory, which is called an *anomaly*.

## Connections

The theorem rests on the [Lagrangian density](lagrangian-density.md) and its field equations. Lorentz symmetry adds six more currents to the four of the energy-momentum tensor: together they match the ten generators of the [Poincaré group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md). Making the phase symmetry local requires a potential, and the geometry of that step is the subject of [gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md).
