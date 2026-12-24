---
id: quantum-mechanics/angular-momentum/pauli-matrices
title: Pauli matrices
summary: The three two-by-two Hermitian matrices that represent spin one half operators.
prerequisites:
  - quantum-mechanics/angular-momentum/spin
tags: [quantum-mechanics, pauli-matrices, spin, linear-algebra, two-state-systems]
aliases: [matrici di Pauli, matrici sigma]
references:
  - title: Pauli matrices
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pauli_matrices
    license: CC-BY-SA-4.0
    note: Checked the general properties (Hermitian, unitary, traceless, square one, eigenvalues ±1), the basis property and the relation to spin.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spin one-half has two independent states, so every operator on it is a $2\times2$ matrix. The Pauli matrices are the three such matrices that represent the spin along $x$, $y$ and $z$, with the factor $\hbar/2$ removed. They are useful well beyond spin. Together with the identity they are enough to write *any* $2\times2$ matrix, and so they describe any quantum system with two levels: a polarized photon, two coupled states of a molecule, or a qubit.

## The idea in words

Each Pauli matrix answers a question with two answers: "is the spin up or down along this axis?" Its eigenvalues are $+1$ and $-1$. The three questions are incompatible, and this shows in the algebra, because two different Pauli matrices anticommute: exchanging them changes the sign of the product.

The picture to keep in mind has two parts. First, the matrices behave like three perpendicular unit vectors, so a combination $n_x\sigma_x+n_y\sigma_y+n_z\sigma_z$ stands for the spin along the direction $\vers n$. Second, multiplying two of them gives $\mathrm i$ times the third, in cyclic order.

![Left: a sphere of spin directions; the ends of the three axes are the eigenstates of the Pauli matrices, filled for +1 and open for −1, and the arrow is the direction (1, 2, 2)/3 of the worked example. Right: the cyclic product rule; going against the arrows changes the sign](../../../figures/quantum-mechanics/angular-momentum/pauli-directions-and-products.svg)

## Precise statement

In the ordered basis $|\uparrow\rangle,|\downarrow\rangle$ of eigenstates of $S_z$, the **Pauli matrices** are

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\sigma_y=\begin{pmatrix}0&-\mathrm i\\\mathrm i&0\end{pmatrix},\qquad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

They are dimensionless, and the [spin](spin.md) operators, in J s, are $S_i=\tfrac\hbar2\sigma_i$. Each matrix is Hermitian, has trace $0$ and determinant $-1$, and squares to the identity $\mathbb 1$. Being Hermitian with square $\mathbb 1$, each is also unitary. All products are contained in one formula:

$$
\sigma_i\sigma_j=\delta_{ij}\,\mathbb 1+\mathrm i\sum_k\epsilon_{ijk}\,\sigma_k .
$$

Here $\delta_{ij}$ is 1 for equal indices and 0 otherwise, and $\epsilon_{ijk}$ is $+1$ for the orders $xyz$, $yzx$, $zxy$, $-1$ for the reversed orders and $0$ if two indices coincide. Subtracting or adding the formula with $i$ and $j$ exchanged gives the commutator and the anticommutator:

$$
[\sigma_i,\sigma_j]=2\mathrm i\sum_k\epsilon_{ijk}\sigma_k,\qquad \{\sigma_i,\sigma_j\}=\sigma_i\sigma_j+\sigma_j\sigma_i=2\delta_{ij}\mathbb 1 .
$$

For a vector $\vec a=(a_x,a_y,a_z)$ of numbers we write $\vec a\cdot\vec\sigma=a_x\sigma_x+a_y\sigma_y+a_z\sigma_z$.

## Where the matrices and the product rule come from

**The matrices.** For spin one half, $S_+|\downarrow\rangle=\hbar|\uparrow\rangle$, $S_+|\uparrow\rangle=0$, and $S_-=S_+^\dagger$. As matrices,

$$
S_+=\hbar\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad S_-=\hbar\begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

Then $S_x=(S_++S_-)/2=\tfrac\hbar2\sigma_x$ and $S_y=(S_+-S_-)/2\mathrm i=\tfrac\hbar2\sigma_y$, because $1/\mathrm i=-\mathrm i$. The matrix $S_z$ is diagonal with entries $\pm\hbar/2$.

**The products.** Multiply directly:

