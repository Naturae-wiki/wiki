---
id: computational-physics/computational-methods/tensor-network-methods
title: "Tensor network methods"
summary: "Compressed representations of many-body states, such as matrix product states, used for one-dimensional systems."
prerequisites:
  - computational-physics/computational-methods/exact-diagonalization
tags: [computational-physics, tensor-networks, matrix-product-states, entanglement, many-body]
aliases: [reti tensoriali, metodi a reti tensoriali, stati prodotto di matrici]
references:
  - title: "Matrix product state"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Matrix_product_state"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the role of the bond dimension, the construction by repeated singular value decompositions, the canonical forms, the gauge freedom, and the GHZ and AKLT examples."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Exact diagonalization](exact-diagonalization.md) stores a many-body state as a list of all its components, and the list doubles with every added spin. Most of this space is never visited by the ground states of ordinary Hamiltonians. In a chain with short-range forces each half is only weakly entangled with the other, and a state of this kind can be written with far fewer numbers. A **tensor network** is such a compressed form: a product of small tensors, one for each site, joined together in a pattern that follows the geometry of the system.

## The idea in words

Think of how an image is compressed. A picture of a million pixels usually contains much less than a million independent facts, because neighbouring pixels resemble each other. A photograph of pure noise cannot be compressed. For quantum states the role of redundancy is played by weak entanglement. A state with little entanglement across every cut compresses well, and a state chosen at random does not.

The price is paid at the joints. Each joint carries an index with $D$ values, through which one part of the chain knows about the other. A larger $D$ describes more entanglement and costs more memory.

## Precise statement

Take $N$ sites with $d$ local states each, $s_i = 1,\dots,d$. A general state has $d^N$ components $\Psi_{s_1s_2\dots s_N}$, that is, a tensor with $N$ indices. A **matrix product state** (MPS) has the form

$$
\Psi_{s_1s_2\dots s_N} = A_1^{s_1}A_2^{s_2}\cdots A_N^{s_N} ,
$$

where for each site $i$ and each local state $s_i$ there is a matrix $A_i^{s_i}$ of size $D_{i-1}\times D_i$. The ends have $D_0 = D_N = 1$, so the product is a number. The largest of the $D_i$ is the **bond dimension** $D$. The components are dimensionless, and so are the tensors.

In diagrams a tensor is a shape with one leg for each index, and a leg that joins two shapes is an index summed over. An MPS is a row of shapes, each with a free leg for its site.

- **Memory.** There are at most $NdD^2$ numbers instead of $d^N$.
- **Not unique.** Between two neighbours one may insert $GG^{-1}$, with $G$ any invertible $D\times D$ matrix, and absorb the two factors into the tensors. The state does not change. This freedom is used to give the tensors convenient properties.

## Where the form comes from

Every state can be put in this form. The tool is the **singular value decomposition** (SVD): any matrix $M$ can be written as $M = USV^\dagger$, where the columns of $U$ and of $V$ are orthonormal and $S$ is diagonal with entries $\lambda_1\ge\lambda_2\ge\dots\ge0$.

**One cut.** Divide the chain after site $l$. Group $s_1\dots s_l$ into a row index and the rest into a column index, so that $\Psi$ becomes a matrix. Its SVD gives the **Schmidt decomposition**

$$
|\Psi\rangle = \sum_a\lambda_a\,|L_a\rangle|R_a\rangle ,\qquad \sum_a\lambda_a^2 = 1 ,
$$

with orthonormal states $|L_a\rangle$ of the left part and $|R_a\rangle$ of the right part. The number of nonzero $\lambda_a$ is at most the smaller of $d^l$ and $d^{N-l}$. The entropy of entanglement across the cut is $S = -\sum_a\lambda_a^2\ln\lambda_a^2$.

**All the cuts.** Start with the cut after the first site and call $A_1^{s_1}$ the row $s_1$ of $U$. What remains, $SV^\dagger$, has indices $a_1,s_2,\dots,s_N$. Group $(a_1,s_2)$ as a new row index and decompose again: the new $U$ gives $A_2^{s_2}$. Continue to the end. The result is exact and has the form above.

**Truncation.** In general the exact $D$ in the middle is $d^{N/2}$, and nothing has been gained. The gain comes from keeping only the $D$ largest $\lambda_a$ at each cut. At a single cut this is the best approximation with $D$ terms. The error, as the squared norm of the difference, is the **discarded weight** $\sum_{a>D}\lambda_a^2$. When all the cuts are truncated, the squared error is at most the sum of the discarded weights.

**How large must $D$ be?** With $D$ terms, $S$ is at most $\ln D$, reached when all the $\lambda_a$ are equal. So a state with entropy $S$ needs at least $D = e^S$. For ground states of gapped chains with short-range forces $S$ does not grow with the length of the chain, a result called the **area law**. A fixed $D$ then suffices for any length at a given local accuracy. Without a gap $S$ typically grows as $\ln N$, and $D$ as a power of $N$. A random state has $S$ proportional to $N$, and $D$ grows exponentially.

![Left: a tensor with six legs is turned by singular value decompositions into a chain of six tensors, whose exact bond dimensions are 2, 4, 8, 4, 2. Right: weight discarded when D Schmidt states are kept at the middle of 20 spins. For the Heisenberg ground state, solid, it falls below one part in a million at D = 16; for a random state, dashed, it is still 0.94](../../../figures/computational-physics/computational-methods/mps-truncation.svg)

