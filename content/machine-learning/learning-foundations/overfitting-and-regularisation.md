---
id: machine-learning/learning-foundations/overfitting-and-regularisation
title: Overfitting and regularisation
summary: Why a model can fit its data and still predict badly, the bias and variance trade-off and penalties that help.
prerequisites: [machine-learning/classical-models/linear-regression]
tags: [machine-learning, bias-variance, ridge-regression]
aliases: [sovradattamento, regolarizzazione, compromesso bias-varianza]
references:
  - title: "Dive into Deep Learning, Generalization"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-regression/generalization.md
    license: CC-BY-SA-4.0
    note: Checked underfitting, overfitting, polynomial degree as complexity and the effect of more data.
  - title: "Dive into Deep Learning, Weight Decay"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-regression/weight-decay.md
    license: CC-BY-SA-4.0
    note: Checked the squared penalty (ridge), the absolute value penalty (lasso) and choosing the strength on validation data.
  - title: "Dive into Deep Learning, Statistics"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/statistics.md
    license: CC-BY-SA-4.0
    note: Checked the split of the mean squared error into squared bias, variance and irreducible error.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Data contain a pattern and noise, and a fitting procedure cannot tell which is which. A model that is flexible enough will bend to follow both. It then describes its own training data beautifully and predicts new data badly, because the noise will be different next time. This is overfitting. The opposite failure, underfitting, happens when the model is too rigid to follow even the pattern. Regularisation is the name for ways of holding a flexible model back, so that it follows the pattern more than the noise.

## An experiment with polynomials

Let the true relation be $f(x) = \sin(2\pi x)$, observed at 12 equally spaced points of $[0, 1]$ with independent noise of mean zero and standard deviation $0.3$. Fit a polynomial of degree $d$ by [least squares](../classical-models/linear-regression.md), treating the powers $1, x, \dots, x^d$ as features.

The training error cannot grow with $d$, since a polynomial of degree $d$ is also one of degree $d+1$ with a zero coefficient. At $d = 11$ it reaches zero: twelve coefficients can match twelve points with distinct $x$ exactly. But panel (b) of the figure shows what that flexibility is spent on. The straight line misses the wave altogether, the cubic follows it, and the polynomial of degree 9 swings between the points and near the ends of the interval in ways that have nothing to do with the sine.

![(a) Errors averaged over all possible training sets, against the degree. The training error falls with every added degree, squared bias is small from degree 3 on, variance keeps rising, and the test error is lowest at degree 3. (b) One training set of 12 points with its fits: degree 1 underfits, degree 3 is close to the sine, degree 9 overfits.](../../../figures/machine-learning/learning-foundations/bias-variance-by-degree.svg)

## Bias and variance

The two failures can be separated exactly for the squared error. Suppose $y = f(x) + \varepsilon$, where the noise $\varepsilon$ has mean 0 and variance $\sigma^2$. The fitted model $\hat h$ depends on the training set, which is random, so $\hat h(x)$ is a random variable. Let $\bar h(x) = \mathbb{E}[\hat h(x)]$ be its average over training sets. For a new observation at a fixed $x$, with noise independent of the training set, write

$$
y - \hat h(x) = \varepsilon + \big(f(x) - \bar h(x)\big) + \big(\bar h(x) - \hat h(x)\big)
$$

Square and take the expectation. The middle term is a constant. The first and third have mean zero and are independent of each other, so all three cross terms vanish, and

$$
\mathbb{E}\big[(y - \hat h(x))^2\big] = \underbrace{\sigma^2}_{\text{noise}} + \underbrace{\big(f(x) - \bar h(x)\big)^2}_{\text{bias}^2} + \underbrace{\operatorname{Var}\big(\hat h(x)\big)}_{\text{variance}}
$$

The bias is the error that remains after averaging over many training sets: the model family, as fitted, misses the truth systematically. The variance measures how much the fit changes from one training set to another. The noise is out of reach. Underfitting is mostly bias, overfitting mostly variance.

For least squares the prediction is a linear function of the labels, so both terms can be computed without simulation. If $M$ is the matrix that turns the 12 training labels into predictions on a fine grid, the average prediction is $M$ applied to the noiseless labels, and the variance at a grid point is $\sigma^2$ times the sum of the squares of that row of $M$.

```python
import numpy as np

x, grid, sigma = np.linspace(0, 1, 12), np.linspace(0, 1, 101), 0.3
f = lambda t: np.sin(2 * np.pi * t)
for d in (1, 2, 3, 5, 9):
    M = np.vander(grid, d + 1) @ np.linalg.pinv(np.vander(x, d + 1))
    bias2 = np.mean((M @ f(x) - f(grid)) ** 2)
    variance = sigma**2 * np.mean(np.sum(M**2, axis=1))
    print(d, f"{bias2:.3f} {variance:.3f} {bias2 + variance + sigma**2:.3f}")
```

```output
1 0.218 0.014 0.322
2 0.218 0.020 0.327
3 0.006 0.026 0.122
5 0.000 0.039 0.129
9 0.000 0.118 0.208
```

