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
Sunlight warms the ground, and it also pushes on it, very gently. The light therefore carries both energy and momentum, and both are spread through space and on the move. To describe them we need four densities, one for energy and three for the components of momentum. Each of the four can flow in three directions, which makes twelve fluxes. The **energy-momentum tensor**, or stress-energy tensor, is the $4\times4$ table that holds these sixteen numbers at each point. Its rows and columns are not independent bookkeeping: under a change of inertial frame they mix, so energy density in one frame is partly pressure in another.

## Reading the components

The coordinates are $x^\mu = (ct, x, y, z)$ and the metric is $\eta = \operatorname{diag}(1,-1,-1,-1)$. In $T^{\mu\nu}$ the first index says *density or flux*, the second says *of what*. All components have the dimensions of an energy density, $\mathrm{J/m^3} = \mathrm{Pa}$:

- $T^{00} = u$ is the energy density.
- $c\,T^{i0} = S^i$ is the energy flux in direction $i$: energy per unit area and time, in $\mathrm{W/m^2}$.
- $T^{0i}/c = g^i$ is the density of momentum component $i$, in $\mathrm{kg\,m^{-2}\,s^{-1}}$.
- $T^{ij}$ is the flux in direction $i$ of momentum component $j$. A flux of momentum through a surface is a force per unit area, so this block is the **stress**: pressures on the diagonal, shear stresses off it.

![(a) The sixteen components: the first index chooses the row (density or flux through a surface facing $x$, $y$ or $z$), the second the column (energy or a momentum component). (b) The stress of a uniform electric field between charged plates. The surrounding field pulls on a block along the field lines and pushes on it across them.](../../../figures/mechanics/classical-field-theory/energy-momentum-components.svg)

Conservation of all four quantities is one equation, $\partial_\mu T^{\mu\nu} = 0$. For $\nu = 0$, multiplied by $c$, it reads

$$
\partial_tu + \nabla\cdot\vec S = 0 ,
$$

the balance of energy. For $\nu = i$ it is the same balance for momentum. Integrated over a volume that contains the whole field, each gives a constant total.

Many books call $T^{0i}$ the energy flux and $T^{i0}$ the momentum density. When the tensor is symmetric the two readings agree, and $\vec g = \vec S/c^2$: a flow of energy always carries momentum.

## The canonical tensor

Let fields $\phi_a$ have a [Lagrangian density](lagrangian-density.md) $\mathcal{L}(\phi_a, \partial_\mu\phi_a)$ with **no explicit dependence on $x$**. The **canonical energy-momentum tensor** is

$$
T^\mu{}_\nu = \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\nu\phi_a - \delta^\mu{}_\nu\,\mathcal{L},
$$

with a sum over $a$ and $\delta^\mu{}_\nu$ the Kronecker delta; the lower index is raised with $\eta$. To see that it is conserved, differentiate $\mathcal{L}$ along $x^\nu$:

$$
\partial_\nu\mathcal{L} = \frac{\partial\mathcal{L}}{\partial\phi_a}\,\partial_\nu\phi_a + \frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\mu\partial_\nu\phi_a .
$$

The field equations replace $\partial\mathcal{L}/\partial\phi_a$ by $\partial_\mu\big(\partial\mathcal{L}/\partial(\partial_\mu\phi_a)\big)$. The right side is then the derivative of a product:

$$
\partial_\nu\mathcal{L} = \partial_\mu\!\left(\frac{\partial\mathcal{L}}{\partial(\partial_\mu\phi_a)}\,\partial_\nu\phi_a\right).
$$

Since $\partial_\nu\mathcal{L} = \partial_\mu(\delta^\mu{}_\nu\mathcal{L})$, moving everything to one side gives $\partial_\mu T^\mu{}_\nu = 0$. This is [Noether's theorem for fields](noethers-theorem-for-fields.md) applied to translations. If $\mathcal{L}$ depends explicitly on $x^\nu$, the same steps give $\partial_\mu T^\mu{}_\nu = -\partial\mathcal{L}/\partial x^\nu$ (derivative at fixed fields): a background that varies in time or space exchanges energy or momentum with the field.

**Scalar field.** For $\mathcal{L} = \tfrac12\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2$, in natural units,

$$
T^{\mu\nu} = \partial^\mu\phi\,\partial^\nu\phi - \eta^{\mu\nu}\mathcal{L}, \qquad T^{00} = \tfrac12(\partial_t\phi)^2 + \tfrac12|\nabla\phi|^2 + \tfrac12m^2\phi^2 .
$$

The energy density is a sum of squares, and the momentum density is $T^{0i} = -\partial_t\phi\,\partial_i\phi$.

## Making it symmetric

For the electromagnetic field, $\mathcal{L} = -\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}$, the definition gives

$$
T^{\mu\nu}_\text{can} = -\frac{1}{\mu_0}F^{\mu\lambda}\,\partial^\nu A_\lambda + \frac{1}{4\mu_0}\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta} .
$$

It contains the bare potential, so it is neither symmetric nor gauge invariant. The cure is to add $\frac{1}{\mu_0}F^{\mu\lambda}\partial_\lambda A^\nu$. Without charges $\partial_\lambda F^{\mu\lambda} = 0$, so the added term equals $\frac{1}{\mu_0}\partial_\lambda(F^{\mu\lambda}A^\nu)$. Its divergence $\partial_\mu\partial_\lambda(\dots)$ vanishes because $F^{\mu\lambda}$ is antisymmetric, and for localized fields it does not change the total energy or momentum. As $\partial^\nu A_\lambda - \partial_\lambda A^\nu = F^\nu{}_\lambda$, the result is