## Two examples by hand

**An entangled pair of alternatives.** The state $(|{\uparrow\uparrow\dots\uparrow}\rangle+|{\downarrow\downarrow\dots\downarrow}\rangle)/\sqrt2$ needs $D = 2$. In the interior take

$$
A^\uparrow = \begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad A^\downarrow = \begin{pmatrix}0&0\\0&1\end{pmatrix},
$$

with rows $(1,0)$ and $(0,1)$ on the first site and the corresponding columns, divided by $\sqrt2$, on the last. A product that contains both matrices vanishes, and the two uniform products give $1/\sqrt2$. Every cut has $\lambda^2 = \tfrac12,\tfrac12$ and $S = \ln2 = \ln D$. A product state has $D = 1$ and $S = 0$.

**Correlations.** In a long chain with the same tensor on every site, averages are computed with the **transfer matrix** $E = \sum_sA^s\otimes(A^s)^*$, of size $D^2\times D^2$. If its largest eigenvalue is $1$ and the next has modulus $\epsilon<1$, correlations at large distance $r$ decay as $\epsilon^r = e^{-r/\xi}$, with $\xi = -1/\ln\epsilon$ in units of the lattice spacing. The spin-1 chain of Affleck, Kennedy, Lieb and Tasaki has an exact ground state with $D = 2$ and eigenvalues $1$ and $-\tfrac13$, three times. Its correlations are $\langle\hat S^z_0\hat S^z_r\rangle = \tfrac43(-\tfrac13)^r$ for $r\ge1$, and $\xi = 0.91$ spacings. The general lesson is that an MPS with finite $D$ and a unique largest eigenvalue has exponentially decaying correlations. It can imitate the power laws of a gapless system only up to a length that increases with $D$.

## Worked example: compressing twenty spins

Take the open Heisenberg chain $\hat H = J\sum_{i=1}^{19}\hat{\vec S}_i\cdot\hat{\vec S}_{i+1}$ with $N = 20$ and $J>0$. The ground state, computed exactly, has energy $-8.682473\,J$. Written in full it has $2^{20} = 1\,048\,576$ components. At the middle cut the four largest $\lambda_a^2$ are $0.835$ and three equal to $0.0545$, and the entropy is $S = 0.635$.

We truncated every cut to $D$ and compared with the exact state.

| $D$ | numbers stored | squared error | sum of discarded weights |
|---|---|---|---|
| 4 | 552 | $1.9\times10^{-2}$ | $2.3\times10^{-2}$ |
| 8 | 1960 | $2.3\times10^{-4}$ | $2.5\times10^{-4}$ |
| 16 | 6824 | $2.5\times10^{-6}$ | $2.7\times10^{-6}$ |
| 32 | 23208 | $3.5\times10^{-9}$ | $3.5\times10^{-9}$ |

With $D = 16$, a number of parameters $154$ times smaller than the full list reproduces the state to a few parts in a million. For comparison, the random state in the figure has $S = 6.43$ at the middle cut, close to the maximum $10\ln2 = 6.93$, and with $D = 16$ it loses $94\%$ of its weight.

**Checks.** The third column never exceeds the fourth, as the bound requires. The lower bound $e^S$ is $1.9$ for the ground state and $621$ for the random one, consistent with the curves. The three equal values are no accident: total spin zero implies that Schmidt states come in complete multiplets, here a singlet and a triplet. Cutting inside a multiplet would break the symmetry, so $D = 1$ or $4$ is a natural choice and $D = 2$ is not. In the figure the gain from $1$ to $2$ is small for this reason.

## Working with the network

The tensors are useful only if averages can be computed without rebuilding $\Psi$. For an MPS this is possible. The norm $\langle\Psi|\Psi\rangle$ is a ladder of $2N$ tensors. Summing over the sites from left to right, and at each site first with the upper tensor and then with the lower, costs of order $NdD^3$ operations. Doing it in the wrong order, first all the upper row, costs of order $d^N$.

If the tensors come from the SVD, they satisfy $\sum_sA^{s\dagger}A^s = \mathbb 1$. This is the **left-canonical** form. The part of the ladder to the left of a site is then the identity, and need not be computed at all.

In two dimensions the natural generalization has a tensor on each site with a leg for each neighbour (*projected entangled pair states*). Its exact contraction is in general exponentially hard, and approximate schemes are used. Describing a strip of width $W$ with an MPS requires $\ln D$ to grow in proportion to $W$.

## Common mistakes

- **Thinking that the MPS form is an approximation.** The form is general. The approximation is the limit on $D$.
- **Taking a small energy error for a small error in everything.** Correlations at long distance converge later than the energy.
- **Applying it to any state.** After a sudden change of the Hamiltonian the entropy usually grows linearly in time, and the necessary $D$ grows exponentially.
- **Forgetting that $S$ depends on the order of the sites.** If strongly entangled sites are placed far apart in the chain, every cut between them pays.

## Connections

The page starts from [exact diagonalization](exact-diagonalization.md), which provided the states to compress and the test. The space of the whole chain is a [tensor product](../../algebra/linear-algebra/tensor-product.md), and the decompositions belong to [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md). Here the state was known before being compressed. For a long chain it is not, and one has to look for the best tensors directly: this is the task of the *density matrix renormalization group*. Unlike [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md), tensor networks have no statistical noise and no difficulty with states whose components change sign.
