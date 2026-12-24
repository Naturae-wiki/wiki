---
id: algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras
title: Lie groups and Lie algebras
summary: Continuous groups of symmetries and the algebras of their infinitesimal generators.
prerequisites: [algebra/group-theory/group-representations]
tags: [lie-groups, symmetry, generators]
aliases: [gruppi di Lie e algebre di Lie, gruppi di Lie, algebre di Lie]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Lie group is a group whose elements depend smoothly on continuous parameters, such as the angle of a rotation. Because the parameters vary smoothly, the whole group can be studied through the elements infinitesimally close to the identity. These form a vector space with a bracket operation, the Lie algebra, and most of the structure of the group, and of its [representations](../group-theory/group-representations.md), is encoded there.

## Lie groups

A Lie group $G$ is a group that is also a smooth manifold, with multiplication $(g,h)\mapsto gh$ and inversion $g\mapsto g^{-1}$ both smooth maps. The number of independent parameters is the dimension of the group. Examples used constantly in physics are the matrix groups: $\mathrm{SO}(n)$ (real orthogonal matrices with determinant $1$), $\mathrm{SU}(n)$ (complex unitary matrices with determinant $1$) and $\mathrm{U}(1)$ (phases $e^{i\alpha}$).

## Generators and the Lie algebra

Take a matrix group and a smooth curve $g(s)$ with $g(0)=\mathbb 1$. The tangent vector $X = \dd g/\dd s|_{s=0}$ is a generator. All such $X$ form the Lie algebra $\mathfrak g$, a real vector space whose dimension equals that of $G$. For $\mathrm{SO}(n)$, the condition $g^T g = \mathbb 1$ gives $X^T=-X$ (real antisymmetric matrices); for $\mathrm{SU}(n)$ it gives $X^\dagger = -X$ with $\operatorname{tr}X=0$.

The Lie algebra is closed under the commutator, which is its bracket:

$$
[X,Y] = XY - YX \in \mathfrak g .
$$

In a basis $T_a$ of generators the bracket defines the structure constants $f_{ab}{}^{c}$:

$$
[T_a, T_b] = f_{ab}{}^{c}\, T_c .
$$

They are antisymmetric in $a,b$ and satisfy the Jacobi identity $[X,[Y,Z]]+[Y,[Z,X]]+[Z,[X,Y]]=0$, which holds automatically for matrices. A Lie algebra is abelian when all brackets vanish, which is the case for $\mathrm{U}(1)$ and for translations.

## The exponential map

Group elements near the identity are recovered by exponentiating generators:

$$
g = \exp(\theta^a T_a) = \sum_{k=0}^{\infty} \frac{1}{k!}\,(\theta^a T_a)^k .
$$

Since $\exp(X)\exp(Y)=\exp(X+Y+\tfrac12[X,Y]+\dots)$, the commutator measures the failure of two transformations to commute, to leading order. In physics the generators of a symmetry are the conserved charges or observables, such as angular momentum for rotations (via Noether's theorem and, in quantum mechanics, as Hermitian operators $\mathrm{i}T_a$ up to factors of $\hbar$).

**Example.** The group $\mathrm{SO}(2)$ of rotations of the plane is one-dimensional with generator

$$
J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad J^2 = -\mathbb 1 .
$$

Splitting the series into even and odd powers gives $\exp(\theta J) = \mathbb 1\cos\theta + J\sin\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$. For $\theta=\pi/2$ this maps the vector $(1,0)^T$ to $(0,1)^T$, a quarter turn. As a check, $\det\exp(\theta J)=\cos^2\theta+\sin^2\theta=1=\exp(\theta\operatorname{tr}J)$, as required by $\det e^{X}=e^{\operatorname{tr}X}$.

## Global structure

The algebra fixes the group only locally. $\mathrm{SO}(3)$ and $\mathrm{SU}(2)$ have the same Lie algebra but differ globally, since $\mathrm{SU}(2)$ is a double cover of $\mathrm{SO}(3)$, see [SU(2)](su2-group.md). Compact groups have finite volume and all their representations are equivalent to unitary ones, a property that makes quantum symmetries well behaved; non-compact simple groups such as the Lorentz group have no nontrivial finite-dimensional unitary representations.
