---
id: machine-learning/classical-models/decision-trees-and-random-forests
title: Decision trees and random forests
summary: Splitting data by simple questions chosen to reduce impurity, and averaging many different trees to tame their variance.
prerequisites: [machine-learning/learning-foundations/supervised-learning, information-theory/information-and-entropy/shannon-entropy, discrete-mathematics/graph-theory/trees]
tags: [machine-learning, classification, ensembles]
aliases: [alberi di decisione, foreste casuali, random forest]
references:
  - title: "Random forest"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Random_forest
    license: CC-BY-SA-4.0
    note: Checked bagging, the random choice of features at each split, out-of-bag error, the high variance of deep trees, the history and the caveats on importance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A doctor in triage, a mechanic and the game of twenty questions work alike: ask a simple question, and let the answer decide the next one. A decision tree is a classifier of this kind, and the learning algorithm chooses the questions from data. The result can be read by a person, needs no arithmetic on the features beyond comparison, and has one serious weakness: small changes in the data can change the tree a great deal. A random forest turns this weakness into an advantage, by growing many different trees and letting them vote.

## The model

A decision tree is a rooted binary [tree](../../discrete-mathematics/graph-theory/trees.md). Each internal node holds a question "is $x_j \le t$?" about one feature $j$ and a threshold $t$. Each leaf holds a prediction. An input starts at the root and follows the answers to a leaf. A path to a leaf is a conjunction of conditions on single features, so every leaf corresponds to a box with sides parallel to the axes, and the boxes divide the space of inputs without overlap. The prediction is constant on each box.

In a leaf, the best constant for the training examples that arrive there is the most frequent class for the 0-1 loss, or the mean label for the squared loss. The hard part is choosing the questions.

## Measuring impurity

A good question separates the classes. To measure this, let a node contain $n$ examples, a fraction $p_k$ of them in class $k$. Two usual measures of impurity are the [entropy](../../information-theory/information-and-entropy/shannon-entropy.md) and the Gini impurity:

$$
H = -\sum_k p_k \log_2 p_k, \qquad G = \sum_k p_k(1 - p_k) = 1 - \sum_k p_k^2 .
$$

Both are $0$ when a single class is present and largest when all classes are equally frequent. $G$ is the probability of a mistake when an example drawn from the node is labelled at random according to the proportions in the node.

A question sends $n_L$ examples to the left and $n_R$ to the right. Its **gain** is the drop in average impurity, here for the entropy:

$$
\Delta = H - \left(\frac{n_L}{n} H_L + \frac{n_R}{n} H_R\right).
$$

With the entropy this is called information gain. It is never negative. The proportions in the parent are the average of the proportions in the children with weights $n_L/n$ and $n_R/n$, and $H$ is a strictly concave function of the proportions, so its value at the average is at least the average of its values. Equality holds only if both children have the same proportions as the parent.

Why not simply count errors? Take a node with $4$ examples of each class. One question produces groups $(3,1)$ and $(1,3)$, another $(2,4)$ and $(2,0)$. Under a majority vote both leave $2$ errors in $8$. The Gini impurity prefers the second, $\tfrac68\cdot\tfrac49 + 0 = 0.333$ against $0.375$, because it has finished with two examples and later questions can concentrate on the rest.

## Growing a tree by hand

Consider ten examples with two features, invented for illustration. Class 1 holds $(2,5)$, $(5,5)$, $(6,4)$ and $(8,4)$. Class 0 holds $(1,3)$, $(2,1)$, $(3,4)$, $(4,2)$, $(5,1)$ and $(7,2)$.

*Root.* With proportions $0.6$ and $0.4$ the entropy is $0.971$. Only thresholds between consecutive distinct values matter, because moving $t$ within a gap sends the examples the same way. Trying all of them, the best question is $x_2 \le 3.5$. The left side receives five examples of class 0 and has entropy $0$. The right side receives $(3,4)$ of class 0 and all four of class 1, with entropy $-0.2\log_2 0.2 - 0.8\log_2 0.8 = 0.722$. The gain is

