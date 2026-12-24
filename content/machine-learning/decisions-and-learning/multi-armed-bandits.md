---
id: machine-learning/decisions-and-learning/multi-armed-bandits
title: Multi-armed bandits
summary: Choosing among uncertain options while learning about them, and measuring the regret.
prerequisites: [machine-learning/decisions-and-learning/reinforcement-learning, probability-and-statistics/probability/concentration-inequalities]
tags: [machine-learning, reinforcement-learning, probability]
aliases: [banditi multi-braccio, problema del bandito con più braccia]
references:
  - title: "Dive into Deep Learning: Introduction"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_introduction/index.md
    license: CC-BY-SA-4.0
    note: Checked only the definition of the bandit problem as reinforcement learning without state, and of the contextual variant.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A website can show one of three headlines and wants many clicks. Each visitor gives a little information about one headline, the one that was shown. Showing the current favourite uses what is known; showing another may reveal that the favourite was wrong. A row of slot machines with unknown chances of winning poses the same question, and gives the problem its name. It is [reinforcement learning](reinforcement-learning.md) with the states removed: actions have no lasting consequences, and what remains is the pure conflict between exploring and exploiting. In this small setting one can prove a bound on how much the learning costs.

## The model and the regret

There are $K$ **arms**. Arm $i$ gives independent rewards in $[0,1]$ from a fixed distribution with unknown mean $\mu_i$. In each round $t = 1,\dots,T$ the player picks one arm and sees its reward, and nothing about the other arms. Let $\mu^* = \max_i\mu_i$ and call $\Delta_i = \mu^*-\mu_i$ the **gap** of arm $i$.

The **regret** compares the player with someone who knew the best arm from the start. If $n_i(T)$ is the number of times arm $i$ is played in $T$ rounds, then

$$
R_T = T\mu^* - \mathbb E\Big[\sum_{t=1}^T \mu_{a_t}\Big] = \sum_{i=1}^K \Delta_i\,\mathbb E[n_i(T)] ,
$$

where $a_t$ is the arm played in round $t$. The second form follows from $T = \sum_i n_i(T)$. It reduces the whole analysis to one question: how often is each inferior arm played?

**Small example.** Let the means be $0.7$, $0.5$ and $0.4$, and suppose that $100$ rounds are divided as $80$, $15$ and $5$. The gaps are $0$, $0.2$ and $0.3$, so the regret is $15\cdot0.2 + 5\cdot0.3 = 4.5$ expected wins. Uniform play would cost about $33.3\cdot0.5 = 16.7$.

A strategy that keeps making the same share of mistakes has regret proportional to $T$. Learning means that $R_T/T \to 0$.

## Two simple strategies and their flaws

**Greedy** play tries every arm once and then always takes the best average so far. If the best arm starts with a loss while another starts with a win, the best arm is never tried again, because its average stays at zero. This happens with a positive probability that does not depend on $T$, so for rewards of $0$ or $1$ with means strictly between them and not all equal, the regret grows linearly.

**$\varepsilon$-greedy** play chooses a random arm with fixed probability $\varepsilon$. It does find the best arm eventually, but it never stops paying for exploration: at least $\varepsilon\,\bar\Delta$ per round, where $\bar\Delta$ is the average gap over all arms. This is linear growth again, with a smaller slope.

Could one explore first and then commit? With two arms and gap $\Delta$, play each $m$ times. By Hoeffding's inequality the averages come out in the wrong order with probability at most $e^{-m\Delta^2}$, so $R_T \le m\Delta + T\Delta e^{-m\Delta^2}$. With $m = \ln T/\Delta^2$, rounded up, this is about $\ln T/\Delta + \Delta$. The regret is logarithmic, but the right $m$ depends on the unknown gap.

## Optimism: upper confidence bounds

The idea that removes this dependence is to judge each arm by the highest mean that is still plausible. Let $\hat\mu_i$ be the average of the $n_i$ rewards seen from arm $i$. Assume $T\ge K$. After playing each arm once, always play the arm with the largest

$$
U_i = \hat\mu_i + c(n_i), \qquad c(n) = \sqrt{\frac{2\ln T}{n}} .
$$

An arm gets a high index either because its rewards are good or because it has hardly been tried. In the first case playing it is right. In the second the play supplies the missing information and the bonus shrinks.

**By hand.** Let $T = 1000$, so $2\ln T = 13.816$. Arm A has average $0.6$ after $30$ plays and arm B has average $0.4$ after $10$. The bonuses are $\sqrt{13.816/30} = 0.679$ and $\sqrt{13.816/10} = 1.175$. The indices are $1.279$ and $1.575$, so B is played, in spite of its lower average. Ten trials are not enough to dismiss it.

## Why the regret is logarithmic

**Theorem.** For every arm with $\Delta_i > 0$, $\ \mathbb E[n_i(T)] \le \dfrac{8\ln T}{\Delta_i^2} + 1 + \dfrac{2}{T^2}$.

