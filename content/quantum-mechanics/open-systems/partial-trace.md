---
id: quantum-mechanics/open-systems/partial-trace
title: Partial trace
summary: Operation that removes one subsystem from a composite state to obtain the reduced state of the other.
prerequisites:
  - quantum-mechanics/open-systems/density-matrix
tags: [quantum-mechanics, partial-trace, reduced-state, open-systems, entanglement]
aliases: [traccia parziale, matrice densità ridotta]
references:
  - title: Partial trace
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Partial_trace
    license: CC-BY-SA-4.0
    note: Checked basis independence, the uniqueness of the reduced state from the statistics of local observables, its positivity and unit trace, and the classical analogue.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

We rarely have access to everything. An atom has exchanged light with its surroundings, or one member of a pair of particles has travelled to another laboratory, and we can measure only the part in front of us. The partial trace takes the [density matrix](density-matrix.md) of the whole and returns the density matrix of the part, called the **reduced state**. It keeps all the information that measurements on the part can reveal and nothing else.

## The idea in words

Probability theory has the same operation. If $p(x,y)$ is the joint probability of two quantities and we never look at $y$, the statistics of $x$ alone are given by the marginal $p(x) = \sum_y p(x,y)$. We sum over everything the ignored variable could have been.

The partial trace is the quantum version of this sum. There is one important difference. A classical joint state that is known exactly has exactly known parts. A quantum pair can be in a pure state, about which nothing more could be known, while each member taken alone is in a mixed state. The missing information is in the correlations between the two parts.

## Precise statement

Let system $A$ have state space $\mathcal H_A$ with orthonormal basis $|i\rangle$, and system $B$ have $\mathcal H_B$ with orthonormal basis $|b\rangle$. The composite system lives in the [tensor product](../../algebra/linear-algebra/tensor-product.md) $\mathcal H_A\otimes\mathcal H_B$, and its state is a density matrix $\rho$. The **partial trace over $B$** is

$$
\rho_A = \mathrm{tr}_B\,\rho = \sum_b \big(\mathbb 1\otimes\langle b|\big)\,\rho\,\big(\mathbb 1\otimes|b\rangle\big)
$$

It is an operator on $\mathcal H_A$, with matrix elements

$$
\langle i|\rho_A|j\rangle = \sum_b \langle i,b|\rho|j,b\rangle
$$

where $|i,b\rangle = |i\rangle\otimes|b\rangle$. The index of $B$ is set equal on both sides and summed, while the indices of $A$ stay free. On products of operators the rule is $\mathrm{tr}_B(M\otimes K) = M\,\mathrm{tr}\,K$, and linearity extends it to every operator. The reduced state $\rho_B = \mathrm{tr}_A\,\rho$ is defined in the same way. Like $\rho$, reduced states of discrete systems are dimensionless.

## Where it comes from

**The requirement.** An observable $M$ measured on $A$ alone is represented on the whole by $M\otimes\mathbb 1$. We want an operator $\rho_A$ on $\mathcal H_A$ that reproduces every such mean value:

$$
\mathrm{tr}(\rho_A M) = \mathrm{tr}\big(\rho\,(M\otimes\mathbb 1)\big)\qquad\text{for every } M
$$

**The solution.** Write the right-hand side in the product basis and insert the identity $\sum_{j,c}|j,c\rangle\langle j,c|$:

$$
\sum_{i,b}\sum_{j,c}\langle i,b|\rho|j,c\rangle\,\langle j,c|M\otimes\mathbb 1|i,b\rangle = \sum_{i,j}\Big(\sum_b\langle i,b|\rho|j,b\rangle\Big)\langle j|M|i\rangle
$$

because $\langle j,c|M\otimes\mathbb 1|i,b\rangle = \langle j|M|i\rangle\,\delta_{cb}$. The bracket is $\langle i|\rho_A|j\rangle$ as defined above, and the remaining sums form $\mathrm{tr}(\rho_AM)$.

**It is the only one.** Suppose $\rho_A$ and $\rho_A'$ both satisfy the requirement. Then $D = \rho_A-\rho_A'$, which is self-adjoint, has $\mathrm{tr}(DM) = 0$ for every observable $M$. Choose $M = D$: the sum of the squared eigenvalues of $D$ vanishes, so $D = 0$. Since the requirement does not mention a basis, the result cannot depend on the basis used for $B$.

**It is a density matrix.** Self-adjointness follows from that of $\rho$. For any $|\phi\rangle$ in $\mathcal H_A$, $\langle\phi|\rho_A|\phi\rangle = \sum_b\langle\phi,b|\rho|\phi,b\rangle\ge0$. Setting $M = \mathbb 1$ gives $\mathrm{tr}\,\rho_A = \mathrm{tr}\,\rho = 1$.

## Pure states of the whole

Let $|\Psi\rangle = \sum_{i,b}c_{ib}|i,b\rangle$ and collect the amplitudes in a matrix $C$ with entries $c_{ib}$. Then $\langle i|\rho_A|j\rangle = \sum_b c_{ib}c_{jb}^*$, that is

$$
\rho_A = CC^\dagger,\qquad \rho_B = (C^\dagger C)^T
$$

where $T$ is the transpose. The matrices $CC^\dagger$ and $C^\dagger C$ have the same nonzero eigenvalues: if $C^\dagger Cv = \lambda v$ with $\lambda\ne0$, then $Cv\neq0$ and $CC^\dagger(Cv) = \lambda\,Cv$, and the same argument works in the other direction. Independent vectors $v$ with the same $\lambda$ give independent vectors $Cv$, so each eigenvalue also appears equally often in both. Transposition does not change eigenvalues. So the two halves of a pure state are always equally mixed, even when $A$ is a single spin and $B$ is large.

