---
id: quantum-mechanics/angular-momentum/tensor-operators
title: Tensor operators
summary: Sets of operators that transform under rotations like the components of spherical tensors.
prerequisites: [algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients]
tags: [angular-momentum, tensor-operators, rotations, selection-rules]
aliases: [operatori tensoriali, tensori sferici]
references:
  - title: Tensor operator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tensor_operator
    license: CC-BY-SA-4.0
    note: Definition by rotation and by commutators, position as a vector operator, quadrupole as rank 2.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Quantum states are sorted by how they behave under rotations: a state of angular momentum $j$ belongs to a multiplet of $2j+1$ states that rotate into one another. Operators can be sorted in the same way. A Hamiltonian that does not care about orientation is a scalar. Position, momentum and the dipole moment have three components that rotate like an arrow, so they form a vector. The electric quadrupole moment has five independent components that rotate among themselves. A **tensor operator** of rank $k$ is a set of $2k+1$ operators that rotate exactly like the $2k+1$ states $|k,q\rangle$. The picture to keep in mind is that applying such an operator to a state is like adding an extra angular momentum $k$ to it. Everything that follows, from selection rules to the [Wigner-Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md), comes from that picture.

## Definition

Let $U(R)$ be the unitary operator that rotates the states of a system by the rotation $R$, and let $D^k_{q'q}(R)=\langle k\,q'|U(R)|k\,q\rangle$ be the Wigner rotation matrix of the multiplet $k$. A set of operators $T^k_q$, with $q=-k,-k+1,\dots,k$ and $k=0,\tfrac12,1,\dots$, is a **spherical tensor operator of rank $k$** if

$$
U(R)\,T^k_q\,U(R)^\dagger=\sum_{q'=-k}^{k}T^k_{q'}\,D^k_{q'q}(R)\qquad\text{for every rotation }R .
$$

This is the same rule obeyed by the kets, $U(R)|k\,q\rangle=\sum_{q'}|k\,q'\rangle D^k_{q'q}(R)$. An equivalent statement, which is easier to check, uses the angular momentum operators $J_z$ and $J_\pm=J_x\pm\mathrm iJ_y$:

$$
[J_z,T^k_q]=\hbar q\,T^k_q,\qquad
[J_\pm,T^k_q]=\hbar\sqrt{(k\mp q)(k\pm q+1)}\;T^k_{q\pm1}.
$$

Here $\hbar$ is the reduced Planck constant, in $\mathrm{J\,s}$, and $T^k_q$ carries whatever units the physical quantity has: metres for position, $\mathrm{C\,m}$ for a dipole moment. The commutators have units of $\mathrm{J\,s}$ times those units on both sides.

For $k=1$ the components are built from a Cartesian vector operator $\vec V$:

$$
V_{+1}=-\frac{V_x+\mathrm iV_y}{\sqrt2},\qquad V_0=V_z,\qquad V_{-1}=\frac{V_x-\mathrm iV_y}{\sqrt2}.
$$

## From finite rotations to commutators

The commutator form follows by taking a rotation through a small angle $\varepsilon$ about the unit axis $\vers n$, for which $U=1-\mathrm i\varepsilon\,\vers n\cdot\vec J/\hbar+O(\varepsilon^2)$. On the left of the definition,

$$
U\,T^k_q\,U^\dagger=T^k_q-\frac{\mathrm i\varepsilon}{\hbar}\,[\vers n\cdot\vec J,\,T^k_q]+O(\varepsilon^2).
$$

On the right, $D^k_{q'q}=\delta_{q'q}-(\mathrm i\varepsilon/\hbar)\langle k\,q'|\vers n\cdot\vec J|k\,q\rangle+O(\varepsilon^2)$. Matching the terms of order $\varepsilon$ gives

$$
[\vers n\cdot\vec J,\,T^k_q]=\sum_{q'}T^k_{q'}\,\langle k\,q'|\vers n\cdot\vec J|k\,q\rangle .
$$

The commutator of $\vec J$ with the operator is fixed by how $\vec J$ acts on the kets. Choosing $\vers n$ along $z$ and using $J_z|k\,q\rangle=\hbar q|k\,q\rangle$ gives the first relation. Combining the $x$ and $y$ versions into $J_\pm$, and using $J_\pm|k\,q\rangle=\hbar\sqrt{(k\mp q)(k\pm q+1)}\,|k,q\pm1\rangle$, gives the second. Conversely, the commutators fix the operator's behaviour under every finite rotation, because a finite rotation is a product of many small ones.

A quick check of the $k=1$ formulas uses the Cartesian rule $[J_i,V_j]=\mathrm i\hbar\,\epsilon_{ijl}V_l$, which defines a vector operator. Then $[J_x,V_z]=-\mathrm i\hbar V_y$ and $[J_y,V_z]=\mathrm i\hbar V_x$, so

$$
[J_+,V_0]=-\mathrm i\hbar V_y+\mathrm i(\mathrm i\hbar V_x)=-\hbar(V_x+\mathrm iV_y)=\hbar\sqrt2\,V_{+1},
$$

which is the second relation with $k=1$, $q=0$, since $\sqrt{1\cdot2}=\sqrt2$. The minus sign in $V_{+1}$ is what makes this come out right.

## Building tensors and splitting them

Two tensor operators combine exactly like two angular momenta. If $A^{k_1}$ and $B^{k_2}$ are tensor operators, then

$$
[A^{k_1}\otimes B^{k_2}]^k_q=\sum_{q_1,q_2}\langle k_1q_1;k_2q_2|k\,q\rangle\,A^{k_1}_{q_1}B^{k_2}_{q_2}
$$

is a tensor operator of rank $k$ for each $k$ from $|k_1-k_2|$ to $k_1+k_2$, with the [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md) doing the bookkeeping. For two vectors $\vec U$ and $\vec V$, working out the sums with the $1\otimes1$ coefficients gives

$$
[U\otimes V]^0_0=-\frac{\vec U\cdot\vec V}{\sqrt3},\qquad
[U\otimes V]^1_0=\frac{\mathrm i}{\sqrt2}\,(\vec U\times\vec V)_z .
$$

The rank-0 part is the dot product, the rank-1 part is the cross product, and the rank-2 part is what is left. This is the general reason a Cartesian tensor with two indices is not irreducible: its nine components split into $1+3+5$, a trace, an antisymmetric part and a symmetric traceless part, which never rotate into one another.

![A Cartesian two-index tensor, here the dyadic $a_ib_j$ with $\vec a$ along $x$ and $\vec b$ along $y$, is the sum of a trace part (rank 0, one component), an antisymmetric part (rank 1, three components) and a symmetric traceless part (rank 2, five components)](../../../figures/quantum-mechanics/angular-momentum/cartesian-tensor-decomposition.svg)

## Worked example: the quadrupole operator

The position operator is a vector, and its spherical components are proportional to the [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) of degree 1: $r_q=\sqrt{4\pi/3}\;r\,Y_1^q(\theta,\varphi)$. For $q=0$ this is $r\cos\theta=z$, and for $q=+1$ it is $-r\sin\theta\,e^{\mathrm i\varphi}/\sqrt2=-(x+\mathrm iy)/\sqrt2$, as the definition requires.

Couple $\vec r$ with itself to rank 2 and take $q=0$. The three coefficients needed are $\langle1\,1;1\,{-1}|2\,0\rangle=\langle1\,{-1};1\,1|2\,0\rangle=1/\sqrt6$ and $\langle1\,0;1\,0|2\,0\rangle=\sqrt{2/3}$. With $r_{+1}r_{-1}=r_{-1}r_{+1}=-(x^2+y^2)/2$,

$$
[r\otimes r]^2_0=\frac{2}{\sqrt6}\cdot\left(-\frac{x^2+y^2}{2}\right)+\sqrt{\frac23}\,z^2=\frac{2z^2-x^2-y^2}{\sqrt6}=\frac{3z^2-r^2}{\sqrt6}.
$$

This is, up to a constant, the familiar $zz$ component of the quadrupole moment, and it is proportional to $r^2Y_2^0$. Two checks: it commutes with $L_z$, as $q=0$ requires, because rotations about $z$ leave $z$ and $r$ unchanged; and it averages to zero over all directions, as any operator of rank greater than 0 must, because $\langle x^2\rangle=\langle y^2\rangle=\langle z^2\rangle=r^2/3$ on a sphere.

## Worked example: selection rules in the Stark effect

In the hydrogen atom in an electric field $E$ along $z$, the perturbation is $eEz=eE\,r_0$, a $q=0$ component of a rank-1 operator. Among the four $n=2$ states, $2s$ and $2p$ with $m=-1,0,1$, there are $16$ matrix elements of $z$. The tensor character removes most of them before any integral is done. The rule $m'=m+q$ with $q=0$ demands $m'=m$. The triangle rule for $k=1$ forbids $0\to0$, so $\langle2s|z|2s\rangle=0$. Parity, which is a separate symmetry, forbids $\langle2p|z|2p\rangle$, because $z$ is odd and both states have the same parity. Only $\langle2s|z|2p,m{=}0\rangle$ and its complex conjugate survive. With the standard wavefunctions this radial and angular integral equals $-3a_0$, where $a_0=5.29\times10^{-11}\unit{m}$ is the Bohr radius. Diagonalising the $2\times2$ block gives energy shifts $\pm3ea_0E$. For $E=1.0\times10^{7}\unit{V/m}$ that is $3\times5.29\times10^{-11}\unit{m}\times10^{7}\unit{V/m}\approx1.6\times10^{-3}\unit{eV}$, while the $m=\pm1$ states do not shift at first order. The dimensional check is direct: charge times length times field is an energy.

## Checks and limiting cases

- **Rank 0.** For $k=0$ both commutators vanish: a scalar operator commutes with $\vec J$, which is why a rotation-invariant Hamiltonian conserves angular momentum.
- **$\vec J$ itself.** $\vec J$ is a vector operator, with $J_{\pm1}=\mp J_\pm/\sqrt2$ and $J_0=J_z$. The first relation becomes $[J_z,J_+]=\hbar J_+$, the familiar ladder relation.
- **Counting.** The components of $[A^{k_1}\otimes B^{k_2}]$ over all $k$ number $\sum_k(2k+1)=(2k_1+1)(2k_2+1)$, the number of products $A_{q_1}B_{q_2}$. For two vectors $1+3+5=9$, which the figure shows entry by entry.
- **Dot product.** In spherical components $\vec U\cdot\vec V=\sum_q(-1)^qU_qV_{-q}$. Expanding the $q=\pm1$ terms gives $U_xV_x+U_yV_y$, and the $q=0$ term gives $U_zV_z$.

## Common mistakes

- **Treating spherical components as Hermitian.** For a Hermitian vector, $V_{+1}^\dagger=-V_{-1}$, and in general $(T^k_q)^\dagger=(-1)^qT^k_{-q}$ for tensors built from Hermitian Cartesian operators. $V_{+1}$ is not an observable; it raises $m$ by one.
- **Dropping the minus sign in $V_{+1}$.** With $V_{+1}=+(V_x+\mathrm iV_y)/\sqrt2$ the $J_\pm$ commutators fail, and every Clebsch-Gordan coefficient used later picks up wrong signs.
- **Counting indices instead of rank.** A Cartesian tensor with two indices is not a rank-2 spherical tensor; it contains ranks 0, 1 and 2. Only its symmetric traceless part has rank 2.
- **Expecting rank to fix parity.** Rotations say nothing about inversion. Position and orbital angular momentum are both rank 1, but $\vec r$ is odd and $\vec L$ is even, so only $\vec r$ connects states of opposite parity. The rule $\Delta l=\pm1$ for dipole transitions needs both facts.
- **Thinking a rank-$k$ operator changes $j$ by exactly $k$.** It allows any $j'$ from $|j-k|$ to $j+k$, including $j'=j$.
- **Mixing conventions.** Books differ in the normalisation of reduced matrix elements and sometimes in phases; compare formulas only within one convention.

## Connections

This page builds on [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md), which are the coefficients both for coupling states and for coupling operators, and on the representation theory of the [SU(2) group](../../algebra/lie-groups-and-lie-algebras/su2-group.md). Its main use is the [Wigner-Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md), which says that every matrix element of $T^k_q$ between angular momentum states is a Clebsch-Gordan coefficient times one reduced matrix element. The [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) supply the standard examples: $r^kY_k^q$ is a rank-$k$ operator. Later pages use tensor operators for *atomic selection rules*, *hyperfine structure*, *nuclear quadrupole moments* and the *Landé projection theorem*.
