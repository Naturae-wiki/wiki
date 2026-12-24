---
id: algebra/lie-groups-and-lie-algebras/so3-group
title: SO(3)
summary: The rotation group in three dimensions, its generators and angular momentum algebra.
prerequisites: [algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras]
tags: [rotations, angular-momentum, lie-groups]
aliases: [gruppo SO(3), gruppo delle rotazioni, gruppo ortogonale speciale]
references:
  - title: "3D rotation group"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/3D_rotation_group"
    license: "CC-BY-SA-4.0"
    note: "Ball-of-radius-π model, topology (real projective space, fundamental group of order 2), Euler's rotation theorem, Lie algebra and cross product, SU(2) double cover."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Turn a book on a table, spin a top, look at a planet from a different angle: each of these is a rotation of three-dimensional space about some axis through a fixed point. Rotations can be undone, done one after another, and combined in any order, so they form a group. The picture to keep in mind is a rigid body pinned at its centre: every way of reorienting it is one element of the group, and nothing else is. That group is $\mathrm{SO}(3)$. Its most important feature is that the order of two rotations matters, and this single fact, written as a commutator, is the root of the angular momentum algebra of quantum mechanics.

## Definition and parameters

$\mathrm{SO}(3)$ is the group of real $3\times3$ matrices $R$ with

$$
R^TR=\mathbb 1, \qquad \det R=1 .
$$

The first condition says $R$ is [orthogonal](../linear-algebra/hermitian-unitary-orthogonal-matrices.md): it preserves lengths and angles, since $(R\vec u)\cdot(R\vec v)=\vec u^{\,T}R^TR\,\vec v=\vec u\cdot\vec v$. Orthogonality alone gives $\det R=\pm1$; the second condition throws away the matrices with $\det R=-1$, which include reflections and the inversion $\vec v\to-\vec v$. What is left are the **proper rotations**, those that can be reached continuously from the identity. The "S" stands for special (unit determinant), the "O" for orthogonal.

The condition $R^TR=\mathbb 1$ is a symmetric matrix equation, so it imposes six independent conditions on the nine entries of $R$, leaving $9-6=3$ free parameters. A natural choice is an axis $\vers n$ (two numbers, for instance two angles on the unit sphere) and an angle $\theta$ about it. **Euler's rotation theorem** guarantees this always works: every proper rotation other than the identity leaves exactly one line through the origin fixed, its axis. Other parametrisations, such as the three [Euler angles](../../mechanics/rigid-body/euler-angles.md) used for rigid bodies, describe the same three-dimensional group.

The angle can be read off without finding the axis. In a basis whose third vector is $\vers n$ the matrix is a $2\times2$ rotation block plus a $1$ on the diagonal, so

$$
\operatorname{tr}R = 1+2\cos\theta ,
$$

and the trace does not depend on the basis. The eigenvalues of $R$ are $1$ (eigenvector $\vers n$) and $e^{\pm\mathrm i\theta}$.

## Generators and the Lie algebra

Near the identity a rotation by a small angle $\varepsilon$ is $R\approx\mathbb 1+\varepsilon A$. Inserting this into $R^TR=\mathbb 1$ and keeping first order gives $A^T+A=0$: the [Lie algebra](lie-groups-and-lie-algebras.md) $\mathfrak{so}(3)$ consists of the real antisymmetric $3\times3$ matrices, a three-dimensional space as expected. A convenient basis is

$$
(L_i)_{jk} = -\epsilon_{ijk}, \qquad
L_z = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix},
$$

with $L_x, L_y$ defined likewise, where $\epsilon_{ijk}$ is the Levi-Civita symbol. Acting on a vector, $(\vers n\cdot\vec L)\vec v=\vers n\times\vec v$: each generator is a cross product in disguise, and this is the same cross product as in $\vec v=\vec\omega\times\vec r$ for the [angular velocity vector](../../mechanics/kinematics/angular-velocity-vector.md). The generators satisfy