$$
0.971 - \left(\tfrac{5}{10}\cdot 0 + \tfrac{5}{10}\cdot 0.722\right) = 0.610\ \text{bits}.
$$

*Right child.* The question $x_1 \le 4$ separates $\{(2,5), (3,4)\}$, one of each class with entropy $1$, from three examples of class 1. The gain is $0.722 - \tfrac25\cdot 1 = 0.322$.

*Last node.* The question $x_1 \le 2.5$ splits the remaining pair, and every leaf is pure.

![(a) The tree grown on the ten examples; each node gives its question and the number of examples of class 0 and class 1 that reach it. (b) The same tree as a division of the plane into four boxes. The lone circle at (3, 4) forces two extra questions and a narrow box of class 0.](../../../figures/machine-learning/classical-models/decision-tree-boxes.svg)

This procedure is **greedy**: each question is the best at that moment, with no look ahead. It need not give the smallest tree. For exclusive or, with the four points $(0,0)$ and $(1,1)$ in class 0 and $(0,1)$ and $(1,0)$ in class 1, every first question leaves half of each class on each side and has gain $0$. A learner that demands a positive gain stops at once, although two levels of questions would classify all four correctly.

In code, a leaf is a class and an internal node is a tuple `(feature, threshold, left, right)`, with features numbered from 0. The argument `m` will be needed for forests; here every question may use both features.

```python
import random
from math import log2

def entropy(labels):
    n = len(labels)
    return -sum(c / n * log2(c / n) for c in map(labels.count, set(labels)))

def best_split(rows, features):
    """rows are (features..., label); returns (gain, feature, threshold)."""
    labels, best = [r[-1] for r in rows], (0.0, None, None)
    for f in features:
        values = sorted({r[f] for r in rows})
        for lo, hi in zip(values, values[1:]):
            t = (lo + hi) / 2
            parts = [[r[-1] for r in rows if (r[f] <= t) == side] for side in (True, False)]
            gain = entropy(labels) - sum(len(p) / len(rows) * entropy(p) for p in parts)
            if gain > best[0] + 1e-12:
                best = (gain, f, t)
    return best

def grow(rows, m):
    """m: how many randomly chosen features each split may look at."""
    labels = [r[-1] for r in rows]
    k = len(rows[0]) - 1
    gain, f, t = best_split(rows, random.sample(range(k), m) if m < k else range(k))
    if f is None:
        return max(sorted(set(labels)), key=labels.count)
    return (f, t, grow([r for r in rows if r[f] <= t], m), grow([r for r in rows if r[f] > t], m))

def predict(tree, x):
    while isinstance(tree, tuple):
        f, t, left, right = tree
        tree = left if x[f] <= t else right
    return tree

data = [(1,3,0), (2,1,0), (2,5,1), (3,4,0), (4,2,0), (5,5,1), (5,1,0), (6,4,1), (7,2,0), (8,4,1)]
print(best_split(data, range(2)))
print(grow(data, 2))
```

```output
(0.6099865470109874, 1, 3.5)
(1, 3.5, 0, (0, 4.0, (0, 2.5, 1, 0), 1))
```

## Why one tree is unstable

Grown to the end, a tree gives zero training error whenever no two examples have the same features and different labels, provided the learner does not stop at a gain of zero. It does so by carving a box around each exception, whether the exception is a pattern or noise. In the example, one point at $(3,4)$ creates two of the three questions. This is [overfitting](../learning-foundations/overfitting-and-regularisation.md), and mostly of the high-variance kind. A different sample may change the root, and with it everything below.

One remedy is to restrain the tree, by limiting its depth, requiring a minimum number of examples in a leaf, or growing it fully and then **pruning** branches that do not help on validation data. The other is to average.

## Averaging many trees

Suppose $B$ predictors have the same variance $\sigma^2$ at a given input, and each pair has correlation $\rho$. The variance of their average is the sum of $B$ variances and $B(B-1)$ covariances $\rho\sigma^2$, divided by $B^2$:

$$
\frac{B\sigma^2 + B(B-1)\rho\sigma^2}{B^2} = \rho\,\sigma^2 + \frac{1-\rho}{B}\,\sigma^2 .
$$

For identical trees, $\rho = 1$, nothing is gained. For uncorrelated ones the variance falls as $1/B$. In between, adding trees removes the second term but leaves $\rho\sigma^2$: with $\rho = 0.3$ and $B = 100$ the variance is $0.307\,\sigma^2$, already close to the limit $0.3\,\sigma^2$. The bias of the average equals that of a single such tree. So the aim is trees that are individually flexible and as different from each other as possible.

A **random forest** creates the differences in two ways.

1. **Bagging** (bootstrap aggregating). Each tree is trained on $n$ examples drawn from the training set with replacement.
2. **Random features.** At every split, only $m$ randomly chosen features are considered. Without this, one strong feature would sit at the root of almost all the trees and keep them alike. A common choice for classification is $m \approx \sqrt d$ for $d$ features.

The forest predicts by majority vote, or by the mean for regression. Leo Breiman gave the method its present form in 2001, building on Tin Kam Ho's random decision forests of 1995.

Here the true rule is $x_1 + x_2 > 1$, two further features are irrelevant, and $10\%$ of the labels are flipped, so no rule can have an expected test error below $0.1$.

```python
def sample(n):
    rows = []
    for _ in range(n):
        x = [random.random() for _ in range(4)]
        y = int(x[0] + x[1] > 1)
        rows.append((*x, y if random.random() < 0.9 else 1 - y))
    return rows

random.seed(1)
train, test = sample(120), sample(1000)
error = lambda rule, rows: sum(rule(r) != r[-1] for r in rows) / len(rows)

tree = grow(train, 4)
print("one tree:", error(lambda x: predict(tree, x), train), error(lambda x: predict(tree, x), test))
forest = [grow(random.choices(train, k=len(train)), 2) for _ in range(101)]
vote = lambda x: int(sum(predict(t, x) for t in forest) > 50)
print("forest:  ", error(vote, train), error(vote, test))
print("its trees:", round(sum(error(lambda x: predict(t, x), test) for t in forest) / 101, 3))
```

```output
one tree: 0.0 0.237
forest:   0.0 0.201
its trees: 0.29
```

The columns are training and test error, and the last line is the mean test error of the forest's 101 trees taken singly. On average they are worse than the ordinary tree, since each sees fewer distinct examples and fewer features, yet their vote is better. This is one run on random data; another seed changes the numbers.

Bagging also gives a free estimate of the test error. A given example is missing from a bootstrap sample with probability $(1 - 1/n)^n$, which tends to $1/e \approx 0.368$. Predicting each example with only the trees that did not see it gives the **out-of-bag error**.

## Common mistakes

**Judging a forest by its training error.** It is $0$ above and says nothing. Use the out-of-bag error or [held-out data](../learning-foundations/model-evaluation-and-cross-validation.md).

**Fearing too many trees.** More trees bring the vote closer to its limit and do not by themselves cause overfitting. They cost time and memory.

**Scaling the features.** A question depends only on the order of the values, so an increasing transformation of a feature leaves the predictions on the training examples unchanged. This differs from [k-nearest neighbours](k-nearest-neighbours.md), where rescaling one feature can change the prediction.

**Extrapolating.** A regression tree predicts averages of training labels, so neither it nor a forest can predict beyond the range of labels it has seen.

**Reading importance scores as causes.** Scores based on the total gain favour features with many distinct values, and correlated features share or hide their importance.

## Connections

Trees draw boundaries as staircases of axis-parallel steps, whereas [logistic regression](logistic-regression.md) draws a single straight one, in any direction. The diagonal rule above is easy for the second and laborious for the first, and a rule made of thresholds is the opposite case. Forests keep the flexibility and lose the readability of a single tree. Boosting, another way to combine trees, grows small ones in sequence, each correcting its predecessors, and so attacks bias where bagging attacks variance.
