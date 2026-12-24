---
id: probability-and-statistics/stochastic-processes/random-walks
title: Random walks
summary: Sums of random steps, their spread with the square root of time, return to the origin and the gambler's ruin.
prerequisites: [probability-and-statistics/probability/expectation-and-variance, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [stochastic-processes, probability, diffusion]
aliases: [passeggiata aleatoria, cammino casuale, rovina del giocatore]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Martingale Approach to Gambler's Ruin Problem for Correlated Random Walks
    author: Vladimir Pozdnyakov
    url: https://arxiv.org/abs/2501.10302
    license: CC-BY-4.0
    note: 'Section 3 and 3.3: gambler''s ruin probabilities for independent steps, symmetric and asymmetric. Not a source for recurrence or Pólya''s theorem.'
---

Stand at zero on a line of integers and toss a coin: heads, one step right; tails, one step left. Repeat. The position after many tosses is a random walk. Steps in opposite directions largely cancel, so the walker drifts away from the start much more slowly than someone who walks steadily, and yet the cancellation is not complete. The same sum of random steps describes a gambler's winnings, a molecule knocked about in a liquid and the accumulated error of many small roundings.

## Definition, mean and spread

Let $X_1, X_2, \dots$ be independent, each equal to $+1$ with probability $p$ and $-1$ with probability $q = 1-p$, where $0 < p < 1$. The walk started at $0$ is

$$
S_0 = 0, \qquad S_n = X_1 + X_2 + \dots + X_n
$$

It is called symmetric when $p = 1/2$. One step has mean $p - q$ and, since $X_i^2 = 1$, variance $1 - (p-q)^2 = 4pq$. [Expectations add, and variances add for independent variables](../probability/expectation-and-variance.md), so

$$
E[S_n] = n(p-q), \qquad \operatorname{Var}(S_n) = 4pq\,n
$$

For the symmetric walk the mean is $0$ and the variance is $n$. The standard deviation is $\sqrt n$: after $100$ steps the typical distance from the start is about $10$, after $10\,000$ steps about $100$. Going ten times as far takes about a hundred times as many steps. With a bias the mean moves in proportion to $n$ while the spread still grows like $\sqrt n$, so in the long run the drift dominates.

![Six simulated symmetric random walks of 400 steps, with dashed curves at plus and minus the square root of n and dotted curves at twice that. Most of the paths stay between the dotted curves most of the time, and the envelope widens ever more slowly.](../../../figures/probability-and-statistics/stochastic-processes/random-walk-paths.svg)

## The exact distribution

If $k$ of the $n$ steps go right, the position is $k - (n-k) = 2k - n$. The number $k$ is [binomial](../probability/binomial-and-poisson-distributions.md), hence

$$
P(S_n = 2k - n) = \binom nk p^k q^{\,n-k}, \qquad k = 0, 1, \dots, n
$$

The position has the same parity as $n$, so the walk can be at the origin at even times and at no others. For four symmetric steps the probabilities of $-4, -2, 0, 2, 4$ are $1, 4, 6, 4, 1$ sixteenths. As a check, the variance is $(16 \cdot 1 + 4 \cdot 4 + 0 + 4 \cdot 4 + 16 \cdot 1)/16 = 64/16 = 4$, equal to $n$.

## Does the walk come back?

For the symmetric walk the probability of being at the origin at time $2m$ is

$$
u_{2m} = \binom{2m}{m}\frac{1}{4^m} \approx \frac{1}{\sqrt{\pi m}}
$$

where the approximation, for large $m$, comes from Stirling's formula $m! \approx \sqrt{2\pi m}\,(m/e)^m$. It tends to zero, which might suggest that the walk eventually leaves for good. The opposite is true.

Let $f$ be the probability that the walk ever returns to the origin. After each return it starts afresh, independently of the past. The probability of at least $j$ returns is therefore $f^j$, and the expected number of returns is $\sum_{j\ge1} f^j$, which is finite if $f < 1$. That expected number is also the sum of the probabilities of being at the origin at each later time, $\sum_{m \ge 1} u_{2m}$. Since $\sum 1/\sqrt m$ diverges, the sum is infinite, so $f$ cannot be less than one. The symmetric walk on the line returns with probability $1$, and hence infinitely often. A walk with this property is called recurrent.

With $p \neq q$ the return probabilities contain the factor $(4pq)^m$ with $4pq < 1$. The sum converges, so $f < 1$: a biased walk may never return. It is called transient.

Dimension matters as well. On the square lattice, with four equally likely steps, the return probability at time $2m$ falls like $1/m$, whose sum still diverges, so the walk is recurrent. On the cubic lattice it falls like $m^{-3/2}$, whose sum converges, and the walk is transient. This is Pólya's theorem; the two rates of decay are stated here without proof.

Certain return does not mean quick return. For the symmetric walk on the line the expected time of the first return is infinite (again stated without proof): very long excursions are rare, but not rare enough.

## The gambler's ruin

A gambler starts with $i$ euros and bets one euro at a time, winning each bet with probability $p$, until the fortune reaches $N$ or $0$. Let $h_i$ be the probability of reaching $N$ first. Looking at the outcome of the first bet gives

$$
h_i = p\,h_{i+1} + q\,h_{i-1}, \qquad h_0 = 0, \quad h_N = 1
$$

Since $p + q = 1$, this rearranges to $h_{i+1} - h_i = \rho\,(h_i - h_{i-1})$ with $\rho = q/p$. Each increment is $\rho$ times the one before it, so $h_i = h_1(1 + \rho + \dots + \rho^{i-1})$. The condition $h_N = 1$ fixes $h_1$:

$$
h_i = \frac{1 - \rho^i}{1 - \rho^N} \quad (p \ne q), \qquad h_i = \frac iN \quad (p = q)
$$

Start with 3 euros and aim at 10. In a fair game the chance of success is $3/10$. If each bet is won with probability $0.45$, then $\rho = 11/9$ and $h_3 = (\rho^3 - 1)/(\rho^{10} - 1) \approx 0.128$. A small disadvantage in each bet has more than halved the chance. The code compares the formula with a simulation.

```python
import random

def success(i, N, p):
    if p == 0.5:
        return i / N
    rho = (1 - p) / p
    return (1 - rho**i) / (1 - rho**N)

def play(i, N, p, rng):
    steps = 0
    while 0 < i < N:
        i += 1 if rng.random() < p else -1
        steps += 1
    return i == N, steps

rng = random.Random(1)
for p in (0.5, 0.45):
    runs = [play(3, 10, p, rng) for _ in range(20_000)]
    wins = sum(w for w, _ in runs) / len(runs)
    length = sum(s for _, s in runs) / len(runs)
    print(p, round(success(3, 10, p), 3), round(wins, 2), round(length))
```

```output
0.5 0.3 0.3 21
0.45 0.128 0.13 17
```

The last column is the average number of bets. For the fair game it can be derived the same way: the expected duration $d_i$ satisfies $d_i = 1 + \tfrac12 d_{i+1} + \tfrac12 d_{i-1}$ with $d_0 = d_N = 0$. The solution is $d_i = i(N-i)$, as substitution confirms, because $(i+1)(N-i-1) + (i-1)(N-i+1) = 2i(N-i) - 2$. Here it gives $3 \cdot 7 = 21$.

**Limiting case.** Let the opponent be so rich that $N \to \infty$. In a fair game $i/N \to 0$, and with $p < q$ also $h_i \to 0$: ruin is certain. With $p > q$ we have $\rho < 1$ and $h_i \to 1 - \rho^i$, so a favourable game can be survived for ever, with a chance that rises with the starting fortune.

## Common mistakes

The statement that the walk is "at distance $\sqrt n$" refers to the root mean square. The mean distance $E|S_n|$ is a little smaller, about $\sqrt{2n/\pi} \approx 0.80\sqrt n$ for large $n$. Next, the walk has no tendency to go back to zero after straying. From position $20$ the expected later position is $20$, not $0$; return is certain in one dimension because there is unlimited time, not because anything pulls. It is also wrong to expect the walk to spend about half its time on each side in a typical run. Long stretches on one side are common, as the figure shows. Finally, the $\sqrt n$ law needs steps that are uncorrelated and have finite variance. Steps that tend to repeat the previous direction spread faster.

## Connections

A random walk is one of the simplest [Markov chains](markov-chains.md): the next position depends on the present one alone. The central limit theorem says that $S_n/\sqrt n$ for the symmetric walk approaches a standard Gaussian, and shrinking the steps while speeding up time leads to Brownian motion and diffusion. The symmetric walk is also the model of a fair game, which the theory of martingales generalises, and the gambler's ruin formula can be derived there in one line.
