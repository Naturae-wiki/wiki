---
id: probability-and-statistics/statistics/bayesian-inference
title: Bayesian inference
summary: Learning a parameter by turning a prior distribution into a posterior, with conjugate priors, credible intervals and predictions.
prerequisites: [probability-and-statistics/probability/bayes-theorem, probability-and-statistics/probability/exponential-and-gamma-distributions, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [statistics, bayesian-inference, estimation]
aliases: [inferenza bayesiana, statistica bayesiana]
references:
  - title: "Dive into Deep Learning: Probability and Statistics"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_preliminaries/probability.md
    license: CC-BY-SA-4.0
    note: Checked the terms prior, likelihood, evidence and posterior, and normalising over the hypotheses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A coin lands heads 7 times in 10 tosses. What do we now know about its probability of heads? Bayesian inference answers with a whole distribution instead of one number. Before the data, a prior distribution says how plausible each value of the unknown is. Each value also predicts the data more or less well. Multiplying the two and rescaling gives the posterior distribution, which says how plausible each value is afterwards. The unknown is treated as random not because the coin's probability fluctuates, but because our knowledge of it is incomplete.

## From prior to posterior

Let $\theta$ be the unknown parameter with prior density $p(\theta)$, and let $p(x \mid \theta)$ be the probability of the observed data $x$ if the parameter is $\theta$. Read as a function of $\theta$ with $x$ fixed, this is the likelihood. [Bayes' theorem](../probability/bayes-theorem.md) for a continuous parameter reads

$$
p(\theta \mid x) = \frac{p(x \mid \theta)\,p(\theta)}{p(x)}, \qquad p(x) = \int p(x \mid \theta)\,p(\theta)\,\dd\theta
$$

The denominator, called the evidence, does not contain $\theta$. It is the constant that makes the posterior integrate to one, so one may work with $p(\theta \mid x) \propto p(x \mid \theta)\,p(\theta)$ and restore the constant at the end.

The likelihood itself is not a density in $\theta$: its integral over $\theta$ need not be one. Multiplying it by any factor free of $\theta$ leaves the posterior unchanged.

Learning can be done in stages. If $x_1$ and $x_2$ are independent given $\theta$, then $p(\theta \mid x_1, x_2) \propto p(x_2 \mid \theta)\,[p(x_1 \mid \theta)\,p(\theta)]$. The bracket is proportional to the posterior after $x_1$, which therefore serves as the prior for $x_2$. The order in which the data arrive makes no difference.

## An unknown probability and the beta prior

Let $\theta$ be a success probability and let $k$ successes be seen in $n$ independent trials. The [binomial](../probability/binomial-and-poisson-distributions.md) likelihood is proportional to $\theta^k (1-\theta)^{n-k}$. A convenient prior has the same shape. The beta distribution with parameters $a, b > 0$ has density on $0 < \theta < 1$

$$
p(\theta) = \frac{\Gamma(a+b)}{\Gamma(a)\,\Gamma(b)}\,\theta^{a-1}(1-\theta)^{b-1}
$$

Here $\Gamma$ is the gamma function, with $\Gamma(m) = (m-1)!$ for positive integers $m$ and $\Gamma(z+1) = z\,\Gamma(z)$. Its mean follows from the normalising constant, since multiplying by $\theta$ just raises $a$ by one:

$$
E[\theta] = \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)} \cdot \frac{\Gamma(a+1)\Gamma(b)}{\Gamma(a+b+1)} = \frac{a}{a+b}
$$

Multiplying prior and likelihood adds the exponents:

$$
p(\theta \mid k) \propto \theta^{a+k-1}(1-\theta)^{b+n-k-1}
$$

This is again a beta density, with parameters $a + k$ and $b + n - k$. A family of priors that a given likelihood sends back into itself is called conjugate. The update is then arithmetic: add the successes to $a$ and the failures to $b$. The numbers $a$ and $b$ behave like successes and failures seen before the experiment.

The posterior mean can be written as a compromise:

$$
\frac{a+k}{a+b+n} = \frac{a+b}{a+b+n}\cdot\frac{a}{a+b} + \frac{n}{a+b+n}\cdot\frac{k}{n}
$$

It is a weighted average of the prior mean and the observed frequency. As $n$ grows with $a$ and $b$ fixed, the weight of the prior goes to zero.

## Worked example: seven heads in ten

