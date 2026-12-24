---
id: machine-learning/classical-models/principal-component-analysis
title: Principal component analysis
summary: The directions along which data vary most, from the eigenvectors of the covariance matrix.
prerequisites: [machine-learning/learning-foundations/supervised-learning, algebra/linear-algebra/spectral-theorem]
tags: [machine-learning, dimensionality-reduction, linear-algebra]
aliases: [analisi delle componenti principali, PCA]
references:
  - title: "Principal component analysis"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Principal_component_analysis
    license: CC-BY-SA-4.0
    note: Checked the variance and reconstruction properties, the link with singular values, explained variance and sensitivity to scaling.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Measure the height, arm length and leg length of many people and you get three numbers per person, yet much of the variation is a single thing: some people are larger than others. The points form an elongated cloud in space, and one coordinate along its long axis says most of what there is to say. Principal component analysis (PCA) finds such axes. It rotates the coordinate system so that the first axis points where the data vary most, the second where they vary most among the directions perpendicular to the first, and so on. Dropping the last axes gives a shorter description that loses as little as possible, in a sense made precise below. No labels are used, so unlike [supervised learning](../learning-foundations/supervised-learning.md) this is a method for unlabelled data.

## Variance along a direction

Let $\vec x_1, \dots, \vec x_n$ be points in $\mathbb{R}^d$, written as columns, with mean $\bar x$. Centre them by setting $\vec z_i = \vec x_i - \bar x$. The **sample covariance matrix** is the $d \times d$ matrix

$$
S = \frac{1}{n-1}\sum_{i=1}^{n} \vec z_i \vec z_i^{\,T} .
$$

Its diagonal entries are the variances of the single variables and its other entries are their covariances. For a unit vector $\vec u$, the coordinate of a centred point along $\vec u$ is the inner product $\vec u^{\,T}\vec z_i$. These numbers have mean zero, so their variance is

$$
\frac{1}{n-1}\sum_i (\vec u^{\,T}\vec z_i)^2 = \frac{1}{n-1}\sum_i \vec u^{\,T}\vec z_i\vec z_i^{\,T}\vec u = \vec u^{\,T} S\, \vec u .
$$

One matrix thus gives the variance along every direction. The first principal direction is a unit vector that makes $\vec u^{\,T} S \vec u$ as large as possible.

## Why the answer is an eigenvector

$S$ is real and symmetric, so by the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) it has an orthonormal basis of eigenvectors $\vec v_1, \dots, \vec v_d$ with real eigenvalues, which we order as $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d$. None is negative, since $\lambda_j = \vec v_j^{\,T} S \vec v_j$ is a variance. Write a unit vector as $\vec u = \sum_j \alpha_j \vec v_j$ with $\sum_j \alpha_j^2 = 1$. Then

$$
\vec u^{\,T} S\, \vec u = \sum_j \lambda_j \alpha_j^2 \le \lambda_1 \sum_j \alpha_j^2 = \lambda_1 ,
$$

with equality for $\vec u = \vec v_1$. The variance along any direction is a weighted average of the eigenvalues, and no average exceeds the largest of them. If $\vec u$ must be perpendicular to $\vec v_1$, then $\alpha_1 = 0$ and the same argument gives $\lambda_2$, reached at $\vec v_2$. Continuing in this way, the $j$-th **principal direction** is $\vec v_j$ and the variance along it is $\lambda_j$.

The coordinates $t_{ij} = \vec v_j^{\,T}\vec z_i$ are called the scores, or principal components, of the point. Scores along different axes are uncorrelated, because their covariance is $\vec v_j^{\,T} S \vec v_l = \lambda_l\, \vec v_j^{\,T}\vec v_l = 0$ for $j \ne l$.

The sum of the eigenvalues is the trace of $S$, that is, the sum of the variances of the original variables. The ratio $\lambda_j / \sum_l \lambda_l$ is the share of the total variance **explained** by component $j$.

## The best projection

The same directions solve another problem. Suppose we want to replace the centred points by their projections on a subspace of dimension $k$ with orthonormal basis $\vec u_1, \dots, \vec u_k$, losing as little as possible in squared distance. By Pythagoras, for each point

$$
|\vec z_i|^2 = |\text{projection}|^2 + |\text{error}|^2 .
$$

The left side does not depend on the subspace, so the smallest total error goes with the largest total squared projection, which is $(n-1)\sum_{m=1}^{k} \vec u_m^{\,T} S\, \vec u_m$. In terms of the eigenvectors,

$$
\sum_{m=1}^{k} \vec u_m^{\,T} S\, \vec u_m = \sum_{j=1}^{d} \lambda_j p_j, \qquad p_j = \sum_{m=1}^{k} (\vec u_m^{\,T}\vec v_j)^2 .
$$