$$
[L_i, L_j] = \epsilon_{ijk} L_k ,
$$

so the structure constants are $\epsilon_{ijk}$ themselves, and the bracket of $\mathfrak{so}(3)$ is the cross product of $\mathbb R^3$. This follows from the Jacobi identity of the cross product, $\vec a\times(\vec b\times\vec v)-\vec b\times(\vec a\times\vec v)=(\vec a\times\vec b)\times\vec v$. The Hermitian operators $J_i = \mathrm{i}\hbar L_i$ (acting on a quantum state space) obey $[J_i,J_j]=\mathrm{i}\hbar\,\epsilon_{ijk}J_k$, the standard angular momentum commutation relations. Angles are dimensionless, so the $L_i$ are pure numbers and $\hbar$ supplies the dimensions of angular momentum to $J_i$.

## Finite rotations

A rotation by angle $\theta$ about the unit vector $\vers n$ is $R(\vers n,\theta)=\exp(\theta\,\vers n\cdot\vec L)$. To evaluate the exponential, write $K=\vers n\cdot\vec L$ and use $K\vec v=\vers n\times\vec v$. Applying $K$ twice gives $K^2\vec v=\vers n\times(\vers n\times\vec v)=\vers n(\vers n\cdot\vec v)-\vec v$, and then $K^3=-K$. The power series therefore splits into odd powers, which sum to $K\sin\theta$, and even powers, which sum to $K^2(1-\cos\theta)$:

$$
R=\mathbb 1+K\sin\theta+K^2(1-\cos\theta).
$$

Acting on a vector this is Rodrigues' formula,

$$
R\vec v = \vec v\cos\theta + (\vers n\times\vec v)\sin\theta + \vers n(\vers n\cdot\vec v)(1-\cos\theta).
$$

**Checks.** For $\vec v\parallel\vers n$ the result is $\vec v$: the axis is fixed. For $\theta\to0$ it reduces to $\vec v+\theta\,\vers n\times\vec v$, the infinitesimal rotation. Taking the trace of the matrix form gives $3+0-2(1-\cos\theta)=1+2\cos\theta$, since $\operatorname{tr}K=0$ and $\operatorname{tr}K^2=-2$, in agreement with the trace formula above.

## The shape of the group

Every rotation can be written with $\theta\in[0,\pi]$, because a rotation by $\theta>\pi$ about $\vers n$ equals a rotation by $2\pi-\theta$ about $-\vers n$. Assign to $R(\vers n,\theta)$ the point $\theta\vers n$ in space. The rotations then fill a solid ball of radius $\pi$, with the identity at the centre. The only redundancy is on the surface: a rotation by $\pi$ about $\vers n$ is the same as one by $\pi$ about $-\vers n$, so **opposite points of the boundary are identified**. The group is therefore compact, and topologically it is the real projective space $\mathbb{RP}^3$.

![A disc of radius π, the slice of the rotation ball through the x and z axes. Each point is the rotation about the direction from the centre by the angle equal to its distance from the centre. The red dashed diameter is the family of rotations about z, which closes up through the identified antipodal points; the green markers are the 90 degree rotations about z and x used in the worked example.](../../../figures/algebra/lie-groups-and-lie-algebras/so3-rotation-ball.svg)

The figure shows a slice of the ball. Follow the rotations about $z$ as the angle grows from $-\pi$ to $\pi$: the path runs along a diameter from the south pole to the north pole, and since these two points are the same rotation it is a closed loop. This loop cannot be shrunk to a point inside the ball, because any deformation must keep its two ends at opposite boundary points. Going round it twice, however, can be shrunk. In the language of topology the fundamental group of $\mathrm{SO}(3)$ has two elements. This is exactly why the group has a double cover, [SU(2)](su2-group.md), in which a $2\pi$ rotation is not the identity but $-\mathbb 1$; the plate trick (a waiter turning a plate held flat in the hand) shows the same fact with an arm.

## Worked example: two quarter turns

