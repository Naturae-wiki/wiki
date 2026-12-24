---
id: probability-and-statistics/probability/binomial-and-poisson-distributions
title: Binomial and Poisson distributions
summary: Discrete distributions for counting successes in repeated trials and for rare independent events.
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [probability, discrete-distributions, counting]
aliases: [distribuzione binomiale e di Poisson, distribuzione binomiale, distribuzione di Poisson]
references:
  - title: "Binomial distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Binomial_distribution"
    license: "CC-BY-SA-4.0"
    note: "Bernoulli trials, mean np, variance npq, mode, rules of thumb for the Poisson approximation, de Moivre-Laplace limit."
  - title: "Poisson distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Poisson_distribution"
    license: "CC-BY-SA-4.0"
    note: "Limit of the binomial, mode, normal approximation with continuity correction, history (Poisson 1837, Bortkiewicz 1898)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many measurements are counts: photons arriving at a detector, spins pointing up, nuclei decaying in a second, defective parts in a batch. A count is a [random variable](random-variables.md) that takes the values $0, 1, 2, \dots$, and two distributions cover most counting problems. The **binomial** distribution counts successes in a fixed number of independent tries, each with the same chance. The **Poisson** distribution counts events that happen independently at a steady average rate, when there are very many opportunities and each is very unlikely. The second is a limit of the first, and both become the [Gaussian distribution](gaussian-distribution.md) when the counts are large.

## Binomial distribution

Perform $n$ independent trials (Bernoulli trials), each succeeding with probability $p$ and failing with probability $q = 1-p$. The number of successes $K$ has the binomial distribution $B(n, p)$:

$$
P(K = k) = \binom{n}{k} p^k q^{\,n-k}, \qquad k = 0, 1, \dots, n .
$$

**Where it comes from.** Take one particular sequence with $k$ successes and $n-k$ failures, say $k$ successes followed by $n-k$ failures. By independence its probability is the product $p^k q^{n-k}$, and every other arrangement of the same numbers has the same probability. The number of arrangements is the number of ways of choosing which $k$ of the $n$ trials succeed, the binomial coefficient $\binom{n}{k} = n!/(k!\,(n-k)!)$. Adding the probabilities of these disjoint sequences gives the formula. The probabilities sum to one because, by the binomial theorem, $\sum_k \binom{n}{k}p^k q^{n-k} = (p+q)^n = 1$, which is where the name comes from.

**Mean and variance.** Write $K = I_1 + \dots + I_n$, where $I_j$ is $1$ if trial $j$ succeeds and $0$ otherwise. Each indicator has $\mathbb{E}[I_j] = p$ and $\mathbb{E}[I_j^2] = p$, so $\operatorname{Var}(I_j) = p - p^2 = pq$. Expectations always add, and variances add for independent variables, so

$$
\mathbb{E}[K] = np, \qquad \operatorname{Var}(K) = npq .
$$

The most probable value (the mode) is usually $\lfloor (n+1)p \rfloor$, the integer part of $(n+1)p$; when $(n+1)p$ is itself an integer, both it and the integer below are modes.

**Examples.** For $n = 10$ fair coin tosses ($p = 1/2$) the probability of exactly three heads is $\binom{10}{3}/2^{10} = 120/1024 \approx 0.117$; the mean is $5$ and the variance $2.5$. For a batch of $n = 50$ components, each failing independently with probability $p = 0.02$, the probability of three or more failures is $1 - P(0) - P(1) - P(2) \approx 0.078$.

## Poisson distribution

Now let $n \to \infty$ and $p \to 0$ with the product $\lambda = np$ held fixed: many opportunities, each very unlikely, with a fixed expected number of events. Put $p = \lambda/n$ in the binomial formula and group the factors:

$$
P(K = k) = \frac{n(n-1)\cdots(n-k+1)}{n^k}\;\frac{\lambda^k}{k!}\;\left(1 - \frac{\lambda}{n}\right)^{n}\left(1 - \frac{\lambda}{n}\right)^{-k} .
$$

For fixed $k$, as $n \to \infty$ the first fraction is a product of $k$ factors each tending to $1$, the last factor tends to $1$, and $(1 - \lambda/n)^n \to e^{-\lambda}$. What survives is the Poisson distribution

