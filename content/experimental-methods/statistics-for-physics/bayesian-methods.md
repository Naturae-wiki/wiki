---
id: experimental-methods/statistics-for-physics/bayesian-methods
title: Bayesian methods
summary: Inference that updates prior beliefs with data via Bayes' theorem to obtain posterior distributions.
prerequisites: [experimental-methods/statistics-for-physics/maximum-likelihood-estimation]
tags: [statistics, data-analysis, bayesian-inference, probability, uncertainty]
aliases: [metodi bayesiani, inferenza bayesiana]
references:
  - title: Bayesian inference
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bayesian_inference
    license: CC-BY-SA-4.0
    note: Checked the names and roles of prior, likelihood, evidence and posterior, sequential updating, the large-sample Gaussian limit, and the history (Bayes, Laplace, Monte Carlo methods).
  - title: Credible interval
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Credible_interval
    license: CC-BY-SA-4.0
    note: Checked equal-tailed and highest density intervals, the contrast with confidence intervals, and the special cases of location and scale parameters where the two agree.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A laboratory measured the background rate of a detector last year. Today you count for six hours and get a slightly different answer. What should you now believe about the rate? You should not throw away last year's work, nor ignore today's. Bayesian methods give a rule for combining the two: start from a probability distribution that expresses what is known before the data, multiply it by the likelihood of the data, and normalize. The result is a new probability distribution for the parameter, which expresses what is known afterwards.

This uses the word "probability" in a wider sense than the frequency of an outcome in repeated trials. The rate has one true value, and nothing about it is random. The distribution describes our *knowledge* of it: narrow if we know the rate well, broad if we do not. Once this is accepted, one theorem does all the work.

## Bayes' theorem for a parameter

Let $\theta$ be a parameter and $D$ the data. The joint probability of both can be factored in two ways, by the definition of conditional probability:

$$
p(\theta, D) = p(\theta\mid D)\,p(D) = p(D\mid\theta)\,p(\theta).
$$

Dividing by $p(D)$, which must not be zero, gives **Bayes' theorem**:

$$
p(\theta\mid D) = \frac{p(D\mid\theta)\,p(\theta)}{p(D)},\qquad p(D) = \int p(D\mid\theta)\,p(\theta)\,\dd\theta .
$$

Each factor has a name.

- $p(\theta)$ is the **prior**, the density of $\theta$ before the data are considered.
- $p(D\mid\theta)$, read as a function of $\theta$, is the likelihood $L(\theta)$ of [maximum likelihood estimation](maximum-likelihood-estimation.md).
- $p(\theta\mid D)$ is the **posterior**, the density of $\theta$ given the data.
- $p(D)$ is the **evidence**. It does not depend on $\theta$ and makes the posterior integrate to one.

In short, posterior $\propto$ likelihood $\times$ prior. The densities $p(\theta)$ and $p(\theta\mid D)$ have the units of $1/\theta$, so that $p\,\dd\theta$ is a pure number; the likelihood and the evidence share the same units, which cancel in the ratio.

**Updating step by step.** Suppose independent data $D_1$ and $D_2$ arrive one after the other. Independence means $p(D_1,D_2\mid\theta) = p(D_1\mid\theta)\,p(D_2\mid\theta)$, hence

$$
p(\theta\mid D_1,D_2)\propto p(D_2\mid\theta)\left[p(D_1\mid\theta)\,p(\theta)\right]\propto p(D_2\mid\theta)\,p(\theta\mid D_1).
$$

The posterior of the first experiment is the prior of the second. The order does not matter, and analysing everything at once gives the same answer.

**A case with two hypotheses.** The rule works for discrete alternatives too. In a beam, $1\,\%$ of the particles are kaons. A detector flags $95\,\%$ of the kaons and, by mistake, $2\,\%$ of the others. The probability that a flagged particle is a kaon is

$$
\frac{0.95\times0.01}{0.95\times0.01+0.02\times0.99} = 0.32 .
$$

