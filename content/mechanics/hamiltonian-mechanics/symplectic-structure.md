---
id: mechanics/hamiltonian-mechanics/symplectic-structure
title: Symplectic structure
summary: The geometric structure of phase space defined by a closed non-degenerate two-form underlying Hamiltonian dynamics.
prerequisites: [mechanics/hamiltonian-mechanics/poisson-brackets, mechanics/hamiltonian-mechanics/canonical-transformations]
tags: [symplectic, differential-forms, phase-space]
aliases: [struttura simplettica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

[Hamilton's equations](hamiltons-equations.md), [canonical transformations](canonical-transformations.md), [Poisson brackets](poisson-brackets.md) and [Liouville's theorem](liouvilles-theorem.md) look like four separate topics. They are four views of one geometric object: a rule, called the **symplectic form**, that assigns a signed area to every small parallelogram in phase space. Ordinary geometry starts from a rule for lengths and angles. The geometry of phase space has no lengths, since a position and a momentum cannot be added by Pythagoras, but it has areas, because position times momentum is always an action. The picture to keep in mind is a set of planes, one for each pair $(q_i,p_i)$, on which the shadows of a parallelogram are measured and their areas added.

## The symplectic form

Let phase space have coordinates $q_i,p_i$ with $i=1,\dots,n$. The symplectic form is the [two-form](../../geometry/differential-geometry/differential-forms.md)

$$
\omega=\sum_{i=1}^n\dd q_i\wedge\dd p_i .
$$

It takes two displacement vectors $X=(X^{q_i},X^{p_i})$ and $Y=(Y^{q_i},Y^{p_i})$ and returns the number

$$
\omega(X,Y)=\sum_{i=1}^n\left(X^{q_i}Y^{p_i}-X^{p_i}Y^{q_i}\right),
$$

in $\mathrm{J\,s}$. Each term is the signed area of the parallelogram of $X$ and $Y$ projected on the $(q_i,p_i)$ plane, and $\omega(X,X)=0$. The form has two defining properties:

- it is **closed**, $\dd\omega=0$, because its coefficients are constant. It is even a derivative: $\omega=-\dd\big(\sum_ip_i\,\dd q_i\big)$;
- it is **non-degenerate**: if $\omega(X,Y)=0$ for every $Y$, then $X=0$. Indeed, choosing $Y$ along a single axis picks out one component of $X$ at a time.

A smooth space with such a form is a **symplectic manifold**. Non-degeneracy requires an even dimension: an antisymmetric matrix $A$ of odd size has $\det A=\det A^{\mathsf T}=\det(-A)=-\det A$, hence zero determinant. Darboux's theorem, not proved here, says that near any point coordinates can be found in which $\omega$ has the form above. Symplectic manifolds therefore have no local features to tell them apart, in contrast with the [curvature](../../geometry/differential-geometry/curvature.md) of ordinary geometry.

## Hamilton's equations from the form

A function $H$ alone gives a gradient, not a direction of motion. The symplectic form converts one into the other. Define the vector field $X_H$ by the condition

$$
\omega(X_H,Y)=\dd H(Y)\qquad\text{for every }Y .
$$

Non-degeneracy guarantees that exactly one such field exists. Written out,

$$
\sum_i\left(X_H^{q_i}Y^{p_i}-X_H^{p_i}Y^{q_i}\right)=\sum_i\left(\frac{\partial H}{\partial q_i}Y^{q_i}+\frac{\partial H}{\partial p_i}Y^{p_i}\right).
$$

Comparing the coefficients of $Y^{p_i}$ and $Y^{q_i}$ gives $X_H^{q_i}=\partial H/\partial p_i$ and $X_H^{p_i}=-\partial H/\partial q_i$. The flow $\dot z=X_H(z)$ is Hamilton's equations. Setting $Y=X_H$ gives $\dd H(X_H)=\omega(X_H,X_H)=0$: energy is conserved because $\omega$ is antisymmetric.

The Poisson bracket is the form applied to two such fields. Inserting $X_f=(\partial f/\partial p,-\partial f/\partial q)$ and the same for $g$,

$$
\omega(X_f,X_g)=\sum_i\left(-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i}+\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i}\right)=\{f,g\} ,
$$

in the convention $\{q,p\}=+1$. The closure $\dd\omega=0$ is what makes the Jacobi identity of the brackets true.

## The flow preserves the form

Let $\iota_X\omega$ be the one-form $\omega(X,\cdot)$, so that $\iota_{X_H}\omega=\dd H$. Cartan's formula for the [Lie derivative](../../geometry/differential-geometry/lie-derivative.md), the rate of change of $\omega$ along the flow, gives

$$
\mathcal L_{X_H}\omega=\dd(\iota_{X_H}\omega)+\iota_{X_H}\dd\omega=\dd(\dd H)+0=0 .
$$

Both properties of the form have been used. Motion under any Hamiltonian, even one that depends on time, carries every small parallelogram into another with the same $\omega$. The maps with this property are called **symplectic**, and they are exactly the canonical transformations.