Choose the prior $\text{Beta}(2,2)$, which has mean $1/2$ and mildly favours balanced coins. After 7 heads and 3 tails the posterior is $\text{Beta}(9,5)$. Its mean is $9/14 \approx 0.643$, between the prior mean $0.5$ and the observed $0.7$. The weights are $4/14$ and $10/14$.

A 95% credible interval is an interval that holds 95% of the posterior probability. The equal-tailed choice leaves 2.5% on each side. The code finds it by adding up the density on a fine grid, a method that works for any prior in one dimension, conjugate or not.

```python
def posterior(a, b, k, n, m=100_000):
    grid = [(i + 0.5) / m for i in range(m)]
    w = [t**(a + k - 1) * (1 - t)**(b + n - k - 1) for t in grid]
    total = sum(w)
    return grid, [v / total for v in w]

def quantile(grid, w, q):
    acc = 0
    for t, v in zip(grid, w):
        acc += v
        if acc >= q:
            return t

for k, n in [(7, 10), (70, 100)]:
    grid, w = posterior(2, 2, k, n)
    mean = sum(t * v for t, v in zip(grid, w))
    above = sum(v for t, v in zip(grid, w) if t > 0.5)
    print(k, n, round(mean, 3), round(quantile(grid, w, 0.025), 3),
          round(quantile(grid, w, 0.975), 3), round(above, 3))
```

```output
7 10 0.643 0.386 0.861 0.867
70 100 0.692 0.601 0.777 1.0
```

With 10 tosses the interval runs from about $0.39$ to $0.86$, and the posterior probability that heads is favoured is $0.87$: suggestive, far from settled. With 70 heads in 100 the observed frequency is the same, while the interval is a little over a third as wide, and the last figure, rounded to three decimals, has reached one.

![Prior and posterior densities for the probability of heads. The broad prior Beta(2, 2) is centred at one half; after 7 heads in 10 tosses the posterior Beta(9, 5) has moved right and narrowed; after 70 heads in 100 the posterior Beta(72, 32) is much narrower and sits close to the observed 0.7.](../../../figures/probability-and-statistics/statistics/beta-prior-to-posterior.svg)

**Prediction.** The chance that the next toss is heads averages $\theta$ over the posterior, which gives the posterior mean, $9/14$. With the uniform prior $\text{Beta}(1,1)$ the same argument gives $(k+1)/(n+2)$, Laplace's rule of succession. After three heads in three tosses it predicts $4/5$, not the certainty that the raw frequency $3/3$ suggests.

## An unknown rate and the gamma prior

The same idea works for counts. Let $x_1, \dots, x_n$ be independent Poisson counts with mean $\lambda$ and give $\lambda$ a [gamma](../probability/exponential-and-gamma-distributions.md) prior with shape $a$ and rate $b$, whose density is proportional to $\lambda^{a-1}e^{-b\lambda}$. The likelihood is proportional to $\lambda^{\sum x_i}e^{-n\lambda}$, so

$$
p(\lambda \mid x) \propto \lambda^{a + \sum x_i - 1}\,e^{-(b+n)\lambda}
$$

The posterior is gamma with shape $a + \sum x_i$ and rate $b + n$. Starting from shape $2$ and rate $1$ and observing the counts $3, 5, 4$, the posterior has shape $14$ and rate $4$, with mean $14/4 = 3.5$. The prior mean was $2$ and the sample mean is $4$; the weights are $1/4$ and $3/4$.

## Credible and confidence intervals

A 95% credible interval says: given this model, this prior and these data, the parameter lies in the interval with probability $0.95$. A 95% confidence interval makes a claim about a procedure: over repeated samples, 95% of the intervals it produces would contain the fixed true value. The two can be numerically close, particularly with much data and a smooth prior, but they answer different questions, and in small samples or near the edge of the parameter's range they can differ noticeably.

## Common mistakes

A prior that gives probability zero to some region keeps it at zero whatever the data say, because the product with the likelihood is still zero. Reserve zero for the truly impossible. A flat prior is also not free of assumptions: a density that is uniform in $\theta$ is not uniform in $\theta^2$ or in the odds $\theta/(1-\theta)$. The prior must not be tuned with the same data that enter the likelihood, or the data are counted twice and the posterior comes out too narrow. And conjugacy is a convenience of calculation, not a reason to believe the prior. A sound habit is to repeat the analysis with another reasonable prior and report whether the conclusion survives.

With many parameters the evidence integral is rarely available in closed form and a grid becomes too large. Markov chain Monte Carlo draws samples from the posterior without needing the constant, which is why the proportional form above is so useful.
