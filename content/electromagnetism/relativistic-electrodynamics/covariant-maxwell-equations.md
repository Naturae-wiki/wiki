---
id: electromagnetism/relativistic-electrodynamics/covariant-maxwell-equations
title: Covariant formulation of Maxwell's equations
summary: Maxwell's equations written as tensor equations in terms of the field tensor and four-current.
prerequisites:
- electromagnetism/relativistic-electrodynamics/electromagnetic-field-tensor
- electromagnetism/maxwells-equations/potentials-and-gauges
tags: [electromagnetism, relativity, maxwells-equations, four-current, four-potential, field-tensor]
aliases: [formulazione covariante delle equazioni di Maxwell, equazioni di Maxwell in forma covariante, quadricorrente]
references:
- title: Covariant formulation of classical electromagnetism
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Covariant_formulation_of_classical_electromagnetism
  license: CC-BY-SA-4.0
  note: Checked the signature, the grouping of the four laws into two tensor equations, the invariance of the Lorenz but not of the Coulomb gauge, and the restriction to inertial rectilinear coordinates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Maxwell's equations were written forty years before relativity, and they obeyed it all along. You would not guess it from their usual form. Time stands apart from space, $\vec E$ from $\vec B$, and it takes a long calculation to show that a moving observer finds the same four equations. Written with the [field tensor](electromagnetic-field-tensor.md) the same laws take two lines, and the agreement can be seen at a glance: both sides of each line change in the same way when the observer changes.

This is the meaning of *covariant*. It is not a new theory, nor an approximation for high speeds. It is the old theory in a notation that displays its symmetry.

## The four-current

Charge density $\rho$, in $\mathrm{C/m^3}$, and current density $\vec J$, in $\mathrm{A/m^2}$, belong together. Take a cloud of charge that moves with velocity $\vec u$, and let $\rho_0$ be its density in the frame where it is at rest. Seen in motion, a piece of the cloud contains the same charge, since charge is the same for every observer, but its length along the motion is shorter by $\gamma_u = 1/\sqrt{1 - u^2/c^2}$. So $\rho = \gamma_u\rho_0$ and $\vec J = \rho\vec u = \gamma_u\rho_0\vec u$. These are the components of

$$
J^\mu = \rho_0u^\mu = (c\rho, \vec J)
$$

with $u^\mu = \gamma_u(c, \vec u)$ the four-velocity. Since $\rho_0$ is by definition a number on which all agree, $J^\mu$ is a four-vector, the **four-current**, in $\mathrm{A/m^2}$. If several kinds of charge move with different velocities, their four-currents add.

The derivatives with respect to the coordinates $x^\mu = (ct, x, y, z)$ also have a definite behaviour:

$$
\partial_\mu = \frac{\partial}{\partial x^\mu} = \left(\frac1c\frac{\partial}{\partial t}, \nabla\right),\qquad \partial^\mu = \left(\frac1c\frac{\partial}{\partial t}, -\nabla\right)
$$

By the chain rule $\partial_\mu$ transforms as a four-vector with its index down. With signature $(+,-,-,-)$ raising the index changes the sign of the space part.

## The two equations

$$
\partial_\mu F^{\mu\nu} = \mu_0J^\nu
$$

$$
\partial_\lambda F_{\mu\nu} + \partial_\mu F_{\nu\lambda} + \partial_\nu F_{\lambda\mu} = 0
$$

A repeated index, once up and once down, is summed from 0 to 3. $F^{\mu\nu}$ is antisymmetric, with $F^{i0} = E_i/c$, $F^{12} = -B_z$, $F^{23} = -B_x$, $F^{31} = -B_y$. In $F_{\mu\nu}$, with both indices lowered, the entries with $E$ have the opposite sign and those with $B$ the same: $F_{0i} = E_i/c$ and $F_{12} = -B_z$. The fields are those in vacuum, with *all* charges and currents in $J^\nu$.

**The first equation: the laws with sources.** Set $\nu = 0$. Since $F^{00} = 0$, only space derivatives survive:

$$
\partial_iF^{i0} = \frac1c\nabla\cdot\vec E = \mu_0c\rho\quad\Rightarrow\quad \nabla\cdot\vec E = \mu_0c^2\rho = \frac{\rho}{\varepsilon_0}
$$

That is Gauss's law. Set $\nu = 1$:

$$
\partial_0F^{01} + \partial_2F^{21} + \partial_3F^{31} = -\frac{1}{c^2}\frac{\partial E_x}{\partial t} + \frac{\partial B_z}{\partial y} - \frac{\partial B_y}{\partial z} = \mu_0J_x
$$

