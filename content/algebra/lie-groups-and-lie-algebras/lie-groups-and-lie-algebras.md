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
references:
  - title: "Lie group–Lie algebra correspondence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lie_group%E2%80%93Lie_algebra_correspondence"
    license: "CC-BY-SA-4.0"
    note: "Lie's third theorem, one-to-one correspondence for simply connected groups, lifting of algebra homomorphisms, BCH formula valid for small X and Y."
---

A Lie group is a group whose elements depend smoothly on continuous parameters, such as the angle of a rotation. Because the parameters vary smoothly, the whole group can be studied through the elements infinitesimally close to the identity. These form a vector space with a bracket operation, the Lie algebra, and most of the structure of the group, and of its [representations](../group-theory/group-representations.md), is encoded there. The picture to keep in mind is a curved surface (the group) and the flat plane that touches it at the identity (the algebra): the plane is much easier to work with, and the exponential map carries it back onto the surface.

## Lie groups

A Lie group $G$ is a group that is also a smooth [manifold](../../geometry/differential-geometry/manifolds.md), with multiplication $(g,h)\mapsto gh$ and inversion $g\mapsto g^{-1}$ both smooth maps. The number of independent real parameters is the dimension of the group. The examples used constantly in physics are matrix groups:

- $\mathrm{U}(1)$, the phases $e^{i\alpha}$: dimension $1$;
- $\mathrm{SO}(n)$, real orthogonal matrices with determinant $1$: dimension $n(n-1)/2$, so $1$, $3$, $6$ for $n=2,3,4$;
- $\mathrm{SU}(n)$, complex unitary matrices with determinant $1$: dimension $n^2-1$, so $3$, $8$, $15$ for $n=2,3,4$;
- the Lorentz group $\mathrm{SO}(1,3)$, which preserves the Minkowski metric: dimension $6$ (three rotations and three boosts).

The dimensions follow from counting: an $n\times n$ real matrix has $n^2$ entries, and $g^Tg=\mathbb 1$ is a symmetric matrix equation, imposing $n(n+1)/2$ conditions, which leaves $n(n-1)/2$. A group is compact when its parameter space is closed and bounded, like the angles of $\mathrm{SO}(3)$; the Lorentz group is not, because the rapidity of a boost is unbounded. These matrices are the orthogonal and unitary matrices of *[Hermitian, unitary and orthogonal matrices](../linear-algebra/hermitian-unitary-orthogonal-matrices.md)*.

## Generators and the Lie algebra

Take a matrix group and a smooth curve $g(s)$ in it with $g(0)=\mathbb 1$. The tangent vector $X = \dd g/\dd s|_{s=0}$ is a generator. All such $X$ form the Lie algebra $\mathfrak g$, a real vector space whose dimension equals that of $G$.

**Conditions on generators.** For $\mathrm{SO}(n)$, differentiate $g(s)^Tg(s)=\mathbb 1$ at $s=0$: $X^T+X=0$, so the generators are the real antisymmetric matrices, with $n(n-1)/2$ independent entries, as expected. For $\mathrm{SU}(n)$, differentiating $g^\dagger g=\mathbb 1$ gives $X^\dagger=-X$, and $\det g=1$ together with $\det e^{X}=e^{\operatorname{tr}X}$ gives $\operatorname{tr}X=0$.

**Closure under the commutator.** Let $g(s)$ and $h(t)$ be curves with tangents $X$ and $Y$. For fixed $s$, the curve $t\mapsto g(s)h(t)g(s)^{-1}$ passes through $\mathbb 1$ at $t=0$, so its tangent $g(s)\,Y\,g(s)^{-1}$ lies in $\mathfrak g$ for every $s$. A curve in a vector space has its derivative in that space, so differentiating at $s=0$, with $\dd(g^{-1})/\dd s|_0=-X$,

$$
\frac{\dd}{\dd s}\Big(g(s)\,Y\,g(s)^{-1}\Big)\Big|_{s=0}=XY-YX=[X,Y]\in\mathfrak g .
$$

The commutator is the bracket of the Lie algebra. In a basis $T_a$ of generators it defines the structure constants $f_{ab}{}^{c}$:

$$
[T_a, T_b] = f_{ab}{}^{c}\, T_c .
$$

They are antisymmetric in $a,b$ and obey the Jacobi identity $[X,[Y,Z]]+[Y,[Z,X]]+[Z,[X,Y]]=0$, which holds automatically for matrices. A Lie algebra is abelian when all brackets vanish, as for $\mathrm{U}(1)$ and for translations. For $\mathrm{SO}(3)$ a basis is $(L_i)_{jk}=-\epsilon_{ijk}$, the generators of rotations about the three axes, and $[L_i,L_j]=\epsilon_{ijk}L_k$.

