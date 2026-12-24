---
id: machine-learning/classical-models/k-means-clustering
title: k-means clustering
summary: Grouping unlabelled points around centres by alternating assignment and averaging.
prerequisites: [machine-learning/learning-foundations/supervised-learning]
tags: [machine-learning, clustering, unsupervised-learning]
aliases: [algoritmo k-means, clustering k-means, algoritmo di Lloyd]
references:
  - title: "k-means clustering"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/K-means_clustering
    license: CC-BY-SA-4.0
    note: Checked the objective, Lloyd's algorithm and its convergence, NP-hardness, the k-means++ guarantee and the limitations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In [supervised learning](../learning-foundations/supervised-learning.md) every example comes with the answer. Often there are no answers, only points: customers described by their purchases, pixels described by their colours. Clustering looks for groups in such data. The k-means method describes each group by one point, its centre, and asks for the $k$ centres that lie as close as possible to the data. If we knew the groups, the centres would be easy to find; if we knew the centres, the groups would be easy to find. The algorithm guesses the centres and then alternates between the two easy problems.

## The objective

Let $\vec x_1, \dots, \vec x_n$ be points in $\mathbb{R}^d$ and let $k$ be a chosen number of clusters. We look for centres $\vec c_1, \dots, \vec c_k$ and a label $a_i \in \{1, \dots, k\}$ for every point that minimise the sum of squared distances

$$
J = \sum_{i=1}^{n} |\vec x_i - \vec c_{a_i}|^2 .
$$

$J$ is called the within-cluster sum of squares, or inertia. It is measured in the squared units of the data, and dividing it by $n$ gives the mean squared error made when every point is replaced by its centre.

Finding the global minimum is hard: the problem is NP-hard in general dimension even for $k = 2$, and in the plane when $k$ is part of the input. In practice one uses a fast method that finds a good solution without a promise that it is the best.

## Lloyd's algorithm

Start from some centres, for instance $k$ distinct data points chosen at random, and repeat two steps.

1. **Assignment.** Give each point the label of its nearest centre.
2. **Update.** Move each centre to the mean of the points that carry its label.

Stop when an assignment step changes no label. Each round computes $nk$ distances in $d$ dimensions, so it costs $O(nkd)$ operations.

Both steps are exact solutions of half of the problem. With the centres fixed, each term of $J$ depends on one label only, so choosing the nearest centre for every point minimises $J$ over the labels. With the labels fixed, consider one cluster of $m$ points with mean $\vec\mu$. For any candidate centre $\vec c$, write $\vec x - \vec c = (\vec x - \vec\mu) + (\vec\mu - \vec c)$ and expand the square:

$$
\sum |\vec x - \vec c|^2 = \sum |\vec x - \vec\mu|^2 + 2(\vec\mu - \vec c)\cdot\sum(\vec x - \vec\mu) + m\,|\vec\mu - \vec c|^2 .
$$

The middle sum vanishes, because deviations from the mean add up to zero. What remains is smallest when $\vec c = \vec\mu$, and this is why the centre is the mean. The argument uses squared Euclidean distance: for the sum of unsquared distances the mean is in general not the minimiser.

## Why it stops

Neither step can increase $J$. Suppose ties are broken in favour of the label a point already has. Then a label changes only if the new centre is strictly nearer, so every round that changes a label strictly lowers $J$. After an update step $J$ is determined by the labels alone, so no labelling can occur twice, and there are at most $k^n$ labellings. The algorithm therefore stops after finitely many rounds.

That bound says nothing useful about speed. Special inputs are known that need a number of rounds larger than any polynomial in $n$, but on ordinary data the first dozen or so rounds usually bring most of the improvement.

The point where it stops is one that neither step can improve. It need not be the global minimum.

## Worked example

Take the six points $(1,1)$, $(1,3)$, $(2,2)$, $(5,2)$, $(6,4)$, $(7,3)$ with $k = 2$, and start badly, with both centres on the left: $\vec c_1 = (1,1)$ and $\vec c_2 = (2,2)$.

In the first assignment only $(1,1)$ is nearest to $\vec c_1$. The point $(1,3)$ is at squared distance $4$ from $\vec c_1$ and $2$ from $\vec c_2$, so it goes with the other four. The squared distances add up to $0 + 2 + 0 + 9 + 20 + 26 = 57$. In the update $\vec c_1$ stays at $(1,1)$ and $\vec c_2$ moves to the mean of five points, $(21/5, 14/5) = (4.2, 2.8)$, which lowers $J$ to $29.6$.

