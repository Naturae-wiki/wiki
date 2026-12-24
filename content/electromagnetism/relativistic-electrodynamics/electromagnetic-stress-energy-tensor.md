---
id: electromagnetism/relativistic-electrodynamics/electromagnetic-stress-energy-tensor
title: Electromagnetic stress-energy tensor
summary: The tensor combining energy density, Poynting flux and Maxwell stresses, whose divergence gives the Lorentz force density.
prerequisites:
- electromagnetism/relativistic-electrodynamics/covariant-maxwell-equations
- electromagnetism/maxwells-equations/maxwell-stress-tensor
tags: [electromagnetism, relativity, stress-energy-tensor, field-tensor, conservation-laws, radiation-pressure]
aliases: [tensore energia-impulso elettromagnetico, tensore energia-impulso del campo elettromagnetico]
references:
  - title: "Electromagnetic stress–energy tensor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electromagnetic_stress%E2%80%93energy_tensor"
    license: "CC-BY-SA-4.0"
    note: "Text only, not formulas: entries (energy density, Poynting vector, minus Maxwell stress), symmetry, zero trace, positive energy, divergence as Lorentz force density and the two conservation laws."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charged capacitor stands on a table. In the laboratory it holds electric energy, but there is no current of energy and no momentum. Someone runs past it. For this observer the field moves, a magnetic field appears beside the electric one, and energy flows. How much energy, and how much flow? One might guess that energy density and energy flux mix like the time and space parts of a four-vector. They don't. The answer needs a third ingredient, the *stress* in the field, its tension and pressure.

Energy density, energy flux, momentum density and stress are the sixteen entries of one array, the **electromagnetic stress-energy tensor**. No smaller set of them is complete for all observers. In return, conservation of energy and of momentum become one equation.

## Definition

We use the conventions of the [covariant formulation](covariant-maxwell-equations.md): $x^\mu = (ct, x, y, z)$, signature $(+,-,-,-)$ with $\eta^{\mu\nu}$ the diagonal array $(1, -1, -1, -1)$, field tensor $F^{\mu\nu}$ with $F^{i0} = E_i/c$ and $F^{12} = -B_z$. The fields are the total ones, in vacuum. Then

$$
T^{\mu\nu} = \frac{1}{\mu_0}\left(F^{\mu\alpha}F_\alpha{}^\nu + \tfrac14\,\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right)
$$

in $\mathrm{J/m^3}$, the same as $\mathrm{N/m^2}$. It is made from two factors $F$, each a tensor, so it is a tensor too: for another inertial observer $T'^{\mu\nu} = \Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta T^{\alpha\beta}$.

**Reading the entries.** Take $T^{00}$. Lowering an index of $F$ gives $F_i{}^0 = -F^{i0} = -E_i/c$, and $F^{0i} = -E_i/c$, so $F^{0\alpha}F_\alpha{}^0 = E^2/c^2$. With $F_{\alpha\beta}F^{\alpha\beta} = 2(B^2 - E^2/c^2)$,

$$
T^{00} = \frac{1}{\mu_0}\left(\frac{E^2}{c^2} + \frac{B^2}{2} - \frac{E^2}{2c^2}\right) = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0} = u
$$

the energy density. For $T^{01}$ the second term is absent, because $\eta^{01} = 0$, and

$$
T^{01} = \frac{1}{\mu_0}\left(F^{02}F_2{}^1 + F^{03}F_3{}^1\right) = \frac{1}{\mu_0}\left[\left(-\frac{E_y}{c}\right)(-B_z) + \left(-\frac{E_z}{c}\right)B_y\right] = \frac{E_yB_z - E_zB_y}{\mu_0c} = \frac{S_x}{c}
$$

with $\vec S = \vec E\times\vec B/\mu_0$ the Poynting vector. For $T^{11}$, $F^{1\alpha}F_\alpha{}^1 = E_x^2/c^2\cdot(-1) + B_z^2 + B_y^2$, and the second term adds $-\tfrac12(B^2 - E^2/c^2)$. Collecting, $T^{11} = -\sigma_{xx}$, where

$$
\sigma_{ij} = \varepsilon_0\left(E_iE_j - \tfrac12\delta_{ij}E^2\right) + \frac{1}{\mu_0}\left(B_iB_j - \tfrac12\delta_{ij}B^2\right)
$$

is the [Maxwell stress tensor](../maxwells-equations/maxwell-stress-tensor.md) (there called $T_{ij}$; here we need another letter). The remaining entries follow in the same way:

$$
T^{\mu\nu} = \begin{pmatrix} u & S_x/c & S_y/c & S_z/c\\ S_x/c & -\sigma_{xx} & -\sigma_{xy} & -\sigma_{xz}\\ S_y/c & -\sigma_{yx} & -\sigma_{yy} & -\sigma_{yz}\\ S_z/c & -\sigma_{zx} & -\sigma_{zy} & -\sigma_{zz}\end{pmatrix}
$$

