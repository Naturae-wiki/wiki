---
id: quantum-mechanics/postulates-and-formalism/commutators
title: Commutators
summary: The operator difference AB minus BA, which determines whether two observables can be measured together.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/observables-and-operators
tags: [quantum-mechanics, commutators, compatible-observables, canonical-commutation-relation]
aliases: [commutatore, commutatori, osservabili compatibili]
references:
  - title: Canonical commutation relation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Canonical_commutation_relation
    license: CC-BY-SA-4.0
    note: "Checked the 1925 origin, the trace and norm arguments against finite or bounded matrices, and the limits of the Poisson bracket rule (Groenewold 1946)."
  - title: Commutator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Commutator
    license: CC-BY-SA-4.0
    note: "Checked that the commutator obeys antisymmetry, the Leibniz rule and the Jacobi identity, and its meaning for simultaneous measurements."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Multiplying numbers in either order gives the same answer. Multiplying operators in general does not, and the commutator is the operator that measures the difference. In quantum mechanics this piece of algebra has a direct physical meaning: it tells us whether two [observables](observables-and-operators.md) can have definite values at the same time. The most famous case, position and momentum, is the origin of the uncertainty principle.

## The idea in words

An operator does something to a vector: it rotates it, stretches it or projects it. Doing first $B$ and then $A$ may end in a different place from doing first $A$ and then $B$, just as turning a book about two different axes gives a result that depends on the order.

For observables the relevant actions are the projections that accompany measurements. The left panel of the figure shows a vector $\psi$ projected onto two directions $45^\circ$ apart, in both orders. The final vectors differ in direction and in length. Their squared lengths are probabilities, so the statistics of the two sequences differ as well. If instead two observables share a common set of eigenvectors, all their projections are made along the same perpendicular axes and the order has no effect.

![Left: the vector ψ projected onto the axis of P₀ and then onto that of P₊ (solid blue arrow), and in the opposite order (dashed red arrow); the results differ. Right: diagonal entries of the commutator of x and p, divided by iħ, when both are cut to 6 × 6 matrices in the oscillator basis; five entries are 1 and the last is −5, so the trace is zero](../../../figures/quantum-mechanics/postulates-and-formalism/order-of-operators.svg)

## Precise statement

The **commutator** of two operators $A$ and $B$ on the same space is the operator
$$
[A,B] = AB - BA
$$
Its units are the product of the units of $A$ and $B$. The operators **commute** if $[A,B] = 0$. Two observables that commute are called **compatible**.

For all operators $A,B,C$ and numbers $\alpha,\beta$:

- antisymmetry: $[A,B] = -[B,A]$, so $[A,A] = 0$;
- linearity: $[A,\alpha B+\beta C] = \alpha[A,B]+\beta[A,C]$;
- product (Leibniz) rule: $[A,BC] = [A,B]\,C+B\,[A,C]$;
- Jacobi identity: $[A,[B,C]]+[B,[C,A]]+[C,[A,B]] = 0$.

To prove the product rule, expand the right-hand side: $(AB-BA)C+B(AC-CA) = ABC-BCA$, which is the left-hand side. The Jacobi identity follows in the same way: each of the six orderings of $A,B,C$ appears twice with opposite signs.

If $A$ and $B$ are Hermitian, then $[A,B]^\dagger = BA-AB = -[A,B]$. The commutator is anti-Hermitian, and it can be written as $\mathrm iC$ with $C$ Hermitian.

## Compatible observables share eigenvectors

**Theorem.** Two Hermitian operators on a finite-dimensional space commute if and only if there is an orthonormal basis made of eigenvectors of both.

*If a common basis exists.* Let $A|n\rangle = a_n|n\rangle$ and $B|n\rangle = b_n|n\rangle$. Then $AB|n\rangle = a_nb_n|n\rangle = BA|n\rangle$. The two products agree on every basis vector, hence everywhere.

*If the operators commute.* Let $A|\phi\rangle = a|\phi\rangle$. Then $A\,(B|\phi\rangle) = BA|\phi\rangle = a\,(B|\phi\rangle)$, so $B$ sends each eigenspace of $A$ into itself. Restricted to one eigenspace, $B$ is still Hermitian. By the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) that eigenspace has an orthonormal basis of eigenvectors of $B$, and all of them are eigenvectors of $A$ with eigenvalue $a$. Eigenspaces of $A$ with different eigenvalues are orthogonal and fill the whole space. Joining the bases of all of them gives the common basis.

In such a basis both observables have definite values, labelled $|a,b\rangle$. Let $P_a$ and $Q_b$ be the projectors onto the eigenspaces of $A$ and $B$. They commute too, so measuring $a$ then $b$ has probability $\lVert Q_bP_a|\psi\rangle\rVert^2 = \lVert P_aQ_b|\psi\rangle\rVert^2$ in every state, whatever the order. If the pairs $(a,b)$ identify each basis vector uniquely, $A$ and $B$ form a **complete set of commuting observables**. If two are not enough, further commuting observables are added.

## Position and momentum

