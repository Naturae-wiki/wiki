---
id: algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups
title: Lorentz and Poincare groups
summary: Symmetry groups of special relativity, with boosts, rotations and translations.
prerequisites: [algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras]
tags: [lorentz-group, poincare-group, boosts, relativity]
aliases: [gruppi di Lorentz e di Poincaré, gruppo di Lorentz, gruppo di Poincaré]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Lorentz group
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lorentz_group
    license: CC-BY-SA-4.0
    note: "Six dimensions, non-compact, four connected components related by P and T, restricted group, SL(2,C) as double cover, two non-collinear boosts equal a boost and a rotation."
  - title: Wigner's classification
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wigner%27s_classification
    license: CC-BY-SA-4.0
    note: "Wigner 1939; two Casimir invariants from the four-momentum and the Pauli-Lubanski vector; little group SU(2), the double cover of SO(3), for massive particles, helicity for massless ones."
---

The Lorentz group consists of all linear transformations of spacetime coordinates that preserve the interval $s^2=c^2t^2-x^2-y^2-z^2$. It plays for spacetime the role that the rotation group plays for space: rotations keep the distance $x^2+y^2+z^2$ fixed and move points along spheres, Lorentz transformations keep $s^2$ fixed and move events along hyperboloids. Besides the ordinary rotations it contains the boosts, which relate observers in uniform relative motion. Adding translations in space and time gives the Poincare group, the full group of symmetries of flat spacetime. Both are [Lie groups](lie-groups-and-lie-algebras.md), with six and ten parameters respectively, and the requirement that the laws of physics look the same after any of these transformations is the content of special relativity.

## Definition

Let $x^\mu=(ct,x,y,z)$ and $\eta=\mathrm{diag}(1,-1,-1,-1)$, so that $s^2=x^T\eta x$. A Lorentz transformation is a real $4\times4$ matrix $\Lambda$ with

$$
\Lambda^T\eta\Lambda=\eta ,
$$

since then $(\Lambda x)^T\eta(\Lambda x)=x^T\eta x$ for every $x$. This group is called $\mathrm O(1,3)$. A $4\times4$ matrix has $16$ entries; the condition is an equation between symmetric matrices, hence $10$ independent equations, and $16-10=6$ parameters remain.

Two consequences split the group into four disconnected pieces. Taking the determinant gives $(\det\Lambda)^2=1$, so $\det\Lambda=\pm1$. The time-time component of the condition reads $(\Lambda^0{}_0)^2-\sum_i(\Lambda^i{}_0)^2=1$, so $|\Lambda^0{}_0|\ge1$: either $\Lambda^0{}_0\ge1$ or $\Lambda^0{}_0\le-1$. Neither sign can change continuously. The piece containing the identity, with $\det\Lambda=1$ and $\Lambda^0{}_0\ge1$, is the proper orthochronous (or restricted) group $\mathrm{SO}^+(1,3)$: it preserves orientation and the direction of time. The other three pieces are obtained from it by multiplying with the parity $P=\mathrm{diag}(1,-1,-1,-1)$, the time reversal $T=\mathrm{diag}(-1,1,1,1)$, or $PT$.

## Generators and algebra

Near the identity write $\Lambda=\mathbb 1+\omega$. To first order the condition becomes $\omega^T\eta+\eta\omega=0$: the matrix $\eta\omega$ is antisymmetric, and an antisymmetric $4\times4$ matrix has $6$ independent entries, in agreement with the count above. Three of them mix two space coordinates and generate rotations, $J_i$; three mix time with one space coordinate and generate boosts, $K_i$. With the convention $\Lambda=\exp(-\mathrm i\,\vec\theta\cdot\vec J-\mathrm i\,\vec\varphi\cdot\vec K)$, two of the six matrices are

$$
J_z=\begin{pmatrix}0&0&0&0\\0&0&-\mathrm i&0\\0&\mathrm i&0&0\\0&0&0&0\end{pmatrix},\qquad
K_x=\begin{pmatrix}0&\mathrm i&0&0\\ \mathrm i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
$$

and the others follow by relabelling the axes. Writing $K_x=\mathrm iM$, the real matrix $M$ satisfies $M^3=M$, so the exponential series sums to $\exp(\varphi M)=\mathbb 1+M\sinh\varphi+M^2(\cosh\varphi-1)$. On the $(ct,x)$ block this is

$$
\exp(-\mathrm i\varphi K_x)=\begin{pmatrix}\cosh\varphi&\sinh\varphi\\ \sinh\varphi&\cosh\varphi\end{pmatrix},\qquad \tanh\varphi=\beta=\frac vc ,
$$

