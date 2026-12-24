---
id: probability-and-statistics/stochastic-processes/markov-chain-monte-carlo
title: Markov chain Monte Carlo
summary: Sampling from a distribution known only up to a constant by running a Markov chain that has it as its limit.
prerequisites: [probability-and-statistics/statistics/bayesian-inference, probability-and-statistics/stochastic-processes/markov-chains]
tags: [probability, sampling, bayesian-statistics, algorithms]
aliases: [metodi Monte Carlo basati su catene di Markov, algoritmo di Metropolis-Hastings, MCMC]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Bayesian neural networks via MCMC: a Python-based tutorial'
    author: Rohitash Chandra, Joshua Simmons
    url: https://arxiv.org/abs/2304.02595
    license: CC-BY-4.0
    note: 'MCMC background and Algorithm 1: detailed balance, Metropolis-Hastings acceptance probability, a rejected proposal repeats the current state, burn-in.'
---

Many distributions are easy to write down and hard to sample. In [Bayesian inference](../statistics/bayesian-inference.md) the posterior is the likelihood times the prior, divided by a constant that makes the total probability one. The product takes a line of code; the constant is an integral or a sum over all parameter values, which is often out of reach when there are many parameters. Markov chain Monte Carlo (MCMC) avoids the constant. It wanders through the space of possible values, comparing the current point with a nearby candidate, and only the ratio of the two probabilities matters. The rule for moving is chosen so that, in the long run, the walk spends in each region a share of time equal to its probability.

[Markov chains](markov-chains.md) are usually studied by starting from the transition matrix and finding the stationary distribution. Here the problem is reversed: the distribution is given, and we have to build a chain that has it as its limit.

## The Metropolis-Hastings rule

Let the target be $\pi(x) = w(x)/Z$ on a finite or countable set of states, where the weight $w(x) \ge 0$ can be computed and $Z = \sum_x w(x)$ is unknown. Choose a proposal distribution $q(y \mid x)$: the probability of suggesting $y$ when the chain is at $x$. From the current state $x$, with $w(x) > 0$, do the following.

1. Draw a candidate $y$ from $q(\cdot \mid x)$.
2. Compute the acceptance probability
$$
a(x, y) = \min\left(1,\ \frac{w(y)\,q(x \mid y)}{w(x)\,q(y \mid x)}\right).
$$
3. With probability $a(x,y)$ the next state is $y$. Otherwise the next state is $x$ again.

The constant $Z$ would appear in both $\pi(y)$ and $\pi(x)$, so it cancels. If the proposal is symmetric, $q(y \mid x) = q(x \mid y)$, the ratio is simply $w(y)/w(x)$, and the method is called the Metropolis algorithm: uphill moves are always accepted, downhill moves sometimes. For a continuous variable the same formula holds with probability densities in place of probabilities.

## Why the target is stationary

For $y \ne x$, the chain moves from $x$ to $y$ when $y$ is proposed and accepted, so $P_{xy} = q(y \mid x)\,a(x,y)$. Multiply by $\pi(x)$ and take the factor inside the minimum:

$$
\pi(x) P_{xy} = \min\bigl(\pi(x)\,q(y \mid x),\ \pi(y)\,q(x \mid y)\bigr).
$$

The right-hand side does not change when $x$ and $y$ are exchanged, so $\pi(x)P_{xy} = \pi(y)P_{yx}$. This is detailed balance. Summing over $x$ gives $\sum_x \pi(x)P_{xy} = \pi(y)\sum_x P_{yx} = \pi(y)$, which says that $\pi$ is stationary.

Stationarity alone does not make the chain converge. On a finite set, if the chain can also get from every state of positive weight to every other (it is irreducible) and is aperiodic, the distribution of the state tends to $\pi$ from any start. Irreducibility depends on the proposal and must be checked. Aperiodicity often comes free: an irreducible chain in which some state can reject a move, and so repeat itself, is aperiodic.

## Worked example: three states

Take states 1, 2, 3 in a row with weights $w = (1, 2, 3)$. The proposal is a step left or right with probability $\tfrac12$ each; a step off the end has weight zero and is rejected. From state 2, a step to 1 is accepted with probability $\tfrac12$ and a step to 3 with probability 1, so $P_{21} = \tfrac14$, $P_{23} = \tfrac12$, and the remaining $\tfrac14$ is the probability of staying. From state 3, a step to 2 is accepted with probability $\tfrac23$. Altogether

$$
P = \begin{pmatrix} \tfrac12 & \tfrac12 & 0 \\ \tfrac14 & \tfrac14 & \tfrac12 \\ 0 & \tfrac13 & \tfrac23 \end{pmatrix}.
$$