Two flagged particles out of three are not kaons, although the detector is right at least $95\,\%$ of the time for each type. Kaons are rare, and the prior keeps track of that.

## Reading the posterior

The posterior is the full answer. It is often summarized by its mean and standard deviation, or by its highest point. A **credible interval** at level $95\,\%$ is a range that contains $95\,\%$ of the posterior probability:

$$
\int_{\theta_1}^{\theta_2}p(\theta\mid D)\,\dd\theta = 0.95 .
$$

One can leave $2.5\,\%$ on each side (the equal-tailed interval) or choose the shortest such range (the highest density interval). For a credible interval the sentence "the parameter lies between $\theta_1$ and $\theta_2$ with probability $95\,\%$" is correct, given the prior and the model. For a *confidence interval* it is not: there the $95\,\%$ is the success rate of the procedure in repeated experiments.

## Combining two Gaussian measurements

Let the prior be [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) with mean $\mu_0$ and standard deviation $\sigma_0$, and let one measurement give $x$ with Gaussian error $\sigma$. The exponent of the posterior is

$$
-\frac{(\theta-\mu_0)^2}{2\sigma_0^2}-\frac{(x-\theta)^2}{2\sigma^2}
= -\frac12\left(\frac1{\sigma_0^2}+\frac1{\sigma^2}\right)\theta^2+\left(\frac{\mu_0}{\sigma_0^2}+\frac{x}{\sigma^2}\right)\theta+\text{constant}.
$$

A Gaussian with mean $\mu_1$ and standard deviation $\sigma_1$ has exponent $-\theta^2/(2\sigma_1^2)+\mu_1\theta/\sigma_1^2+\text{constant}$. Comparing the coefficients of $\theta^2$ and of $\theta$,

$$
\frac1{\sigma_1^2} = \frac1{\sigma_0^2}+\frac1{\sigma^2},\qquad
\mu_1 = \sigma_1^2\left(\frac{\mu_0}{\sigma_0^2}+\frac{x}{\sigma^2}\right).
$$

The inverse variances add, and the mean is the average weighted by them. If a certificate gives a resistance as $880\pm10\unit{\Omega}$ and you measure $868\pm5\unit{\Omega}$, the posterior is $870.4\pm4.5\unit{\Omega}$: close to the more precise value, and better known than either.

## Worked example: a counting rate

For counts, a convenient prior for a rate $r>0$ is the gamma density

$$
p(r) = \frac{\beta^{\alpha}}{\Gamma(\alpha)}\,r^{\alpha-1}e^{-\beta r},\qquad \text{mean }\frac{\alpha}{\beta},\qquad\text{standard deviation }\frac{\sqrt\alpha}{\beta},
$$