![Left: the meaning of the sixteen entries. The row says what is transported, energy or a component of momentum, and the column the direction of transport, with column 0 for the density. Right: energy density measured by observers moving along x at various speeds, relative to its value u at rest, for a static electric field across the motion (solid), one along the motion (dashed), and a light wave that the observer follows (dotted)](../../../figures/electromagnetism/relativistic-electrodynamics/stress-energy-blocks-and-boosts.svg)

The first column can be read as $c\,g_i$, with $\vec g = \vec S/c^2$ the momentum density. The row index says *what* is transported, the column index *where to*. $-\sigma_{ij}$ is the flux of the $i$ component of momentum in direction $j$: a pressure when it is positive on the diagonal.

## Three properties

- **Symmetry.** $T^{\mu\nu} = T^{\nu\mu}$. The equality of $T^{0i}$ and $T^{i0}$ says that a flow of energy *is* a density of momentum, $\vec g = \vec S/c^2$. That of the space part keeps angular momentum in balance.
- **Zero trace.** $T^\mu{}_\mu = \frac{1}{\mu_0}(F^{\mu\alpha}F_{\alpha\mu} + F_{\alpha\beta}F^{\alpha\beta}) = 0$, because $\eta^\mu{}_\mu = 4$ and $F_{\alpha\mu} = -F_{\mu\alpha}$. In components, $u = -(\sigma_{xx} + \sigma_{yy} + \sigma_{zz})$: the energy density equals the sum of the three pressures.
- **Positive energy.** $T^{00}\ge0$ for all observers, and it is zero only without field.

## The divergence: energy and momentum in one equation

**Claim.**

$$
\partial_\mu T^{\mu\nu} = -f^\nu,\qquad f^\nu = F^{\nu\lambda}J_\lambda = \left(\frac{\vec J\cdot\vec E}{c},\ \rho\vec E + \vec J\times\vec B\right)
$$

where $f^\nu$, the **four-force density**, collects the power and the Lorentz force per unit volume exerted by the field on the charges.

**Proof.** Differentiate the definition, with the product rule:

$$
\mu_0\,\partial_\mu T^{\mu\nu} = (\partial_\mu F^{\mu\alpha})F_\alpha{}^\nu + F^{\mu\alpha}\,\partial_\mu F_\alpha{}^\nu + \tfrac12F_{\alpha\beta}\,\partial^\nu F^{\alpha\beta}
$$

*First term.* By $\partial_\mu F^{\mu\alpha} = \mu_0J^\alpha$ it is $\mu_0J^\alpha F_\alpha{}^\nu = \mu_0J_\alpha F^{\alpha\nu} = -\mu_0F^{\nu\alpha}J_\alpha = -\mu_0f^\nu$.

*Second term.* Move the indices so that it reads $F_{\mu\alpha}\,\partial^\mu F^{\alpha\nu}$. Since $F_{\mu\alpha}$ is antisymmetric, only the antisymmetric part of the other factor counts:

$$
F_{\mu\alpha}\,\partial^\mu F^{\alpha\nu} = \tfrac12F_{\mu\alpha}\left(\partial^\mu F^{\alpha\nu} - \partial^\alpha F^{\mu\nu}\right) = \tfrac12F_{\mu\alpha}\left(\partial^\mu F^{\alpha\nu} + \partial^\alpha F^{\nu\mu}\right)
$$

The sourceless Maxwell equation says that $\partial^\mu F^{\alpha\nu} + \partial^\alpha F^{\nu\mu} + \partial^\nu F^{\mu\alpha} = 0$, so the bracket is $-\partial^\nu F^{\mu\alpha}$. The second term is $-\tfrac12F_{\mu\alpha}\,\partial^\nu F^{\mu\alpha}$ and cancels the third. Dividing by $\mu_0$ gives the claim. Every one of Maxwell's equations has been used.

**What it contains.** For $\nu = 0$, multiplied by $c$:

$$
\frac{\partial u}{\partial t} + \nabla\cdot\vec S = -\vec J\cdot\vec E
$$