This is the $x$ component of $\nabla\times\vec B = \mu_0\vec J + \mu_0\varepsilon_0\,\partial\vec E/\partial t$. The values $\nu = 2, 3$ give the other two.

**The second equation: the laws without sources.** If two of the three indices are equal, antisymmetry makes the left side vanish identically. There remain four independent choices. For $(1,2,3)$,

$$
\partial_1F_{23} + \partial_2F_{31} + \partial_3F_{12} = -\nabla\cdot\vec B = 0
$$

For $(0,1,2)$, with $F_{20} = -E_y/c$ and $F_{01} = E_x/c$,

$$
\partial_0F_{12} + \partial_1F_{20} + \partial_2F_{01} = -\frac1c\left(\frac{\partial B_z}{\partial t} + \frac{\partial E_y}{\partial x} - \frac{\partial E_x}{\partial y}\right) = 0
$$

which is the $z$ component of Faraday's law. The choices $(0,2,3)$ and $(0,3,1)$ give $x$ and $y$.

**Why this proves the covariance.** In a new frame each upper index brings a factor $\Lambda$ and each lower one the inverse. In $\partial_\mu F^{\mu\nu}$ the two factors for the repeated $\mu$ cancel, and one $\Lambda$ remains, for $\nu$. The right-hand side has the same $\Lambda$. So if the equation holds in one inertial frame it holds in all. Gauss's law and the Ampere-Maxwell law need each other: they are the time and space components of a single statement, and a moving observer mixes them.

## Conservation of charge, for free

Apply $\partial_\nu$ to the first equation. On the left, $\partial_\nu\partial_\mu F^{\mu\nu}$: the derivatives can be exchanged, so they are symmetric in $\mu$ and $\nu$, while $F$ is antisymmetric. Exchanging the names of the two summed indices shows that the sum equals its own opposite, so it is zero. Therefore

$$
\partial_\nu J^\nu = \frac{\partial\rho}{\partial t} + \nabla\cdot\vec J = 0
$$

Fields can only exist with sources that satisfy the continuity equation.

## The four-potential

The [potentials](../maxwells-equations/potentials-and-gauges.md) also combine:

$$
A^\mu = \left(\frac\phi c, \vec A\right),\qquad F^{\mu\nu} = \partial^\mu A^\nu - \partial^\nu A^\mu
$$

with $A^\mu$ in $\mathrm{T\,m}$. Check two entries:

$$
F^{10} = -\frac{\partial}{\partial x}\frac\phi c - \frac1c\frac{\partial A_x}{\partial t} = \frac{E_x}{c},\qquad F^{12} = -\frac{\partial A_y}{\partial x} + \frac{\partial A_x}{\partial y} = -B_z
$$

They reproduce $\vec E = -\nabla\phi - \partial\vec A/\partial t$ and $\vec B = \nabla\times\vec A$. Inserted in the second Maxwell equation, this $F$ gives six terms that cancel in pairs, so the sourceless laws hold automatically.

A gauge transformation is $A'^\mu = A^\mu - \partial^\mu\chi$, that is $\vec A' = \vec A + \nabla\chi$ and $\phi' = \phi - \partial\chi/\partial t$. $F^{\mu\nu}$ changes by $-\partial^\mu\partial^\nu\chi + \partial^\nu\partial^\mu\chi = 0$.

The first equation becomes

$$
\partial_\mu\partial^\mu A^\nu - \partial^\nu(\partial_\mu A^\mu) = \mu_0J^\nu
$$

The Lorenz condition $\nabla\cdot\vec A + \dot\phi/c^2 = 0$ is $\partial_\mu A^\mu = 0$, the same for all inertial observers. With it,

$$
\Box A^\nu = \mu_0J^\nu,\qquad \Box = \partial_\mu\partial^\mu = \frac{1}{c^2}\frac{\partial^2}{\partial t^2} - \nabla^2
$$

one wave equation for each component. The condition of the Coulomb gauge, $\nabla\cdot\vec A = 0$, treats space separately and is not preserved by a change of frame. In the Lorenz gauge $A^\mu$ can be taken to be a four-vector; in general it transforms as one up to a gauge transformation.

## Worked example: a neutral wire is not neutral for everyone

A long straight wire carries $I = 10\unit A$ along $+x$ and is neutral in the laboratory: $J^\mu = (0, J_x, 0, 0)$. For an observer who moves along $x$ at $v = \beta c$,

