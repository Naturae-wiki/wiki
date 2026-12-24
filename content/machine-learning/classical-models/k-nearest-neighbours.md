---
id: machine-learning/classical-models/k-nearest-neighbours
title: k-nearest neighbours
summary: Predicting from the closest known examples, and why this fails in many dimensions.
prerequisites: [machine-learning/learning-foundations/supervised-learning]
tags: [machine-learning, classification, regression]
aliases: [k vicini più prossimi, k-NN]
references:
  - title: "k-nearest neighbors algorithm"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm
    license: CC-BY-SA-4.0
    note: Checked the voting rule, the role of k and of scaling, the asymptotic bound of twice the Bayes error, and high dimensions.
  - title: "Dive into Deep Learning: Generalization in Deep Learning"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_multilayer-perceptrons/generalization-deep.md
    license: CC-BY-SA-4.0
    note: Checked the zero training error of one neighbour and the role of the distance as an assumption.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To guess the price of a flat, look at the most similar flats sold recently. The k-nearest neighbours method does this literally. It stores the examples, and when a new input arrives it finds the $k$ stored inputs closest to it and lets them decide. There is no formula to fit and no training phase beyond storage. All the assumptions of the method sit in one place, the meaning of "close", and that is also where it breaks down.

## The rule

We are given labelled examples $(\vec x_1, y_1), \dots, (\vec x_n, y_n)$, as in any problem of [supervised learning](../learning-foundations/supervised-learning.md), a distance between inputs, and a positive integer $k \le n$. The usual distance for numerical features is the Euclidean one,

$$
D(\vec x, \vec x') = \sqrt{\sum_{j=1}^d (x_j - x'_j)^2} .
$$

For a query $\vec x$, find the $k$ examples with the smallest distances. For classification, predict the label that occurs most often among them. For regression, predict the average of their outputs. With two classes an odd $k$ avoids tied votes; with more classes ties can still occur and need a rule, such as preferring the closest neighbour.

The method assumes that inputs close to each other tend to have similar outputs. It needs no straight boundary or other fixed shape, which makes it flexible, but it also means that every prediction requires the training set.

## A worked example

There are seven examples in the plane. Class A has $(3,4)$, $(1,1)$, $(0,1)$ and $(0,0)$. Class B has $(5,3)$, $(4,5)$ and $(6,4)$. The query is $(3,3)$. Sorted by squared distance, which gives the same order as the distance and avoids square roots:

| example | class | squared distance | votes A : B so far |
|---|---|---|---|
| $(3,4)$ | A | $0 + 1 = 1$ | 1 : 0 |
| $(5,3)$ | B | $4 + 0 = 4$ | 1 : 1 |
| $(4,5)$ | B | $1 + 4 = 5$ | 1 : 2 |
| $(1,1)$ | A | $4 + 4 = 8$ | 2 : 2 |
| $(6,4)$ | B | $9 + 1 = 10$ | 2 : 3 |
| $(0,1)$ | A | $9 + 4 = 13$ | 3 : 3 |
| $(0,0)$ | A | $9 + 9 = 18$ | 4 : 3 |

With $k = 1$ the answer is A, with $k = 3$ or $k = 5$ it is B, and with $k = 7$ it is A again. The first answer rests on a single example that may be an accident. The last ignores the query altogether, because the whole data set votes and the larger class wins.

![Panel (a) shows the seven examples and the query, with circles that enclose its 1, 3 and 5 nearest neighbours; the majority inside changes from A to B. Panel (b) shows the edge length of a cube that holds 1% of points spread evenly in a unit cube, which grows from 0.1 in two dimensions to 0.95 in a hundred.](../../../figures/machine-learning/classical-models/nearest-neighbours-vote.svg)

For regression the vote becomes a mean. If inputs $1, 2, 4, 7$ have outputs $2, 3, 5, 11$, then the query $3$ with $k = 3$ has the neighbours $2$, $4$ and $1$ and the prediction $(3 + 5 + 2)/3 \approx 3.33$.

The whole classifier is a few lines:

```python
from collections import Counter

examples = [((3, 4), "A"), ((1, 1), "A"), ((0, 1), "A"), ((0, 0), "A"),
            ((5, 3), "B"), ((4, 5), "B"), ((6, 4), "B")]

def classify(query, k, scale=(1, 1)):
    def sq_dist(example):
        return sum((s * (a - b)) ** 2 for s, a, b in zip(scale, query, example[0]))
    nearest = sorted(examples, key=sq_dist)[:k]
    return Counter(label for _, label in nearest).most_common(1)[0][0]

print([classify((3, 3), k) for k in (1, 3, 5, 7)])
print(classify((3, 3), 1, scale=(0.1, 1)))
```