where $\varphi$ is the rapidity. Applied to a particle at rest, $(ct,x)=(1,0)$, it gives $(\cosh\varphi,\sinh\varphi)=(\gamma,\gamma\beta)$: the particle now moves with velocity $+v$, and $\gamma=\cosh\varphi=1/\sqrt{1-\beta^2}$. The coordinates of a fixed event in a frame that moves with velocity $+v$ are given by the inverse matrix, $\varphi\to-\varphi$, which is the familiar $ct'=\gamma(ct-\beta x)$, $x'=\gamma(x-\beta ct)$. Because $\varphi$ runs over the whole real line the group is non-compact, unlike the rotation group [SO(3)](so3-group.md).

Multiplying the matrices gives the algebra

$$
[J_i,J_j]=\mathrm i\epsilon_{ijk}J_k,\quad
[J_i,K_j]=\mathrm i\epsilon_{ijk}K_k,\quad
[K_i,K_j]=-\mathrm i\epsilon_{ijk}J_k .
$$

The first relation says that rotations form a subgroup; the second that the three boost generators are the components of a vector. The third says that boosts do not form a subgroup: the commutator of two boosts is a rotation, the origin of Thomas precession.

## Two copies of the SU(2) algebra

The combinations $\vec A=(\vec J+\mathrm i\vec K)/2$ and $\vec B=(\vec J-\mathrm i\vec K)/2$ commute with each other, $[A_i,B_j]=0$, and each satisfies the algebra of [SU(2)](su2-group.md): $[A_i,A_j]=\mathrm i\epsilon_{ijk}A_k$ and the same for $\vec B$. Over the complex numbers the Lorentz algebra is therefore two copies of $\mathfrak{su}(2)$, and its finite-dimensional representations are labelled by a pair of spins $(j_A,j_B)$, with dimension $(2j_A+1)(2j_B+1)$. The scalar is $(0,0)$, the two kinds of two-component Weyl spinor are $(\tfrac12,0)$ and $(0,\tfrac12)$, and the four-vector is $(\tfrac12,\tfrac12)$, of dimension $2\times2=4$; see [spinors](spinors.md) and [Clifford algebras](clifford-algebras.md). Since $\vec J=\vec A+\vec B$, the spins contained in $(j_A,j_B)$ run from $|j_A-j_B|$ to $j_A+j_B$. The half-integer cases are representations of the double cover $\mathrm{SL}(2,\mathbb C)$ of the restricted Lorentz group, exactly as half-integer spins belong to $\mathrm{SU}(2)$ and not to $\mathrm{SO}(3)$.

## Worked example: adding rapidities

Boosts along the same axis commute and their rapidities add, because $\exp(-\mathrm i\varphi_1K_x)\exp(-\mathrm i\varphi_2K_x)=\exp(-\mathrm i(\varphi_1+\varphi_2)K_x)$. Take $\beta=0.6$: $\varphi=\operatorname{artanh}0.6=\tfrac12\ln\frac{1.6}{0.4}=\ln2\approx0.6931$, and $\gamma=\cosh\varphi=\tfrac12(2+\tfrac12)=1.25$ (equal to $1/\sqrt{1-0.36}$). Two such boosts give rapidity $2\ln2$, and

$$
\beta_\text{tot}=\tanh(2\ln2)=\frac{4-\tfrac14}{4+\tfrac14}=\frac{3.75}{4.25}\approx0.8824 ,
$$

in agreement with the velocity addition law $(0.6+0.6)/(1+0.36)=1.2/1.36\approx0.8824$.

![Plane of x and ct with the light cone dashed and the hyperbola (ct)² − x² = 1. Three events on it at rapidity 0, 0.6931 and 1.3863, with coordinates (1, 0), (1.25, 0.75) and (2.125, 1.875) and speeds 0, 0.6 and 0.8824 of c](../../../figures/algebra/lie-groups-and-lie-algebras/lorentz-boost-rapidity.svg)

The figure shows the three states of the example. A boost slides the event $(1,0)$ along the hyperbola $(ct)^2-x^2=1$, the rapidity measuring how far, and the event approaches the light cone without reaching it.

## Worked example: two perpendicular boosts

Boost a particle at rest by $\beta=0.6$ along $x$, then by $\beta=0.6$ along $y$ ($\gamma=1.25$, $\gamma\beta=0.75$ for each). On $(ct,x,y)$ the product of the two boost matrices is

$$
\Lambda=\begin{pmatrix}1.25&0&0.75\\0&1&0\\0.75&0&1.25\end{pmatrix}\begin{pmatrix}1.25&0.75&0\\0.75&1.25&0\\0&0&1\end{pmatrix}
=\begin{pmatrix}1.5625&0.9375&0.75\\0.75&1.25&0\\0.9375&0.5625&1.25\end{pmatrix}.
$$

