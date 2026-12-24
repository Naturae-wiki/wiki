---
id: probability-and-statistics/probability/geometric-and-negative-binomial-distributions
title: Geometric and negative binomial distributions
summary: How many trials until the first success, or the r-th, and the lack of memory.
prerequisites: [probability-and-statistics/probability/expectation-and-variance]
tags: [probability, distributions, waiting-times]
aliases: [distribuzione geometrica, distribuzione binomiale negativa, distribuzione di Pascal]
references:
  - title: "OpenIntro Statistics, chapter Distributions of random variables"
    author: Diez, Cetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_distributions/TeX/ch_distributions.tex
    license: CC-BY-SA-3.0
    note: Checked both probability formulas, the geometric mean and variance, and the contrast with the binomial.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Throw a die until a six appears. How long will it take? The number of throws is random: it may be 1, and no finite number is certain to be enough. The geometric distribution describes this waiting time. If you go on until the third six, or in general the $r$-th success, the waiting time follows a negative binomial distribution.

The setting is the same as for the [binomial distribution](binomial-and-poisson-distributions.md), a series of independent trials with a constant success probability, but the question is turned round. The binomial fixes the number of trials and counts successes. Here the number of successes is fixed and the trials are counted.

## The geometric distribution

Let the trials be independent, each succeeding with probability $p$, where $0 < p \le 1$, and write $q = 1 - p$. Let $N$ be the number of the trial on which the first success occurs. For $N = n$ the first $n-1$ trials must fail and the $n$-th must succeed, so

$$
P(N = n) = q^{\,n-1}p, \qquad n = 1, 2, 3, \dots
$$

The tail is simpler still. The wait exceeds $n$ exactly when the first $n$ trials all fail:

$$
P(N > n) = q^{\,n}
$$

For $p > 0$ this tends to 0 as $n$ grows, so a success comes eventually with probability 1, and the probabilities above add up to 1.

Successive probabilities have the constant ratio $q$. The most likely value is therefore always $n = 1$, however small $p$ is, which surprises many people. With a die, the single most probable throw for the first six is the first one, with probability $1/6$.

## Mean and variance

Split on the first trial. One trial is always used. With probability $q$ it fails, and then the situation is as at the start, so the remaining wait has the same distribution as $N$. If $m = \mathbb{E}[N]$, then

$$
m = 1 + q\,m \quad\Longrightarrow\quad m = \frac1{1-q} = \frac1p
$$

The step of subtracting $qm$ needs $m$ to be finite. It is, because the series $\sum n\,q^{n-1}p$ converges by the ratio test.

For the second moment, $N$ equals 1 on success and $1 + N'$ on failure, where $N'$ is distributed like $N$. Hence

