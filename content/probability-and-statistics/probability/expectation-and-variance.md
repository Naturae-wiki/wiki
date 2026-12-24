---
id: probability-and-statistics/probability/expectation-and-variance
title: Expectation and variance
summary: The centre and the spread of a random variable, linearity and the variance of a sum.
prerequisites: [probability-and-statistics/probability/random-variables, probability-and-statistics/probability/conditional-probability-and-independence]
tags: [probability, random-variables, variance]
aliases: [valore atteso e varianza, speranza matematica]
references:
  - title: "OpenIntro Statistics, chapter Probability"
    author: Diez, Cetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_probability/TeX/ch_probability.tex
    license: CC-BY-SA-3.0
    note: Checked the definitions, the mean of a linear combination and its variance under independence.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A whole distribution is a lot to carry around. Two numbers often say enough: where the values are centred and how far they typically stray from the centre. The expectation is the balance point of the distribution, as if each value had a weight equal to its probability. The variance is the average squared distance from that point.

What makes these two numbers so useful is how they behave under addition. The expectation of a sum is the sum of the expectations, whether or not the parts influence each other. The variance of a sum is the sum of the variances when the parts are independent, and otherwise needs a correction. Many calculations in probability consist of splitting a complicated quantity into simple pieces and applying these two facts.

## Definitions

The page on [random variables](random-variables.md) defines the expectation $\mathbb{E}[X]$ as $\sum_i x_i\,P(X = x_i)$ for a discrete variable and as $\int x f(x)\,\dd x$ for one with density $f$. The sum or integral must converge absolutely. Some variables with heavy tails have no expectation, and nothing below applies to them.

If $\mu = \mathbb{E}[X]$, the variance and the standard deviation are

$$
\operatorname{Var}(X) = \mathbb{E}\big[(X-\mu)^2\big], \qquad \sigma = \sqrt{\operatorname{Var}(X)}
$$

The plain deviation $X - \mu$ would be useless as a measure of spread because its average is zero. Squaring stops positive and negative deviations from cancelling. The price is that the variance has squared units, and the square root brings them back.

Expanding the square and using linearity (proved below) gives the form most used in calculations:

$$
\operatorname{Var}(X) = \mathbb{E}[X^2] - 2\mu\,\mathbb{E}[X] + \mu^2 = \mathbb{E}[X^2] - \mu^2
$$

Since a variance is an average of squares, it cannot be negative, so $\mathbb{E}[X^2] \ge \mu^2$.

## Linearity of expectation

For random variables $X$ and $Y$ with finite expectations and constants $a, b, c$,

$$
\mathbb{E}[aX + bY + c] = a\,\mathbb{E}[X] + b\,\mathbb{E}[Y] + c
$$

To see why, take a finite or countable sample space and write the expectation as a sum over outcomes $\omega$ instead of over values: $\mathbb{E}[X] = \sum_\omega X(\omega)\,P(\omega)$. The two sums agree, since grouping the outcomes with $X(\omega) = x_i$ collects the total weight $P(X = x_i)$. Then

$$
\sum_\omega \big(aX(\omega) + bY(\omega) + c\big)P(\omega) = a\sum_\omega X(\omega)P(\omega) + b\sum_\omega Y(\omega)P(\omega) + c\sum_\omega P(\omega)
$$

and the last sum is 1. Independence is never used. At each outcome, $X$ and $Y$ are just two numbers, and it does not matter how they are related. The same argument with integrals covers the continuous case.

## Variance of a sum

Let $X$ and $Y$ have finite variances and means $\mu_X$ and $\mu_Y$. The deviation of $X + Y$ from its mean is $(X - \mu_X) + (Y - \mu_Y)$. Square it and take expectations:

$$
\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\,\mathbb{E}\big[(X-\mu_X)(Y-\mu_Y)\big]
$$

The expectation in the last term is the covariance. By linearity it equals $\mathbb{E}[XY] - \mu_X\mu_Y$. If $X$ and $Y$ are independent it vanishes, because for discrete variables

$$
\mathbb{E}[XY] = \sum_{i,j} x_i y_j\,P(X=x_i)\,P(Y=y_j) = \Big(\sum_i x_i P(X=x_i)\Big)\Big(\sum_j y_j P(Y=y_j)\Big) = \mu_X\mu_Y
$$

where the joint probability was replaced by a product, which is what [independence](conditional-probability-and-independence.md) means. So variances of independent variables add. Constants behave differently here: $\operatorname{Var}(aX + b) = a^2\operatorname{Var}(X)$, because a shift moves the mean along with the values and a factor $a$ is squared.

