---
id: computational-physics/computational-methods/metropolis-algorithm
title: Metropolis algorithm
summary: Markov chain sampling method that accepts or rejects moves so that configurations follow a target distribution.
prerequisites: [numerical-analysis/core-algorithms/monte-carlo-methods]
tags: [monte-carlo, markov-chain, sampling, statistical-mechanics, numerical-methods]
aliases: [algoritmo di Metropolis, metodo Monte Carlo Metropolis]
references:
  - title: Metropolis–Hastings algorithm
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Metropolis%E2%80%93Hastings_algorithm
    license: CC-BY-SA-4.0
    note: 1953 paper and authors, Hastings 1970, acceptance rule, detailed balance, burn-in, autocorrelation, 23% acceptance in many dimensions. It quotes about 50% in one dimension; the 44% here was computed.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The [Monte Carlo method](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) estimates an average by drawing independent samples from a distribution. In statistical physics the distribution of interest is usually the Boltzmann distribution, $\pi(x) \propto e^{-E(x)/k_BT}$, over an enormous space of configurations: the positions of a thousand atoms, or the orientations of a million spins. Drawing *independent* samples from it is hopeless, because its normalisation (the partition function) is unknown and almost all of the space has negligible weight. The Metropolis algorithm gets around both problems. It takes a random walk through configuration space, proposing small changes and accepting or rejecting them by a simple rule, built so that in the long run the walk visits each configuration in proportion to its target probability.

## The idea in words

Imagine a walker on a landscape whose height is the energy. At each step the walker considers a nearby spot chosen at random. If the spot is lower, the walker always moves there. If it is higher, the walker moves there only sometimes, with a probability that falls off exponentially with the climb, $e^{-\Delta E/k_BT}$; otherwise it stays put and *counts the current spot again*. Downhill moves pull the walker into the valleys where the probability is concentrated, while the occasional uphill move keeps it from getting stuck and lets it explore the whole landscape at the right temperature.

Two features make this practical. First, only *ratios* of probabilities appear, so the unknown normalisation cancels. Second, each step changes the configuration only a little, so computing $\Delta E$ is cheap. The price is that consecutive samples are correlated, which the error analysis must take into account.

## Precise statement

Let $\pi(x)$ be the target distribution over states $x$, known up to a constant factor. Choose a **proposal** rule $q(x \to y)$ that is symmetric, $q(x \to y) = q(y \to x)$, such as "add a uniform random displacement in $[-\delta, \delta]$". Starting from any state $x_0$, repeat:

1. Propose $y$ from $q(x_t \to y)$.
2. Compute the acceptance probability
$$
A(x_t \to y) = \min\!\left(1,\ \frac{\pi(y)}{\pi(x_t)}\right)
$$
which for a Boltzmann target is $\min(1, e^{-[E(y) - E(x_t)]/k_BT})$.
3. Draw a uniform random number $u \in [0, 1)$. If $u < A$, set $x_{t+1} = y$ (accept); otherwise set $x_{t+1} = x_t$ (reject, and repeat the old state).

If the chain can reach every state from every other (it is *irreducible*) and is aperiodic, the distribution of $x_t$ converges to $\pi$, and averages along the chain converge to averages over $\pi$:

$$
\langle f\rangle_\pi \approx \frac{1}{N}\sum_{t = t_0 + 1}^{t_0 + N} f(x_t)
$$

where the first $t_0$ steps (the **burn-in**) are discarded so that the arbitrary starting point is forgotten. The algorithm was introduced in 1953 by Nicholas Metropolis, Arianna and Marshall Rosenbluth, and Augusta and Edward Teller, in a paper on the equation of state of a fluid computed on the MANIAC computer at Los Alamos. In 1970 W. K. Hastings extended it to asymmetric proposals, multiplying the ratio in $A$ by $q(y \to x)/q(x \to y)$.

## Why it works

The algorithm defines a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) with transition probability, for $y \neq x$,

$$
P(x \to y) = q(x \to y)\,A(x \to y)
$$

and the rejected moves add to the probability of staying at $x$. A distribution is stationary for the chain if it satisfies **detailed balance**, $\pi(x)\,P(x \to y) = \pi(y)\,P(y \to x)$ for every pair, because then the probability flowing from $x$ to $y$ in one step equals the flow back, and summing over $y$ leaves $\pi$ unchanged.

Check detailed balance for the Metropolis rule. Take any pair with $\pi(y) \le \pi(x)$. Then $A(x \to y) = \pi(y)/\pi(x)$ and $A(y \to x) = 1$, so

$$
\pi(x)\,q(x \to y)\,\frac{\pi(y)}{\pi(x)} = \pi(y)\,q(x \to y) = \pi(y)\,q(y \to x)\cdot 1
$$

where the last step uses the symmetry of $q$. The left side is $\pi(x)P(x\to y)$ and the right side is $\pi(y)P(y\to x)$, so detailed balance holds. The case $\pi(y) > \pi(x)$ is the same with $x$ and $y$ swapped. Notice that only the ratio $\pi(y)/\pi(x)$ was ever needed. Irreducibility then makes $\pi$ the *unique* stationary distribution, and the chain approaches it from any start.

