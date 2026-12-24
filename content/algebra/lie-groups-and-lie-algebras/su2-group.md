---
id: algebra/lie-groups-and-lie-algebras/su2-group
title: SU(2)
summary: The group of unitary 2 by 2 matrices of unit determinant, the double cover of SO(3) behind spin one half.
prerequisites: [algebra/lie-groups-and-lie-algebras/so3-group]
tags: [su2, spin, double-cover]
aliases: [gruppo SU(2), gruppo speciale unitario SU(2)]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Spinor
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spinor
    license: CC-BY-SA-4.0
    note: "Map from special unitary 2 by 2 matrices to rotations, two-to-one with kernel plus or minus the identity; sign change of a spinor under a full turn."
  - title: Special unitary group
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Special_unitary_group
    license: CC-BY-SA-4.0
    note: "Section on SU(2): diffeomorphic to the 3-sphere, isomorphic to the unit quaternions, universal cover of SO(3)."
---

$\mathrm{SU}(2)$ is the group of complex $2\times2$ matrices $U$ with $U^\dagger U=\mathbb 1$ and $\det U=1$. The picture to keep in mind is a second, finer description of rotations. Every rotation of space, an element of [SO(3)](so3-group.md), corresponds to exactly two matrices of $\mathrm{SU}(2)$, $U$ and $-U$, and going once around an axis takes $U$ only halfway home. The group is three-dimensional, has the same [Lie algebra](lie-groups-and-lie-algebras.md) as $\mathrm{SO}(3)$, and its smallest representation, on two complex numbers, is what quantum mechanics calls spin one half.

## The group as a three-sphere

Write a general complex matrix as $U=\begin{pmatrix}a&c\\ b&d\end{pmatrix}$. If $\det U=1$ its inverse is $\begin{pmatrix}d&-c\\ -b&a\end{pmatrix}$, and unitarity demands that this equal $U^\dagger=\begin{pmatrix}\bar a&\bar b\\ \bar c&\bar d\end{pmatrix}$. Comparing entries gives $d=\bar a$ and $c=-\bar b$, so every element has the form

$$
U=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix},\qquad \det U=|a|^2+|b|^2=1 .
$$

Two complex numbers are four real numbers, and the single real condition leaves three free parameters. The condition says that the point $(\operatorname{Re}a,\operatorname{Im}a,\operatorname{Re}b,\operatorname{Im}b)$ lies on the unit sphere in four dimensions: as a space, $\mathrm{SU}(2)$ is the three-sphere $S^3$. It is therefore compact and simply connected (every closed loop can be shrunk to a point), unlike $\mathrm{SO}(3)$; see [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md).

## Generators and the exponential formula

Write $U=\exp(-\mathrm iH)$. Unitarity holds for every such $U$ near the identity exactly when $H$ is Hermitian, and $\det U=\exp(-\mathrm i\operatorname{tr}H)=1$ requires $\operatorname{tr}H=0$. Traceless Hermitian $2\times2$ matrices form a real three-dimensional space with the Pauli matrices as a basis:

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_y=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix},\quad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

They satisfy $\sigma_i\sigma_j=\delta_{ij}\mathbb 1+\mathrm i\epsilon_{ijk}\sigma_k$ (sum over $k$). With $S_i=\sigma_i/2$ the commutators are $[S_i,S_j]=\mathrm i\epsilon_{ijk}S_k$, the angular momentum algebra in units $\hbar=1$ and the same algebra as that of $\mathrm{SO}(3)$. Taking $H=\theta\,\vers n\cdot\vec S$, with $\vers n$ a unit vector and $\theta$ a real angle, gives every element of the group:

$$
U(\vers n,\theta)=\exp\!\left(-\mathrm i\,\frac{\theta}{2}\,\vers n\cdot\vec\sigma\right)=\mathbb 1\cos\frac\theta2-\mathrm i\,(\vers n\cdot\vec\sigma)\sin\frac\theta2 .
$$

