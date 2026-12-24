---
id: probability-and-statistics/probability/exponential-and-gamma-distributions
title: Exponential and gamma distributions
summary: Waiting times between random events, their lack of memory and the sum of several waits.
prerequisites: [probability-and-statistics/probability/expectation-and-variance]
tags: [probability, distributions, waiting-times]
aliases: [distribuzione esponenziale, distribuzione gamma, distribuzione di Erlang]
references:
  - title: "Exponential distribution"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Exponential_distribution
    license: CC-BY-SA-4.0
    note: Checked density, CDF, mean, variance, median, lack of memory, the minimum of several waits and the gamma law of sums.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Calls reach a help desk, atoms in a sample decay, cars pass a quiet corner. If such events occur at a steady average rate and each stretch of time is unaffected by what happened in the others, the wait until the next event follows the exponential distribution. The wait until the third or the tenth event follows a gamma distribution. Both are continuous counterparts of counting trials until a success, with time flowing smoothly instead of in steps.

## The exponential distribution

Let events occur at rate $\lambda > 0$, measured in events per unit time. Divide an interval of length $t$ into $n$ short slots, and suppose that in each slot, independently, an event occurs with probability $\lambda t/n$. No event occurs in the whole interval with probability $(1 - \lambda t/n)^n$, which tends to $e^{-\lambda t}$ as $n \to \infty$. If $T$ is the wait until the first event, then

$$
P(T > t) = e^{-\lambda t}, \qquad f(t) = \lambda e^{-\lambda t}, \qquad t \ge 0
$$

The density comes from differentiating $F(t) = 1 - e^{-\lambda t}$. This says that $T$ is exponential with rate $\lambda$. In this model the number of events in a fixed interval has a [Poisson distribution](binomial-and-poisson-distributions.md) with mean $\lambda t$, and $e^{-\lambda t}$ is its probability of zero events.

The rate has units of one over time, so $\lambda t$ is a pure number, as an exponent must be. The density has the units of $\lambda$ and may exceed 1.

## Mean, variance and median

Integrating by parts,

$$
\mathbb{E}[T] = \int_0^\infty t\,\lambda e^{-\lambda t}\,\dd t = \Big[-t e^{-\lambda t}\Big]_0^\infty + \int_0^\infty e^{-\lambda t}\,\dd t = \frac1\lambda
$$

A second integration by parts gives $\mathbb{E}[T^2] = 2\int_0^\infty t e^{-\lambda t}\,\dd t = 2/\lambda^2$, so

$$
\operatorname{Var}(T) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac1{\lambda^2}
$$

The standard deviation equals the mean. The median solves $e^{-\lambda t} = 1/2$ and is $\ln 2/\lambda \approx 0.693/\lambda$. It lies below the mean, because a few long waits pull the average up. For radioactive decay, the median lifetime is the half-life. The chance that a wait exceeds the mean is $e^{-1} \approx 0.368$ for every rate.

## Lack of memory

If nothing has happened up to time $s$, the probability of waiting at least another $t$ is

$$
P(T > s + t \mid T > s) = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(T > t)
$$

The elapsed time $s$ has cancelled. A component with an exponential lifetime does not age: as long as it works, it is as good as new.

No other continuous distribution on $t \ge 0$ behaves like this. Let $G(t) = P(T > t)$. Lack of memory means $G(s+t) = G(s)\,G(t)$. Applying this repeatedly gives $G(m/n) = G(1)^{m/n}$ for positive integers $m, n$. Since $G$ never increases, its values between fractions are squeezed, so $G(t) = G(1)^t$ for every $t > 0$. The value $G(1)$ must lie strictly between 0 and 1: if it were 1, the event would never come, and if it were 0, then $G(1/n) = 0$ for every $n$ and the wait would be zero. Setting $\lambda = -\ln G(1)$ gives the exponential law.

## The first of several

Let $T_1$ and $T_2$ be independent exponential waits with rates $\lambda_1$ and $\lambda_2$. The earlier of the two exceeds $t$ only if both do, so

$$
P(\min(T_1, T_2) > t) = e^{-\lambda_1 t}\,e^{-\lambda_2 t} = e^{-(\lambda_1 + \lambda_2)t}
$$

The minimum is again exponential, and the rates add. The probability that the first one wins is found by integrating over the moment at which it arrives:

$$
P(T_1 < T_2) = \int_0^\infty \lambda_1 e^{-\lambda_1 t}\,e^{-\lambda_2 t}\,\dd t = \frac{\lambda_1}{\lambda_1 + \lambda_2}
$$