*Proof.* [Hoeffding's inequality](../../probability-and-statistics/probability/concentration-inequalities.md) says that the average of $n$ rewards exceeds its mean by $c(n)$ or more with probability at most $e^{-2n\,c(n)^2} = e^{-4\ln T} = T^{-4}$, and the same holds for falling short. Consider arm $i$ and one best arm. Apply the bound to the first $n$ rewards of each, for every $n$ from $1$ to $T$. The probability that any of the following fails is at most $2T\cdot T^{-4} = 2T^{-3}$: the average of arm $i$ stays below $\mu_i + c(n)$ for all $n$, and the average of the best arm stays above $\mu^* - c(n)$ for all $n$.

Suppose nothing fails, and arm $i$ is chosen when it has been played $n_i$ times and the best arm $n_*$ times. Its index was at least as large, so

$$
\mu_i + 2c(n_i) > \hat\mu_i + c(n_i) \ge \hat\mu_* + c(n_*) > \mu^* .
$$

Therefore $2c(n_i) > \Delta_i$, that is $n_i < 8\ln T/\Delta_i^2$. Once the count has reached this value the arm is not chosen again, so its final count is at most $8\ln T/\Delta_i^2 + 1$. If something fails, the count is at most $T$, and this contributes at most $T\cdot 2T^{-3} = 2/T^2$ to the expectation. $\blacksquare$

Multiplying by the gaps gives

$$
R_T \le \sum_{i:\,\Delta_i>0}\Big(\frac{8\ln T}{\Delta_i} + \Delta_i + \frac{2\Delta_i}{T^2}\Big).
$$

Small gaps look alarming here, but an arm with gap $\Delta_i$ can never cost more than $T\Delta_i$. Arms with gaps below $s = \sqrt{8K\ln T/T}$ cost at most $sT$ together, and the logarithmic terms of the others at most $8K\ln T/s$. Both equal $\sqrt{8KT\ln T}$, so whatever the means are, the regret is at most about $2\sqrt{8KT\ln T}$, plus about $K$ for the small terms.

The logarithm cannot be avoided. A theorem of Lai and Robbins, quoted here without proof, says this for rewards of $0$ or $1$ with means strictly between them: a strategy whose regret grows more slowly than every positive power of $T$, whatever the means are, must play each inferior arm a number of times that grows at least in proportion to $\ln T$.

## A numerical comparison

A common variant replaces $\ln T$ by $\ln t$, with $t$ the current round, so that the horizon need not be known. **Thompson sampling** uses randomness instead of a bonus: for rewards $0$ or $1$ it keeps a Beta distribution for each mean, starting from the uniform one, draws one value from each and plays the arm with the largest draw. An uncertain arm sometimes produces a high draw and gets its chance.

```python
import math, random

P = [0.8, 0.6, 0.4]

def ucb(wins, n, t, rng):
    if 0 in n:
        return n.index(0)
    index = [w / k + math.sqrt(2 * math.log(t) / k) for w, k in zip(wins, n)]
    return index.index(max(index))

def thompson(wins, n, t, rng):
    draw = [rng.betavariate(1 + w, 1 + k - w) for w, k in zip(wins, n)]
    return draw.index(max(draw))

def play(rule, T, seed):
    rng, wins, n = random.Random(seed), [0] * 3, [0] * 3
    for t in range(1, T + 1):
        i = rule(wins, n, t, rng)
        n[i] += 1
        wins[i] += rng.random() < P[i]
    return n

for rule in (ucb, thompson):
    n = play(rule, 3000, seed=1)
    print(rule.__name__, n, round(sum((0.8 - p) * k for p, k in zip(P, n)), 1))
```

```output
ucb [2607, 316, 77] 94.0
thompson [2951, 38, 11] 12.0
```

The output shows how often each arm was played in one run, and the sum of the gaps paid. One run proves little, so the figure averages $200$.

![Average regret over 200 simulated runs with means 0.8, 0.6 and 0.4, with final values in brackets. Greedy play and epsilon-greedy play with one random choice in ten keep rising in a straight line, while the curves of UCB, with the bonus using the current round, and of Thompson sampling flatten.](../../../figures/machine-learning/decisions-and-learning/bandit-regret-curves.svg)

The slope of the $\varepsilon$-greedy line can be predicted. The average gap is $(0+0.2+0.4)/3 = 0.2$, so exploration with $\varepsilon = 0.1$ costs $0.02$ per round, or $60$ in $3000$ rounds, close to the simulated $69$. At this horizon UCB does no better than $\varepsilon$-greedy. Its advantage appears later, because its curve bends and the other does not. The bound for the fixed-horizon version, $8\ln 3000\,(1/0.2+1/0.4) + 0.6 \approx 481$, is far above what the simulated variant pays: the proof describes the growth, not the actual size.

## Common mistakes

- **Counting luck as regret.** Regret here uses the means $\mu_i$, not the rewards received, which fluctuate.
- **Ignoring the reward range.** The bonus is derived for rewards in $[0,1]$. Rewards in $[0,100]$ must be rescaled first.
- **Applying the guarantee to drifting means.** If the best arm changes over time, old data mislead, and a method that hardly explores any more reacts slowly.
- **Reading final averages as unbiased estimates.** An arm that starts badly is played less and its low average is seldom corrected.

## Connections

The proof is a direct use of concentration inequalities. When each round comes with information such as the visitor's language, one has a *contextual* bandit; when actions also change the situation, the full problem of reinforcement learning returns. The same optimistic rule guides the choice of moves in Monte Carlo versions of [game tree search](game-tree-search.md).
