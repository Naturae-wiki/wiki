---
id: probability-and-statistics/stochastic-processes/markov-chains
title: Markov chains
summary: Stochastic processes where the next state depends only on the current one, with transition matrices and stationary distributions.
prerequisites: [probability-and-statistics/stochastic-processes/stochastic-processes, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [probability, markov-chains, linear-algebra]
aliases: [catene di Markov]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Markov chain is a [stochastic process](stochastic-processes.md) that hops between a finite set of states at discrete steps, with the key property that the probability of the next state depends only on the present one, not on how it was reached.

## Transition matrix

Label the states $1, \dots, M$ and let $X_t$ be the state at step $t$. The Markov property is $P(X_{t+1} = j \mid X_t = i, X_{t-1}, \dots) = P_{ij}$. The numbers $P_{ij}$ form the transition matrix $P$. Its entries are non-negative and each row sums to one, $\sum_j P_{ij} = 1$, because the system must go somewhere.

If $\vec\pi^{(t)}$ is the row vector of state probabilities at step $t$, then

$$
\vec\pi^{(t+1)} = \vec\pi^{(t)} P, \qquad \vec\pi^{(t)} = \vec\pi^{(0)} P^t
$$

so the $t$-step transition probabilities are the entries of the matrix power $P^t$.

## Stationary distribution

A distribution $\vec\pi$ is stationary if it does not change under a step:

$$
\vec\pi P = \vec\pi
$$

This says $\vec\pi$ is a left [eigenvector](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $P$ with eigenvalue $1$, normalised so that $\sum_i \pi_i = 1$. Every transition matrix has eigenvalue $1$, since the right eigenvector $(1,\dots,1)^T$ satisfies $P\vec 1 = \vec 1$. If the chain is irreducible (every state reachable from every other) and aperiodic, the stationary distribution is unique and $\vec\pi^{(t)} \to \vec\pi$ from any start; the other eigenvalues satisfy $|\lambda| < 1$, and the slowest of them sets the convergence rate $|\lambda_2|^t$.

A sufficient condition for stationarity is detailed balance, $\pi_i P_{ij} = \pi_j P_{ji}$ for all pairs, meaning that the probability flow between any two states is equal in both directions.

## Worked example: two states

Let a two-level system flip between states $1$ and $2$ with
$$
P = \begin{pmatrix} 0.9 & 0.1 \\ 0.5 & 0.5 \end{pmatrix}
$$

Writing $\vec\pi = (\pi_1, \pi_2)$, the stationary equation gives $0.1\,\pi_1 = 0.5\,\pi_2$ (detailed balance), so $\pi_1 = 5\pi_2$. Normalising, $\vec\pi = (5/6,\ 1/6)$. Check: $\tfrac56 \cdot 0.9 + \tfrac16 \cdot 0.5 = 0.75 + 0.0833 = 0.8333 = \pi_1$. The trace of $P$ is $1.4$, so the second eigenvalue is $1.4 - 1 = 0.4$, and the distance from equilibrium shrinks by a factor $0.4$ at each step.

**Limiting case.** If $P$ were the identity matrix, no transitions occur and every distribution is stationary, so uniqueness fails: the chain is not irreducible.

## Use in physics

Master equations for populations of atomic levels are continuous-time versions of Markov chains. The Metropolis algorithm for sampling a Boltzmann distribution constructs a chain with detailed balance and the desired $\vec\pi \propto e^{-E_i/k_BT}$, and underlies the Markov chain Monte Carlo variant of [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md).
