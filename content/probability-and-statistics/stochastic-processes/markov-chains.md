---
id: probability-and-statistics/stochastic-processes/markov-chains
title: Markov chains
summary: Stochastic processes where the next state depends only on the current one, with transition matrices and stationary distributions.
prerequisites: [probability-and-statistics/stochastic-processes/stochastic-processes, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [probability, markov-chains, linear-algebra]
aliases: [catene di Markov]
references:
  - title: "Markov chain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Markov_chain"
    license: "CC-BY-SA-4.0"
    note: "Markov's 1906 paper and Eugene Onegin; Markov property; irreducibility and aperiodicity as conditions for uniqueness and convergence."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many systems forget. A molecule that has just changed shape does not care which shapes it had an hour ago; a well-shuffled deck keeps no record of earlier shuffles beyond its present order. A **Markov chain** is the simplest model of such a system: it sits in one of several states, and at each tick of a clock it jumps, with fixed probabilities that depend only on *where it is now*. The picture to keep in mind is a board game played with dice: the next square depends on the current square and the throw, not on the route taken so far. Andrey Markov published his first paper on such sequences in 1906, and later applied them to the pattern of vowels in Pushkin's *Eugene Onegin*. This page shows how matrices describe the chain, why it usually settles into a fixed distribution, and how fast.

## The transition matrix

Label the states $1, \dots, M$ and let $X_t$ be the state at step $t = 0, 1, 2, \dots$ The chain is a [stochastic process](stochastic-processes.md) with the **Markov property**

$$
P(X_{t+1} = j \mid X_t = i, X_{t-1}, \dots, X_0) = P(X_{t+1} = j \mid X_t = i) = P_{ij}.
$$

The numbers $P_{ij}$, pure numbers between $0$ and $1$, form the **transition matrix** $P$. Row $i$ lists the probabilities of all moves out of state $i$, and since the system must go somewhere (staying put counts), each row sums to one: $\sum_j P_{ij} = 1$. Here $P$ is taken not to change with time.

Let $\pi_i^{(t)}$ be the probability of being in state $i$ at step $t$. To be in $j$ at the next step, the chain must be in some $i$ now and then jump from $i$ to $j$. Adding over the possibilities,

$$
\pi_j^{(t+1)} = \sum_i \pi_i^{(t)} P_{ij}, \qquad\text{or}\qquad \vec\pi^{(t+1)} = \vec\pi^{(t)}P,
$$

with $\vec\pi$ written as a row vector. Repeating the step gives $\vec\pi^{(t)} = \vec\pi^{(0)}P^t$: the probability of going from $i$ to $j$ in exactly $t$ steps is the entry $(P^t)_{ij}$. A random dynamics has become plain matrix multiplication.

## The stationary distribution

A distribution $\vec\pi$ is **stationary** if one step leaves it unchanged:

$$
\vec\pi P = \vec\pi, \qquad \sum_i \pi_i = 1 .
$$

So $\vec\pi$ is a left [eigenvector](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $P$ with eigenvalue $1$. That eigenvalue always exists: the column vector with all entries $1$ satisfies $P\vec 1 = \vec 1$ because the rows sum to one, and a matrix and its transpose have the same eigenvalues.

No eigenvalue is larger than $1$ in modulus. Suppose $P\vec v = \lambda\vec v$, and let $i$ be the index where $|v_i|$ is largest. Then

$$
|\lambda|\,|v_i| = \Big|\sum_j P_{ij}v_j\Big| \le \sum_j P_{ij}|v_j| \le |v_i|\sum_j P_{ij} = |v_i|,
$$

so $|\lambda| \le 1$. Nothing can grow under repeated steps.

Two conditions, for a finite chain, settle the rest:

- If the chain is **irreducible**, meaning that every state can be reached from every other, the stationary distribution exists and is unique.
- If it is also **aperiodic**, meaning that returns to a state are not locked to multiples of some period greater than one, then $\vec\pi^{(t)} \to \vec\pi$ from *any* starting distribution.

In the second case every other eigenvalue has $|\lambda| < 1$, and the largest of these, $\lambda_2$, sets the speed: for a diagonalisable $P$ the distance from $\vec\pi$ eventually shrinks at least as fast as $|\lambda_2|^t$.

## Two states, solved completely

Let the chain leave state $1$ with probability $a$ and leave state $2$ with probability $b$ at each step:

$$
P = \begin{pmatrix} 1 - a & a \\ b & 1 - b \end{pmatrix}.
$$

Since $\pi_2 = 1 - \pi_1$, the update for state $1$ is

$$
\pi_1^{(t+1)} = (1-a)\,\pi_1^{(t)} + b\,(1 - \pi_1^{(t)}) = (1 - a - b)\,\pi_1^{(t)} + b .
$$

The value that repeats itself satisfies $\pi_1 = (1-a-b)\pi_1 + b$, which gives $\pi_1 = b/(a+b)$ and $\pi_2 = a/(a+b)$. Subtracting this fixed value from both sides of the update,

$$
\pi_1^{(t)} - \pi_1 = (1 - a - b)^t\left(\pi_1^{(0)} - \pi_1\right).
$$

The deviation is multiplied by $\lambda_2 = 1 - a - b$ at each step. This is the second eigenvalue: the trace of $P$ is $2 - a - b$ and the first eigenvalue is $1$.

## Worked example: an ion channel

A model channel in a cell membrane is either closed (state 1) or open (state 2). Observed once per millisecond, it opens with probability $a = 0.1$ and closes with probability $b = 0.5$. These are illustrative numbers. Then

$$
P = \begin{pmatrix} 0.9 & 0.1 \\ 0.5 & 0.5 \end{pmatrix}, \qquad
\vec\pi = \left(\frac{0.5}{0.6},\ \frac{0.1}{0.6}\right) = \left(\frac56,\ \frac16\right), \qquad \lambda_2 = 0.4 .
$$

In the long run the channel is open one sixth of the time. Check: $\tfrac56\times0.9 + \tfrac16\times0.5 = 0.7500 + 0.0833 = 0.8333 = \tfrac56$. Starting open, the probability of being closed runs $0,\ 0.5,\ 0.7,\ 0.78,\ 0.812,\ 0.825, \dots$ The initial deviation of $0.833$ is down to $0.833\times0.4^5 = 0.0085$ after $5\unit{ms}$: the start is almost forgotten.

![Left: the two states with the probability written on each arrow. Right: the probability of state 1 at each step, starting surely in state 1 (circles) or surely in state 2 (squares); both approach the stationary value 5/6, and the gap shrinks by a factor 0.4 per step.](../../../figures/probability-and-statistics/stochastic-processes/two-state-chain-convergence.svg)

The chain also predicts how long each visit lasts. It stays open for exactly $n$ observations with probability $b(1-b)^{n-1}$, a geometric distribution with mean $1/b = 2$ steps, against $1/a = 10$ steps closed. The ratio of open time to total time is $2/12 = 1/6$, as before.

## Detailed balance

A strong sufficient condition for $\vec\pi$ to be stationary is **detailed balance**:

$$
\pi_i P_{ij} = \pi_j P_{ji} \quad\text{for every pair } i, j .
$$

The probability flowing from $i$ to $j$ in one step equals the flow back. Summing over $i$ proves the claim: $\sum_i \pi_iP_{ij} = \sum_i \pi_jP_{ji} = \pi_j\sum_i P_{ji} = \pi_j$.

The converse is false. Take three states in a ring, moving clockwise with probability $0.8$ and anticlockwise with $0.2$. By symmetry $\vec\pi = (\tfrac13, \tfrac13, \tfrac13)$ is stationary, yet across each link the net flow is $\tfrac13(0.8 - 0.2) = 0.2$ per step. The probabilities are steady but a current circulates, as in a driven system. Thermal equilibrium has no such currents, so models of it are built to satisfy detailed balance.

## Checks, limits and common mistakes

- **No jumps** ($a = b = 0$): $P$ is the identity and every distribution is stationary. The chain is not irreducible, so uniqueness fails.
- **Certain jumps** ($a = b = 1$): the chain alternates $1, 2, 1, 2, \dots$ The stationary distribution $(\tfrac12, \tfrac12)$ is unique, but $\lambda_2 = -1$ and a chain started in state $1$ never approaches it. It is irreducible but periodic.
- **Instant forgetting** ($a + b = 1$): $\lambda_2 = 0$, both rows are equal, and the chain is a sequence of independent draws.
- **Confusing a stationary distribution with a system at rest.** The state keeps jumping; only the probabilities are constant.
- **Mixing conventions.** Some texts write probabilities as columns, with $P$ transposed. Check whether rows or columns sum to one.
- **Treating "memoryless" as "independent".** Successive states are correlated; what is absent is any *additional* influence of the past once the present is known.
- **Assuming the Markov property for free.** If the observed state hides a relevant variable, the observed sequence has memory. Enlarging the state to include that variable often restores the property.

## Connections

The chain rests on [stochastic processes](stochastic-processes.md) and on [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md). Its main use in physics turns the question round: instead of finding $\vec\pi$ for a given $P$, the [Metropolis algorithm](../../computational-physics/computational-methods/metropolis-algorithm.md) designs a $P$ in detailed balance with a chosen $\vec\pi$, usually the Boltzmann distribution, and so extends [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) to systems too large to sample directly. When jumps may happen at any instant rather than at ticks, the chain becomes a *master equation*, used for the populations of atomic levels and chemical species.
