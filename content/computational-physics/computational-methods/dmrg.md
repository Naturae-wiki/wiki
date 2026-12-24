---
id: computational-physics/computational-methods/dmrg
title: "Density matrix renormalization group"
summary: "Variational algorithm over matrix product states that gives accurate ground states of one-dimensional quantum systems."
prerequisites:
  - computational-physics/computational-methods/tensor-network-methods
tags: [computational-physics, dmrg, matrix-product-states, variational-method, heisenberg-model]
aliases: [gruppo di rinormalizzazione della matrice densità, DMRG]
references:
  - title: "Density matrix renormalization group"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Density_matrix_renormalization_group"
    license: "CC-BY-SA-4.0"
    note: "Checked White 1992, the two blocks with two sites between them, the density-matrix truncation, the sweeps, the link with MPS, the limits in two dimensions, the 2004 extension."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A chain of $100$ spins has $2^{100}$ basis states, about $10^{30}$. No computer can store its ground state as a list. The **density matrix renormalization group**, or DMRG, finds its energy to nine digits in a couple of minutes on one processor core. It does so by never writing the full state. It looks for the lowest energy among states of a compressed form, and improves two sites at a time while the rest of the chain is held fixed.

## The idea in words

Imagine tuning a long row of coupled instruments. Adjusting all of them at once is impossible. Adjusting two while the others stay as they are is a small problem that can be solved perfectly. Do it for the first two, then for the second and third, and so on to the end, then come back. After a few passes nothing changes any more.

For this to work the small problem must take the rest of the chain into account. Everything to the left of the two sites is summarized by a few states, and the same on the right. Which states deserve to be kept is the central question. Steven White's answer, in 1992, was to keep those with the largest weight in the state of the *whole* chain, and not those of lowest energy of the isolated block. The low-energy states of an isolated block have the wrong shape at its end, where the neighbour will be attached.

## Precise statement

Let $\hat H$ be a Hamiltonian on a chain of $N$ sites with $d$ local states. DMRG minimizes

$$
E[\Psi] = \frac{\langle\Psi|\hat H|\Psi\rangle}{\langle\Psi|\Psi\rangle}
$$

over [matrix product states](tensor-network-methods.md) of bond dimension at most $D$. Two properties follow.

- **Upper bound.** Expand $\Psi$ in the exact eigenstates of $\hat H$: $E[\Psi]$ is an average of the eigenvalues with weights that are not negative. Hence it is never below the ground-state energy $E_0$, and a larger $D$ can only lower the minimum.
- **Exact limit.** For $D = d^{N/2}$ every state can be represented, and the minimum is $E_0$.

The energy has the units of $\hat H$, here the exchange constant $J$.

## Derivation of the local step

**A special gauge.** Choose two neighbouring sites $i$ and $i+1$. With repeated singular value decompositions one can write the state as

$$
|\Psi\rangle = \sum_{a,s,s',b}\Theta_{a\,s\,s'\,b}\;|L_a\rangle\,|s\rangle\,|s'\rangle\,|R_b\rangle .
$$

The $D$ states $|L_a\rangle$ describe the sites to the left of $i$ and are orthonormal. The $D$ states $|R_b\rangle$ describe those to the right of $i+1$ and are orthonormal too. They are products of tensors already found. The tensor $\Theta$, with $d^2D^2$ components, is free.

**The small problem.** Because the basis is orthonormal, $\langle\Psi|\Psi\rangle = \sum|\Theta|^2$. The energy becomes

$$
E = \frac{\Theta^\dagger H_\text{eff}\,\Theta}{\Theta^\dagger\Theta},\qquad
(H_\text{eff})_{ass'b,\;\bar a\bar s\bar s'\bar b} = \langle L_a\,s\,s'\,R_b|\hat H|L_{\bar a}\,\bar s\,\bar s'\,R_{\bar b}\rangle ,
$$

where $\Theta$ is read as a vector. Setting the derivative with respect to $\Theta^*$ to zero gives

$$
H_\text{eff}\,\Theta = E\,\Theta .
$$

The best $\Theta$ is the lowest eigenvector of a Hermitian matrix of order $d^2D^2$. This is a small [exact diagonalization](exact-diagonalization.md), done with a few steps of the Lanczos method starting from the present $\Theta$. Without the orthonormal gauge there would be a matrix also on the right-hand side, and the problem would be less stable.