which is [Poynting's theorem](../maxwells-equations/poynting-theorem.md). For $\nu = i$, with $T^{0i} = c\,g_i$:

$$
\frac{\partial g_i}{\partial t} - \sum_j\frac{\partial\sigma_{ij}}{\partial x_j} = -f_i
$$

which is the balance of momentum. In relativity neither can hold for all observers without the other, since a change of observer mixes them. Where there are no charges, $\partial_\mu T^{\mu\nu} = 0$. If the matter has a stress-energy tensor of its own, with divergence $+f^\nu$, the sum of the two has zero divergence, and total energy and momentum are conserved.

## Worked example: running past a capacitor

Between the plates let $E = 1.0\times10^6\unit{V/m}$, so $u = \tfrac12\varepsilon_0E^2 = 4.43\unit{J/m^3}$. An observer moves along $x$ at $v = \beta c$. The transformation with two factors $\Lambda$ gives

$$
u' = T'^{00} = \gamma^2\left(T^{00} - 2\beta T^{01} + \beta^2T^{11}\right),\qquad \gamma = \frac{1}{\sqrt{1 - \beta^2}}
$$

**Motion parallel to the plates.** $\vec E$ is along $y$. Across the lines there is a pressure, $T^{11} = -\sigma_{xx} = +u$, and $T^{01} = 0$. So

$$
u' = \gamma^2(1 + \beta^2)\,u
$$

For $\beta = 0.60$, $\gamma = 1.25$ and $u' = 2.125\,u = 9.41\unit{J/m^3}$. Check it with the fields: $E' = \gamma E = 1.25\times10^6\unit{V/m}$ and $B' = \gamma vE/c^2 = 2.50\unit{mT}$ give $\tfrac12\varepsilon_0E'^2 + B'^2/2\mu_0 = 9.41\unit{J/m^3}$. A cloud of particles at rest, without stress, would have given $\gamma^2u = 6.92\unit{J/m^3}$. The rest is due to the pressure.

**Motion along the field.** Now $\vec E$ is along $x$, where there is a tension, $T^{11} = -u$. Then $u' = \gamma^2(1 - \beta^2)u = u$. Nothing changes, as it must, since the component of $\vec E$ along the motion is the same for all. The entries of the tensor are arranged so that a stretched field looks the same to everyone who moves along it.

## Worked example: light and thermal radiation

**A light wave.** For a plane wave along $x$, $S_x = cu$ and $-\sigma_{xx} = u$, all other entries being zero. So $T^{00} = T^{01} = T^{11} = u$ and

$$
u' = \gamma^2(1 - \beta)^2u = \frac{1 - \beta}{1 + \beta}\,u
$$

An observer who runs after the wave at $0.60c$ finds a quarter of the energy density, and of the intensity. For sunlight outside the atmosphere, $1361\unit{W/m^2}$, $u = 4.54\unit{\mu J/m^3}$ would become $1.13\unit{\mu J/m^3}$.

**Radiation in a hot cavity.** Waves run in all directions with random phases. On average there is no net flow, $\langle T^{0i}\rangle = 0$, and the three pressures are equal. Zero trace then fixes them:

$$
p = \frac u3
$$

At $5772\unit K$, the effective temperature of the Sun's surface, black-body radiation has $u = 0.840\unit{J/m^3}$, so $p = 0.280\unit{Pa}$. The relation used no detail of the spectrum.

## Checks

- **Dimensions.** $F^2/\mu_0$ is in $\mathrm{T^2\,A/(T\,m) = T\,A/m = N/m^2}$.
- **Pure magnetic field.** $u = B^2/2\mu_0$, with tension along the lines and pressure across, as in the electric case.
- **Low speed.** For $\beta\ll1$ the capacitor gives $u'\approx(1 + 2\beta^2)u$: a correction of second order.

## Common mistakes and limits

- **Treating $(u, \vec S/c)$ as a four-vector.** It is one row of a tensor. Even the *total* energy and momentum of a field with sources form a four-vector only when the stresses that hold the charges in place are counted as well.
- **Confusing signs.** The space part is *minus* the Maxwell stress tensor as defined for forces. With signature $(-,+,+,+)$ the formula in terms of $F$ changes, but the array above does not.
- **Using the canonical tensor.** The recipe of [field theory](../../mechanics/classical-field-theory/energy-momentum-tensor.md) applied directly to the electromagnetic Lagrangian gives an array that is neither symmetric nor gauge invariant. The one given here differs from it, in empty space, by a term whose divergence vanishes.
- **Expecting $\partial_\mu T^{\mu\nu} = 0$ with charges present.** The field alone is not isolated there.
- **Applying it inside matter with free charges only.** As it stands the tensor needs all charges, bound ones included.

## Connections

The page unites [Poynting's theorem](../maxwells-equations/poynting-theorem.md) and the [Maxwell stress tensor](../maxwells-equations/maxwell-stress-tensor.md) in the language of the [field tensor](electromagnetic-field-tensor.md). It can also be derived from the *Lagrangian of the electromagnetic field*. In general relativity the stress-energy tensor is the source of gravity, so electromagnetic fields, light included, produce gravity. The relation $p = u/3$ holds for the radiation inside stars and in the early universe.