$$
T^{\mu\nu} = \frac{1}{\mu_0}\left(F^{\mu\lambda}F_\lambda{}^\nu + \tfrac14\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right),
$$

with $u = \tfrac12\varepsilon_0|\vec E|^2 + |\vec B|^2/2\mu_0$ and $\vec S = \vec E\times\vec B/\mu_0$, the Poynting vector. The general recipe is the *Belinfante–Rosenfeld* construction. Symmetry matters for angular momentum: with $M^{\lambda\mu\nu} = x^\mu T^{\lambda\nu} - x^\nu T^{\lambda\mu}$,

$$
\partial_\lambda M^{\lambda\mu\nu} = T^{\mu\nu} - T^{\nu\mu},
$$

which vanishes only for a symmetric tensor.

When charges are present, the field alone does not conserve energy. For $\nu = 0$ the divergence becomes $\partial_\mu T^{\mu0} = -\vec E\cdot\vec J/c$, the rate at which the field does work on the charges. The sum of the tensors of field and matter is still conserved.

## Worked examples

**Sunlight.** Above the atmosphere sunlight brings $S = 1361\unit{W/m^2}$. For a plane wave along $x$ all the energy moves at $c$, so $u = S/c = 4.54\times10^{-6}\unit{J/m^3}$ and $g = S/c^2 = 1.51\times10^{-14}\unit{kg\,m^{-2}\,s^{-1}}$. That momentum also moves at $c$, and what crosses a unit area in one second is the content of a column of length $c\times1\unit{s}$, so its flux is $T^{11} = gc = 4.54\times10^{-6}\unit{Pa}$. The averaged tensor has four equal entries, $T^{00} = T^{01} = T^{10} = T^{11} = 4.54\unit{\mu Pa}$, and zeros elsewhere. A black sail of $100\unit{m^2}$ facing the Sun feels a force of $0.45\unit{mN}$, and a perfect mirror twice that. The trace $\eta_{\mu\nu}T^{\mu\nu} = T^{00} - T^{11}$ is zero, as it is for every electromagnetic field.

**The field between plates.** For $\vec E$ along $x$ and $\vec B = 0$ the formula gives $T^{11} = -\tfrac12\varepsilon_0E^2$ and $T^{22} = T^{33} = +\tfrac12\varepsilon_0E^2$: tension along the lines, pressure across them, as in panel (b). At $E = 10^6\unit{V/m}$ this is $4.43\unit{Pa}$, which is the attraction per unit area between the plates of a capacitor.

**A string.** With tension $T$ (now a force), mass per length $\mu$ and displacement $u(x, t)$, the canonical tensor in the coordinates $(t, x)$ has $T^t{}_t = \tfrac12\mu(\partial_tu)^2 + \tfrac12T(\partial_xu)^2$ and $T^x{}_t = -T\,\partial_tu\,\partial_xu$. These are the energy density and the power found by elementary means in [energy transport by waves](../mechanical-waves/energy-transport-by-waves.md). For $T = 100\unit{N}$, $\mu = 0.01\unit{kg/m}$, amplitude $1\unit{mm}$ and wavelength $0.5\unit{m}$, the wave number is $k = 12.57\unit{m^{-1}}$. The mean energy density is $\tfrac12TA^2k^2 = 7.90\times10^{-3}\unit{J/m}$, and at $v = 100\unit{m/s}$ the mean power is $0.790\unit{W}$.

## Matter and gravity

A perfect fluid, one with no viscosity or heat conduction, has

$$
T^{\mu\nu} = \left(\rho + \frac{p}{c^2}\right)U^\mu U^\nu - p\,\eta^{\mu\nu},
$$

where $\rho c^2$ is the energy density and $p$ the pressure measured in its rest frame, and $U^\mu$ is its four-velocity. **Check:** at rest $U^\mu = (c, 0, 0, 0)$, and the tensor is $\operatorname{diag}(\rho c^2, p, p, p)$.

In general relativity this tensor is the source of the [curvature](../../geometry/differential-geometry/curvature.md) of spacetime. There it is defined by the response of the matter action to the metric,

$$
T_{\mu\nu} = \frac{2}{\sqrt{-g}}\,\frac{\delta S_\text{matter}}{\delta g^{\mu\nu}},
$$

for this signature and $c = 1$, with $g$ the determinant of the metric. It is symmetric from the start. Pressure gravitates as well as mass, which matters in the expansion of the universe described by the [FLRW metric](../../cosmology/homogeneous-universe/flrw-metric.md).

## Common mistakes

- **Mixing signatures.** With $\operatorname{diag}(-1,1,1,1)$ the fluid formula has $+p\,g^{\mu\nu}$, and the metric definition has a minus sign.
- **Lowering one index without care.** $T^0{}_0 = T^{00}$, but $T^i{}_j = -T^{ij}$.
- **Expecting $T^{ii}$ to be positive.** A diagonal stress is a pressure when positive and a tension when negative.
- **Taking the local energy density as unique.** Different tensors can give the same totals. Gravity, which responds to $T^{\mu\nu}$ at each point, selects one.
- **Conserving the wrong total.** $\partial_\mu T^{\mu\nu} = 0$ holds for the complete system, not for a part that is being pushed.
