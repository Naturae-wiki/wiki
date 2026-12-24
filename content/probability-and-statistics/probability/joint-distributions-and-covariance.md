---
id: probability-and-statistics/probability/joint-distributions-and-covariance
title: Joint distributions and covariance
summary: Several random variables together, their marginals, covariance and correlation, and why zero correlation is not independence.
prerequisites: [probability-and-statistics/probability/expectation-and-variance]
tags: [probability, covariance, correlation]
aliases: [distribuzioni congiunte, covarianza e correlazione, distribuzioni marginali]
references:
  - title: "Dive into Deep Learning, appendix Random Variables"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/random-variables.md
    license: CC-BY-SA-4.0
    note: Checked joint and marginal densities, the properties of covariance and correlation, and the zero covariance of a variable and its square.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Knowing how height is distributed in a population and how weight is distributed does not tell you whether tall people tend to be heavier. That information lives in the pairs. A joint distribution assigns probabilities to combinations of values, and the separate distributions of each variable can be recovered from it, but not the other way round. Covariance and correlation condense the joint distribution into one number that says whether two variables tend to be large together. It is a useful summary, and one that misses a great deal.

## Joint and marginal distributions

For two discrete random variables defined on the same experiment, the joint distribution is the table

$$
p(x, y) = P(X = x \text{ and } Y = y)
$$

with non-negative entries that add up to 1. The event $X = x$ is the disjoint union of the events in which $Y$ also takes some particular value, so adding along a row or a column gives the distribution of one variable:

$$
p_X(x) = \sum_y p(x,y), \qquad p_Y(y) = \sum_x p(x,y)
$$

These are called marginal distributions because they are the totals one would write in the margins of the table.

Two continuous variables may have a joint density $f(x,y) \ge 0$, whose integral over a region of the plane is the probability that the pair falls there. The marginal density is $f_X(x) = \int f(x,y)\,\dd y$, with an integral in place of the sum.

Fixing $X = x$ and rescaling that slice gives the conditional distribution $p(y \mid x) = p(x,y)/p_X(x)$, where $p_X(x) > 0$. The variables are independent when $p(x,y) = p_X(x)\,p_Y(y)$ for all $x$ and $y$: every slice, once rescaled, is then the same. For densities the condition is $f(x,y) = f_X(x) f_Y(y)$, apart from a possible set of points of zero area.

## Covariance and correlation

Let $\mu_X$ and $\mu_Y$ be the means and assume finite variances. The covariance is

$$
\operatorname{Cov}(X, Y) = \mathbb{E}\big[(X - \mu_X)(Y - \mu_Y)\big] = \mathbb{E}[XY] - \mu_X\mu_Y
$$

The second form follows by expanding the product and using linearity. The product of deviations is positive when both variables are on the same side of their means and negative when they are on opposite sides, so the sign of the covariance tells which situation dominates.

From the definition, $\operatorname{Cov}(X,X) = \operatorname{Var}(X)$, the covariance is symmetric, and it is linear in each argument: $\operatorname{Cov}(aX + bY + c, Z) = a\operatorname{Cov}(X,Z) + b\operatorname{Cov}(Y,Z)$. Expanding $\operatorname{Cov}(X+Y, X+Y)$ with these rules gives

$$
\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X,Y)
$$

which was derived directly in [expectation and variance](expectation-and-variance.md).

Covariance carries the product of the two units, so its size means little by itself. Dividing by the standard deviations, when neither is zero, gives the correlation coefficient

$$
\rho = \frac{\operatorname{Cov}(X,Y)}{\sigma_X\,\sigma_Y}
$$

It has no unit and does not change when either variable is shifted or multiplied by a positive constant.

## Why correlation lies between −1 and 1

Rescale both variables to unit variance and consider their sum and difference. A variance cannot be negative, so

$$
0 \le \operatorname{Var}\!\left(\frac{X}{\sigma_X} \pm \frac{Y}{\sigma_Y}\right) = 1 + 1 \pm 2\rho
$$

The plus sign gives $\rho \ge -1$ and the minus sign $\rho \le 1$. The extreme cases are informative too. If $\rho = 1$, the difference has variance zero, so with probability 1 it is constant, and $Y$ is a linear function of $X$ with positive slope $\sigma_Y/\sigma_X$. If $\rho = -1$ the slope is $-\sigma_Y/\sigma_X$. Correlation therefore measures closeness to a straight line.