The closed form follows from the product rule above: $(\vers n\cdot\vec\sigma)^2=n_in_j\sigma_i\sigma_j=|\vers n|^2\,\mathbb 1=\mathbb 1$, because the antisymmetric $\epsilon_{ijk}$ term cancels against the symmetric $n_in_j$. Even powers of $\vers n\cdot\vec\sigma$ are then $\mathbb 1$ and odd powers are $\vers n\cdot\vec\sigma$, so the exponential series splits into the series of $\cos(\theta/2)$ and of $\sin(\theta/2)$. Comparing with the previous section, $a=\cos\frac\theta2-\mathrm in_z\sin\frac\theta2$ and $b=(n_y-\mathrm in_x)\sin\frac\theta2$, which indeed satisfy $|a|^2+|b|^2=1$.

## The double cover of SO(3)

To turn $U$ into a rotation, pack a real vector $\vec v$ into the traceless Hermitian matrix $X=\vec v\cdot\vec\sigma$, for which $\det X=-|\vec v|^2$. The matrix $X'=UXU^\dagger$ is again Hermitian and traceless, so $X'=\vec v'\cdot\vec\sigma$ for some real $\vec v'$, and $\det X'=\det X$ gives $|\vec v'|=|\vec v|$. The map $\vec v\mapsto\vec v'$ is linear and preserves lengths, so it is an orthogonal matrix $R$; using $\operatorname{tr}(\sigma_i\sigma_j)=2\delta_{ij}$ to extract components,

$$
R_{ij}(U)=\tfrac12\operatorname{tr}\!\left(\sigma_i\,U\sigma_jU^\dagger\right).
$$

Since $R$ depends continuously on $U$, equals $\mathbb 1$ at $U=\mathbb 1$, and the group is connected, $\det R=+1$ everywhere: $R\in\mathrm{SO}(3)$. One checks from $X''=U_1(U_2XU_2^\dagger)U_1^\dagger$ that $R(U_1U_2)=R(U_1)R(U_2)$, and $R(U(\vers n,\theta))$ is the rotation by $\theta$ about $\vers n$. For $\vers n=\hat z$, for instance, $U\sigma_xU^\dagger=\sigma_x\cos\theta+\sigma_y\sin\theta$.

Which $U$ give $R=\mathbb 1$? Those with $U\sigma_jU^\dagger=\sigma_j$ for all $j$, that is, matrices commuting with every $2\times2$ matrix. These are multiples of the identity, and $\det U=1$ leaves $U=\pm\mathbb 1$. Hence $U$ and $-U$ give the same rotation and nothing else does:

$$
\mathrm{SU}(2)/\{\pm\mathbb 1\}\cong\mathrm{SO}(3).
$$

At $\theta=2\pi$ the formula gives $U=-\mathbb 1$ while the rotation is the identity; only at $\theta=4\pi$ does $U$ return to $\mathbb 1$.

![Half the trace of the SU(2) matrix, cos(θ/2), and the reduced trace of the rotation matrix, cos θ, against the rotation angle θ from 0 to 4π; at θ = 2π the rotation R is the identity while U = −1](../../../figures/algebra/lie-groups-and-lie-algebras/su2-double-cover.svg)

The figure follows both matrices during two full turns about a fixed axis. The dashed curve, $(\operatorname{tr}R-1)/2=\cos\theta$, is back at $1$ after one turn; the solid curve, $\tfrac12\operatorname{tr}U=\cos(\theta/2)$, has only reached $-1$ and needs a second turn.

## Worked example: a third of a turn about the diagonal

Take $\vers n=(1,1,1)/\sqrt3$ and $\theta=2\pi/3$, so $\cos\frac\theta2=\frac12$ and $\sin\frac\theta2=\frac{\sqrt3}2$. Then

$$
U=\tfrac12\mathbb 1-\tfrac{\mathrm i}{2}(\sigma_x+\sigma_y+\sigma_z)=\frac12\begin{pmatrix}1-\mathrm i&-1-\mathrm i\\ 1-\mathrm i&1+\mathrm i\end{pmatrix}.
$$

Here $a=b=(1-\mathrm i)/2$, and $|a|^2+|b|^2=\frac12+\frac12=1$. Evaluating the trace formula entry by entry gives

$$
R=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
$$

which sends $\hat x\to\hat y\to\hat z\to\hat x$: the cyclic permutation of the axes, exactly the rotation by $120^\circ$ about the diagonal. Applying it three times gives $R^3=\mathbb 1$, but $U^3=U(\vers n,2\pi)=-\mathbb 1$. A simpler check: for $\vers n=\hat z$, $\theta=\pi$, $U=-\mathrm i\sigma_z=\mathrm{diag}(-\mathrm i,\mathrm i)$ has $\det U=1$, and $U\sigma_xU^\dagger=-\sigma_x$, $U\sigma_yU^\dagger=-\sigma_y$, so $R=\mathrm{diag}(-1,-1,1)$, a half turn about $z$.