$$
\mathbb{E}[N^2] = p + q\,\mathbb{E}[(1+N')^2] = 1 + 2q\,m + q\,\mathbb{E}[N^2]
$$

which gives $\mathbb{E}[N^2] = (1 + 2q/p)/p = (1+q)/p^2$, and so

$$
\operatorname{Var}(N) = \frac{1+q}{p^2} - \frac1{p^2} = \frac{q}{p^2}
$$

For the die, $p = 1/6$ gives a mean of 6 throws and a variance of $(5/6)\cdot 36 = 30$, a standard deviation of about 5.5. The spread is nearly as large as the mean, so waits much shorter or longer than 6 are ordinary. The mean is also not the halfway point: $P(N > 3) = (5/6)^3 \approx 0.579$ and $P(N > 4) = (5/6)^4 \approx 0.482$, so the first six is more likely than not to have arrived by throw 4.

## Lack of memory

Suppose $m$ throws have already failed, and let $0 < p < 1$. The chance that the next $n$ will also fail is

$$
P(N > m + n \mid N > m) = \frac{P(N > m+n)}{P(N > m)} = \frac{q^{m+n}}{q^m} = q^n = P(N > n)
$$

The past has dropped out. A player who has thrown twelve times without a six, which happens with probability $(5/6)^{12} \approx 0.112$, still expects 6 more throws, exactly as a newcomer does. No six is ever "due".

Among distributions on $1, 2, 3, \dots$ the geometric ones are the only ones with this property. Write $G(n) = P(N > n)$ and assume $0 < G(1) < 1$. Lack of memory with one further trial says $G(m+1) = G(m)\,G(1)$, and by induction $G(n) = G(1)^n$. This is the geometric tail with $q = G(1)$.

## The negative binomial distribution

Now let $N_r$ be the trial on which the $r$-th success occurs. For $N_r = n$, two things must happen: trial $n$ is a success, and the first $n - 1$ trials contain exactly $r - 1$ successes. They concern different trials, so they are independent and their probabilities multiply:

$$
P(N_r = n) = \binom{n-1}{r-1}\,p^{\,r}\,q^{\,n-r}, \qquad n = r, r+1, \dots
$$

The binomial coefficient has $n-1$ and not $n$ because the last trial has no freedom. For $r = 1$ the formula reduces to the geometric distribution.

Mean and variance need no new sums. After each success the process starts afresh, so $N_r$ is the sum of $r$ independent geometric waits. By the rules in [expectation and variance](expectation-and-variance.md),

$$
\mathbb{E}[N_r] = \frac rp, \qquad \operatorname{Var}(N_r) = \frac{rq}{p^2}
$$

## Worked example: the third six

For $r = 3$ and $p = 1/6$ the mean is 18 throws and the variance is 90, a standard deviation of about 9.5. The shortest possible wait is 3 throws, with probability $1/216$. The probability that the third six arrives exactly on throw 12 is

$$
P(N_3 = 12) = \binom{11}{2}\left(\frac16\right)^3\left(\frac56\right)^9 = \frac{55}{216}\cdot 0.1938 \approx 0.0493
$$

Throw 13 has the same probability. Indeed the ratio $P(N_3 = n+1)/P(N_3 = n) = \frac{n}{n-2}\cdot\frac56$ equals 1 when $5n = 6(n-2)$, that is at $n = 12$. Before that the probabilities rise and afterwards they fall.

![Probability of the throw on which the first six and the third six appear. The first wait is most likely to end at once and its bars shrink by the factor 5/6 each time. The third six has a hump at throws 12 and 13, with its mean at 18 because of the long tail on the right.](../../../figures/probability-and-statistics/probability/waiting-for-sixes.svg)

## A check through the binomial

There is a useful bridge between the two viewpoints. The $r$-th success comes after trial $n$ exactly when the first $n$ trials contain fewer than $r$ successes:

$$
P(N_r > n) = P(\text{at most } r-1 \text{ successes in } n \text{ trials})
$$

For 18 throws, the chance of at least three sixes is one minus the binomial probabilities of 0, 1 and 2 sixes. The code computes the same quantity both ways.

```python
from math import comb

p, q, r, n = 1/6, 5/6, 3, 18
waiting = sum(comb(k-1, r-1) * p**r * q**(k-r) for k in range(r, n+1))
counting = 1 - sum(comb(n, k) * p**k * q**(n-k) for k in range(r))
print(round(waiting, 4), round(counting, 4))
```

```output
0.5973 0.5973
```

So about 60% of the time the third six has arrived by throw 18, the mean. The long right tail pulls the mean above the median.

## Collecting all six faces

How many throws are needed to see every face at least once? When $k$ faces are still missing, the next new face is a geometric wait with success probability $k/6$ and mean $6/k$. Adding the stages gives an expected total of

$$
6\left(\frac16 + \frac15 + \frac14 + \frac13 + \frac12 + 1\right) = 14.7
$$

throws. The last face alone accounts for 6 of them. The total is not negative binomial, because the success probability changes from stage to stage.

## Common mistakes

Some books and software count the failures before the success instead of the trials. The number of failures is $N - 1$ in the geometric case, with mean $q/p$, and $N_r - r$ in general, with mean $rq/p$. The variances are unchanged, but the means and the starting values are not, so check the convention before using a library function.

The formulas also require a constant $p$ and independent trials. Drawing cards without replacement until an ace appears is not geometric: the chance of success rises with each failure, and the wait cannot exceed 49 draws.

## Where this leads

If trials become very frequent and success very rare, with a fixed average number of successes per unit time, the geometric wait turns into the continuous waiting time described in [exponential and gamma distributions](exponential-and-gamma-distributions.md). That law inherits the lack of memory, and the gamma distribution plays the part of the negative binomial.