$$
\sigma_x\sigma_y=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&-\mathrm i\\\mathrm i&0\end{pmatrix}=\begin{pmatrix}\mathrm i&0\\0&-\mathrm i\end{pmatrix}=\mathrm i\sigma_z .
$$

The other two cyclic products, $\sigma_y\sigma_z=\mathrm i\sigma_x$ and $\sigma_z\sigma_x=\mathrm i\sigma_y$, are computed in the same way. Taking the adjoint of $\sigma_x\sigma_y=\mathrm i\sigma_z$ reverses the order and conjugates the number, so $\sigma_y\sigma_x=-\mathrm i\sigma_z$. With $\sigma_i^2=\mathbb 1$ this covers all nine products.

**Products of vectors.** Multiply the product rule by $a_ib_j$ and sum over $i$ and $j$. The first term becomes a scalar product, and the second a cross product:

$$
(\vec a\cdot\vec\sigma)(\vec b\cdot\vec\sigma)=(\vec a\cdot\vec b)\,\mathbb 1+\mathrm i\,(\vec a\times\vec b)\cdot\vec\sigma .
$$

For $\vec a=\vec b=\vers n$, a unit vector, this gives $(\vers n\cdot\vec\sigma)^2=\mathbb 1$. The eigenvalues of $\vers n\cdot\vec\sigma$ are therefore $\pm1$, and both occur because the trace is zero. A spin measured along *any* axis gives $\pm\hbar/2$.

**The exponential.** Since $(\vers n\cdot\vec\sigma)^2=\mathbb 1$, the even powers in the exponential series are all $\mathbb 1$ and the odd ones all $\vers n\cdot\vec\sigma$. Collecting them gives, for a real number $\phi$,

$$
\mathrm e^{-\mathrm i\phi\,\vers n\cdot\vec\sigma}=\cos\phi\;\mathbb 1-\mathrm i\sin\phi\;\vers n\cdot\vec\sigma .
$$

With $\phi=\theta/2$ this is the operator $\mathrm e^{-\mathrm i\theta\,\vers n\cdot\vec S/\hbar}$ that rotates a spin by the angle $\theta$ about $\vers n$.

**A basis for all matrices.** The product rule and the zero traces give $\operatorname{tr}(\sigma_i\sigma_j)=2\delta_{ij}$. The four matrices $\mathbb 1,\sigma_x,\sigma_y,\sigma_z$ are thus independent, and the space of $2\times2$ matrices has dimension four, so every such matrix can be written as

$$
M=c_0\mathbb 1+\vec c\cdot\vec\sigma,\qquad c_0=\tfrac12\operatorname{tr}M,\qquad c_i=\tfrac12\operatorname{tr}(\sigma_iM).
$$

The coefficients are real exactly when $M$ is Hermitian.

**The arrow of a state.** The averages $r_i=\langle\chi|\sigma_i|\chi\rangle$ of a normalized spin state form a real vector $\vec r$. For $|\chi\rangle=\alpha|\uparrow\rangle+\beta|\downarrow\rangle$ the matrices give $r_x+\mathrm ir_y=2\alpha^*\beta$ and $r_z=|\alpha|^2-|\beta|^2$. Its squared length is

$$
|\vec r|^2=4|\alpha|^2|\beta|^2+\left(|\alpha|^2-|\beta|^2\right)^2=\left(|\alpha|^2+|\beta|^2\right)^2=1 .
$$

So every state of a spin one-half corresponds to a point on the unit sphere in the figure, and it is "up" along the direction $\vec r$. Orthogonal states sit at opposite points, which is why the eigenstates of each Pauli matrix lie at the two ends of one axis. The overall phase of the state drops out of $\vec r$, as it must for a quantity that can be measured.

## Worked example: a two-level Hamiltonian

Consider a system with two states whose Hamiltonian, in units of meV, is

$$
H=\begin{pmatrix}5&1-2\mathrm i\\1+2\mathrm i&1\end{pmatrix}.
$$

**Decomposition.** Half the trace is $c_0=3$. Half the difference of the diagonal entries is $c_z=2$. The lower-left entry is $c_x+\mathrm ic_y=1+2\mathrm i$. So $H=3\,\mathbb 1+\vec c\cdot\vec\sigma$ with $\vec c=(1,2,2)$, whose length is $\sqrt{1+4+4}=3$.