## Checks and limiting cases

For small $\theta$ the exponential formula gives $U\approx\mathbb 1-\mathrm i\theta\,\vers n\cdot\vec S$, and inserting it in $X'=UXU^\dagger$ gives $X'\approx X-\mathrm i\theta[\vers n\cdot\vec S,X]=(\vec v+\theta\,\vers n\times\vec v)\cdot\vec\sigma$, the infinitesimal rotation of $\mathrm{SO}(3)$. The counting agrees as well: both groups have three parameters, so the map between them can lose no continuous information, only the discrete sign. Finally, the angle is dimensionless and so are the $\sigma_i$; the dimensions of angular momentum enter only through $\hbar$ in $\vec S=\tfrac\hbar2\vec\sigma$.

## Spin one half

A spin-$\tfrac12$ state is a two-component [spinor](spinors.md) $\chi$ that transforms as $\chi\to U\chi$. The expectation values $\langle\sigma_i\rangle=\chi^\dagger\sigma_i\chi$ then rotate as an ordinary vector, $\langle\sigma_i\rangle\to R_{ij}\langle\sigma_j\rangle$, because $U^\dagger\sigma_iU=R_{ij}\sigma_j$. Rotating spin up, $\chi=(1,0)^T$, by $\pi$ about $y$ uses $U=-\mathrm i\sigma_y=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, giving $(0,1)^T$, spin down, with $\langle\sigma_z\rangle$ changing from $+1$ to $-1$. A $2\pi$ rotation multiplies the spinor by $-1$. This sign drops out of every expectation value of a single isolated system, but it is observable as a relative phase: in neutron interferometry one of two beams is rotated and the interference pattern shifts.

## Representations

The irreducible representations are labelled by $j=0,\tfrac12,1,\dots$ with dimension $2j+1$. In the spin-$j$ representation $-\mathbb 1$ is represented by $(-1)^{2j}$, so integer $j$ cannot tell $U$ from $-U$ and are representations of $\mathrm{SO}(3)$ as well; half-integer $j$ belong to $\mathrm{SU}(2)$ only. The invariant that labels them, $\vec S^2=j(j+1)$, is a [Casimir operator](casimir-operators.md): for $j=\tfrac12$, $\vec S^2=\tfrac14(\sigma_x^2+\sigma_y^2+\sigma_z^2)=\tfrac34\mathbb 1$. The product of two representations decomposes as $j_1\otimes j_2=|j_1-j_2|\oplus\dots\oplus(j_1+j_2)$; for example $\tfrac12\otimes\tfrac12=0\oplus1$, dimensions $4=1+3$. The change of basis is given by the [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md), and the [Wigner-Eckart theorem](wigner-eckart-theorem.md) uses them to factor matrix elements.

## Common mistakes

- **Calling SU(2) and SO(3) the same group.** They share a Lie algebra, so they agree near the identity, but globally one is $S^3$ and the other is $S^3$ with opposite points identified.
- **Forgetting the half angle.** The parameter in $U$ is $\theta/2$: a spinor rotated by $\theta=\pi$ about $z$ picks up phases $\mp\mathrm i$, not $-1$.
- **Reading the sign as a failure of rotation symmetry.** After a full turn every measurable vector is back where it started; only the phase of $\chi$ relative to an unrotated reference has changed.
- **Treating $\vec\sigma$ as a vector of numbers.** The components do not commute, and identities such as $(\vers n\cdot\vec\sigma)^2=\mathbb 1$ rely on that.

## Where it leads

In physics $\mathrm{SU}(2)$ appears as spin, as the isospin that relates proton and neutron, and as the weak-isospin gauge group of the electroweak theory. Its two commuting copies organise the representations of the [Lorentz group](lorentz-and-poincare-groups.md), and it sits inside [SU(3)](su3-group.md) in several ways, for example as the isospin, U-spin and V-spin subgroups. The general pattern for $N\times N$ matrices is on the page [SU(N)](sun-groups.md).