Physicists usually write $g=\exp(-i\theta^aT_a)$ with Hermitian $T_a$, so that $[T_a,T_b]=if_{abc}T_c$; for rotations in quantum mechanics the Hermitian generators are the angular momentum operators divided by $\hbar$. This is the same algebra with a factor of $i$ moved around, and the conserved charges of *[Noether's theorem](../../mechanics/lagrangian-mechanics/noethers-theorem.md)* are these generators.

## The exponential map

Group elements are recovered by exponentiating generators:

$$
g = \exp(\theta^a T_a) = \sum_{k=0}^{\infty} \frac{1}{k!}\,(\theta^a T_a)^k .
$$

The product of two exponentials is given by the Baker–Campbell–Hausdorff (BCH) formula, valid for small enough $X$ and $Y$:

$$
\exp(X)\exp(Y)=\exp\!\Big(X+Y+\tfrac12[X,Y]+\tfrac1{12}\big[X,[X,Y]\big]-\tfrac1{12}\big[Y,[X,Y]\big]+\cdots\Big).
$$

Every term after $X+Y$ is built from commutators, so the bracket alone fixes the multiplication near the identity. The commutator measures the failure of two transformations to commute: to leading order, $e^{\epsilon X}e^{\delta Y}e^{-\epsilon X}e^{-\delta Y}=e^{\epsilon\delta[X,Y]+\dots}$.

**Example: $\mathrm{SO}(2)$.** The group of rotations of the plane is one-dimensional with generator

$$
J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad J^2 = -\mathbb 1 .
$$

Splitting the series into even and odd powers gives $\exp(\theta J) = \mathbb 1\cos\theta + J\sin\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$. For $\theta=\pi/2$ this maps $(1,0)^T$ to $(0,1)^T$, a quarter turn. As a check, $\det\exp(\theta J)=\cos^2\theta+\sin^2\theta=1=\exp(\theta\operatorname{tr}J)$. Identifying $J$ with $i$, this is $\mathrm{U}(1)$: the algebra is the line $i\theta$ and the group the unit circle.

![The unit circle of U(1) in the complex plane with the tangent line at 1; the points iπ/4, iπ/2 and iπ on the line are carried to e^(iπ/4), e^(iπ/2) and e^(iπ) on the circle, matched by marker shape](../../../figures/algebra/lie-groups-and-lie-algebras/exponential-map-u1.svg)

The figure shows the exponential map wrapping the tangent line onto the circle: the distance $\theta$ along the line becomes the arc length $\theta$ along the circle, and $\theta$ and $\theta+2\pi$ land on the same element.

**Example: $\mathrm{SO}(3)$ and the commutator.** Take the product $e^{\epsilon L_x}e^{\delta L_y}e^{-\epsilon L_x}e^{-\delta L_y}$ with $\epsilon=\delta=0.1\unit{rad}$: two small rotations about $x$ and $y$ and their inverses. The BCH estimate is a rotation by $\epsilon\delta=0.0100\unit{rad}$ about $z$, since $[L_x,L_y]=L_z$. Multiplying the exact $3\times3$ matrices numerically gives a rotation by $0.00999\unit{rad}$, about an axis $4^\circ$ away from $z$; the difference is of third order in the angles. Likewise, for $X=0.3L_x$ and $Y=0.2L_y$, replacing $\log(e^Xe^Y)$ by $X+Y$ makes an error of $0.03$ in the matrix entries, the size of $\tfrac12[X,Y]$, and adding $\tfrac12[X,Y]$ reduces it to $0.0015$.

## Global structure and common mistakes

The algebra fixes the group only locally. $\mathrm{SO}(3)$ and $\mathrm{SU}(2)$ have the same Lie algebra but differ globally, since $\mathrm{SU}(2)$ is a double cover of $\mathrm{SO}(3)$, see *[SU(2)](su2-group.md)* and *[SO(3)](so3-group.md)*. Lie's third theorem says that every finite-dimensional real Lie algebra is the algebra of some simply connected Lie group, and for simply connected groups the correspondence is one-to-one; a homomorphism of algebras then lifts to one of groups. This is why spin $\tfrac12$ exists as a representation of $\mathrm{SU}(2)$ but not of $\mathrm{SO}(3)$.

**Common mistakes.**

- **Assuming $e^Xe^Y=e^{X+Y}$.** This is guaranteed only when $[X,Y]=0$; the BCH corrections are the whole content of a non-abelian group.
- **Assuming every element is an exponential.** For compact connected groups it is, but not in general. In $\mathrm{SL}(2,\mathbb R)$ (real $2\times2$ matrices with determinant $1$) take $g=\operatorname{diag}(-2,-\tfrac12)$. A real traceless $X$ has eigenvalues $\pm\lambda$ with $\lambda$ real or purely imaginary, so $e^X$ has eigenvalues $e^{\pm\lambda}$: either positive reals or a pair on the unit circle. The eigenvalue $-2$ is neither, so $g$ is not $e^X$ for any $X$, although it is a product of two exponentials.
- **Mixing conventions** for the factor $i$ in generators and structure constants between books.
- **Over-reading compactness.** Compact groups have finite volume, and all their finite-dimensional representations are equivalent to unitary ones. Non-compact simple groups, such as the Lorentz group, have no nontrivial finite-dimensional unitary representations, which is why its physical unitary representations are infinite-dimensional (see *[Lorentz and Poincaré groups](lorentz-and-poincare-groups.md)*). Non-compact abelian groups such as the translations do have one-dimensional unitary representations, the plane waves.

**Where it leads.** The simple Lie algebras over the complex numbers were classified by Killing and Cartan: four infinite families, $A_n$ ($\mathfrak{su}(n+1)$), $B_n$ ($\mathfrak{so}(2n+1)$), $C_n$ ($\mathfrak{sp}(2n)$), $D_n$ ($\mathfrak{so}(2n)$), and five exceptional algebras $G_2$, $F_4$, $E_6$, $E_7$, $E_8$. Their representations are built from *[roots and weights](roots-and-weights.md)*, labelled by *[Casimir operators](casimir-operators.md)*, and worked out in detail for *[SU(3)](su3-group.md)* and *[SU(N)](sun-groups.md)*.