**Energies.** Write $\vec c=3\vers n$ with $\vers n=(1,2,2)/3$. The eigenvalues are $c_0\pm|\vec c|$, that is $6\unit{meV}$ and $0$. Check: their sum is the trace, $6$, and their product is the determinant, $5\cdot1-(1-2\mathrm i)(1+2\mathrm i)=5-5=0$.

**Eigenstates.** The projector onto the upper level is $P_+=\tfrac12(\mathbb 1+\vers n\cdot\vec\sigma)$. In this state the first basis state has probability $\tfrac12(1+n_z)=\tfrac56$. In the language of spin, the upper state is "up along $\vers n$".

**Time evolution.** The evolution operator $\mathrm e^{-\mathrm iHt/\hbar}$ is a phase from $c_0$ times the exponential above with $\phi=|\vec c|t/\hbar$. Starting from the first state, the probability of being found in the second one after a time $t$ is the squared modulus of the lower-left entry:

$$
P(t)=(n_x^2+n_y^2)\sin^2\frac{|\vec c|t}{\hbar}=\frac59\sin^2\frac{|\vec c|t}{\hbar} .
$$

It oscillates with period $\pi\hbar/|\vec c|=h/(6\unit{meV})=0.689\unit{ps}$ and never exceeds $0.556$. The transfer is complete only when $n_z=0$, that is, when the two diagonal energies are equal.

## Checks

**Spin algebra.** With $S_i=\tfrac\hbar2\sigma_i$, $[S_x,S_y]=\tfrac{\hbar^2}{4}\,2\mathrm i\sigma_z=\mathrm i\hbar S_z$, as required. Also $S^2=\tfrac{\hbar^2}{4}\cdot3\,\mathbb 1=\hbar^2\,\tfrac12\left(\tfrac12+1\right)\mathbb 1$.

**Limits of the exponential.** For small $\phi$ it reduces to $\mathbb 1-\mathrm i\phi\,\vers n\cdot\vec\sigma$. For a full turn, $\theta=2\pi$ and $\phi=\pi$, it is $-\mathbb 1$, the sign change of a spin one-half.

**Dimensions.** In the example $\vec c$ is an energy, so $|\vec c|t/\hbar$ is a pure number, as the argument of a sine must be.

**Classical counterpart.** For a state that is "up" along $\vers n$, the average of $\vec a\cdot\vec\sigma$ is $\vec a\cdot\vers n$, the ordinary projection of one vector on another. The averages therefore behave like classical arrows. Single measurements do not: each one still gives $+1$ or $-1$ (times $|\vec a|$), and the projection appears only after many repetitions.

## Common mistakes

- **Forgetting the factor $\tfrac12$.** The matrices $\sigma_i$ do not obey the angular momentum algebra; $\tfrac12\sigma_i$ do, in units of $\hbar$. The same factor explains why a rotation by $\theta$ contains $\theta/2$.
- **Using the anticommutator for higher spin.** The relation $\{\sigma_i,\sigma_j\}=2\delta_{ij}\mathbb 1$ is special to spin one half. For spin 1 the matrix of $S_z^2$ is not proportional to the identity.
- **Splitting exponentials.** $\mathrm e^{\mathrm i(\alpha\sigma_x+\beta\sigma_z)}$ is not $\mathrm e^{\mathrm i\alpha\sigma_x}\mathrm e^{\mathrm i\beta\sigma_z}$ in general, because $\sigma_x$ and $\sigma_z$ do not commute. The safe route is to write the exponent as $\mathrm i\phi\,\vers n\cdot\vec\sigma$ with $\phi=\sqrt{\alpha^2+\beta^2}$ and use the closed formula.
- **Reading $\vec\sigma$ as an ordinary vector.** Its components are matrices, so the order matters: $(\vec a\cdot\vec\sigma)(\vec b\cdot\vec\sigma)$ and $(\vec b\cdot\vec\sigma)(\vec a\cdot\vec\sigma)$ differ in the sign of the cross product.

## Connections

The matrices are the simplest non-trivial example of [Hermitian and unitary matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md). Their exponentials form the group [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md), and their anticommutators define a [Clifford algebra](../../algebra/lie-groups-and-lie-algebras/clifford-algebras.md). The *Dirac equation* extends the same idea to $4\times4$ matrices for a relativistic electron. In quantum information the state of a *qubit* is described by its three averages $\langle\sigma_i\rangle$, and $\sigma_x$, $\sigma_y$, $\sigma_z$ act as elementary gates.