The same argument works for any number of waits. Twenty independent components with exponential lifetimes, each with a mean of 10 years, therefore have a mean time to the first failure of $10/20$ years, that is six months.

## Sums of waits: the gamma distribution

Let $S_k = T_1 + \dots + T_k$ be the sum of $k$ independent waits with the same rate $\lambda$, that is, the time of the $k$-th event. Its density is

$$
f_k(t) = \frac{\lambda^k\,t^{k-1}}{(k-1)!}\,e^{-\lambda t}, \qquad t \ge 0
$$

The proof is by induction. For $k = 1$ this is the exponential density. For the step, the sum reaches $t$ when $S_k = u$ for some $u$ between 0 and $t$ and the next wait is $t - u$. Adding over $u$,

$$
f_{k+1}(t) = \int_0^t \frac{\lambda^k u^{k-1}}{(k-1)!}e^{-\lambda u}\,\lambda e^{-\lambda (t-u)}\,\dd u = \frac{\lambda^{k+1}e^{-\lambda t}}{(k-1)!}\int_0^t u^{k-1}\,\dd u = \frac{\lambda^{k+1}t^k}{k!}e^{-\lambda t}
$$

which is the formula with $k+1$ in place of $k$. The two exponentials combined into a factor without $u$, and that is why the result is so simple.

Means and variances of independent waits add, so $\mathbb{E}[S_k] = k/\lambda$ and $\operatorname{Var}(S_k) = k/\lambda^2$. The relative spread, standard deviation over mean, is $1/\sqrt k$: long sequences of waits are proportionally more regular than single ones.

Replacing $(k-1)!$ by the gamma function $\Gamma(\alpha) = \int_0^\infty x^{\alpha-1}e^{-x}\,\dd x$, which equals $(\alpha-1)!$ at positive integers, extends the family to any real shape $\alpha > 0$. The mean is still $\alpha/\lambda$ and the variance $\alpha/\lambda^2$, because integration by parts gives $\Gamma(\alpha+1) = \alpha\,\Gamma(\alpha)$. For integer shape the name Erlang distribution is also used.

## Worked example: a help desk

Calls arrive at a rate of 3 per hour (an invented figure), so the mean gap is 20 minutes. The probability of more than half an hour of silence is

$$
P(T > 0.5\ \text{h}) = e^{-3 \cdot 0.5} = e^{-1.5} \approx 0.223
$$

and the median gap is $60 \ln 2/3 \approx 13.9$ minutes.

The third call has an expected time of one hour, with standard deviation $\sqrt3/3$ hours, about 35 minutes. When is it later than one hour? Exactly when at most two calls arrive in the first hour, and that count is Poisson with mean 3:

$$
P(S_3 > 1\ \text{h}) = e^{-3}\left(1 + 3 + \frac{3^2}{2}\right) = 8.5\,e^{-3} \approx 0.423
$$

This link between waiting and counting holds for every integer $k$, and it avoids integrating the gamma density.

![Densities of the time until the first, second, third and sixth call at a rate of 3 calls per hour. The first is exponential and starts at its highest point. Later calls have humps that move right and flatten; the shaded area to the right of one hour under the curve for the third call is 0.423.](../../../figures/probability-and-statistics/probability/gamma-waits.svg)

## Common mistakes and limits

Books and software disagree on the parameter: some use the rate $\lambda$, others the scale $\theta = 1/\lambda$, which is the mean wait. Python's `random.expovariate` takes the rate, while `random.gammavariate` takes the shape and the scale.

The most likely value is not the mean. The exponential density is highest at $t = 0$, so short gaps are the most common, and random events look clustered even though nothing attracts them to each other.

The model fails when the rate changes or the past matters. People and machines wear out, so their remaining life shortens with age. A gamma wait with $k \ge 2$ does have memory: once two of three calls have come, the remaining wait is shorter on average. Adding waits with different rates does not give a gamma distribution either, and the sum rule needs independence.

## Where this leads

The discrete version of this page is [geometric and negative binomial distributions](geometric-and-negative-binomial-distributions.md). As $k$ grows, $S_k$ is a sum of many independent terms and approaches a Gaussian, as the [central limit theorem](central-limit-theorem.md) states. The [chi-squared distribution](../statistics/chi-squared-and-student-t-distributions.md) with $\nu$ degrees of freedom is a gamma distribution with shape $\nu/2$ and rate $1/2$. Queueing theory and the simplest models of reliability start from exponential waits because their lack of memory keeps the calculations short.
