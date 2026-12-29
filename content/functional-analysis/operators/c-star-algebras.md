---
id: functional-analysis/operators/c-star-algebras
title: "C*-algebras"
summary: "Algebras of operators closed under the adjoint, states, and their representation on a Hilbert space."
prerequisites: [functional-analysis/operators/banach-algebras, functional-analysis/operators/spectral-theorem-for-bounded-operators]
tags: [functional-analysis, operator-algebras, quantum-mechanics]
aliases: [C*-algebra, Algebra C-stella, Costruzione GNS]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: 'Background only, chapter "Duals, adjoint, and transposes": the adjoint in finite dimension. C*-algebras, states and the GNS construction are not covered.'
  - title: "Gelfand–Naimark–Segal construction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gelfand%E2%80%93Naimark%E2%80%93Segal_construction"
    license: "CC-BY-SA-4.0"
    note: "States, pure states as extreme points, GNS theorem with unit cyclic vector, left ideal, bounded action. Read as text without formulas."
  - title: "C*-algebra"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/C*-algebra"
    license: "CC-BY-SA-4.0"
    note: "Norm determined by the algebra through the spectral radius, commutative case, Gelfand-Naimark theorem. Read as text without formulas."
---

Bounded operators on a Hilbert space can be added, multiplied, and also reflected: every operator has an adjoint. A C*-algebra keeps exactly these operations, together with one identity linking the norm to the adjoint, and forgets the Hilbert space. That single identity is remarkably strong. It makes the norm a consequence of the algebra, it turns the commutative examples into algebras of continuous functions, and it lets us rebuild a Hilbert space on which the abstract elements act as operators. In quantum mechanics the self-adjoint elements are observables and the *states* assign to each its average value.

## Definition and examples

A (unital) **C\*-algebra** is a complex [Banach algebra](banach-algebras.md) $A$ with a map $a\mapsto a^*$ such that, for $a,b\in A$ and $\lambda\in\mathbb{C}$,
$$
(a+b)^*=a^*+b^*,\quad(\lambda a)^*=\bar\lambda a^*,\quad(ab)^*=b^*a^*,\quad a^{**}=a,
$$
and the **C\*-identity** holds:
$$
\|a^*a\|=\|a\|^2 .
$$
An element is *self-adjoint* if $a^*=a$, *normal* if $a^*a=aa^*$, *unitary* if $a^*a=aa^*=1$.

- **Operators.** The bounded operators $B(H)$ on a Hilbert space $H\ne0$ form a C\*-algebra. Indeed $\|a^*a\|\le\|a\|^2$, and conversely $\|ax\|^2=\langle a^*ax,x\rangle\le\|a^*a\|$ for $\|x\|\le1$. So does every norm-closed subalgebra of $B(H)$ containing $1$ and closed under adjoints.
- **Functions.** $C(K)$, with $K$ nonempty, compact and Hausdorff, is a commutative C\*-algebra with $f^*=\bar f$.

**A near miss.** The algebra $\ell^1(\mathbb{Z})$ with convolution and $(a^*)_n=\overline{a_{-n}}$ has a well-behaved involution, but it is not a C\*-algebra. Take $a$ with entries $1,1,-1$ at positions $0,1,2$. Then $\|a\|^2=9$. The entries of $a^**a$ are $3$ at position $0$, $1\cdot1+1\cdot(-1)=0$ at positions $\pm1$ and $-1$ at positions $\pm2$, so its norm is $5$.

## The norm is determined by the algebra

**Theorem.** If $a$ is self-adjoint, then $\|a\|=r(a)$, the spectral radius. For every $a\in A$ we have $\|a\|=\sqrt{r(a^*a)}$.

*Proof.* For self-adjoint $a$ the C\*-identity reads $\|a^2\|=\|a\|^2$. The element $a^2$ is self-adjoint as well, so by induction $\|a^{2^n}\|=\|a\|^{2^n}$. Gelfand's formula for the spectral radius, taken along the powers $2^n$, gives
$$
r(a)=\lim_{n\to\infty}\|a^{2^n}\|^{2^{-n}}=\|a\| .
$$
For general $a$ the element $a^*a$ is self-adjoint, so $\|a\|^2=\|a^*a\|=r(a^*a)$. $\blacksquare$

The right-hand side involves invertibility alone. So a given algebra with involution carries at most one norm making it a C\*-algebra.

**Worked example.** Let $a=\begin{pmatrix}1&2\\0&1\end{pmatrix}$. Then
$$
a^*a=\begin{pmatrix}1&2\\2&5\end{pmatrix},\qquad \lambda^2-6\lambda+1=0,\qquad\lambda=3\pm2\sqrt2 .
$$
So $\|a\|=\sqrt{3+2\sqrt2}=1+\sqrt2\approx2.414$, since $(1+\sqrt2)^2=3+2\sqrt2$. The spectral radius of $a$ itself is $1$: this matrix is not normal, and self-adjointness cannot simply be dropped from the first claim.

The first claim extends to normal $a$: then $(a^2)^*a^2=(a^*a)^2$, so $\|a^2\|^2=\|(a^*a)^2\|=\|a^*a\|^2=\|a\|^4$, and the same induction applies, since powers of $a$ are normal. In a commutative C\*-algebra every element is normal, so the Gelfand transform, whose maximum is $r(a)$, preserves the norm. With the Stone-Weierstrass theorem one obtains the *commutative Gelfand-Naimark theorem*, which we do not prove: every commutative unital C\*-algebra is isomorphic to $C(\Delta)$, where $\Delta$ is its compact space of characters.