For a particle on a line, position $x$ multiplies a wave function $\psi(x)$ by $x$, and momentum is $p = -\mathrm i\hbar\,\frac{\dd}{\dd x}$, with $\hbar = 1.0546\times10^{-34}\unit{J\,s}$. Apply both orders to an arbitrary smooth function:
$$
xp\,\psi = -\mathrm i\hbar\,x\psi',\qquad px\,\psi = -\mathrm i\hbar\,(x\psi)' = -\mathrm i\hbar\,\psi-\mathrm i\hbar\,x\psi'
$$
Subtracting, the terms in $\psi'$ cancel and
$$
[x,p] = \mathrm i\hbar
$$
where the right-hand side means $\mathrm i\hbar$ times the identity. This is the **canonical commutation relation**, introduced by Heisenberg, Born and Jordan in 1925. In three dimensions $[x_j,p_k] = \mathrm i\hbar\,\delta_{jk}$: each coordinate commutes with the momenta along the other axes.

The product rule extends it to powers. Since $[x,p^2] = [x,p]\,p+p\,[x,p] = 2\mathrm i\hbar\,p$, repeating the step gives $[x,p^n] = \mathrm i\hbar\,n\,p^{n-1}$. The commutator with $x$ acts as $\mathrm i\hbar$ times a derivative with respect to $p$. For a free particle of mass $m$ with energy $H = p^2/2m$, this gives $[x,H] = \mathrm i\hbar\,p/m$, which is $\mathrm i\hbar$ times the velocity.

## Worked examples

**A commuting pair.** Take
$$
A = \begin{pmatrix}1&0&0\\0&1&0\\0&0&2\end{pmatrix},\qquad B = \begin{pmatrix}0&1&0\\1&0&0\\0&0&3\end{pmatrix}
$$
Both products give $AB = BA = \begin{pmatrix}0&1&0\\1&0&0\\0&0&6\end{pmatrix}$. The eigenvalue $1$ of $A$ is degenerate, so $A$ alone does not choose a basis in the first two dimensions. $B$ does: the common eigenvectors are $(1,1,0)/\sqrt2$, $(1,-1,0)/\sqrt2$ and $(0,0,1)$, with pairs $(a,b) = (1,1)$, $(1,-1)$ and $(2,3)$. Note that $(1,0,0)$ is an eigenvector of $A$ but not of $B$. Commuting guarantees that a common basis exists, not that every eigenvector is shared.

**A non-commuting pair.** The projectors in the figure are
$$
P_0 = \begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad P_+ = \frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad [P_0,P_+] = \frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$
For the vector at $20^\circ$, $\psi = (0.940, 0.342)$. Projecting with $P_0$ first gives $P_+P_0\psi = (0.470, 0.470)$, with squared length $0.442$. The other order gives $P_0P_+\psi = (0.641, 0)$, with squared length $0.411$. A yes-yes result thus has probability $0.442$ in one order and $0.411$ in the other.

## Checks

**Dimensions.** The product $xp$ has units $\mathrm{m\cdot kg\,m/s} = \mathrm{J\,s}$, the units of $\hbar$.

**Finite matrices cannot do it.** For $N\times N$ matrices the trace satisfies $\operatorname{tr}(AB) = \operatorname{tr}(BA)$, so every commutator has trace zero. But $\mathrm i\hbar\,\mathbb 1$ has trace $\mathrm i\hbar N\neq0$. The relation $[x,p] = \mathrm i\hbar$ therefore needs an infinite-dimensional space. The right panel of the figure shows what happens when $x$ and $p$, written as matrices between the energy states of a harmonic oscillator, are cut to $6\times6$: the relation holds in the first five diagonal entries, and the last one becomes $-5$ to restore the zero trace. This matters in numerical work, where the edge of a truncated basis is unreliable.

**Classical limit.** Commutators of $x$ and $p$ are proportional to $\hbar$. When $\hbar$ is negligible compared with the actions (length times momentum) in the problem, the order of factors stops mattering, as in classical mechanics. The classical counterpart is the [Poisson bracket](../../mechanics/hamiltonian-mechanics/poisson-brackets.md): $\{x,p\} = 1$ corresponds to $[x,p] = \mathrm i\hbar$. The rule "bracket times $\mathrm i\hbar$" is a guide for simple quantities. Groenewold showed in 1946 that it cannot hold consistently for all of them.

## Common mistakes and limits

- **Using ordinary algebra on operators.** $(A+B)^2 = A^2+AB+BA+B^2$, and $e^Ae^B = e^{A+B}$ is guaranteed only when $A$ and $B$ commute.
- **Assuming that commuting is transitive.** The momentum $p_y$ commutes with both $x$ and $p_x$, yet $x$ and $p_x$ do not commute with each other.
- **Concluding that non-commuting observables never share an eigenstate.** They lack a common *basis*, but single common eigenvectors may exist: a state with zero angular momentum is an eigenstate of all three components. For $x$ and $p$ none exists, because the commutator $\mathrm i\hbar$ never vanishes on a state.
- **Dropping the test function.** Computing $[x,p]$ without a $\psi$ to act on is the usual way to lose the term from the product rule.
- **Forgetting domains.** $x$ and $p$ are [unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md), defined only on part of the Hilbert space. For such operators the theorem above needs a more careful definition of "commute", through their spectral projectors.

## Connections

The page builds on [observables and operators](observables-and-operators.md). The next step is the *uncertainty principle*, which turns $[A,B]$ into a lower bound on the product of two spreads. Commutators with the Hamiltonian give the rate of change of averages in the *Ehrenfest theorem*, and an observable without explicit time dependence that commutes with $H$ is conserved. The relations between the components of angular momentum lead to the *angular momentum algebra*, and those of $x$ and $p$ to the *ladder operators* of the harmonic oscillator.
