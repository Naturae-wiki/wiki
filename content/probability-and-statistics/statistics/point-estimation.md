---
id: probability-and-statistics/statistics/point-estimation
title: Point estimation
summary: Judging estimators by bias, variance and consistency, and the bound of Cramér and Rao.
prerequisites: [probability-and-statistics/statistics/sampling-distributions, experimental-methods/statistics-for-physics/maximum-likelihood-estimation]
tags: [statistics, estimation, fisher-information]
aliases: [stima puntuale, stimatori, disuguaglianza di Cramér-Rao]
references:
  - title: "Dive into Deep Learning, Statistics"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/statistics.md
    license: CC-BY-SA-4.0
    note: Checked the definitions of estimator, bias, standard error and mean squared error; the Cramér-Rao part is derived on the page.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An unknown quantity can be estimated from the same data in many ways. The centre of a symmetric distribution could be estimated by the sample mean, by the median, or by the midpoint between the smallest and largest value. On a given data set the three answers differ, and since the truth is unknown, nobody can say which answer is closest. What can be judged is the recipe: over all the samples that might have been drawn, how does each rule behave? Point estimation is the study of such recipes, and its tools are the centre and the spread of their [sampling distributions](sampling-distributions.md).

## Bias, variance and mean squared error

Let the data $X_1, \dots, X_n$ have a distribution that depends on an unknown parameter $\theta$. An **estimator** $\hat\theta = g(X_1, \dots, X_n)$ is a statistic used to guess $\theta$; the number it gives on particular data is an **estimate**. All expectations below are taken with $\theta$ as the true value. The **bias** is

$$
b(\theta) = E[\hat\theta] - \theta ,
$$

and the estimator is **unbiased** if $b(\theta) = 0$ for every possible $\theta$. The **mean squared error** is $\operatorname{MSE}(\hat\theta) = E[(\hat\theta - \theta)^2]$. Writing $m = E[\hat\theta]$ and splitting $\hat\theta - \theta = (\hat\theta - m) + (m - \theta)$,

$$
E[(\hat\theta-\theta)^2] = E[(\hat\theta - m)^2] + 2(m-\theta)\,E[\hat\theta - m] + (m-\theta)^2
= \operatorname{Var}(\hat\theta) + b(\theta)^2 ,
$$

because $E[\hat\theta - m] = 0$. Bias is a systematic error that repeating the experiment does not average away. Variance is the scatter from one experiment to the next. An estimator with a little bias may have the smaller total.

## Two estimators of a probability

Let $X$ be the number of successes in $n$ independent trials with success probability $p$, so $E[X] = np$ and $\operatorname{Var}(X) = np(1-p)$. The [maximum likelihood](../../experimental-methods/statistics-for-physics/maximum-likelihood-estimation.md) estimator is $\hat p = X/n$, which is unbiased with

$$
\operatorname{MSE}(\hat p) = \frac{p(1-p)}{n} .
$$

A rival pretends that one extra success and one extra failure were seen: $\tilde p = (X+1)/(n+2)$. Its expected value is $(np+1)/(n+2)$, so its bias is $(1-2p)/(n+2)$, a pull towards $\frac12$, and

$$
\operatorname{MSE}(\tilde p) = \frac{np(1-p) + (1-2p)^2}{(n+2)^2} .
$$

Take $n = 10$. At $p = 0.5$ the values are $0.25/10 = 0.0250$ for $\hat p$ and $2.5/144 = 0.0174$ for $\tilde p$: the biased estimator is better. At $p = 0.05$ they are $0.0475/10 = 0.0048$ and $(0.475 + 0.81)/144 = 0.0089$: now it is worse. Setting the two expressions equal gives $p(1-p) = n/(8n+4) = 10/84$, so the curves cross at $p = 0.14$ and $p = 0.86$. Neither rule beats the other everywhere, and choosing between them requires some idea of where $p$ is likely to be.

![Mean squared error of the two estimators for ten trials, computed from the formulas above: the unbiased proportion (dashed) is worse in the middle and better near 0 and 1, and the curves cross at p = 0.14 and p = 0.86.](../../../figures/probability-and-statistics/statistics/mse-of-two-estimators.svg)

## Consistency

An estimator is **consistent** if, for every $\varepsilon > 0$ and every $\theta$, the probability $P(|\hat\theta_n - \theta| > \varepsilon)$ tends to $0$ as $n \to \infty$. A convenient sufficient condition is that the mean squared error tends to zero. Indeed, Markov's inequality applied to the non-negative variable $(\hat\theta_n - \theta)^2$ gives

$$
P(|\hat\theta_n - \theta| > \varepsilon) \le \frac{\operatorname{MSE}(\hat\theta_n)}{\varepsilon^2} \to 0 .
$$