## States

An element is **positive** if it has the form $b^*b$; for operators this means $\langle ax,x\rangle\ge0$ for all $x$. A **state** is a linear functional $\omega:A\to\mathbb{C}$ with $\omega(b^*b)\ge0$ for all $b$ and $\omega(1)=1$. A unit vector $\psi\in H$ gives the *vector state* $\omega(a)=\langle a\psi,\psi\rangle$ on $B(H)$. On $C(K)$ the states are integrals against regular Borel probability measures (the *Riesz-Markov theorem*, quoted here without proof).

States form a convex set. Its extreme points, those that are not proper mixtures of two different states, are called **pure**. For the $2\times2$ matrices every state is $\omega(a)=\mathrm{tr}(\rho a)$ with
$$
\rho=\frac12\begin{pmatrix}1+z&x-iy\\x+iy&1-z\end{pmatrix},\qquad x^2+y^2+z^2\le1 .
$$
The condition comes from the eigenvalues $\tfrac12\big(1\pm\sqrt{x^2+y^2+z^2}\big)$ of $\rho$, which must not be negative. The states thus form a solid ball, and the pure ones are its surface.

![Section $y=0$ of the ball of states of the $2\times2$ matrices. Pure states $P_1$, $P_2$ lie on the boundary; the mixture $\rho$ with weights $3/4$ and $1/4$ is on the segment between them.](../../../figures/functional-analysis/operators/state-space-qubit.svg)

## From a state to a Hilbert space

**Theorem (Gelfand, Naimark, Segal).** For each state $\omega$ of $A$ there are a Hilbert space $H_\omega$, a unital homomorphism $\pi:A\to B(H_\omega)$ with $\pi(a^*)=\pi(a)^*$, and a unit vector $\Omega$ such that $\omega(a)=\langle\pi(a)\Omega,\Omega\rangle$ and the vectors $\pi(a)\Omega$ are dense.

*Proof.* Put $\langle a,b\rangle=\omega(b^*a)$ on $A$. This form is linear in $a$, conjugate-linear in $b$, and $\langle a,a\rangle\ge0$. Such a form is Hermitian and satisfies the Cauchy-Schwarz inequality. So the set $N=\{a:\omega(a^*a)=0\}$ equals $\{a:\omega(b^*a)=0\ \text{for all }b\}$, which is a linear subspace. It is a left ideal: if $a\in N$ and $c\in A$, then $\omega(b^*ca)=\omega((c^*b)^*a)=0$ for all $b$.

Therefore $A/N$ is an inner product space, and $\pi(c)(a+N)=ca+N$ is well defined. Its completion is $H_\omega$. To see that $\pi(c)$ is bounded, use a fact from the functional calculus: the self-adjoint element $\|c\|^21-c^*c$ has nonnegative spectrum, so it equals $h^2$ with $h=h^*$. Then
$$
\|c\|^2\omega(a^*a)-\omega(a^*c^*ca)=\omega\big((ha)^*(ha)\big)\ge0,
$$
that is, $\|\pi(c)(a+N)\|\le\|c\|\,\|a+N\|$. So $\pi(c)$ extends to $H_\omega$. Clearly $\pi(cd)=\pi(c)\pi(d)$, and $\langle ca,b\rangle=\omega(b^*ca)=\langle a,c^*b\rangle$ gives $\pi(c)^*=\pi(c^*)$. Finally, let $\Omega=1+N$. Then $\langle\pi(a)\Omega,\Omega\rangle=\omega(a)$, $\|\Omega\|^2=\omega(1)=1$, and the vectors $\pi(a)\Omega=a+N$ are dense. $\blacksquare$

By a Hahn-Banach argument, not given here, each $a$ admits a state with $\omega(a^*a)=\|a\|^2$, and then $\|\pi(a)\Omega\|=\|a\|$. Taking the direct sum over all states gives an isometric representation: every C\*-algebra is a closed algebra of operators on some Hilbert space.

**Check on matrices.** Let $\omega(a)=p\,a_{11}+(1-p)a_{22}$ on the $2\times2$ matrices. Then
$$
\omega(a^*a)=p\big(|a_{11}|^2+|a_{21}|^2\big)+(1-p)\big(|a_{12}|^2+|a_{22}|^2\big).
$$
For $p=1$ the space $N$ consists of matrices with zero first column, so $H_\omega$ has dimension $4-2=2$ and we recover $\mathbb{C}^2$. For $0<p<1$ we have $N=0$, and $H_\omega$ has dimension $4$: two copies of the original representation. The pure state gives the smaller, irreducible space.

## Common mistakes

- Assuming that $\|a^*\|=\|a\|$ is enough. It follows from the C\*-identity, but the example $\ell^1(\mathbb{Z})$ satisfies it and is not a C\*-algebra.
- Calling a matrix with positive entries positive. The matrix with rows $(1,2)$ and $(2,1)$ has the eigenvalue $-1$.
- Expecting a unique representation. Different states may give inequivalent ones.
- Confusing a mixed state with a vector state of the same space. On the $2\times2$ matrices the state with $p=1/2$ is not given by any vector of $\mathbb{C}^2$; it becomes a vector state on the larger, four-dimensional space constructed above.

## Where it leads

The functional calculus used above is the algebraic side of the [spectral theorem for bounded operators](spectral-theorem-for-bounded-operators.md), and its matrix version is the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) of linear algebra. Closing an operator algebra in a weaker topology leads to *von Neumann algebras*, and dropping commutativity from $C(K)$ is the starting idea of *noncommutative geometry*.
