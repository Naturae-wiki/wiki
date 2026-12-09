---
id: algebra/lie-groups-and-lie-algebras/so3-group
title: SO(3)
summary: The rotation group in three dimensions, its generators and angular momentum algebra.
prerequisites: [algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras]
tags: [rotations, angular-momentum, lie-groups]
aliases: [gruppo SO(3), gruppo delle rotazioni]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

$\mathrm{SO}(3)$ is the group of real $3\times3$ matrices $R$ with $R^TR=\mathbb 1$ and $\det R=1$: the proper rotations of three-dimensional space. It has three parameters, for instance an axis (two numbers) and an angle (one number), so its [Lie algebra](lie-groups-and-lie-algebras.md) is three-dimensional. Its non-commutativity is the mathematical root of the angular momentum algebra of quantum mechanics.

## Generators

The Lie algebra consists of real antisymmetric $3\times3$ matrices. A convenient basis is

$$
(L_i)_{jk} = -\epsilon_{ijk}, \qquad
L_z = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix},
$$

with $L_x, L_y$ defined likewise, where $\epsilon_{ijk}$ is the Levi-Civita symbol. They satisfy

$$
[L_i, L_j] = \epsilon_{ijk} L_k .
$$

The structure constants are $\epsilon_{ijk}$ themselves. The Hermitian operators $J_i = \mathrm{i}\hbar L_i$ (acting on a quantum state space) obey $[J_i,J_j]=\mathrm{i}\hbar\,\epsilon_{ijk}J_k$, the standard angular momentum commutation relations.

## Finite rotations

A rotation by angle $\theta$ about the unit vector $\vers n$ is $R(\vers n,\theta)=\exp(\theta\,\vers n\cdot\vec L)$. Evaluating the exponential on a vector $\vec v$ gives Rodrigues' formula:

$$
R\vec v = \vec v\cos\theta + (\vers n\times\vec v)\sin\theta + \vers n(\vers n\cdot\vec v)(1-\cos\theta).
$$

For $\vec v\parallel\vers n$ the result is $\vec v$, and for $\theta\to0$ it reduces to $\vec v+\theta\,\vers n\times\vec v$, the infinitesimal rotation. The group is compact: every rotation has $\theta\in[0,\pi]$ and rotations by $\pi$ about $\vers n$ and $-\vers n$ coincide, so the parameter space is a ball of radius $\pi$ with opposite points on the boundary identified.

## Non-commutativity: a worked example

Let $R_z$ and $R_x$ denote rotations by $90^\circ$ about $z$ and $x$. Apply them to $\hat x=(1,0,0)^T$:

- $R_x R_z\,\hat x$: first $R_z\hat x=\hat y$, then $R_x\hat y=\hat z$. Result $(0,0,1)^T$.
- $R_z R_x\,\hat x$: first $R_x\hat x=\hat x$, then $R_z\hat x=\hat y$. Result $(0,1,0)^T$.

The order matters. For small angles $\alpha,\beta$ the difference of the two orders is a rotation by about $\alpha\beta$ about the third axis, which is the content of $[L_x,L_z]\neq0$. Dimensional note: angles are dimensionless, so $L_i$ are pure numbers; $\hbar$ in $J_i$ supplies the dimensions of angular momentum.

## Representations and use in physics

Irreducible representations of the algebra are labelled by $j=0,\tfrac12,1,\tfrac32,\dots$ with dimension $2j+1$, built from $J_z$ eigenvalues $m\hbar$, $m=-j,\dots,j$. Only integer $j$ exponentiate to genuine representations of $\mathrm{SO}(3)$ (for instance $j=1$ is the defining vector representation and $j=l$ are spherical harmonics $Y_{lm}$); half-integer $j$ are representations of the double cover, [SU(2)](su2-group.md). $\mathrm{SO}(3)$ symmetry explains the degeneracy of $2l+1$ states in central potentials such as the hydrogen atom, and the conservation of angular momentum.