It follows at once that the product of $n$ factors $\omega\wedge\dots\wedge\omega$ is preserved as well. This product is $n!$ times the volume form $\dd q_1\wedge\dd p_1\wedge\cdots\wedge\dd q_n\wedge\dd p_n$, so phase-space volume is conserved, which is Liouville's theorem. For $n=1$ the two statements are the same. For $n\geq2$ preserving $\omega$ is much stronger than preserving volume.

## The test with matrices

For a linear map $z'=Mz$, or for the matrix of derivatives $M$ of any map, order the variables as $(q_1,\dots,q_n,p_1,\dots,p_n)$ and write $\omega(X,Y)=X^{\mathsf T}\Omega Y$ with

$$
\Omega=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
$$

The map preserves $\omega$ if $(MX)^{\mathsf T}\Omega(MY)=X^{\mathsf T}\Omega Y$ for all $X$ and $Y$, that is, if

$$
M^{\mathsf T}\Omega M=\Omega .
$$

For $n=1$, multiplying out shows that $M^{\mathsf T}\Omega M=(\det M)\,\Omega$, so the condition is $\det M=1$. A free particle has $M=\begin{pmatrix}1&t/m\\0&1\end{pmatrix}$, with determinant $1$ at all times.

## Worked example: two degrees of freedom

Two unit masses are coupled by a brief kick that depends on position, $P_1=p_1+cq_2$ and $P_2=p_2+cq_1$, and then move freely for one unit of time, $Q_i=q_i+P_i$. Take $c=0.5$, in dimensionless units, and the two displacements, with components in the order $(q_1,p_1;\,q_2,p_2)$,

$$
X=(1,0;\,0,0.5),\qquad Y=(0,1;\,-1,0) .
$$

The projected areas are $1\times1-0\times0=1$ on the first plane and $0\times0-0.5\times(-1)=0.5$ on the second, so $\omega(X,Y)=1.5$.

The kick turns $X$ into $(1,0;\,0,1)$ and $Y$ into $(0,0.5;\,-1,0)$. The free motion then gives $X'=(1,0;\,1,1)$ and $Y'=(0.5,0.5;\,-1,0)$. The new areas are

$$
1\times0.5-0\times0.5=0.5,\qquad 1\times0-1\times(-1)=1 .
$$

Each plane has gained or lost area, but the sum is still $1.5$, as the figure shows.

![A canonical map with two degrees of freedom, applied to the parallelogram spanned by two vectors X and Y in four-dimensional phase space. Before the map its projections on the two coordinate planes have areas 1.00 and 0.50; afterwards they have areas 0.50 and 1.00. Only the sum, 1.50, is preserved.](../../../figures/mechanics/hamiltonian-mechanics/symplectic-projected-areas.svg)

**A map that fails.** $Q_1=2q_1$, $Q_2=q_2/2$, with the momenta unchanged, has determinant $1$ and preserves volume. But the areas become $2$ and $0.25$, with sum $2.25$. It is not symplectic, and no Hamiltonian can produce it.

## A phase space that is not flat

A classical spin is a vector $\vec S$ of fixed length $S$, in $\mathrm{J\,s}$, so its phase space is the surface of a sphere. The azimuth $\varphi$ and the component $S_z$ serve as coordinate and momentum, and $\omega=\dd\varphi\wedge\dd S_z$. In a magnetic field $B$ along $z$, $H=-\gamma BS_z$, where $\gamma$ is the gyromagnetic ratio. Hamilton's equations give $\dot S_z=0$ and $\dot\varphi=-\gamma B$: the spin precesses at a fixed inclination, as used in [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md).

The total area of this phase space is $2\pi\times2S=4\pi S$, a finite number. Here $\omega$ is still closed but no longer the derivative of a one-form defined everywhere. If it were, [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) would make its integral over the closed sphere zero. No choice of global coordinates $(q,p)$ exists either, and the coordinate-free formulation is needed.

## Common mistakes and limits

- **Reading $\omega$ as a distance.** $\omega(X,X)=0$ for every vector; there are no lengths or angles.
- **Checking only $\det M=1$.** That is enough for $n=1$ only.
- **Expecting each projected area to be conserved.** Only the sum over the planes is, unless the degrees of freedom are uncoupled.
- **Mixing sign conventions.** Some books use $\omega=\sum_i\dd p_i\wedge\dd q_i$. The definition of $X_H$ then changes sign as well, and Hamilton's equations are unaffected.
- **Friction.** Dissipative forces do not preserve $\omega$, and the equations with friction do not have the form $\dot z=X_H(z)$ in $(q,m\dot q)$.

**Dimensional check.** $\omega(X_H,Y)$ is an action divided by a time, an energy, when $Y$ is a displacement. So is $\dd H(Y)$.

## Connections

This page gives the common origin of the results on [Poisson brackets](poisson-brackets.md) and [canonical transformations](canonical-transformations.md). The space of all positions and momenta over a [manifold](../../geometry/differential-geometry/manifolds.md) of configurations, its *cotangent bundle*, always carries the form $-\dd(\sum p_i\,\dd q_i)$, which is how mechanics with constraints fits in. In computation, [symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md) are built so that each step preserves $\omega$. The tori of [integrable systems](../integrable-systems-and-perturbations/integrable-systems.md) are surfaces on which $\omega$ vanishes.