Each $p_j$ is the squared length of the projection of the unit vector $\vec v_j$ on the subspace, so $0 \le p_j \le 1$, and the $p_j$ add up to $k$. The sum is largest when the weight goes to the $k$ largest eigenvalues, and the subspace spanned by $\vec v_1, \dots, \vec v_k$ achieves that. The total squared error is then $(n-1)(\lambda_{k+1} + \dots + \lambda_d)$: the discarded eigenvalues measure exactly what is lost.

## Worked example

Take five points in the plane: $(1,4)$, $(15,2)$, $(20,12)$, $(31,14)$, $(33,28)$. The mean is $(20, 12)$ and the centred points are $(-19,-8)$, $(-5,-10)$, $(0,0)$, $(11,2)$, $(13,16)$. The sums of squares and products are $361+25+0+121+169 = 676$, $64+100+0+4+256 = 424$ and $152+50+0+22+208 = 432$. Dividing by $n - 1 = 4$,

$$
S = \begin{pmatrix} 169 & 108 \\ 108 & 106 \end{pmatrix}.
$$

The trace is $275$ and the determinant is $17914 - 11664 = 6250$, so the eigenvalues solve $\lambda^2 - 275\lambda + 6250 = 0$, which gives $\lambda_1 = 250$ and $\lambda_2 = 25$. From $(169 - 250)\,u_1 + 108\,u_2 = 0$ we get $u_2/u_1 = 81/108 = 3/4$, hence $\vec v_1 = (0.8, 0.6)$ and $\vec v_2 = (-0.6, 0.8)$.

The scores on the first axis are $-20$, $-10$, $0$, $10$, $20$. For the first point, for example, $0.8\times(-19) + 0.6\times(-8) = -20$. Their variance is $1000/4 = 250$, as it must be. The first component explains $250/275 \approx 91\%$ of the variance. Keeping it alone replaces $(1,4)$ by $(20,12) - 20\,(0.8, 0.6) = (4, 0)$, an error of length $5$. The errors of the five points have lengths $5, 5, 0, 5, 5$, with total square $100 = 4 \times 25$, in agreement with the formula.

![The five points of the example with the principal directions from their covariance matrix. Each arrow is one standard deviation long, √250 ≈ 15.8 along the first axis and 5 along the second. The squares are the projections on the first axis, and the short segments, perpendicular to it, are what the projection loses.](../../../figures/machine-learning/classical-models/pca-projection.svg)

## Computing it

Numerical libraries usually avoid forming $S$. If $Z$ is the $n \times d$ matrix whose rows are the centred points, it has a singular value decomposition $Z = U\Sigma V^T$, with $U$ and $V$ having orthonormal columns and $\Sigma$ diagonal. Then $(n-1)S = Z^T Z = V\Sigma^2 V^T$. The columns of $V$ are the principal directions, and $\lambda_j = \sigma_j^2/(n-1)$.

```python
import numpy as np

X = np.array([(1, 4), (15, 2), (20, 12), (31, 14), (33, 28)], float)

def pca(X):
    Z = X - X.mean(axis=0)
    U, s, Vt = np.linalg.svd(Z, full_matrices=False)
    return s**2 / (len(X) - 1), np.abs(Vt[0])   # absolute values: the sign is arbitrary

for data in (X, X * [1, 10], X / X.std(axis=0)):
    lam, v1 = pca(data)
    print(v1.round(2), "explains", (lam[0] / lam.sum()).round(3))
```

```output
[0.8 0.6] explains 0.909
[0.1  0.99] explains 0.995
[0.71 0.71] explains 0.903
```

Taking absolute values is safe here only because both entries of $\vec v_1$ have the same sign in all three cases.

## Units matter

The second line of the output comes from the same data with the second variable multiplied by ten, as if centimetres had been turned into millimetres. The first direction has swung almost onto that variable, and it now "explains" 99.5% of the variance, though nothing about the data has changed. PCA compares variances, so it depends on the units. When the variables have different units, it is common to divide each by its standard deviation first, which amounts to using the correlation matrix (third line). With exactly two positively correlated variables this always yields the direction $(1,1)/\sqrt2$, so in that case the direction itself says nothing about the data.

## Common mistakes

- **Forgetting to centre.** Without subtracting the mean, the first direction tends to point from the origin towards the cloud instead of along it.
- **Taking large variance for importance.** The direction that separates two classes may have small variance and be thrown away, because PCA never sees the labels.
- **Expecting curves.** The components are straight axes. Points spread evenly along a circle have two equal eigenvalues, although one angle would describe them.
- **Reading meaning into signs and ties.** Both $\vec v_j$ and $-\vec v_j$ are valid, and when two eigenvalues coincide any orthonormal basis of their plane is as good as any other.

A few outliers can also turn the axes, since deviations enter squared.

## Connections

PCA describes a point by a few coordinates; [k-means clustering](k-means-clustering.md) describes it by the nearest of a few centres. The scores are often used as inputs to a supervised method, or plotted when $k = 2$ to look at data in many dimensions. The mean, the directions and the choice of $k$ must then be computed from the training data alone, otherwise information leaks from the test set. Autoencoders, treated with generative models, pursue the same goal of a short description with nonlinear maps.
