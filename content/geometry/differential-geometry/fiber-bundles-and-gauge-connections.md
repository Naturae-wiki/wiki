---
id: geometry/differential-geometry/fiber-bundles-and-gauge-connections
title: Fiber bundles and gauge connections
summary: The geometric framework for gauge fields, with the connection as the gauge potential and curvature as field strength.
prerequisites: [geometry/differential-geometry/curvature, geometry/differential-geometry/differential-forms, algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras]
tags: [fiber-bundles, gauge-theory, yang-mills]
aliases: [fibrati, connessioni di gauge]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A gauge theory attaches an internal space, such as a phase or a colour triplet, to every point of spacetime. A fiber bundle is the geometric object that does this consistently, and a connection on it is the gauge potential. The curvature of the connection is the field strength: electromagnetism and Yang-Mills theory are, mathematically, the geometry of bundles.

## Fiber bundles

A fiber bundle consists of a total space $E$, a base manifold $M$ (spacetime) and a projection $\pi:E\to M$ such that, over each small enough region $U\subset M$, $E$ looks like a product $U\times F$ with $F$ the fiber. In a principal bundle the fiber is a [Lie group](../../algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras.md) $G$, the gauge group. Matter fields are sections of an associated bundle, whose fibers are representation spaces of $G$: locally a field $\psi(x)$ with values in $\mathbb C^N$ on which $G$ acts by matrices. Different regions are glued with $G$-valued transition functions, which in physics are the gauge transformations. A bundle may be globally nontrivial, as in the case of a magnetic monopole.

## Gauge connection and curvature

A gauge transformation $g(x)\in G$ acts as $\psi\to g\psi$. The derivative $\partial_\mu\psi$ does not transform covariantly, since it also differentiates $g$. The remedy is a connection, a Lie-algebra-valued one-form $A=A_\mu\dd x^\mu$ (anti-Hermitian matrices here), and the covariant derivative

$$
D_\mu\psi=\partial_\mu\psi+A_\mu\psi .
$$

Requiring $D'\psi'=g\,D\psi$ gives the transformation law

$$
A'_\mu=gA_\mu g^{-1}-(\partial_\mu g)g^{-1}.
$$

The commutator of covariant derivatives defines the curvature, the field strength:

$$
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu],\qquad F=\dd A+A\wedge A,
$$

which transforms as $F\to gFg^{-1}$, and obeys the Bianchi identity $DF=0$. The Yang-Mills action is proportional to $\int\operatorname{tr}(F\wedge\star F)$. For the abelian group $\mathrm U(1)$ the commutator vanishes and $F=\dd A$ is the electromagnetic field tensor, with $A\to A+\dd\lambda$-type transformations. For $\mathrm{SU}(2)$, $\mathrm{SU}(3)$ the commutator term is the gauge boson self-interaction.

## Holonomy and a worked example

Transporting a charged particle around a closed loop $C$ multiplies its wave function by the holonomy, for $\mathrm U(1)$ with charge $q$,

$$
\exp\!\left(\frac{\mathrm iq}{\hbar}\oint_CA_\mu\dd x^\mu\right)=\exp\!\left(\frac{\mathrm iq}{\hbar}\Phi\right),
$$

where $\Phi$ is the magnetic flux through the loop (Stokes' theorem, with $\vec A$ in the usual sign convention). This is the Aharonov-Bohm effect: the particle is sensitive to $\Phi$ even where $\vec B=0$ along its path. **Numerical example.** For an electron ($q=e=1.602\times10^{-19}\unit{C}$) the phase equals $\pi$ when $\Phi=\pi\hbar/e=h/(2e)=\dfrac{6.626\times10^{-34}}{2\times1.602\times10^{-19}}\unit{Wb}\approx2.07\times10^{-15}\unit{Wb}$. Dimensional check: $q\Phi/\hbar$ is dimensionless since $\mathrm{C\cdot Wb}=\mathrm{J\cdot s}$. A flux of $h/e$ gives phase $2\pi$ and an unobservable change. The same argument with charge $2e$ gives the superconducting flux quantum $h/(2e)$.

## Nontrivial bundles

The topology of the bundle gives physical effects. A Dirac monopole of magnetic charge $g_m$ requires that the total flux $\oint F$ through a sphere surrounding it satisfy $qg_m/\hbar\in2\pi\mathbb Z$, because the bundle over $S^2$ is labelled by an integer, the Chern number (see [topology for physicists](topology-for-physicists.md)). Instantons in $\mathrm{SU}(2)$ gauge theory are likewise classified by an integer characteristic number of the bundle.