$$
P(K = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \dots
$$

The parameter $\lambda > 0$ is a pure number, the expected count. If events occur at a rate $r$ per unit time, then $\lambda = r\,t$ for a window of duration $t$.

**Checks from the formula itself.** The probabilities sum to one because $\sum_k \lambda^k/k! = e^{\lambda}$. The mean is

$$
\mathbb{E}[K] = \sum_{k \ge 1} k\,\frac{\lambda^k e^{-\lambda}}{k!} = \lambda \sum_{k \ge 1} \frac{\lambda^{k-1} e^{-\lambda}}{(k-1)!} = \lambda ,
$$

and the same shift applied twice gives $\mathbb{E}[K(K-1)] = \lambda^2$, so $\operatorname{Var}(K) = \lambda^2 + \lambda - \lambda^2 = \lambda$. This agrees with the binomial $npq = \lambda(1 - \lambda/n) \to \lambda$. The mode is $\lfloor \lambda \rfloor$; for whole-number $\lambda$, both $\lambda$ and $\lambda - 1$ are modes.

Because mean and variance are equal, the typical fluctuation of a count is $\sqrt{\lambda}$ and the relative fluctuation is $1/\sqrt{\lambda}$. A count of $10^4$ events is known to about $1\%$; a count of $100$, to about $10\%$.

**Sums.** If $K_1$ and $K_2$ are independent Poisson counts with means $\lambda_1$ and $\lambda_2$, then $K_1 + K_2$ is Poisson with mean $\lambda_1 + \lambda_2$. The generating function shows it in one line: $\mathbb{E}[s^K] = e^{\lambda(s-1)}$ for a Poisson count, and the product of two such functions is of the same form. Physically, counting in two adjacent time windows is the same as counting in their union.

Siméon Denis Poisson published the distribution in 1837, in a treatise on the probability of judgements in criminal and civil cases. Its most famous early test was Ladislaus Bortkiewicz's study of 1898, showing that the numbers of Prussian soldiers killed by horse kicks were well described by it.

## From binomial to Poisson, in a picture

The figure keeps $np = 2$ and increases $n$. With $n = 5$ the binomial still differs visibly from the Poisson bars (it gives $0.346$ for $k = 2$ against $0.271$); with $n = 20$ the points are already close, and with $n = 1000$ they agree to three decimal places.

![Poisson probabilities for mean 2 drawn as grey bars for counts 0 to 8, with binomial probabilities for n = 5, p = 0.4 as circles on dashed stems and for n = 20, p = 0.1 as squares on solid stems; the n = 20 points lie close to the bars](../../../figures/probability-and-statistics/probability/binomial-to-poisson.svg)

A common rule of thumb is that the Poisson law is a good approximation to the binomial when $n \ge 20$ and $p \le 0.05$. In the batch example above ($n = 50$, $p = 0.02$, so $\lambda = 1$) it gives $P(K \ge 3) = 1 - e^{-1}(1 + 1 + \tfrac12) \approx 0.080$, against the exact $0.078$.

## Worked example: decay counting

A source produces on average $\lambda = 2$ counts in a one-second window, with decays independent. The probability of seeing no count is $P(0) = e^{-2} \approx 0.135$, the probability of at least one is $1 - e^{-2} \approx 0.865$, and the probability of five or more is $0.053$: not rare enough to signal that anything is wrong.

Check against the binomial law: divide the second into $n = 1000$ slots with $p = 0.002$ each, so $np = 2$. Then $P(0) = 0.998^{1000} \approx 0.1351$, matching $e^{-2} = 0.1353$ to three digits, and the agreement improves as $n$ grows.

Now a rate measurement. A detector records $N = 400$ counts in $t = 100\unit{s}$. The best estimate of the rate is $r = N/t = 4.00\unit{s^{-1}}$. The uncertainty belongs to the count, $\sqrt{400} = 20$, and is carried over by dividing by the same $t$: $r = (4.00 \pm 0.20)\unit{s^{-1}}$, a $5\%$ uncertainty. Counting four times longer would halve it.

**Dimensional check.** $\lambda = r t$ is a rate times a time and is dimensionless, as it must be to appear in $\lambda^k$ and $e^{-\lambda}$. A rate in $\mathrm{s^{-1}}$ can never be put directly into the Poisson formula.

## Large counts and the Gaussian limit

When $\lambda$ is large, the Poisson probabilities form a bell centred on $\lambda$ with width $\sqrt{\lambda}$, approaching the Gaussian $N(\lambda, \lambda)$; likewise $B(n,p)$ approaches $N(np, npq)$ for fixed $p$ and large $n$ (the de Moivre–Laplace theorem, an early case of the [central limit theorem](central-limit-theorem.md)). Because the count is an integer, the approximation is better with a continuity correction, replacing $P(K \ge 120)$ by $P(X > 119.5)$. For $\lambda = 100$, the exact $P(K \ge 120) = 0.0282$ and the corrected Gaussian gives $0.0256$; the residual difference comes from the slight right skew that the Poisson law keeps at moderate $\lambda$.

## Common mistakes

- **Changing conditions.** The binomial law needs a fixed number of trials, independence and the same $p$ every time. Drawing without replacement from a small population breaks independence (the hypergeometric distribution applies instead).
- **Using Poisson when $p$ is not small.** For $n = 10$, $p = 1/2$ the binomial gives $P(5) = 0.246$; the Poisson formula with $\lambda = 5$ gives $0.175$.
- **Clustered events.** The Poisson law assumes events do not trigger one another. Aftershocks following an earthquake, or a detector that is blind for a short dead time after each hit, violate it.
- **Taking $\sqrt{\cdot}$ of the wrong thing.** The $\sqrt{N}$ rule applies to the raw count, not to a rate or to a background-subtracted difference, whose variances must be propagated.

## Connections

Photon counting, radioactive decay and shot noise in currents are Poisson processes, the simplest of the *[stochastic processes](../stochastic-processes/stochastic-processes.md)*; the waiting time between events in such a process is exponential. The binomial law counts spins up in a paramagnet of $n$ independent spins, the starting point for its entropy in statistical mechanics. In data analysis, Pearson's test compares observed counts with expected ones through the *[chi-squared distribution](../statistics/chi-squared-and-student-t-distributions.md)*, and for large counts both distributions hand over to the *[Gaussian](gaussian-distribution.md)*.