$$
c\rho' = \gamma(0 - \beta J_x)\quad\Rightarrow\quad \rho' = -\frac{\gamma vJ_x}{c^2},\qquad J'_x = \gamma J_x
$$

The cross-section is transverse and does not change, so the wire has a charge per unit length $\lambda' = -\gamma vI/c^2$. For $\beta = 0.10$ this is $-3.4\unit{nC/m}$. At $r = 5.0\unit{cm}$ it produces the radial field

$$
E' = \frac{\lambda'}{2\pi\varepsilon_0r} = -1.2\times10^3\unit{V/m}
$$

directed towards the wire. The transformation of the fields gives the same value by another way: $\vec E' = \gamma\vec v\times\vec B$, with $B = \mu_0I/2\pi r = 40\unit{\mu T}$, has modulus $\gamma vB = 1.2\times10^3\unit{V/m}$, and points towards the wire, since $\uI\times\vec B$ does.

**Where does the charge come from?** Nobody has added any. The figure shows a wire in which fixed positive ions and moving electrons are equally spaced in the laboratory. "How many are there in one metre *now*?" is a question about simultaneous events, and the moving observer has a different *now*. Counted along that line, the two kinds have different spacings. Going round a complete circuit, the excess in one branch is balanced by the deficit in the other, and the total charge is the same for all.

![Spacetime diagram of a neutral wire. Vertical lines are positive ions at rest, dashed slanted lines are electrons moving to the right at 0.4 c, with the same spacing in the laboratory at ct = 0. The oblique line is the present of an observer who moves with the electrons. Along it the electrons (open circles) are farther apart than the ions (filled circles), so for this observer the wire is positively charged](../../../figures/electromagnetism/relativistic-electrodynamics/neutral-wire-spacetime.svg)

In the figure the current of the electrons points to $-x$ while the observer moves to $+x$, so $\rho' = -\gamma vJ_x/c^2$ is positive, as the count shows.

## Worked example: a plane wave

In empty space with $\partial_\mu A^\mu = 0$, try $A^\mu = a^\mu e^{i(kz - \omega t)}$ with constant $a^\mu$ (the real part is understood). Put $k^\mu = (\omega/c, 0, 0, k)$; then $k_\mu x^\mu = \omega t - kz$ and the exponential is $e^{-ik_\mu x^\mu}$. Each $\partial_\mu$ becomes a factor $-ik_\mu$. So

$$
\Box A^\nu = -k_\mu k^\mu A^\nu = 0\quad\Rightarrow\quad k_\mu k^\mu = \frac{\omega^2}{c^2} - k^2 = 0
$$

and the Lorenz condition requires $k_\mu a^\mu = 0$. The first is $\omega = ck$, and because it is an invariant statement, light has speed $c$ for all inertial observers. $k^\mu$ is itself a four-vector: its transformation contains the *relativistic Doppler effect*.

## Checks

- **Dimensions.** $\partial_\mu F^{\mu\nu}$ is in $\mathrm{T/m}$, and $\mu_0J^\nu$ in $\mathrm{(T\,m/A)(A/m^2) = T/m}$.
- **Counting.** The first equation has 4 components and the second 4 independent ones: together eight, as many as the scalar components of [Maxwell's equations](../maxwells-equations/maxwells-equations.md).
- **Statics.** Without time dependence $\Box = -\nabla^2$, and the wave equation gives $\nabla^2\phi = -\mu_0c^2\rho = -\rho/\varepsilon_0$, Poisson's equation.

## Common mistakes and limits

- **Losing the sign in $\partial^\mu$.** The derivative with index *down* has $+\nabla$, the opposite of ordinary four-vectors such as $J_\mu = (c\rho, -\vec J)$.
- **Summing over two indices at the same height.** Only one up and one down gives an invariant sum.
- **Changing the order of indices.** $\partial_\nu F^{\mu\nu} = -\mu_0J^\mu$. Books with other conventions have other signs, with the same physics.
- **Deducing relativity from the notation.** The notation displays the symmetry. That nature has it is an experimental fact.
- **Going beyond the range.** The form given here is for inertial frames and Cartesian coordinates. In accelerated frames or with gravity the derivatives must be modified. In matter one may use the same equations with the bound charges and currents included in $J^\nu$.

## Connections

The page completes the programme begun with the [field tensor](electromagnetic-field-tensor.md): force and field equations now have the same form for every inertial observer. The *Lagrangian of the electromagnetic field* derives both equations from one invariant quantity. The *electromagnetic stress-energy tensor* does for energy and momentum what $J^\mu$ does for charge.