Differences deserve attention. For independent variables $\operatorname{Var}(X - Y) = \operatorname{Var}(X) + (-1)^2\operatorname{Var}(Y)$, which is again the sum. Subtracting one noisy quantity from another does not subtract the noise.

## Worked example: shuffled hats

Three people leave their hats and get them back in random order, all 6 orders being equally likely. Let $N$ be the number who receive their own hat. Write $N = I_1 + I_2 + I_3$, where the indicator $I_k$ is 1 if person $k$ gets the right hat and 0 otherwise.

An indicator has $\mathbb{E}[I_k] = P(I_k = 1) = 1/3$, so linearity gives $\mathbb{E}[N] = 3 \cdot \tfrac13 = 1$. The indicators are dependent (if two people have their own hats, so has the third), and linearity does not mind.

The variance does mind. Since $I_k^2 = I_k$, $\operatorname{Var}(I_k) = \tfrac13 - \tfrac19 = \tfrac29$. For $j \ne k$ the product $I_jI_k$ is 1 when both are right, which happens in 1 order out of 6, so the covariance is $\tfrac16 - \tfrac19 = \tfrac1{18}$. There are three pairs, each counted twice:

$$
\operatorname{Var}(N) = 3 \cdot \frac29 + 2 \cdot 3 \cdot \frac{1}{18} = \frac23 + \frac13 = 1
$$

A direct check: of the 6 orders, one has 3 matches, three have exactly 1 and two have none. Hence $\mathbb{E}[N] = (3 + 3)/6 = 1$, $\mathbb{E}[N^2] = (9 + 3)/6 = 2$ and $\operatorname{Var}(N) = 2 - 1 = 1$. Adding the variances alone would have given $2/3$.

## Averages settle down

Let $X_1, \dots, X_n$ be independent, each with mean $\mu$ and finite variance $\sigma^2$, and let $\bar X$ be their average. Linearity gives $\mathbb{E}[\bar X] = \mu$. The variances add to $n\sigma^2$, and dividing by $n$ divides the variance by $n^2$:

$$
\operatorname{Var}(\bar X) = \frac{\sigma^2}{n}, \qquad \sigma_{\bar X} = \frac{\sigma}{\sqrt n}
$$

One fair die has $\sigma^2 = 35/12$ and $\sigma \approx 1.708$. The average of 4 dice has standard deviation $0.854$, and that of 16 dice $0.427$. Halving the spread takes four times as many throws.

![Exact distributions of the average of 1, 4 and 16 fair dice, each scaled to the same height. The centre stays at 3.5, while the horizontal bar, one standard deviation to each side, halves whenever the number of dice is multiplied by four.](../../../figures/probability-and-statistics/probability/dice-average-spread.svg)

The standard deviation also limits how often large deviations occur. If $\sigma^2$ is finite and $t > 0$, the outcomes with $|X - \mu| \ge t$ contribute at least $t^2$ times their probability to $\operatorname{Var}(X)$, and the other outcomes contribute at least zero. Therefore $P(|X-\mu| \ge t) \le \sigma^2/t^2$. This is Chebyshev's inequality. It is crude, but it holds for every distribution with a finite variance.

## Common mistakes

The expected value need not be a likely value, or even a possible one: a die never shows 3.5. Expectation also does not pass through nonlinear functions. For one die $\mathbb{E}[X^2] = 91/6 \approx 15.17$, whereas $\mathbb{E}[X]^2 = 12.25$. Likewise $\mathbb{E}[XY] = \mathbb{E}[X]\,\mathbb{E}[Y]$ is not a general rule, although independence is enough for it.

Standard deviations do not add for independent variables; variances do. Two independent errors of 3 cm and 4 cm combine to $\sqrt{9 + 16} = 5$ cm, not 7. And $X + X$ is not the sum of two independent copies: $\operatorname{Var}(2X) = 4\operatorname{Var}(X)$, while two independent throws give $2\operatorname{Var}(X)$. As a last check, a variable has variance zero exactly when it equals its mean with probability 1.

## Where this leads

The correction term in the variance of a sum gets its own page, [joint distributions and covariance](joint-distributions-and-covariance.md). The shape of the average for large $n$, beyond its centre and spread, is the subject of the [central limit theorem](central-limit-theorem.md). Splitting into indicators or independent steps yields the mean and variance of the [binomial](binomial-and-poisson-distributions.md) and [negative binomial](geometric-and-negative-binomial-distributions.md) distributions with hardly any algebra.