The columns are the degree, squared bias, variance and expected test error, averaged over $[0,1]$. Going from degree 1 to 3 removes nearly all the bias, $0.218$ down to $0.006$, for little extra variance. Beyond that there is hardly any bias left to remove and the variance only adds. Degree 2 gains nothing over degree 1, because the sine is antisymmetric about $x = 1/2$ and an even term cannot help it. The test error never falls below the noise level $0.09$.

## Penalising large coefficients

Lowering the degree is a coarse control. A finer one keeps all the features but charges for large coefficients. Ridge regression minimises

$$
J(w) = \|y - Xw\|^2 + \lambda \|w\|^2
$$

where $X$ is the matrix of features with one row per example, $y$ the vector of labels, $w$ the coefficients and $\lambda \ge 0$ the strength of the penalty. Setting the gradient $-2X^\top(y - Xw) + 2\lambda w$ to zero gives

$$
(X^\top X + \lambda I)\,w = X^\top y
$$

For $\lambda > 0$ this always has exactly one solution, even with more features than examples. If $v \ne 0$, then $v^\top (X^\top X + \lambda I) v = \|Xv\|^2 + \lambda\|v\|^2 > 0$, so the matrix sends no nonzero vector to zero and is invertible.

To see that the penalty can really help, take a single feature and the model $y_i = \theta x_i + \varepsilon_i$ with fixed $x_i$. Let $S = \sum x_i^2$. Ridge gives

$$
\hat w = \frac{\sum x_i y_i}{S + \lambda} = s\,\hat w_0, \qquad s = \frac{S}{S + \lambda}
$$

that is, the least-squares slope $\hat w_0$ shrunk by a factor $s \le 1$. Since $\hat w_0$ has mean $\theta$ and variance $\sigma^2/S$, the expected squared error of the slope is

$$
\mathbb{E}\big[(\hat w - \theta)^2\big] = (1 - s)^2\theta^2 + s^2\,\frac{\sigma^2}{S}
$$

The first term is squared bias, the second variance. At $s = 1$ the derivative with respect to $s$ is $2\sigma^2/S > 0$, so shrinking a little always reduces the error when there is noise. For $\theta \ne 0$ the derivative vanishes at $s = \theta^2/(\theta^2 + \sigma^2/S)$, which corresponds to $\lambda = \sigma^2/\theta^2$.

**Example.** Let $x = 1, 2, 3, 4$, so $S = 30$, with $\theta = 0.5$ and $\sigma = 2$. Least squares has error $4/30 = 0.133$, all variance. The best penalty is $\lambda = 4/0.25 = 16$, with $s = 30/46 = 0.652$. The squared bias is $0.348^2 \cdot 0.25 = 0.030$ and the variance $0.652^2 \cdot 0.133 = 0.057$. The total is $0.087$, about a third less.

**Limits.** With $\lambda = 0$ ridge is least squares. As $\lambda \to \infty$ the slope goes to 0, the variance disappears and the bias is complete. With less noise or more data, $\sigma^2/S$ is smaller, the best $s$ approaches 1, and the penalty matters less.

## Other ways to hold back

The lasso replaces $\|w\|^2$ by the sum of absolute values $\sum_j |w_j|$. For a single feature, let $b = \sum x_i y_i$. Minimising $\sum (y_i - w x_i)^2 + \lambda |w|$ over $w > 0$ gives $w = (b - \lambda/2)/S$, which is valid only if $b > \lambda/2$, and the case $w < 0$ mirrors it. When $|b| \le \lambda/2$ the minimum sits at exactly $w = 0$. With a single feature ridge shrinks the coefficient in proportion and never makes it exactly zero unless it already was; the lasso subtracts a fixed amount and can remove a feature completely.

Other methods work in the same spirit: stopping an iterative fit early, averaging several models, or adding altered copies of the training examples. More data also helps, since variance falls as the training set grows while the model stays the same.

## Common mistakes

**Choosing $\lambda$ or the degree on the training data.** The training error is smallest at $\lambda = 0$ and at the highest degree, so it always votes for less restraint. The formula $\sigma^2/\theta^2$ is no use in practice either, because it contains the unknown $\theta$. Use data not involved in the fit, as described in [model evaluation and cross-validation](model-evaluation-and-cross-validation.md).

**Penalising features on different scales.** Measuring a length in millimetres instead of metres divides its coefficient by 1000, and so almost frees it from the penalty. Features are usually brought to a common scale first. The constant term is normally left out of the penalty, so that adding a constant to all labels just shifts the predictions.

**Equating overfitting with many parameters.** Parameter count is a rough guide. Ridge changes the variance without changing the number of coefficients. Large neural networks can fit their training data perfectly and still predict well, so the U-shaped curve of the figure is typical of classical models but not a law.

**Calling every gap overfitting.** Some gap between training and test error is normal. The question is whether a more restrained model would have a lower test error.

## Connections

The decomposition explains choices made in many later pages: the number of neighbours in [k-nearest neighbours](../classical-models/k-nearest-neighbours.md), the averaging of trees in random forests, and the width of the margin in [support vector machines](../classical-models/support-vector-machines.md). In neural networks the squared penalty returns under the name of weight decay.
