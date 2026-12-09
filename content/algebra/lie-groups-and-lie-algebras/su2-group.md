---
id: algebra/lie-groups-and-lie-algebras/su2-group
title: SU(2)
summary: The group of unitary 2 by 2 matrices of unit determinant, the double cover of SO(3) behind spin one half.
prerequisites: [algebra/lie-groups-and-lie-algebras/so3-group]
tags: [su2, spin, double-cover]
aliases: [gruppo SU(2)]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

$\mathrm{SU}(2)$ is the group of complex $2\times2$ matrices $U$ with $U^\dagger U=\mathbb 1$ and $\det U=1$. It is three-dimensional, has the same Lie algebra as [SO(3)](so3-group.md), and covers $\mathrm{SO}(3)$ twice. Spin one half lives in its fundamental representation.

## Generators and parametrisation

The Lie algebra consists of anti-Hermitian traceless $2\times2$ matrices. A basis comes from the Pauli matrices

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_y=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix},\quad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
$$

which satisfy $\sigma_i\sigma_j=\delta_{ij}\mathbb 1+\mathrm i\epsilon_{ijk}\sigma_k$. With $S_i=\sigma_i/2$ the commutators are $[S_i,S_j]=\mathrm i\epsilon_{ijk}S_k$, the same as for angular momentum in units $\hbar=1$. Every element is

$$
U(\vers n,\theta)=\exp\!\left(-\mathrm i\,\frac{\theta}{2}\,\vers n\cdot\vec\sigma\right)=\mathbb 1\cos\frac\theta2-\mathrm i\,(\vers n\cdot\vec\sigma)\sin\frac\theta2 ,
$$

where $\vers n$ is a unit vector and $\theta$ an angle. This uses $(\vers n\cdot\vec\sigma)^2=\mathbb 1$.

## The double cover of SO(3)

As a space, $\mathrm{SU}(2)$ is the three-sphere $S^3$: writing $U=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix}$ the condition $\det U=1$ reads $|a|^2+|b|^2=1$. The map to rotations is

$$
R_{ij}(U)=\tfrac12\operatorname{tr}\!\left(\sigma_i\,U\sigma_jU^\dagger\right),
$$

and $U$ and $-U$ give the same $R$. At $\theta=2\pi$ one finds $U=-\mathbb 1$, while the corresponding rotation is the identity; only at $\theta=4\pi$ does $U$ return to $\mathbb 1$. Hence $\mathrm{SU}(2)/\{\pm\mathbb 1\}\cong\mathrm{SO}(3)$.

**Check with numbers.** Take $\vers n=\hat z$, $\theta=\pi$: $U=-\mathrm i\sigma_z=\mathrm{diag}(-\mathrm i,\mathrm i)$, with $\det U=(-\mathrm i)(\mathrm i)=1$. Then $U\sigma_xU^\dagger=-\sigma_x$ and $U\sigma_yU^\dagger=-\sigma_y$, so $R=\mathrm{diag}(-1,-1,1)$, a half turn about $z$, as expected.

## Spin one half

A spin-$\tfrac12$ state is a two-component spinor $\chi$ that transforms as $\chi\to U\chi$. Rotating spin up, $\chi=(1,0)^T$, by $\pi$ about $y$ uses $U=-\mathrm i\sigma_y=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, giving $(0,1)^T$, spin down, with $\langle\sigma_z\rangle$ changing from $+1$ to $-1$. A $2\pi$ rotation multiplies the spinor by $-1$; this sign is observable in neutron interferometry through the relative phase between a rotated and an unrotated beam.

## Representations

The irreducible representations are labelled by $j=0,\tfrac12,1,\dots$ with dimension $2j+1$. The product of two representations decomposes as $j_1\otimes j_2=|j_1-j_2|\oplus\dots\oplus(j_1+j_2)$; for example $\tfrac12\otimes\tfrac12=0\oplus1$, dimensions $4=1+3$. See [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md). In physics $\mathrm{SU}(2)$ appears as spin, as isospin of nucleons and as the weak-isospin gauge group of the electroweak theory.
