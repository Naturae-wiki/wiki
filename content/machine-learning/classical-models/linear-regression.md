---
id: machine-learning/classical-models/linear-regression
title: Linear regression
summary: Fitting a linear relation by least squares, from the normal equations to their geometry.
prerequisites: [machine-learning/learning-foundations/supervised-learning, algebra/linear-algebra/linear-operators, algebra/linear-algebra/inner-product]
tags: [machine-learning, regression, least-squares]
aliases: [regressione lineare, metodo dei minimi quadrati, least squares]
references:
  - title: "Dive into Deep Learning: Linear Regression"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-regression/linear-regression.md
    license: CC-BY-SA-4.0
    note: Checked the model, the normal equations, the uniqueness condition and the link with Gaussian noise.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Linear regression predicts a number as a weighted sum of the inputs plus a constant. It is the simplest useful model of [supervised learning](../learning-foundations/supervised-learning.md), and one of the few whose best parameters can be written down exactly. There are two pictures to keep in mind. In the first, a straight line passes through a cloud of points and we make the vertical gaps small. In the second, all the observed outputs form a single vector, and we drop a perpendicular from it onto the set of vectors that the model can produce. The second picture explains the first.

## The model and the loss

Each example has $d$ features $x_1, \dots, x_d$ and an output $y$. The prediction is $\hat y = b + w_1x_1 + \dots + w_dx_d$, with weights $w_j$ and intercept $b$. To treat the intercept like the other parameters, give every example an extra feature equal to $1$. Collect the $n$ examples as the rows of a matrix $X$ with $n$ rows and $p = d + 1$ columns, the parameters in a vector $\vec w$ and the outputs in a vector $\vec y$. All the predictions together are $X\vec w$. Least squares chooses $\vec w$ to minimise

$$
S(\vec w) = \sum_{i=1}^n (y_i - \hat y_i)^2 = \|\vec y - X\vec w\|^2 .
$$

This is $n$ times the average squared loss, so both have the same minimisers. The differences $r_i = y_i - \hat y_i$ are the residuals. Squaring makes positive and negative errors count alike, gives a smooth function, and weighs large errors heavily, which is a weakness when the data contain gross mistakes.

"Linear" refers to the parameters. The columns of $X$ may contain $x$, $x^2$ or $\log x$, so fitting a parabola is also linear regression.

## The normal equations

**Statement.** A vector $\vec w$ minimises $S$ if and only if

$$
X^\mathsf{T}X\,\vec w = X^\mathsf{T}\vec y .
$$

A solution always exists. It is unique exactly when the columns of $X$ are linearly independent.

**Why.** The predictions $X\vec v$, as $\vec v$ varies, fill the column space of $X$, which is the image of the [linear operator](../../algebra/linear-algebra/linear-operators.md) $X$. This is a subspace of $\mathbb{R}^n$. Let $X\vec w$ be the orthogonal projection of $\vec y$ on it, which exists because a finite-dimensional subspace has an orthonormal basis. The residual $\vec r = \vec y - X\vec w$ is then orthogonal to every column of $X$, and this statement, written for all the columns at once, is $X^\mathsf{T}(\vec y - X\vec w) = \vec 0$: the normal equations. So a solution exists.

Now take any solution $\vec w$ and any other vector $\vec v$. Split

$$
\vec y - X\vec v = (\vec y - X\vec w) + X(\vec w - \vec v) .
$$

The first part is orthogonal to the column space and the second lies in it, so by the rule for the [inner product](../../algebra/linear-algebra/inner-product.md) of orthogonal vectors (Pythagoras)

$$
\|\vec y - X\vec v\|^2 = \|\vec y - X\vec w\|^2 + \|X(\vec w - \vec v)\|^2 \ge \|\vec y - X\vec w\|^2 .
$$

Hence $\vec w$ is a minimum. Equality requires $X(\vec w - \vec v) = \vec 0$, so any other minimiser gives the same predictions and also satisfies the normal equations. If the columns are independent, $X(\vec w - \vec v) = \vec 0$ forces $\vec v = \vec w$. If they are dependent, some $\vec u \ne \vec 0$ has $X\vec u = \vec 0$, and $\vec w + \vec u$ is another solution. When the columns are independent, $X^\mathsf{T}X$ is invertible, because $X^\mathsf{T}X\vec u = \vec 0$ implies $\|X\vec u\|^2 = \vec u\cdot X^\mathsf{T}X\vec u = 0$, and we may write $\vec w = (X^\mathsf{T}X)^{-1}X^\mathsf{T}\vec y$.

Calculus leads to the same place: the gradient is $\nabla S = -2X^\mathsf{T}(\vec y - X\vec w)$, and it vanishes when the normal equations hold.

## A worked example