The first column is the final four-velocity: $\gamma=1.5625$ and $\vec\beta=(0.75,0.9375)/1.5625=(0.48,0.6)$, with $|\vec\beta|\approx0.768$, below $1$ as it must be. But a pure boost matrix is symmetric and $\Lambda$ is not. Multiplying $\Lambda$ on the left by the inverse of the pure boost with velocity $\vec\beta$ leaves a rotation about $z$ with $\cos\alpha=40/41$ and $\sin\alpha=9/41$, an angle $\alpha\approx12.7^\circ$. Check against the algebra: to second order, $\exp(-\mathrm i\varphi K_y)\exp(-\mathrm i\varphi K_x)$ contains the term $-\tfrac12\varphi^2[K_y,K_x]=-\mathrm i\tfrac12\varphi^2J_z$, a rotation by $\varphi^2/2=(\ln2)^2/2\approx0.24\unit{rad}\approx13.8^\circ$, close to the exact value.

## Poincare group

A Poincare transformation is $x\to\Lambda x+a$, with $a$ a constant four-vector. Performing $(\Lambda_2,a_2)$ and then $(\Lambda_1,a_1)$ gives $x\to\Lambda_1\Lambda_2x+\Lambda_1a_2+a_1$:

$$
(\Lambda_1,a_1)(\Lambda_2,a_2)=(\Lambda_1\Lambda_2,\;a_1+\Lambda_1a_2).
$$

Translations are rotated and boosted by the Lorentz part, so the group is not a simple product of the two; it has $6+4=10$ parameters. With four translation generators $P^\mu$ (in quantum mechanics $P^0=H/c$ is the energy and $\vec P$ the momentum, here in units $\hbar=1$) and the sign conventions used above for $\vec J$ and $\vec K$, the additional commutators are

$$
[P^\mu,P^\nu]=0,\quad [J_i,P^0]=0,\quad [J_i,P^j]=\mathrm i\epsilon_{ijk}P^k,\quad [K_i,P^0]=-\mathrm iP^i,\quad [K_i,P^j]=-\mathrm i\delta_{ij}P^0 .
$$

Energy is a scalar under rotations, momentum is a vector, and a boost mixes energy with the momentum along its direction. By [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md) the ten generators are the ten conserved quantities of a relativistic theory: energy, momentum, angular momentum and the motion of the centre of energy.

Two combinations commute with all ten generators, the [Casimir operators](casimir-operators.md) of the group. The first is $P^\mu P_\mu=m^2c^2$, the mass. The second is the square of the Pauli-Lubanski vector, which in the rest frame of a massive particle reduces to $mc$ times its spin; its value is fixed by the spin $s$. Irreducible unitary representations are thus labelled by mass and spin, or for massless particles by the helicity, the component of angular momentum along the momentum. This is Wigner's classification of elementary particles (1939).

## Checks and limits

Rapidity is dimensionless, like an angle, and for $\beta\ll1$, $\varphi\approx\beta$ and $\gamma\approx1$: the boost reduces to the [Galilean transformation](../../mechanics/kinematics/galilean-transformations.md) $x'=x-vt$, $t'=t$. In the same limit the rotation produced by two boosts, of order $\varphi_1\varphi_2/2\approx v_1v_2/(2c^2)$, disappears: Galilean boosts commute. Setting $\vec\varphi=0$ leaves the rotation group, a compact subgroup.

## Common mistakes

- **Adding velocities.** Collinear rapidities add; velocities do not, and rapidities of non-collinear boosts do not either.
- **Treating boosts as a subgroup.** Two boosts in different directions give a boost and a rotation, and the result depends on the order.
- **Saying the Lorentz group is $\mathrm{SU}(2)\times\mathrm{SU}(2)$.** $\vec A$ and $\vec B$ are complex combinations of the real generators. The statement holds for the complexified algebra only; the group is non-compact, $\mathrm{SU}(2)\times\mathrm{SU}(2)$ is compact.
- **Expecting unitary matrices.** In the four-vector representation $K_i$ is anti-Hermitian and the boost matrix is not unitary. The unitary representations of the Poincare group act on infinite-dimensional spaces of states.
- **Ignoring conventions.** The opposite metric signature, or boosts defined with the opposite sign, change signs in individual formulas but not the structure of the algebra.

## Where it leads

Fields are classified by the representation $(j_A,j_B)$ in which they transform: the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) is the case $(0,0)$, and [spinors](spinors.md) the cases with one half.