The reduced state is pure only if $|\Psi\rangle$ is a product. Indeed, a pure $\rho_A$ has one nonzero eigenvalue, so $C$ has rank one, $c_{ib} = \alpha_i\beta_b$, and $|\Psi\rangle = |\alpha\rangle|\beta\rangle$. A pure state that is not a product is called *entangled*, and mixed reduced states are its signature.

## Worked example: two qubits

Take two two-state systems in the state $|\Psi\rangle = \big(|00\rangle+|01\rangle+|11\rangle\big)/\sqrt3$, where the first digit refers to $A$. The amplitude matrix, with rows for $A$ and columns for $B$, gives

$$
C = \frac{1}{\sqrt3}\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
\rho_A = CC^\dagger = \frac13\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
\rho_B = \frac13\begin{pmatrix}1&1\\1&2\end{pmatrix}
$$

The same result can be read from the $4\times4$ matrix $\rho = |\Psi\rangle\langle\Psi|$, as in the figure. Order the basis as $00, 01, 10, 11$ and cut the matrix into $2\times2$ blocks. The trace of each block is an entry of $\rho_A$. The sum of the two diagonal blocks is $\rho_B$.

The eigenvalues of both reduced states solve $\lambda^2-\lambda+\tfrac19 = 0$ and are $\lambda = (3\pm\sqrt5)/6$, or $0.873$ and $0.127$. The purity is $\mathrm{tr}\,\rho_A^2 = (4+1+1+1)/9 = 0.778$, below $1$, although the pair is in a pure state.

**A prediction.** The probability of finding $A$ in $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$ is $\langle+|\rho_A|+\rangle = \tfrac12\cdot\tfrac13(2+1+1+1) = 5/6$. The direct count agrees. Projecting $A$ onto $|+\rangle$ leaves $B$ in the unnormalized state $\big(|0\rangle+2|1\rangle\big)/\sqrt6$, whose squared norm is $(1+4)/6 = 5/6$.

![Left: density matrix of the two-qubit example multiplied by 3 and cut into four blocks; the trace of each block gives an entry of the reduced state of A, and the sum of the diagonal blocks gives the reduced state of B. Right: purity of one member of the pair cos θ|00⟩ + sin θ|11⟩; it falls to 1/2 at 45° while the pair as a whole keeps purity 1](../../../figures/quantum-mechanics/open-systems/partial-trace-blocks.svg)

## Checks

**Product limit.** If $\rho = \rho_1\otimes\rho_2$ then $\mathrm{tr}_B\,\rho = \rho_1\,\mathrm{tr}\,\rho_2 = \rho_1$. Independent systems can be described separately.

**Maximal entanglement.** For $|\Psi\rangle = \cos\theta\,|00\rangle+\sin\theta\,|11\rangle$, $\rho_A$ is diagonal with entries $\cos^2\theta$ and $\sin^2\theta$, and its purity is $\cos^4\theta+\sin^4\theta$. At $\theta = 0$ the state is a product and the purity is $1$. At $\theta = 45^\circ$ it is $1/2$, the minimum for a two-state system: $\rho_A = \mathbb 1/2$, and every measurement on $A$ alone gives a fair coin toss.

**No signalling.** Let someone measure $B$ with projectors $P_b$ and tell us nothing. The state becomes $\sum_b(\mathbb 1\otimes P_b)\,\rho\,(\mathbb 1\otimes P_b)$. Inside $\mathrm{tr}_B$ an operator acting on $B$ alone may be moved cyclically, just as in an ordinary trace. This gives $\mathrm{tr}_B\big[(\mathbb 1\otimes\sum_bP_b^2)\,\rho\big] = \mathrm{tr}_B\,\rho = \rho_A$, since $P_b^2 = P_b$ and $\sum_bP_b = \mathbb 1$. The statistics of $A$ do not change, so a measurement on a distant partner cannot be used to send a message.

## Common mistakes

- **Tracing the wrong factor.** $\mathrm{tr}_B$ removes $B$ and leaves the state of $A$. In the block picture, block traces and block sums give different answers, as the example shows.
- **Rebuilding the whole from the parts.** In general $\rho\ne\rho_A\otimes\rho_B$. The entangled state $(|00\rangle+|11\rangle)/\sqrt2$ and the random mixture of $|00\rangle$ and $|11\rangle$ with equal weights both have $\rho_A = \rho_B = \mathbb 1/2$, yet they are different states. Only joint measurements tell them apart.
- **Treating a reduced state as ignorance of a definite ket.** If the pair is in a pure entangled state, $A$ is not secretly in one eigenstate of $\rho_A$. The mathematics is the same as for a random source, but the origin is different; one speaks of an *improper* mixture.
- **Taking the full trace.** $\mathrm{tr}\,\rho$ is a number, and $\mathrm{tr}_B\,\rho$ is an operator.
- **Tracing kets.** The operation acts on operators. Deleting the $B$ label from $|\Psi\rangle$ would give $2|0\rangle+|1\rangle$ in the example, which is wrong even after normalization, because it adds amplitudes that belong to orthogonal states of $B$.

## Limits and connections

The construction supposes that the whole splits into a tensor product of the two parts. For identical particles the factors carry unphysical labels, so tracing over "particle 2" gives a useful one-particle density matrix but not the state of a separate system.

The partial trace extends the subsystem rule of the [density matrix](density-matrix.md) page. *Decoherence* applies it to a system and its environment, and *completely positive trace-preserving maps* describe every evolution that arises in this way when the two start uncorrelated. If the whole is in a pure state, the spectrum of $\rho_A$ measures its *entanglement* through the *von Neumann entropy*. The *EPR paradox* is a question about what $\rho_A$ leaves out.