The target is $\pi = (\tfrac16, \tfrac13, \tfrac12)$, although 6 was never used in building $P$. Check the first component of $\pi P$: $\tfrac16\cdot\tfrac12 + \tfrac13\cdot\tfrac14 = \tfrac1{12} + \tfrac1{12} = \tfrac16$. The third is $\tfrac13\cdot\tfrac12 + \tfrac12\cdot\tfrac23 = \tfrac16 + \tfrac13 = \tfrac12$. The eigenvalues of $P$ other than 1 are the roots of $12\lambda^2 - 5\lambda - 1 = 0$, about $0.564$ and $-0.148$, so the distance from $\pi$ eventually shrinks by a factor of about $0.564$ per step.

## A posterior by simulation

Suppose a coin shows 7 heads in 10 tosses and the prior for its probability $p$ of heads is uniform on $[0,1]$. The posterior density is proportional to $w(p) = p^7(1-p)^3$. This case can be solved exactly, which makes it a good test: the posterior is a beta distribution with mean $8/12 \approx 0.667$ and standard deviation about $0.131$.

```python
import random, statistics

def weight(p):
    return p**7 * (1 - p)**3 if 0 < p < 1 else 0.0

def metropolis(start, step, n, seed=1):
    rng = random.Random(seed)
    p, chain, accepted = start, [], 0
    for _ in range(n):
        candidate = p + rng.uniform(-step, step)
        if rng.random() < weight(candidate) / weight(p):
            p, accepted = candidate, accepted + 1
        chain.append(p)              # a rejection repeats p
    return chain, accepted / n

chain, rate = metropolis(0.02, 0.3, 100_000)
kept = chain[1000:]
print(round(statistics.mean(kept), 2), round(statistics.pstdev(kept), 2))
```
```output
0.67 0.13
```

Any other posterior expectation comes from the same list: the probability that $p > \tfrac12$, for example, is estimated by the fraction of kept values above $\tfrac12$.

![Metropolis sampling of the density proportional to p⁷(1 − p)³. Left: the first 200 steps from the poor start p = 0.02; the chain with maximum step 0.3 (solid) soon reaches the region of high probability, while the chain with maximum step 0.02 (dashed) creeps towards it. Right: the histogram of 99,000 kept values of the first chain follows the exact density (line).](../../../figures/probability-and-statistics/stochastic-processes/metropolis-coin-posterior.svg)

## How much a correlated sample is worth

Successive states are usually similar, so $N$ steps carry less information than $N$ independent draws. If the chain is stationary and $\rho_k$ is the correlation between values of a quantity $f$ that are $k$ steps apart, then for large $N$, when the sum converges,

$$
\operatorname{Var}\left(\frac1N\sum_{t=1}^N f(X_t)\right) \approx \frac{\sigma^2}{N}\,\tau, \qquad \tau = 1 + 2\sum_{k=1}^\infty \rho_k ,
$$

where $\sigma^2$ is the variance of $f$ under $\pi$. The formula comes from expanding the variance of a sum into covariances: each lag $k$ occurs about $2N$ times. The effective sample size is $N/\tau$. With independent draws $\rho_k = 0$ and the familiar $\sigma^2/N$ returns.

This explains why the step size matters. Tiny steps are nearly always accepted but move slowly, so $\tau$ is large. Huge steps mostly land where the weight is small and are rejected, so the chain repeats itself and $\tau$ is again large. A useful step lies between the two. A high acceptance rate is therefore no proof of good sampling.

## Gibbs sampling

When $x$ has several components, one can update a single component at a time, drawing it from its conditional distribution given all the others. This is Gibbs sampling, a special case of the rule above. If $y$ differs from $x$ only in component $i$, and $x_{-i}$ denotes the shared rest, then $\pi(y)\,q(x\mid y) = \pi(x_{-i})\,\pi(y_i \mid x_{-i})\,\pi(x_i \mid x_{-i})$. The same product is obtained for $\pi(x)\,q(y \mid x)$, so the ratio is 1 and every proposal is accepted. It is attractive when the conditionals are easy to sample, and slow when components are strongly correlated.

## Common mistakes

Dropping the repeated states after a rejection is an error: the repeats are what give likely states their extra weight. Forgetting the factor $q(x\mid y)/q(y\mid x)$ with an asymmetric proposal in general makes the chain converge to a different distribution. The early states reflect the start rather than the target, so it is common to discard a first stretch, called burn-in, as the code does with 1,000 steps.

The hardest failure to notice is a target with two separated peaks. A chain with short steps may stay near one for the whole run and look perfectly settled. Running several chains from distant starts can reveal the problem; agreement between them is encouraging evidence, not a proof of convergence.

In practice one computes with $\log w$, since a product of many small likelihoods underflows to zero in floating-point arithmetic. The same acceptance rule, with a target that is gradually sharpened around its maxima, gives simulated annealing, a method of optimisation.