```output
['A', 'B', 'B', 'A']
B
```

## Choosing k and the scale

The number $k$ sets how much the prediction is smoothed. With $k = 1$ each training example is its own nearest neighbour, so the error on the training set is zero (provided no two identical inputs carry different labels), and noise in the labels is copied faithfully. A large $k$ averages the noise away but reaches out to examples that have little to do with the query. Since the training error favours $k = 1$ in this way, it cannot be used to choose. One compares values of $k$ on data kept aside, as the page on model evaluation and cross-validation describes.

The scale of the features matters as much. The last line of the program expresses the first coordinate in a unit ten times larger, so its differences shrink by ten. The nearest neighbour of $(3,3)$ is then $(5,3)$, at distance $0.2$, instead of $(3,4)$, at distance $1$, and the answer for $k = 1$ changes from A to B though nothing about the world has changed. When features have unrelated units, a common starting point is to divide each by its standard deviation on the training set. Irrelevant features do similar harm: each adds differences to the distance that carry no information.

A frequent refinement weights each vote by $1/D$. In the example with $k = 5$, A collects $1 + 1/\sqrt8 \approx 1.35$ and B collects $1/2 + 1/\sqrt5 + 1/\sqrt{10} \approx 1.26$, so the weighted vote goes to A. The numbers are close, a fair picture of a query near the border.

## How good can one neighbour be?

Suppose there are two classes and that at input $\vec x$ the label is $1$ with probability $p(\vec x)$, independently for each example. Even a perfect rule that knows $p$ errs with probability $r = \min(p, 1-p)$ at that point. The average $R$ of $r$ over the inputs is called the Bayes error.

Now let $n$ grow without limit. Under mild conditions, for example when $p$ is continuous, the nearest neighbour comes so close that its label has the same $p$ as the query. The two labels are independent, and the prediction is wrong when they differ, which has probability

$$
p(1-p) + (1-p)p = 2r(1 - r) .
$$

Averaging over the inputs and using $\mathbb{E}[r^2] \ge (\mathbb{E}[r])^2 = R^2$ gives a limiting error of at most $2R(1 - R) \le 2R$. With unlimited data, then, the crudest version of the method has at most twice the smallest possible error. To reach $R$ itself in general one must let $k$ grow with $n$, but more slowly than $n$, so that the vote averages out the noise while the neighbours still come close.

## The curse of dimensionality

"Unlimited data" hides the difficulty. Spread points evenly in the unit cube of $d$ dimensions and ask for a smaller cube around the query that contains $1\%$ of them. Its volume must be $0.01$, so its edge is $0.01^{1/d}$. That is $0.1$ for $d = 2$, $0.63$ for $d = 10$ and $0.95$ for $d = 100$. In a hundred dimensions the "neighbourhood" stretches over almost the full range of every feature and is no longer local. Keeping ten points along each axis would need $10^d$ examples.

Distances also become alike. For two independent uniform points in the cube, each coordinate contributes a squared difference with mean $1/6$ and variance $1/15 - 1/36 = 7/180$. Summing $d$ of them, the squared distance has mean $d/6$ and standard deviation $\sqrt{7d/180}$, whose ratio to the mean is about $1.18/\sqrt d$. For $d = 2$ this is $0.84$: some points are near, others far. For $d = 1000$ it is $0.037$, and nearly all points are about equally far away, so being the nearest means little.

These figures concern data that fill the space evenly. Real data often lie near a surface of much lower dimension, and nearest neighbours can then work well even with many coordinates. Reducing the dimension first, for instance with principal component analysis, or learning features in which distance is meaningful, serves the same purpose.

## Cost and common mistakes

Training is free but prediction is not: a direct search computes $n$ distances of $d$ terms each for every query. In few dimensions, trees that divide the space avoid most of this work. In many dimensions they lose their advantage, for the reason just seen, and approximate searches that may miss a true neighbour are used instead.

A common mistake is to scale features using the test data as well as the training data, which leaks information into the evaluation. Another is to use the plain vote when one class is much more frequent, since it then tends to win for large $k$. A third is to confuse this method with k-means clustering, which shares the letter but groups points without labels.

## Connections

Nearest neighbours is a useful baseline: a more elaborate model should at least beat it. [Logistic regression](logistic-regression.md) sits at the opposite end, with a few parameters, fast predictions and a straight boundary. A [support vector machine](support-vector-machines.md) with a Gaussian kernel lies in between, comparing the query with a selected part of the training examples and weighting them by similarity.