## Worked example: overlapping tosses

Toss a fair coin three times. Let $X$ count the heads in tosses 1 and 2, and $Y$ the heads in tosses 2 and 3. Each of the 8 sequences has probability $1/8$. For instance, $X = Y = 1$ occurs for THT and HTH, so $p(1,1) = 2/8$. The left panel of the figure shows the full table; the margins are $2/8, 4/8, 2/8$ for both variables.

Both means are 1, and both variances are $\mathbb{E}[X^2] - 1 = (4 + 2 \cdot 4)/8 - 1 = 1/2$. For the product, only cells with $x$ and $y$ non-zero count:

$$
\mathbb{E}[XY] = \frac{1\cdot1\cdot2 + 1\cdot2\cdot1 + 2\cdot1\cdot1 + 2\cdot2\cdot1}{8} = \frac{10}{8}
$$

Hence $\operatorname{Cov}(X,Y) = 10/8 - 1 = 1/4$ and $\rho = (1/4)/(1/2) = 1/2$.

Bilinearity explains the number. Write $X = T_1 + T_2$ and $Y = T_2 + T_3$, where $T_i$ is 1 for heads and 0 for tails. Independent tosses have zero covariance, so of the four terms only $\operatorname{Cov}(T_2, T_2) = \operatorname{Var}(T_2) = 1/4$ remains. Half of each variable's variance comes from the shared toss.

![Two joint distributions with their margins. Left: heads in tosses 1 and 2 against heads in tosses 2 and 3; the weight lies on and next to the rising diagonal and the correlation is 1/2. Right: a variable X uniform on −1, 0, 1 and Y equal to its square; the correlation is 0 although X determines Y.](../../../figures/probability-and-statistics/probability/joint-tables.svg)

## Zero correlation is not independence

If $X$ and $Y$ are independent with finite variances, then $\mathbb{E}[XY] = \mu_X\mu_Y$ and the covariance is zero. The converse fails. Let $X$ be $-1$, $0$ or $1$ with probability $1/3$ each and let $Y = X^2$. Then $\mu_X = 0$ and $\mathbb{E}[XY] = \mathbb{E}[X^3] = 0$, so the covariance is $0 - 0 = 0$. Yet $Y$ is completely determined by $X$. In the table, $p(0,1) = 0$ while $p_X(0)\,p_Y(1) = \tfrac13\cdot\tfrac23 = \tfrac29$.

What happens is that the relation falls on the left and rises on the right, and the two halves cancel in the average. Two variables with $\operatorname{Cov}(X,Y) = 0$ are called uncorrelated. That is enough for their variances to add, but not for joint probabilities to factorise. There is one familiar case where the converse holds: if the pair is jointly Gaussian, zero correlation does imply independence. It is not sufficient that each variable is Gaussian on its own.

## A continuous case

Take $f(x,y) = x + y$ on the unit square and zero elsewhere. The marginal density of $X$ is $\int_0^1 (x+y)\,\dd y = x + \tfrac12$, and that of $Y$ is the same by symmetry. Then

$$
\mu_X = \int_0^1 x\left(x + \tfrac12\right)\dd x = \frac{7}{12}, \qquad \mathbb{E}[XY] = \int_0^1\!\!\int_0^1 xy(x+y)\,\dd x\,\dd y = \frac13
$$

The covariance is $\tfrac13 - \tfrac{49}{144} = -\tfrac1{144}$. With $\mathbb{E}[X^2] = \tfrac14 + \tfrac16 = \tfrac5{12}$, the variance is $\tfrac{60}{144} - \tfrac{49}{144} = \tfrac{11}{144}$, and $\rho = -\tfrac1{11}$. The variables are dependent, since $x + y$ is not the product of the marginals, but the linear association is weak.

## Common mistakes

Marginals do not determine the joint distribution. Two independent fair coins, and one fair coin reported twice, have the same marginals but correlations 0 and 1.

A large correlation does not show that one variable causes the other: a third factor may drive both, as the shared toss does above. Nor does $\rho$ give the slope of a line. It gives how tightly the points follow a line, while the slope depends on the units.

## Where this leads

For $n$ variables the covariances form a symmetric matrix with the variances on its diagonal. It describes the shape of a multivariate [Gaussian](gaussian-distribution.md) and is the starting point of principal component analysis. For a [stochastic process](../stochastic-processes/stochastic-processes.md), the covariance between values at two times measures how long the process remembers its past.