where $\alpha$ is a pure number and $\beta$ a time. Suppose $n$ counts are seen in a time $t$. They follow the [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $rt$, so $L(r) = (rt)^ne^{-rt}/n!$. Multiply and keep only the factors that contain $r$:

$$
p(r\mid n)\propto r^{n}e^{-rt}\,r^{\alpha-1}e^{-\beta r} = r^{(\alpha+n)-1}e^{-(\beta+t)r}.
$$

This is again a gamma density, with $\alpha\to\alpha+n$ and $\beta\to\beta+t$. The prior behaves like an earlier run that had recorded about $\alpha$ counts in a time $\beta$.

Last year's result, $2.0\pm1.0$ counts per hour, corresponds to $\alpha = 4$, $\beta = 2\unit{h}$. Today gives $n = 18$ counts in $t = 6\unit{h}$. The posterior has $\alpha = 22$ and $\beta = 8\unit{h}$:

$$
r = \frac{22}{8}\pm\frac{\sqrt{22}}{8} = 2.75\pm0.59\ \text{per hour}.
$$

![Prior (dashed), likelihood scaled to unit area (dotted) and posterior (solid) for the counting rate of the example. The posterior lies between the other two, closer to the likelihood because today's run carries more information, and it is narrower than both. The shaded region holds 95 % of the posterior probability](../../../figures/experimental-methods/statistics-for-physics/gamma-poisson-update.svg)

The maximum likelihood estimate from today's data alone is $18/6 = 3.0$ per hour. The $95\,\%$ equal-tailed credible interval, computed numerically, is $1.72$ to $4.01$ per hour, and the probability that the rate exceeds $3$ per hour is $0.31$. Such direct statements are the practical attraction of the method.

**How much does the prior matter?** With a flat prior in $r$ the posterior is a gamma density with $\alpha = 19$ and $\beta = 6\unit{h}$: $3.17\pm0.73$ per hour. The two priors give means that differ by $0.42$, a little less than the error. With ten times as much data at the same observed rate, $180$ counts in $60\unit{h}$, they would differ by $0.05$, against an error of $0.22$.

## A signal on top of a known background

Bayesian reasoning handles physical boundaries naturally. Suppose the expected count is $s+b$, with $b$ known and $s\ge0$ the unknown signal. A prior that is flat for $s\ge0$ and zero for $s<0$ gives $p(s\mid n)\propto(s+b)^ne^{-(s+b)}$. If no event is seen, $n=0$, the factor $e^{-b}$ is absorbed in the normalization and

$$
p(s\mid0) = e^{-s},\qquad \int_0^{s_\text{up}}e^{-s}\,\dd s = 0.95\ \Rightarrow\ s_\text{up} = -\ln0.05 = 3.00,
$$

whatever the background. The simplest frequentist limit subtracts $b$ from $3.00$. For $b = 2$ it would claim $s<1.0$, which rewards the experiment for a lucky downward fluctuation of its background.

## Checks and limiting cases

- **Dimensions.** $\beta$ and $t$ are times, so $\alpha/\beta$ is a rate, as required.
- **No data.** For $n = 0$ and $t = 0$ the posterior equals the prior.
- **Much data.** For $n\gg\alpha$ and $t\gg\beta$, the mean tends to $n/t$ and the standard deviation to $\sqrt n/t$, the maximum likelihood results. In general, under regularity conditions, the posterior becomes a Gaussian around the maximum likelihood estimate, for any prior that does not exclude the true value.
- **Flat prior.** The posterior is then proportional to $L(\theta)$ and its peak is the maximum likelihood estimate.
- **A useless measurement.** For $\sigma\to\infty$ the Gaussian formulas return $\mu_1 = \mu_0$ and $\sigma_1 = \sigma_0$.

## Common mistakes and limits

- **Calling a flat prior "no assumption".** A prior flat in the lifetime $\tau$ is not flat in the decay rate $\lambda = 1/\tau$: the density transforms as $p(\lambda) = p(\tau)\,|\dd\tau/\dd\lambda| \propto 1/\lambda^2$. State the variable and the prior that you used.
- **Using the data twice.** A prior tuned to today's data and then multiplied by their likelihood gives errors that are too small.
- **A prior that is zero somewhere.** No amount of data can revive a value to which the prior gave zero probability.
- **Hiding the prior dependence.** Repeat the analysis with two or three reasonable priors. If the conclusion changes, the data do not settle the question, and readers should know.
- **Expecting coverage.** A $95\,\%$ credible interval need not contain the truth in $95\,\%$ of repeated experiments, though in simple cases, such as a Gaussian mean with a flat prior, the two kinds of interval coincide.

With many parameters the evidence integral can rarely be done by hand. Programs then draw random samples from the posterior with Monte Carlo methods based on [Markov chains](../../probability-and-statistics/stochastic-processes/markov-chains.md); their spread since the 1980s is a main reason for the wide use of Bayesian analysis today. The idea itself is much older: it goes back to Thomas Bayes and was developed by Laplace.

## Connections

The method takes the likelihood from [maximum likelihood estimation](maximum-likelihood-estimation.md) and adds a prior. *Confidence intervals* answer a different question with the same data, and comparing the two is a good test of any delicate result. In *unfolding*, a prior that favours smooth distributions tames fluctuations that would otherwise be amplified.