Both $\hat p$ and $\tilde p$ are consistent, the second despite its bias, since that bias shrinks like $1/n$. Conversely, unbiasedness does not imply consistency. For independent observations with mean $\mu$, the rule "report $X_1$ and ignore the rest" is unbiased for $\mu$, but its distribution never narrows.

## The bound of Cramér and Rao

How small can the variance of an unbiased estimator be? Let the sample have joint density $f(x;\theta)$, and define the **score** $S = \frac{\partial}{\partial\theta}\ln f(X;\theta)$. Assume that the set where $f > 0$ does not depend on $\theta$ and that derivatives in $\theta$ may be moved inside integrals over $x$. Differentiating $\int f\,\dd x = 1$ gives

$$
0 = \int \frac{\partial f}{\partial\theta}\,\dd x = \int \frac{\partial \ln f}{\partial\theta}\, f\,\dd x = E[S] ,
$$

so the score has mean zero. Its variance $I(\theta) = E[S^2]$ is the **Fisher information**: it is large when the likelihood changes sharply with $\theta$. Next, differentiate the statement of unbiasedness, $\int \hat\theta(x) f(x;\theta)\,\dd x = \theta$:

$$
1 = \int \hat\theta(x)\,\frac{\partial\ln f}{\partial\theta}\, f\,\dd x = E[\hat\theta S] = \operatorname{Cov}(\hat\theta, S) ,
$$

where the last step uses $E[S] = 0$. By the Cauchy-Schwarz inequality, $\operatorname{Cov}(\hat\theta,S)^2 \le \operatorname{Var}(\hat\theta)\operatorname{Var}(S)$, and hence, when $0 < I(\theta) < \infty$,

$$
\operatorname{Var}(\hat\theta) \ge \frac{1}{I(\theta)} .
$$

For independent, identically distributed observations the log-likelihood is a sum, so the scores add and $I(\theta) = n I_1(\theta)$, with $I_1$ the information in one observation. For discrete data, sums replace the integrals. An unbiased estimator that reaches the bound for every $\theta$ is called **efficient**.

**Check with one trial.** Here $\ln f = x\ln p + (1-x)\ln(1-p)$, so the score is $\frac{x}{p} - \frac{1-x}{1-p} = \frac{x-p}{p(1-p)}$. Its variance is $p(1-p)/[p(1-p)]^2 = 1/[p(1-p)]$. The bound for $n$ trials is $p(1-p)/n$, exactly the variance of $\hat p$. No unbiased estimator of $p$ based on these trials can do better. The mean squared error of $\tilde p$ goes below this value near $p = \frac12$ without contradiction, because $\tilde p$ is biased and the bound was derived for unbiased estimators.

## Limits of the bound

The conditions matter. Let the $X_i$ be uniform on $[0, \theta]$, so that the set of possible values does depend on $\theta$. The maximum $M$ satisfies $P(M \le m) = (m/\theta)^n$, which gives $E[M] = \frac{n}{n+1}\theta$, and $\frac{n+1}{n}M$ is unbiased with variance $\theta^2/[n(n+2)]$. This falls like $1/n^2$, faster than any bound of the form $1/(nI_1)$.

Even when the conditions hold, the bound may be out of reach for a given $n$. Under further regularity conditions, maximum likelihood estimators approach it: $\sqrt n(\hat\theta - \theta)$ tends to a normal distribution with variance $1/I_1(\theta)$. This is a statement about large samples, and it promises neither zero bias nor least variance for small ones.

## Common mistakes

**Treating unbiased as best.** For $n$ Gaussian observations, dividing the sum of squares $\sum_i (X_i - \bar X)^2$ by $n - 1$ gives an unbiased estimator of $\sigma^2$ with mean squared error $2\sigma^4/(n-1)$. Dividing by $n$ gives $(2n-1)\sigma^4/n^2$. For $n = 5$ these are $0.50\,\sigma^4$ and $0.36\,\sigma^4$, so the biased version has the smaller error on this criterion.

**Assuming that unbiasedness survives a transformation.** If $S^2$ is unbiased for $\sigma^2$, then $S$ is generally not unbiased for $\sigma$. Since $\operatorname{Var}(S) = E[S^2] - E[S]^2 \ge 0$, we get $E[S] \le \sigma$, with equality only if $S$ does not vary.

**Calling a single estimate unbiased.** Bias belongs to the rule and the sampling scheme. An individual estimate is simply near the truth or far from it.

**Ignoring the model.** The Fisher information is computed from an assumed $f(x;\theta)$. If the model is wrong, the standard error derived from it may be wrong too.

## Where this leads

Point estimates are normally reported with a standard error, which turns them into interval estimates. The balance between bias and variance returns in machine learning, where regularisation accepts bias in the fitted parameters to reduce their variance. When a formula for the standard error is missing, the bootstrap estimates it by resampling.