Let $R_z$ and $R_x$ be rotations by $90^\circ$ about $z$ and $x$. Apply them to $\hat x=(1,0,0)^T$:

- $R_x R_z\,\hat x$: first $R_z\hat x=\hat y$, then $R_x\hat y=\hat z$. Result $(0,0,1)^T$.
- $R_z R_x\,\hat x$: first $R_x\hat x=\hat x$, then $R_z\hat x=\hat y$. Result $(0,1,0)^T$.

The order matters. Each product is itself a single rotation, as Euler's theorem promises. Multiplying the matrices gives

$$
R_xR_z=\begin{pmatrix}0&-1&0\\0&0&-1\\1&0&0\end{pmatrix},\qquad \operatorname{tr}(R_xR_z)=0 ,
$$

so $1+2\cos\theta=0$ and $\theta=120^\circ$. The axis is the eigenvector with eigenvalue $1$, which is $(1,-1,1)/\sqrt3$; the other order, $R_zR_x$, is also a $120^\circ$ rotation, but about $(1,1,1)/\sqrt3$. Two quarter turns about perpendicular axes make a third of a turn about a diagonal, and which diagonal depends on the order.

For small angles $\alpha$ about $x$ and $\beta$ about $z$, the group commutator $R_x(\alpha)R_z(\beta)R_x(-\alpha)R_z(-\beta)$ equals $\exp(\alpha\beta[L_x,L_z])$ to second order, a rotation by $\alpha\beta$ about $-\hat y$ since $[L_x,L_z]=-L_y$. A numerical check with $\alpha=\beta=0.01$ gives a rotation angle of $1.0000\times10^{-4}$ about the axis $(0.005,-1.000,-0.005)$, as predicted.

## Representations and use in physics

The irreducible representations of the algebra are labelled by $j=0,\tfrac12,1,\tfrac32,\dots$, with dimension $2j+1$, built from $J_z$ eigenvalues $m\hbar$, $m=-j,\dots,j$; the [Casimir operator](casimir-operators.md) $J^2$ takes the value $j(j+1)\hbar^2$ on each. In the defining representation, $\sum_iL_i^2=-2\,\mathbb 1$, so $J^2=2\hbar^2$, the value for $j=1$. Only integer $j$ exponentiate to genuine representations of $\mathrm{SO}(3)$: for half-integer $j$ the rotation by $2\pi$ gives $-\mathbb 1$, so they are representations of SU(2) only and describe [spinors](spinors.md). For integer $j=l$ the representation space is spanned by the [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) $Y_{lm}$. Products of representations are decomposed with [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md), and the [Wigner-Eckart theorem](wigner-eckart-theorem.md) uses the same structure to fix selection rules.

Invariance of a system under $\mathrm{SO}(3)$ means, by [Noether's theorem](../../mechanics/lagrangian-mechanics/noethers-theorem.md), that angular momentum is conserved. In quantum mechanics the same symmetry forces the $2l+1$ states with the same $l$ to have equal energy in any central potential, which is part of the degeneracy of the hydrogen atom. SO(3) is also the spatial part of the [Lorentz group](lorentz-and-poincare-groups.md).

## Common mistakes

- **Treating rotations as vectors.** Finite rotations do not add like vectors, because they do not commute; the vector $\theta\vers n$ is only a label. Infinitesimal rotations, and angular velocities, do add.
- **Forgetting the determinant condition.** $\mathrm O(3)$ contains reflections; a mirror image cannot be produced by turning an object, so $\mathrm{SO}(3)$ is only the part of $\mathrm O(3)$ connected to the identity.
- **Counting the parameter space wrongly.** Angles in $[0,2\pi)$ with all axes count every rotation twice; the ball of radius $\pi$ with identified antipodes counts each once.
- **Confusing the algebra with the group.** SO(3) and SU(2) share one Lie algebra, but they are different groups, and this is why spin one half exists in quantum mechanics but not as a representation of SO(3).