In the second assignment $(1,3)$ and $(2,2)$ change sides: $(2,2)$ is at squared distance $2$ from $\vec c_1$ and $2.2^2 + 0.8^2 = 5.48$ from $\vec c_2$. Now $J = 19.84$. The means become $(4/3, 2)$ and $(6, 3)$, with $J = 20/3 \approx 6.67$. The third assignment changes nothing, and the algorithm stops.

![The three assignment steps of the worked example. The dashed line contains the points equally far from both centres. Between the panels each centre moves to the mean of its points, the line follows, and J falls from 57 to 19.84 to 6.67.](../../../figures/machine-learning/classical-models/k-means-steps.svg)

The same computation in code:

```python
def dist2(p, q):
    return sum((a - b) ** 2 for a, b in zip(p, q))

def kmeans(points, centres):
    labels = None
    while True:
        new = [min(range(len(centres)), key=lambda j: dist2(p, centres[j])) for p in points]
        J = sum(dist2(p, centres[j]) for p, j in zip(points, new))
        print(new, round(J, 2))
        if new == labels:
            return centres, labels
        labels = new
        for j in range(len(centres)):
            group = [p for p, l in zip(points, labels) if l == j]
            if group:                      # an empty cluster keeps its old centre
                centres[j] = tuple(sum(c) / len(group) for c in zip(*group))

points = [(1, 1), (1, 3), (2, 2), (5, 2), (6, 4), (7, 3)]
kmeans(points, [(1, 1), (2, 2)])
```

```output
[0, 1, 1, 1, 1, 1] 57
[0, 0, 0, 1, 1, 1] 19.84
[0, 0, 0, 1, 1, 1] 6.67
```

## The start matters

Place four points at the corners of a rectangle: $(0,0)$, $(0,1)$, $(4,0)$, $(4,1)$. Two centres at $(0, 0.5)$ and $(4, 0.5)$ give $J = 4 \times 0.25 = 1$. But if the algorithm starts from $(2,0)$ and $(2,1)$, the two lower points go to the first centre, the two upper points to the second, and the means are again $(2,0)$ and $(2,1)$. It stops at once with $J = 4 \times 4 = 16$. Stretching the rectangle makes this ratio as large as we like, so a single run comes with no guarantee.

Two remedies are common. One is to run the algorithm from several random starts and keep the result with the smallest $J$. The other is a more careful start called k-means++: choose the first centre uniformly among the data points, then choose each further centre among the points with probability proportional to the squared distance from the nearest centre already chosen. This tends to spread the centres out, and the expected value of $J$ is then within a factor $O(\log k)$ of the optimum.

## Choosing k, and the limits of the method

The minimum of $J$ cannot rise when $k$ grows, since one more centre can always be placed without harming any point. With $k = n$ distinct points it reaches $0$. So $J$ on its own cannot choose $k$. People often plot $J$ against $k$ and look for a bend beyond which the gain becomes small, but the bend may be unclear, and the purpose of the grouping should have a say.

The boundary between two clusters is the set of points equally far from two centres, a straight line in the plane and a hyperplane in general. Every cluster is therefore the part of the data inside a convex cell. Two interlocking crescents, or a ring around a blob, cannot be recovered in this way. Clusters of very different spread that lie close together are often cut in the wrong place too, because the boundary lies halfway between the centres however wide each group is.

## Common mistakes

- **Mixing units.** Distances add the coordinates together, so a variable measured in grams outweighs the same variable in kilograms. Variables with different units are usually rescaled first.
- **Reading clusters as discoveries.** The algorithm returns $k$ groups even for points spread uniformly. That it found groups is no evidence that groups exist.
- **Confusing it with k-nearest neighbours.** That method predicts labels from labelled examples, and its $k$ counts neighbours; here $k$ counts clusters and there are no labels to learn from.

## Connections

The label of the nearest centre is a very short description of a point. [Principal component analysis](principal-component-analysis.md) also compresses data without using labels and minimises a squared error too, but it replaces each point by its projection on a few directions instead of by one of $k$ centres.
