---
id: relativity/advanced-topics/adm-formalism
title: ADM formalism
summary: A Hamiltonian formulation of general relativity splitting spacetime into space and time.
prerequisites: [relativity/foundations-of-general-relativity/einstein-field-equations]
tags: [general-relativity, hamiltonian-mechanics, extrinsic-curvature, constraints, initial-value-problem, numerical-relativity]
aliases: [formalismo ADM, formalismo 3+1, formulazione hamiltoniana della relatività generale]
references:
  - title: ADM formalism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/ADM_formalism
    license: CC-BY-SA-4.0
    note: Checked the authors, the first publication in 1959, the roles of lapse and shift as multipliers, the two constraints and the energy at infinity.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A film is a stack of still pictures. Run it, and the stack becomes motion. The ADM formalism, named after Richard Arnowitt, Stanley Deser and Charles Misner, who first published it in 1959, treats spacetime in the same way: it cuts the four-dimensional whole into a stack of three-dimensional spaces, one for each value of a time coordinate, and asks how the geometry of space changes from one picture to the next.

Two things come out. General relativity takes the form of [Hamilton's equations](../../mechanics/hamiltonian-mechanics/hamiltons-equations.md), with the metric of space as the coordinate and its rate of change as the momentum. And four of the ten field equations turn out not to be laws of motion at all. They are conditions that each single picture must satisfy, as Gauss's law restricts the electric field at one instant.

We assume that spacetime can be cut into such slices, which excludes, for example, spacetimes with closed timelike curves.

## Lapse, shift and the metric of space

We use the signature $(-,+,+,+)$, $x^0 = ct$, and the [field equations](../foundations-of-general-relativity/einstein-field-equations.md) $G_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$. Latin indices run over $1,2,3$. Each slice $t = \text{const}$ is spacelike and has unit normal $n^\mu$, with $n_\mu n^\mu = -1$, pointing to the future. Any metric can then be written

$$
\dd s^2 = -N^2c^2\dd t^2+\gamma_{ij}\left(\dd x^i+N^ic\,\dd t\right)\left(\dd x^j+N^jc\,\dd t\right).
$$

- $\gamma_{ij}$ is the metric of the slice. It measures lengths at one instant $t$.
- The **lapse** $N>0$ says how much proper time passes from one slice to the next along the normal: $\dd\tau = N\,\dd t$.
- The **shift** $N^i$ says how the space coordinates slide with respect to the normal.

All are pure numbers if the $x^i$ are lengths. The $10$ components of $g_{\mu\nu}$ have become $6+1+3$. Lapse and shift describe how we choose to label the slices, not the geometry of any one of them. Indices $i,j$ are moved with $\gamma_{ij}$; $\gamma$ is its determinant, $D_i$ its covariant derivative and ${}^{(3)}\!R$ its scalar curvature. The four-dimensional volume element contains $\sqrt{-g} = N\sqrt\gamma$.

![Left: two neighbouring slices. From the event P the normal direction leads to A after the proper time N dt. The event B has the same space coordinates as P; the shift is the displacement from A to B along the slice. Right: two slices of flat spacetime with their unit normals. Where the normals spread, observers moving along them see space expand and the trace K is positive; where they approach each other, K is negative](../../../figures/relativity/advanced-topics/foliation-lapse-shift.svg)

## Two kinds of curvature

A sheet of paper rolled into a cylinder is still flat for an ant on it, but it bends in the room. The first notion is the intrinsic curvature ${}^{(3)}\!R$. The second is the **extrinsic curvature**, the way the normal changes along the slice:

$$
K_{ij} = \nabla_in_j = \frac1{2N}\left(\frac1c\frac{\partial\gamma_{ij}}{\partial t}-D_iN_j-D_jN_i\right),\qquad K = \gamma^{ij}K_{ij},
$$

in $\mathrm{m^{-1}}$. The second form says that $K_{ij}$ is half the rate of change of $\gamma_{ij}$ along the normal: it is the velocity of the geometry. Many books define $K_{ij}$ with the opposite sign.

**Gauss's relation.** At an event $P$ take a local inertial frame with $n$ along the time axis. Near $P$ the slice is $x^0 = f$ with $f = \frac12K_{ij}x^ix^j$ to second order, because then $n_i = \partial_if$ and $\partial_in_j = K_{ij}$. Inserting $\dd x^0 = \partial_if\,\dd x^i$ in the metric adds to $\gamma_{ij}$ the term $q_{ij} = -\partial_if\,\partial_jf$. A second-order term $q_{ij}$ adds to the scalar curvature at $P$ the amount $\partial_i\partial_jq_{ij}-\partial_j\partial_jq_{ii}$. With $\partial_if = K_{ik}x^k$ this is

$$
\underbrace{-\left(K^2+K_{ij}K_{ij}\right)}_{\partial_i\partial_jq_{ij}}+\underbrace{2K_{ij}K_{ij}}_{-\partial_j\partial_jq_{ii}} = K_{ij}K^{ij}-K^2 .
$$

The rest of ${}^{(3)}\!R$ comes from the curvature of spacetime. It is $\sum_{ij}R_{ijij}$, and since $R = \sum_{ij}R_{ijij}-2R_{00}$ in this frame, it equals $R+2R_{00} = 2G_{00}$. In any coordinates, then,

$$
2\,G_{\mu\nu}n^\mu n^\nu = {}^{(3)}\!R+K^2-K_{ij}K^{ij} .
$$

No second time derivative of $\gamma_{ij}$ appears on the right.

## The action and the momenta

The Einstein-Hilbert action is $S = \frac{c^4}{16\pi G}\int\sqrt{-g}\,R\;\dd^3x\,\dd t$; varying it gives the vacuum field equations. We need $R$ in terms of the slices. By the definition of the Riemann tensor $R_{\mu\nu}n^\mu n^\nu = n^\mu(\nabla_\lambda\nabla_\mu-\nabla_\mu\nabla_\lambda)n^\lambda$. Taking the outer derivatives out as divergences,

$$
R_{\mu\nu}n^\mu n^\nu = (\nabla_\mu n^\mu)^2-(\nabla_\lambda n^\mu)(\nabla_\mu n^\lambda)+\text{div} = K^2-K_{ij}K^{ij}+\text{div} .
$$

Also $2G_{\mu\nu}n^\mu n^\nu = 2R_{\mu\nu}n^\mu n^\nu+R$. Solving for $R$ and using Gauss's relation,

$$
R = {}^{(3)}\!R+K_{ij}K^{ij}-K^2+\text{div} .
$$

A divergence integrates to a boundary term and does not affect the equations inside. The Lagrangian density is therefore

$$
\mathcal L = \frac{c^4}{16\pi G}\,N\sqrt\gamma\left({}^{(3)}\!R+K_{ij}K^{ij}-K^2\right),
$$

"kinetic" terms quadratic in the velocity, and ${}^{(3)}\!R$ in the role of minus a potential. Since $\partial K_{ij}/\partial\dot\gamma_{ij} = 1/(2Nc)$, the momentum conjugate to $\gamma_{ij}$ is

$$
\pi^{ij} = \frac{\partial\mathcal L}{\partial\dot\gamma_{ij}} = \frac{c^3}{16\pi G}\sqrt\gamma\left(K^{ij}-K\gamma^{ij}\right).
$$

No time derivative of $N$ or $N^i$ occurs, so they have no momenta.

## The Hamiltonian is made of constraints

Invert the last formula. Its trace is $\pi = -\frac{c^3}{8\pi G}\sqrt\gamma\,K$, so $K^{ij} = \frac{16\pi G}{c^3\sqrt\gamma}\left(\pi^{ij}-\frac12\pi\gamma^{ij}\right)$. The definition of $K_{ij}$ gives $\dot\gamma_{ij} = 2NcK_{ij}+c(D_iN_j+D_jN_i)$. In $\pi^{ij}\dot\gamma_{ij}-\mathcal L$ integrate the shift term by parts and drop the boundary term. The result is

$$
H = \int\left(N\mathcal H+N^i\mathcal H_i\right)\dd^3x,
$$

$$
\mathcal H = \frac{16\pi G}{c^2\sqrt\gamma}\left(\pi_{ij}\pi^{ij}-\tfrac12\pi^2\right)-\frac{c^4\sqrt\gamma}{16\pi G}\,{}^{(3)}\!R,\qquad
\mathcal H_i = -2c\,D_j\pi^j{}_i .
$$

Lapse and shift enter linearly, as [Lagrange multipliers](../../mechanics/lagrangian-mechanics/constraint-forces-and-lagrange-multipliers.md). Varying them gives four equations without second time derivatives, the **Hamiltonian** and **momentum constraints**:

$$
\mathcal H = 0,\qquad \mathcal H_i = 0 .
$$

With matter, the first becomes, by Gauss's relation and the field equations,

$$
{}^{(3)}\!R+K^2-K_{ij}K^{ij} = \frac{16\pi G}{c^4}\,E ,
$$

where $E = T_{\mu\nu}n^\mu n^\nu$ is the energy density for observers moving along the normals. The other six field equations are contained in Hamilton's equations, $\dot\gamma_{ij} = \delta H/\delta\pi^{ij}$ and $\dot\pi^{ij} = -\delta H/\delta\gamma_{ij}$. The first returns the definition of $K_{ij}$; the second holds the dynamics. Thanks to the Bianchi identity, exact evolution keeps the constraints satisfied if they hold on the first slice.

**Counting.** Each point has $6+6$ variables. Four constraints and the freedom to choose four coordinates remove $8$. The remaining $4$ are two coordinates and two momenta: gravity has **two degrees of freedom per point**, the two polarizations of gravitational waves.

## Worked examples

**The expanding universe.** For the flat [FLRW metric](../../cosmology/homogeneous-universe/flrw-metric.md) $N = 1$, $N^i = 0$ and $\gamma_{ij} = a^2\delta_{ij}$. Then $K_{ij} = (\dot a/ca)\gamma_{ij}$, $K = 3\dot a/ca$, $K_{ij}K^{ij} = K^2/3$, and ${}^{(3)}\!R = 0$. The constraint with $E = \rho c^2$ reads $6\dot a^2/(c^2a^2) = 16\pi G\rho/c^2$, that is $(\dot a/a)^2 = 8\pi G\rho/3$. The first *Friedmann equation* is a constraint, not a law of motion. For $\dot a/a = 70\unit{km/s}$ per megaparsec, $K = 2.3\times10^{-26}\unit{m^{-1}}$ and $\rho = 9.2\times10^{-27}\unit{kg/m^3}$.

**Two black holes at rest.** In vacuum, at a moment when $K_{ij} = 0$, the only condition left is ${}^{(3)}\!R = 0$. Try $\gamma_{ij} = \psi^4\delta_{ij}$, for which ${}^{(3)}\!R = -8\psi^{-5}\nabla^2\psi$. The constraint is Laplace's equation, $\nabla^2\psi = 0$. One solution is

$$
\psi = 1+\frac{\alpha_1}{2r_1}+\frac{\alpha_2}{2r_2},
$$

with $r_1,r_2$ the coordinate distances from two points, $d$ apart. With one term this is a slice of the *Schwarzschild solution* of mass $M = \alpha c^2/G$. Far away the two together look like a body of mass $(\alpha_1+\alpha_2)c^2/G$. Close to the first hole, however, the constant term is $1+\alpha_2/2d$ instead of $1$, and rescaling shows its own mass to be $m_1 = \frac{c^2}G\alpha_1\left(1+\frac{\alpha_2}{2d}\right)$. So

$$
M_\text{tot}c^2-(m_1+m_2)c^2 = -\frac{c^4}G\frac{\alpha_1\alpha_2}d\approx-\frac{Gm_1m_2}d :
$$

the Newtonian binding energy, contained in the constraint. For two holes of $30$ solar masses with $d = 1000\unit{km}$, $\alpha = 43.4\unit{km}$ and the binding energy is $1.27$ solar masses, against $1.33$ from Newton's formula with the same $d$.

## Checks

- **Dimensions.** $c^3/G$ is in $\mathrm{kg/s}$; times $K$ it gives $\mathrm{kg\,m^{-1}s^{-1} = J\,s/m^3}$, a momentum density conjugate to a pure number. $\mathcal H$ is in $\mathrm{J/m^3}$.
- **Flat space.** $\gamma_{ij} = \delta_{ij}$, $\pi^{ij} = 0$ satisfies all constraints.
- **Another slicing.** With $N = 1$, $N^r = \sqrt{r_\text s/r}$ and flat $\gamma_{ij}$, one gets the Schwarzschild field of radius $r_\text s$ again. Put $s = \sqrt{r_\text s/r^3}$. In orthonormal axes $K_{ij} = \operatorname{diag}(\frac12s,-s,-s)$, so $K^2 = K_{ij}K^{ij} = \frac94s^2$: the constraint holds, with all the gravity in the extrinsic curvature.

## Common mistakes

- **"$H = 0$, so nothing happens" or "the energy is zero".** $\mathcal H = 0$ holds on solutions, but its derivatives still generate the evolution. If space is flat at large distance, the boundary terms dropped above must be restored. They give the total (ADM) energy, $Mc^2$ in the example.
- **Taking the slices as physical.** Different choices of $N$ and $N^i$ describe the same spacetime.
- **Choosing $\gamma_{ij}$ and $K_{ij}$ freely.** Initial data must first solve the constraints.
- **Putting the equations as they stand on a computer.** In this form small errors can grow without control. Practical codes use rearranged variables or other formulations.

## Connections

The page reorganizes the [Einstein field equations](../foundations-of-general-relativity/einstein-field-equations.md) through the [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md). The split is the starting point of *numerical relativity*, which computes the waves from merging black holes, and of *canonical quantum gravity*, where the constraint $\mathcal H = 0$ becomes a condition on the wave function of the geometry.