**Truncation.** To return to one tensor for each site, group $(a,s)$ and $(s',b)$ and decompose $\Theta = USV^\dagger$. There can be up to $dD$ singular values $\lambda_k$. Keep the $D$ largest. The reduced density matrix of the left part, including site $i$, is

$$
\rho_L = \Theta\Theta^\dagger = US^2U^\dagger .
$$

So the columns of $U$ kept are the eigenvectors of the density matrix with the largest eigenvalues $\lambda_k^2$. This is the rule that gives the method its name. The **discarded weight** $w = \sum_{k>D}\lambda_k^2$ measures the damage.

**Sweep.** Take $U$ as the new tensor of site $i$, pass $SV^\dagger$ to the right, and move to sites $i+1$ and $i+2$. The block to the left has grown by one site, and its matrix elements are updated from the previous ones without recomputing the rest. At the end of the chain turn around. The cost of a step grows as $D^3$, and that of a sweep as $N D^3$.

![Left: a step of the sweep. The two central tensors are merged into one, the lowest state is found, the result is split and the centre moves by one site. Right: error of the energy, solid, and discarded weight, dashed, for 20 spins against bond dimension, on logarithmic axes. The error falls from 0.028 at D = 4 to 1.5e-8 at D = 32](../../../figures/computational-physics/computational-methods/dmrg-convergence.svg)

## Worked example: the Heisenberg chain

We wrote a program of about sixty lines that follows the steps above, and applied it to the open chain $\hat H = J\sum_{i=1}^{N-1}\hat{\vec S}_i\cdot\hat{\vec S}_{i+1}$ with spin one-half and $J>0$. The starting state is $|{\uparrow\downarrow\uparrow\downarrow\dots}\rangle$.

**Twenty spins.** The exact energy from diagonalization is $E_0 = -8.682473334\,J$. After six sweeps in each direction:

| $D$ | energy$/J$ | error$/J$ | largest discarded weight |
|---|---|---|---|
| 4 | $-8.654625$ | $2.8\times10^{-2}$ | $1.2\times10^{-3}$ |
| 8 | $-8.682025$ | $4.5\times10^{-4}$ | $1.9\times10^{-5}$ |
| 16 | $-8.682468$ | $5.0\times10^{-6}$ | $5.8\times10^{-7}$ |
| 32 | $-8.682473320$ | $1.5\times10^{-8}$ | $9.9\times10^{-10}$ |

Every energy lies above $E_0$, as it must. With $D = 64$ the error is about $10^{-12}J$, close to rounding.

**One hundred spins.** Here there is no exact list to compare with, and the discarded weight serves as a guide. The energies found when the last sweep passes the centre of the chain are $-44.127676\,J$ for $D = 32$, $-44.12773926\,J$ for $D = 64$ and $-44.12773987\,J$ for $D = 100$. The last two have $w = 4.9\times10^{-9}$ and $2.1\times10^{-10}$. For small $w$ the error is roughly proportional to $w$. A straight line through the two points gives $-44.12773990\,J$ at $w = 0$.

**Check against the infinite chain.** The ends of an open chain cost energy, but the cost is nearly the same at all lengths and cancels in a difference. With $60$ spins we find $-26.40301515\,J$. Then

$$
\frac{E_{100}-E_{60}}{40} = \frac{-44.12773987+26.40301515}{40}\,J = -0.443118\,J .
$$

The exact value for an infinite chain is $(\tfrac14-\ln2)J = -0.443147\,J$. The two differ by $3\times10^{-5}J$, a finite-size effect and not an error of the method.

## Why it works, and where it stops

The number of states needed follows from the entropy of entanglement $S$ at the cut, since $D$ must be at least $e^S$. At the centre of the chains above $S$ is $0.635$, $0.834$ and $0.923$ for $20$, $60$ and $100$ spins. The growth is slow, logarithmic in $N$, because this chain has no gap. In a chain with a gap $S$ settles to a constant and the same $D$ serves for any length.

In two dimensions one can wind a chain through a strip of width $W$. The entropy is then proportional to $W$ and $D$ grows exponentially with it. DMRG is used on strips of moderate width, where each further row multiplies the cost.

Although it carries the name of the *renormalization group*, no flow of coupling constants is computed. What it shares with that method is the systematic elimination of states.

## Common mistakes

- **Trusting a converged sweep.** An energy that no longer changes is converged for that $D$. Repeat with larger $D$ and extrapolate in $w$.
- **Stopping at a local minimum.** Each step lowers the energy only with the others fixed. A poor starting state or too small a $D$ in the first sweeps may leave the state trapped. Starting with small $D$ and increasing it, trying different initial states, or adding a small perturbation to the density matrix helps.
- **Forgetting conserved quantities.** The program above starts with zero total $\hat S^z$ and stays there. If the ground state were in another sector, it would not be found.
- **Closing the chain into a ring.** A cut then separates two joints instead of one, and the $D$ needed is roughly squared. Open ends are the natural choice.

## Connections

DMRG turns the [tensor network methods](tensor-network-methods.md) of the previous page from a way of storing states into a way of finding them. White formulated it in terms of blocks of sites. The description with matrix product states was pointed out by Stellan Östlund and Stefan Rommer in 1995. It made extensions natural: evolution in time, developed from 2004, excited states, and infinite chains treated through a repeated unit. Compared with *quantum Monte Carlo*, DMRG has no statistical error and no sign problem, but it works best for chains and narrow strips.
