---
id: mechanics/classical-field-theory/energy-momentum-tensor
title: Energy-momentum tensor
summary: The rank-two tensor collecting the densities and fluxes of energy and momentum of a field, conserved when the Lagrangian density does not depend explicitly on spacetime position.
prerequisites: [mechanics/classical-field-theory/lagrangian-density]
tags: [field-theory, conservation-laws, energy, tensors]
aliases: [tensore energia-impulso]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A field carries energy and momentum spread through space, and these flow from place to place. The energy-momentum tensor (also called the stress-energy tensor) packs the four densities and their twelve flux components into one object $T^{\mu\nu}$, whose divergence vanishes when energy and momentum are conserved.

## Canonical definition and conservation

Let fields $\phi_a$ on spacetime, with coordinates $x^\mu = (ct, \vec x)$ and $\partial_\mu = \partial/\partial x^\mu$, be governed by a [Lagrangian density](lagrangian-density.md) $\mathcal{L}(\phi_a, \partial_\mu\phi_a)$ that has **no explicit dependence on $x$**. The canonical energy-momentum tensor is

$$
T^\mu{}_\nu = \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\nu\phi_a - \delta^\mu{}_\nu\,\mathcal{L},
$$

with a sum over $a$ and $\delta^\mu{}_\nu$ the Kronecker delta. To check conservation, compute $\partial_\nu\mathcal{L}$ by the chain rule and use the field equations $\partial\mathcal{L}/\partial\phi_a = \partial_\mu\big(\partial\mathcal{L}/\partial(\partial_\mu\phi_a)\big)$:

$$
\partial_\nu\mathcal{L} = \partial_\mu\!\left(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\right)\partial_\nu\phi_a + \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\mu\partial_\nu\phi_a = \partial_\mu\!\left(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\partial_\nu\phi_a\right),
$$

hence $\partial_\mu T^\mu{}_\nu = 0$ on every solution. If $\mathcal{L}$ depends explicitly on $x^\nu$, the right-hand side acquires $-\partial\mathcal{L}/\partial x^\nu$ and the corresponding component is not conserved: an external, position-dependent background can exchange energy or momentum with the field. The result is the field version of energy conservation for time-independent Lagrangians and is a special case of [Noether's theorem for fields](noethers-theorem-for-fields.md), applied to spacetime translations.

## Physical meaning of the components

With the index raised by the metric, $T^{\mu\nu}$ has the following interpretation in SI units (all components have the dimensions of an energy density, $\mathrm{J/m^3} = \mathrm{Pa}$):

- $T^{00}$ is the energy density, equal to the Hamiltonian density $\mathcal{H}$;
- $c\,T^{0i}$ is the energy flux (energy per unit area per unit time) in direction $i$, and $T^{i0}/c$ is the density of momentum component $i$;
- $T^{ij}$ is the flux of momentum component $i$ in direction $j$, the stress, with pressure on the diagonal.

The $\nu = 0$ component of $\partial_\mu T^{\mu\nu} = 0$ reads $\partial_t T^{00} + \nabla\cdot(c\,\vec T^{0}) = 0$, a continuity equation for energy, and integrating over a volume whose boundary the fields do not reach shows that the total energy $\int T^{00}\,\dd^3x$ is constant. The spatial components give the conservation of total momentum in the same way.

## Symmetrisation

The canonical tensor need not be symmetric, and for the electromagnetic field it is not even gauge invariant. Since only its divergence matters, one may add a term $\partial_\lambda B^{\lambda\mu\nu}$ with $B^{\lambda\mu\nu} = -B^{\mu\lambda\nu}$: its divergence $\partial_\mu\partial_\lambda B^{\lambda\mu\nu}$ vanishes identically, and for fields that fall off fast enough it leaves the total energy and momentum unchanged. The Belinfante–Rosenfeld construction chooses $B$ from the spin content of the fields so that the result is symmetric. A symmetric tensor is needed for angular momentum $M^{\lambda\mu\nu} = x^\mu T^{\lambda\nu} - x^\nu T^{\lambda\mu}$ to be conserved, and it is the tensor that appears as the source in general relativity, where it is obtained as $T_{\mu\nu} = \frac{2}{\sqrt{-g}}\frac{\delta S_\text{matter}}{\delta g^{\mu\nu}}$, with $g$ the determinant of the metric. For the Maxwell field this gives $T^{00} = \tfrac12(\varepsilon_0E^2 + B^2/\mu_0)$ and $c\,T^{0i}$ equal to the Poynting vector $\vec E\times\vec B/\mu_0$. A perfect fluid of energy density $\rho c^2$, pressure $p$ and four-velocity $u^\mu$ has $T^{\mu\nu} = (\rho + p/c^2)u^\mu u^\nu - p\,\eta^{\mu\nu}$, with the metric $\eta = \operatorname{diag}(1,-1,-1,-1)$.

## Worked example: energy flow on a string

For a string with tension $T$ and linear density $\mu$, $\mathcal{L} = \tfrac12\mu u_t^2 - \tfrac12 T u_x^2$, where $u(x,t)$ is the displacement and subscripts denote partial derivatives. The canonical tensor in coordinates $(t, x)$ gives the energy density and energy flux

$$
\mathcal{E} = \tfrac12\mu u_t^2 + \tfrac12 T u_x^2, \qquad S = -T u_t u_x,
$$

which satisfy $\partial_t\mathcal{E} + \partial_x S = 0$ by the wave equation. For a wave $u = f(x - vt)$ with $v = \sqrt{T/\mu}$, $u_t = -vf'$ and $u_x = f'$, so $\mathcal{E} = \tfrac12\mu v^2f'^2 + \tfrac12 Tf'^2 = Tf'^2$ and $S = Tvf'^2 = v\mathcal{E}$: energy moves with the wave. For $u = A\sin(kx - \omega t)$ with $T = 100\unit{N}$, $\mu = 0.01\unit{kg/m}$, $A = 1\unit{mm}$ and wavelength $0.5\unit{m}$ ($k = 12.57\unit{m^{-1}}$), the average energy per unit length is $\langle\mathcal{E}\rangle = \tfrac12 TA^2k^2 = 7.90\times 10^{-3}\unit{J/m}$, and the transmitted power is $v\langle\mathcal{E}\rangle = 100\unit{m/s}\times 7.90\times10^{-3}\unit{J/m} = 0.790\unit{W}$. This agrees with the elementary formula $\tfrac12\mu\omega^2A^2v$ for $\omega = vk$.
