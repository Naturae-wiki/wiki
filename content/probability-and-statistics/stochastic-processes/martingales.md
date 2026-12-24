---
id: probability-and-statistics/stochastic-processes/martingales
title: Martingales
summary: Fair games in mathematical form, stopping times and why no betting system beats them.
prerequisites: [probability-and-statistics/probability/conditional-expectation, probability-and-statistics/stochastic-processes/random-walks]
tags: [stochastic-processes, probability, martingales]
aliases: [martingala, martingale, teorema di arresto opzionale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Martingale Approach to Gambler's Ruin Problem for Correlated Random Walks
    author: Vladimir Pozdnyakov
    url: https://arxiv.org/abs/2501.10302
    license: CC-BY-4.0
    note: 'Section 3: S_n and S_n^2 - n as martingales of the symmetric walk, first-exit stopping time, optional stopping giving ruin probability B/(A+B) and mean duration AB.'
---

A game is fair if, whatever has happened so far, your expected fortune after the next bet equals your fortune now. A martingale is a sequence of random quantities with that property. The past may influence how large the next change can be, even its possible values, but not its mean, which is zero. From this one condition follows a strong conclusion: no rule for choosing the stakes or the moment to leave can turn a fair game into a favourable one, provided the stakes are bounded and so is either the playing time or the total loss the player can run up. The same condition is a tool well beyond gambling, because it often turns a hard probability into a one-line equation.

## Definition

Let $X_1, X_2, \dots$ be the random outcomes observed one after another, and let $M_n$ be a quantity that can be computed from $X_1, \dots, X_n$; $M_0$ is a constant. The sequence $M_0, M_1, \dots$ is a martingale with respect to these observations if $E|M_n| < \infty$ for every $n$ and

$$
E[M_{n+1} \mid X_1, \dots, X_n] = M_n
$$

The left side is a [conditional expectation](../probability/conditional-expectation.md): the best prediction of the next value from what is known at time $n$. Taking the expectation of both sides and using the law of total expectation gives $E[M_{n+1}] = E[M_n]$, and so $E[M_n] = M_0$ for every fixed $n$. The converse fails. A constant mean is a weaker statement than fairness at every step and after every history.

If the equality is replaced by $\le M_n$, the game is unfavourable and the sequence is called a supermartingale; with $\ge M_n$ it is a submartingale.

## Three examples from a random walk

Let the $X_i$ be independent steps and $S_n = S_0 + X_1 + \dots + X_n$ a [random walk](random-walks.md).

**The symmetric walk.** If each step is $\pm1$ with probability $1/2$, then $E[S_{n+1} \mid X_1, \dots, X_n] = S_n + E[X_{n+1}] = S_n$. So $S_n$ is a martingale.

**The square, corrected.** For the same walk, $S_{n+1}^2 = S_n^2 + 2S_nX_{n+1} + 1$. The middle term has conditional mean zero, since $S_n$ is known and $X_{n+1}$ has mean zero. So $S_n^2$ grows by one per step on average, and $S_n^2 - n$ is a martingale.

**The biased walk.** Let the steps be $+1$ with probability $p$ and $-1$ with probability $q = 1-p$, with $0 < p < 1$, and put $\rho = q/p$. Then

$$
E[\rho^{S_{n+1}} \mid X_1, \dots, X_n] = \rho^{S_n}\left(p\cdot\frac qp + q\cdot\frac pq\right) = \rho^{S_n}(q + p) = \rho^{S_n}
$$

so $\rho^{S_n}$ is a martingale although $S_n$ is not.

## Betting systems

Let $M_n$ be a martingale, and let a player stake $H_n$ on the $n$-th change, winning $H_n(M_n - M_{n-1})$. The stake may use everything seen before the bet, $X_1, \dots, X_{n-1}$, but not its outcome. Assume each $H_n$ is bounded. The fortune is

$$
W_n = W_0 + \sum_{k=1}^{n} H_k\,(M_k - M_{k-1})
$$

Given the first $n$ outcomes, $H_{n+1}$ is a known number and may be taken out of the expectation:

$$
E[W_{n+1} - W_n \mid X_1, \dots, X_n] = H_{n+1}\,\bigl(E[M_{n+1} \mid X_1, \dots, X_n] - M_n\bigr) = 0
$$

The fortune is a martingale too, whatever the system, and after any fixed number of rounds its mean is $W_0$.

## Stopping times

Perhaps the trick is to leave at a good moment. A stopping time $T$ is a random time such that, for each $n$, whether $T \le n$ can be decided from $X_1, \dots, X_n$. "Leave when the fortune first reaches 10" is one. "Leave at the highest point of the evening" is not, because it needs the future.

Stopping is a special betting system: stake $1$ while $T$ has not yet come and $0$ afterwards. The stake for round $n$ depends on whether $T \le n-1$, which is known before the round. So the stopped sequence $M_{\min(T,n)}$ is a martingale, and

$$
E[M_{\min(T,n)}] = M_0 \quad\text{for every } n
$$

To conclude $E[M_T] = M_0$ one must let $n \to \infty$, which needs a condition. The optional stopping theorem says that $E[M_T] = M_0$ holds in particular if $T$ is bounded by a constant, or if $T$ is finite with probability one and the values $M_{\min(T,n)}$ all lie within a fixed bound $K$. The first case is immediate: take $n$ at least as large as the bound. In the second, let $n$ grow. The variables $M_T$ and $M_{\min(T,n)}$ differ only when $T > n$, and then by at most $2K$, so their means differ by at most $2K\,P(T > n)$, which tends to zero.

## Worked example: doubling the stake

Toss a fair coin, stake 1 on heads, and double the stake after each loss until the first win. A win in round $k$ returns $2^{k-1}$ against earlier losses $1 + 2 + \dots + 2^{k-2} = 2^{k-1} - 1$, a net gain of exactly $1$. A win comes sooner or later with probability one. The gain is then $1$ although the game is fair, so $E[M_T] = 1 \ne 0 = M_0$.

The theorem is not contradicted, since neither condition holds: the number of rounds has no bound, and the loss before the win has none either. Give the player a bankroll of $7$, enough for three stakes $1, 2, 4$, and a condition returns. The player gains $1$ unless all three tosses are lost:

$$
E[\text{gain}] = \tfrac78\cdot 1 + \tfrac18\cdot(-7) = 0
$$

With enough money for $m$ stakes the player wins $1$ with probability $1 - 2^{-m}$ and loses $2^m - 1$ with probability $2^{-m}$. The mean is still zero. The system has changed the shape of the risk, many small gains against a rare large loss, not its average.

![The doubling system with a bankroll of 7 on a fair coin. Each win ends the game with a net gain of 1; three losses in a row end it with a loss of 7. The mean of the stopped fortune is zero after one, two and three rounds.](../../../figures/probability-and-statistics/stochastic-processes/doubling-system-tree.svg)

## Gambler's ruin in a few lines

Start a symmetric walk at $i$ and stop at the first time $T$ it hits $0$ or $N$. The time $T$ is finite with probability one: from any interior point, $N$ steps to the right in a row would end the game, so each block of $N$ steps ends it with probability at least $2^{-N}$. The walk stays between $0$ and $N$, so the theorem applies. If $h$ is the probability of ending at $N$, then $i = E[S_T] = hN$, and $h = i/N$.

For the duration use $S_n^2 - n$. This one is not bounded, but the stopped identity $E[S_{\min(T,n)}^2] - E[\min(T,n)] = i^2$ holds for every $n$. As $n$ grows the first term tends to $E[S_T^2] = hN^2 = iN$, because it is bounded, and the second increases to $E[T]$. Therefore $E[T] = iN - i^2 = i(N-i)$. From $3$ with target $10$ this is $21$ rounds.

For a biased walk with $0 < p < 1$ and $p \ne \tfrac12$, the same argument applies to the bounded martingale $\rho^{S_{\min(T,n)}}$. It gives $\rho^i = h\rho^N + (1-h)$, and

$$
h = \frac{1-\rho^i}{1-\rho^N}
$$

These agree with the results found from difference equations. The limiting case $\rho \to 1$ returns $i/N$, since $(1-\rho^i)/(1-\rho^N) = (1 + \dots + \rho^{i-1})/(1 + \dots + \rho^{N-1})$.

## Common mistakes

A martingale need not have independent changes. In the doubling system the size of the next change depends on earlier losses, while its conditional mean stays at zero. Nor is a martingale a Markov chain by definition: the condition constrains the mean of the next value, not its whole distribution.

Using $E[M_T] = M_0$ without checking a condition is the classic error. The symmetric walk from $0$, stopped when it first reaches $1$, stops with probability one and has $S_T = 1$, not mean zero. Its time is unbounded and so are its possible losses on the way.

Nor are casino games fair. They are normally unfavourable to the player, so with non-negative stakes the fortune is a supermartingale, and under the same conditions the expected final fortune is at most the initial one.

## Connections

Martingales extend the idea of the random walk to dependent changes. Many processes can be turned into one by subtracting their predictable growth, as $S_n^2 - n$ shows. They lead to concentration bounds for dependent sums with bounded changes, to convergence theorems, and in finance to the pricing of options, where discounted prices are martingales under a suitably chosen probability.