Fit $\hat y = wx + b$ to the points $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$. With one feature the normal equations become

$$
\begin{aligned}
w\sum x_i^2 + b\sum x_i &= \sum x_iy_i, &\qquad 14w + 6b &= 23,\\
w\sum x_i + bn &= \sum y_i, & 6w + 4b &= 12 .
\end{aligned}
$$

From the second, $b = 3 - 1.5w$. The first then reads $14w + 18 - 9w = 23$, so $w = 1$ and $b = 1.5$. The predictions are $1.5, 2.5, 3.5, 4.5$ and the residuals $-0.5, 0.5, 0.5, -0.5$.

Check the orthogonality. Against the column of ones the residuals sum to zero. Against the column of $x$ they give $0 + 0.5 + 1 - 1.5 = 0$. The minimum of $S$ is $4 \times 0.25 = 1$. Moving the slope to $1.1$ with the same intercept changes the predictions by $0, 0.1, 0.2, 0.3$ and raises $S$ by $0.01 + 0.04 + 0.09 = 0.14$, as Pythagoras says.

![Panel (a) shows the four points, the fitted line and the residuals as dashed vertical gaps. Panel (b) shows the same fit in the space of the outputs, to scale: the vector from the mean to y is the hypotenuse of a right triangle whose sides are the fitted part and the residual.](../../../figures/machine-learning/classical-models/least-squares-fit.svg)

## How much is explained

When the model has an intercept, the vector $\vec m$ with every component equal to the mean $\bar y$ lies in the column space. So does $\hat{\vec y} - \vec m$, which is therefore orthogonal to the residual, and

$$
\sum (y_i - \bar y)^2 = \sum(\hat y_i - \bar y)^2 + \sum (y_i - \hat y_i)^2 .
$$

In the example $\bar y = 3$ and this reads $6 = 5 + 1$, the right triangle of panel (b). The fraction $R^2 = 5/6 \approx 0.83$ is the share of the variation that the line reproduces. It is $1$ for a perfect fit and $0$ when the line is no better than the mean. On the training data $R^2$ cannot fall when a feature is added, because the old model is still available with the new weight set to zero. A high value is thus no proof of a good model.

## Why squares

The squared loss can be derived from an assumption about the noise. Suppose $y_i = \vec w\cdot\vec x_i + \varepsilon_i$, where the $\varepsilon_i$ are independent and follow the same [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) with mean zero and variance $\sigma^2$. The probability density of the observed outputs is a product of factors proportional to $\exp[-(y_i - \vec w\cdot\vec x_i)^2/2\sigma^2]$. Its logarithm is a constant minus $S(\vec w)/2\sigma^2$, so the parameters that make the data most probable are the least-squares ones, whatever $\sigma$ is. The converse is a warning: if the noise has rare huge values, squares are a poor choice. In the example, recording the last output as $12$ instead of $4$ moves the line from $\hat y = x + 1.5$ to $\hat y = 3.4x - 0.1$. One wrong point has more than tripled the slope.

## Computing the solution

Solving the normal equations costs about $np^2$ operations to form $X^\mathsf{T}X$ and about $p^3$ to solve the system. Libraries usually avoid forming this matrix, since it squares the condition number of $X$ (the factor by which relative errors in the data can grow) and so amplifies [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md). They factorise $X$ itself, by orthogonalising its columns or through its singular values.

```python
import numpy as np

x = np.array([0, 1, 2, 3])
y = np.array([1, 3, 4, 4])
X = np.column_stack([x, np.ones(4)])
w, *_ = np.linalg.lstsq(X, y, rcond=None)
print(np.round(w, 6), np.round(y - X @ w, 6))
```

```output
[1.  1.5] [-0.5  0.5  0.5 -0.5]
```

When $p$ is very large, [gradient descent](../learning-foundations/gradient-descent.md) on $S$ avoids the $p^3$ step.

## Common mistakes

If one feature is a combination of others, for instance a temperature in both Celsius and Fahrenheit next to the column of ones, the columns are dependent and infinitely many weights fit equally well. If features are nearly dependent the solution is unique but unstable: small changes in the data move the weights a lot, while the predictions near the data hardly change. A weight describes the change of the prediction when one feature moves and the others stay fixed, which is not by itself a causal effect. The line should not be trusted far outside the range of the data. And regressing $y$ on $x$ differs from regressing $x$ on $y$, because the first makes vertical gaps small and the second horizontal ones.

## What comes next

With many features the fit starts to follow the noise, and the page on overfitting and regularisation adds a penalty to $S$ to restrain it. [Logistic regression](logistic-regression.md) keeps the weighted sum but turns it into the probability of a class. [Support vector machines](support-vector-machines.md) use the same linear function to separate two classes.