The rejected steps are essential. Without the repeated state, a chain that rejects many moves out of a deep valley would under-count the time spent there.

## Worked example: two levels

A system has two states with energies $0$ and $\varepsilon$, at a temperature where $e^{-\varepsilon/k_BT} = 1/3$. The proposal is "switch to the other state". From the lower state the move goes uphill and is accepted with probability $1/3$; from the upper state it goes downhill and is always accepted. The transition matrix is therefore

$$
P = \begin{pmatrix} 2/3 & 1/3 \\ 1 & 0 \end{pmatrix}
$$

The Boltzmann distribution is $\pi = (3/4, 1/4)$. Detailed balance: $\tfrac34\cdot\tfrac13 = \tfrac14 = \tfrac14\cdot 1$. Stationarity: the lower state's weight after one step is $\tfrac34\cdot\tfrac23 + \tfrac14\cdot 1 = \tfrac12 + \tfrac14 = \tfrac34$, as it should be. The second eigenvalue of $P$ is its trace minus one, $-1/3$, so the distance from equilibrium shrinks by a factor of three per step.

## Worked example: a double well

Now take a continuous case in reduced units: a particle with energy $U(x) = (x^2 - 1)^2$, two wells at $x = \pm1$ separated by a barrier of height $1$, at $k_BT = 0.25$. The exact average, from numerical quadrature of $e^{-U/k_BT}$, is $\langle x^2\rangle = 0.918$. Run Metropolis chains of $200\,000$ steps from $x = -1$ with uniform proposals of half-width $\delta$:

| $\delta$ | accepted | estimate of $\langle x^2\rangle$ |
|---|---|---|
| $0.05$ | $95\%$ | $0.913$ |
| $0.5$ | $55\%$ | $0.915$ |
| $1.0$ | $33\%$ | $0.917$ |
| $3.0$ | $21\%$ | $0.918$ |

![Left: positions along two Metropolis chains in the double well $U = (x^2-1)^2$ at $k_BT = 0.25$, one with step half-width 0.05 (dashed, stuck near $x=-1$) and one with half-width 1.0 (solid, hopping between wells). Right: histogram of 200 000 steps of the second chain against the exact Boltzmann density](../../../figures/computational-physics/computational-methods/metropolis-double-well.svg)

The figure shows why the high acceptance of the smallest step is deceptive: the chain creeps, and in $4000$ steps it never crosses the barrier. With $\delta = 1$ it hops often, and its histogram matches the exact density.

**Error bars.** The naive error, the standard deviation of $x^2$ over $\sqrt N$, is $0.0008$ for both chains. It assumes independent samples, which they are not. Averaging the chain in blocks of $1000$ steps and treating the block means as independent gives $0.0017$ for $\delta = 1$: the samples are correlated over a couple of steps, and the honest result is $0.917 \pm 0.002$, consistent with $0.918$. For $\delta = 0.05$ the block error is far larger, $0.012$ for blocks of $1000$ and $0.016$ for blocks of $10\,000$, because positions stay correlated for hundreds of steps. Even that does not reveal the worst problem: $x^2$ has the same average in both wells, so its error says nothing about whether the chain has shared its time fairly between them. With this step that takes tens of thousands of steps, and an average of $x$ itself would be far less reliable.

## Checks

- **Infinite temperature.** As $T \to \infty$ every move is accepted and the chain is a plain random walk, whose stationary distribution on a bounded space is uniform, the correct limit of $e^{-E/k_BT}$.
- **Zero temperature.** As $T \to 0$ only downhill moves are accepted and the walker slides to a local minimum: the algorithm becomes a crude minimiser, which is the basis of simulated annealing.
- **Units.** The exponent $\Delta E/k_BT$ is a ratio of energies and is dimensionless, as it must be.

## Common mistakes

- **Discarding rejected steps** instead of counting the old state again. This biases every average.
- **Using a non-symmetric proposal without the Hastings correction**, for example a step that depends on the current position, or wrapping coordinates incorrectly at a boundary.
- **Treating correlated samples as independent**, which underestimates errors, as the example shows by a factor of two even for a well-tuned chain. Use blocking or the autocorrelation time.
- **Tuning for high acceptance.** A tiny step is almost always accepted but explores slowly; a huge step is almost always rejected. A common target is an acceptance between about $20$ and $50$ per cent: theory for Gaussian targets and proposals gives about $44\%$ in one dimension and about $23\%$ in many dimensions.
- **Forgetting burn-in or broken ergodicity.** A chain that has not crossed a barrier reports the properties of one valley as if they were the whole system. Run several chains from different starts and compare.

## Connections

The algorithm is a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) designed to have a prescribed stationary distribution, and it turns [Monte Carlo integration](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) into a tool for distributions that cannot be sampled directly; the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) still gives the error, once correlations are accounted for. In statistical mechanics it samples the canonical ensemble of the *Ising model* and of simple fluids, and in Bayesian statistics it samples posterior distributions. *Quantum Monte Carlo* uses the same accept–reject machinery to sample paths or wave functions, with the energy replaced by an action or by $|\psi|^2$.
