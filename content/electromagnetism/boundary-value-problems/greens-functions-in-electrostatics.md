---
id: electromagnetism/boundary-value-problems/greens-functions-in-electrostatics
title: Green's functions in electrostatics
summary: The potential of a point source with given boundary conditions, from which the solution for any charge distribution follows.
prerequisites: [differential-equations/partial-differential-equations/laplace-and-poisson-equations]
tags: [electrostatics, green-functions, boundary-value-problems, potential-theory]
aliases: [funzione di Green in elettrostatica, funzioni di Green per l'elettrostatica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Electrostatics is linear: the potential of two charge distributions together is the sum of their potentials. So if one knows the potential of a single point charge, the potential of any distribution follows by adding up point charges. In empty space that point-charge potential is Coulomb's $1/r$. Near conductors, the point charge also induces surface charges, and its potential changes shape; the potential of a unit point charge that also meets the boundary conditions is the **Green's function** of the problem. Once it is known for a given region, every electrostatic problem in that region, with any charges inside and any potentials on the walls, reduces to an integral. The picture to keep in mind is a response function: the Green's function $G(\vec r,\vec r')$ is the potential at $\vec r$ caused by a unit source at $\vec r'$, with the walls doing whatever they must.

## Definition

The potential $\phi$ (in $\mathrm{V}$) obeys the [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) $\nabla^2\phi=-\rho/\varepsilon_0$, with $\rho$ the charge density (in $\mathrm{C/m^3}$) and $\varepsilon_0$ the vacuum permittivity. A Green's function for a region $V$ bounded by a surface $S$ is a function $G(\vec r,\vec r')$ such that

$$
\nabla^2_{\vec r'}\,G(\vec r,\vec r')=-\delta^3(\vec r-\vec r')\qquad\text{for }\vec r,\vec r'\text{ in }V,
$$

where $\delta^3$ is the three-dimensional [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), with units $\mathrm{m^{-3}}$, so $G$ has units $\mathrm{m^{-1}}$. In free space, with $G\to0$ at infinity,

$$
G_0(\vec r,\vec r')=\frac{1}{4\pi|\vec r-\vec r'|}.
$$

This is the potential of a charge $\varepsilon_0$, so a charge $q$ at $\vec r'$ has potential $qG_0/\varepsilon_0$, Coulomb's law. Any other Green's function for the region differs from $G_0$ by a function $F$ with $\nabla'^2F=0$ inside $V$, chosen to meet a boundary condition. The **Dirichlet** Green's function $G_\text{D}$ vanishes when $\vec r'$ is on $S$; physically, it is the potential of a unit charge inside a grounded conducting enclosure.

Some books use $G=1/|\vec r-\vec r'|$ with $\nabla^2G=-4\pi\delta^3$; the factor $4\pi$ then moves into the formulas below.

## The free-space function and the representation formula

First, $\nabla^2G_0=0$ away from $\vec r'$, because $1/r$ is harmonic for $r\neq0$. Its singular part is fixed by the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md): on a sphere of radius $R$ around $\vec r'$, $\nabla G_0=-\vers r/(4\pi R^2)$, whose outward flux is $-4\pi R^2/(4\pi R^2)=-1$ for every $R$. So the integral of $\nabla^2G_0$ over any volume containing $\vec r'$ is $-1$, which is what $-\delta^3$ means.

Next, take Green's second identity for two functions $\phi$ and $G$ in $V$, with $\vers n$ the outward normal on $S$ and all derivatives with respect to $\vec r'$:

$$
\int_V\left(\phi\,\nabla'^2G-G\,\nabla'^2\phi\right)\dd V'=\oint_S\left(\phi\,\frac{\partial G}{\partial n'}-G\,\frac{\partial\phi}{\partial n'}\right)\dd S' .
$$

Substituting $\nabla'^2G=-\delta^3(\vec r-\vec r')$ and $\nabla'^2\phi=-\rho/\varepsilon_0$, the first term of the volume integral gives $-\phi(\vec r)$. Rearranging,

$$
\phi(\vec r)=\frac{1}{\varepsilon_0}\int_V G(\vec r,\vec r')\,\rho(\vec r')\,\dd V'+\oint_S\left(G\,\frac{\partial\phi}{\partial n'}-\phi\,\frac{\partial G}{\partial n'}\right)\dd S' .
$$

This holds for any Green's function, but as it stands it needs both $\phi$ and $\partial\phi/\partial n$ on $S$, which cannot be prescribed independently. Choosing $G=G_\text{D}$, which vanishes on $S$, removes the unknown normal derivative:

$$
\phi(\vec r)=\frac{1}{\varepsilon_0}\int_V G_\text{D}(\vec r,\vec r')\,\rho(\vec r')\,\dd V'-\oint_S\phi(\vec r')\,\frac{\partial G_\text{D}}{\partial n'}\,\dd S' .
$$

The first term is the contribution of the charges inside, screened by the grounded walls; the second carries the potentials imposed on the walls. For prescribed surface charge (Neumann data) one cannot simply set $\partial G/\partial n'=0$, since its integral over $S$ must equal $-1$ by the flux argument; the usual choice $\partial G_\text{N}/\partial n'=-1/A$, with $A$ the area of $S$, adds the average of $\phi$ over $S$, a constant.

The Dirichlet function is symmetric, $G_\text{D}(\vec r,\vec r')=G_\text{D}(\vec r',\vec r)$, as follows from Green's identity with two Green's functions. This is a reciprocity theorem: the potential at $\vec r$ due to a unit charge at $\vec r'$ equals the potential at $\vec r'$ due to a unit charge at $\vec r$, whatever grounded conductors are present.

## Worked example: a disc held at a potential in a grounded plane

Take the half-space $z>0$ above the plane $z=0$. Its Dirichlet Green's function comes from the [method of images](../../differential-equations/greens-functions/method-of-images.md): a unit source at $\vec r'=(x',y',z')$ and an opposite one at its mirror point $(x',y',-z')$,

$$
G_\text{D}=\frac{1}{4\pi}\left[\frac{1}{\sqrt{s^2+(z-z')^2}}-\frac{1}{\sqrt{s^2+(z+z')^2}}\right],\qquad s^2=(x-x')^2+(y-y')^2 ,
$$

which vanishes when $z'=0$. The outward normal on the plane points along $-z$, so $\partial/\partial n'=-\partial/\partial z'$. Differentiating and setting $z'=0$, the two terms contribute equally, and

$$
-\frac{\partial G_\text{D}}{\partial n'}\bigg|_{z'=0}=\frac{z}{2\pi\,(s^2+z^2)^{3/2}} .
$$

With no charges in $z>0$, the potential is therefore the boundary potential averaged with this weight, the Poisson kernel of the half-space shown in panel (a) of the figure. Integrating the weight over the whole plane, with $\dd S'=2\pi s\,\dd s$, gives $z\,[-(s^2+z^2)^{-1/2}]_0^\infty=1$, as it must: a plane held entirely at $V_0$ gives $\phi=V_0$ everywhere above it.

Now hold a disc of radius $a$ at potential $V_0$ and the rest of the plane at zero. On the axis above the centre,

$$
\phi(z)=V_0\int_0^a\frac{z}{2\pi(s^2+z^2)^{3/2}}\,2\pi s\,\dd s=V_0\left(1-\frac{z}{\sqrt{a^2+z^2}}\right).
$$

For $V_0=100\unit{V}$ and $a=1\unit{cm}$, the potential at $z=1\unit{cm}$ is $100\times(1-1/\sqrt2)\approx29.3\unit{V}$, and at $z=5\unit{cm}$ it is $100\times(1-5/\sqrt{26})\approx1.94\unit{V}$.

![The half-space Green's function at work: (a) the weight with which a point at height z samples the boundary potential, for z = 0.5, 1 and 2 cm; (b) the potential on the axis of a disc of radius a held at V0 in a grounded plane, with its far-field form](../../../figures/electromagnetism/boundary-value-problems/half-space-poisson-kernel.svg)

## Checks

- **Limits of the disc.** As $z\to0$, $\phi\to V_0$, the value on the disc. For $z\gg a$, $1-z/\sqrt{a^2+z^2}\approx a^2/(2z^2)$, so $\phi\approx V_0a^2/(2z^2)$: at $z=5\unit{cm}$ this gives $2.0\unit{V}$, close to the exact $1.94\unit{V}$. The $1/z^2$ fall-off is that of a dipole layer, as expected for a patch of potential on a grounded plane.
- **Geometry.** $1-z/\sqrt{a^2+z^2}=1-\cos\alpha$, where $\alpha$ is the half-angle the disc subtends; the result is $V_0$ times the fraction $\Omega/2\pi$ of the half-sky occupied by the disc.
- **Dimensions.** $G$ is in $\mathrm{m^{-1}}$, $G\rho/\varepsilon_0\,\dd V$ is in $\mathrm{(1/m)(C/m^3)(V\,m/C)\,m^3}=\mathrm{V}$, and $\phi\,\partial G/\partial n\,\dd S$ is in $\mathrm{V\,m^{-2}\,m^2}=\mathrm{V}$.

## Common mistakes

- **Using the free-space function with walls present.** $G_0$ ignores the induced charges; with it, the representation formula needs both $\phi$ and its normal derivative on the walls, which overdetermines the problem.
- **Prescribing both $\phi$ and $\partial\phi/\partial n$ on the same surface.** Either one fixes the solution (up to a constant in the Neumann case); giving both generally has no solution.
- **Setting $\partial G_\text{N}/\partial n=0$.** It contradicts Gauss's law for the unit source; the normal derivative must integrate to $-1$ over the boundary.
- **Mixing conventions.** With $\nabla^2G=-4\pi\delta^3$ every formula gains or loses a $4\pi$; and some texts put the source variable first, $G(\vec r',\vec r)$.
- **Forgetting the sign of the normal.** The normal in Green's identity points out of the region where the field is wanted; for the half-space it points downwards.

## Connections

The page applies the general theory of [Green's functions for differential operators](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md) and [for boundary value problems](../../differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md) to the Poisson equation, and uses the [method of images](../../differential-equations/greens-functions/method-of-images.md) to build Dirichlet functions for planes and spheres. Other geometries are handled by expanding $G$ in eigenfunctions, such as spherical harmonics or Bessel functions. For time-dependent fields the same idea, with the wave operator in place of the Laplacian, gives the [retarded Green's function](../../differential-equations/greens-functions/retarded-and-advanced-greens-functions.md) and the *retarded potentials* of moving charges.
