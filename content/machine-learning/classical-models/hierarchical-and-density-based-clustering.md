---
id: machine-learning/classical-models/hierarchical-and-density-based-clustering
title: Hierarchical and density-based clustering
summary: Grouping points by merging the nearest or by following dense regions.
prerequisites: [machine-learning/classical-models/k-means-clustering]
tags: [machine-learning, clustering, unsupervised-learning]
aliases: [clustering gerarchico, clustering basato sulla densità, DBSCAN]
references:
  - title: "Minimum spanning tree - Kruskal's algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/mst_kruskal.md
    license: CC-BY-SA-4.0
    note: Checked only the merging order of Kruskal's algorithm, used for the link with single linkage.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [k-means method](k-means-clustering.md) needs the number of clusters in advance and describes each one by its centre. Both can be wrong for the data: two interlocking crescents have centres that say little about them, and an outlier must be assigned somewhere. This page presents two other ideas of what a cluster is. Hierarchical clustering merges the closest groups step by step and records the whole history, so that the number of clusters can be chosen later. Density-based clustering calls a cluster any region where points are crowded together, whatever its shape, and leaves isolated points out.

## Merging from the bottom up

**Agglomerative clustering** starts with each of the $n$ points as its own cluster. At each step it merges the two closest clusters, until one remains after $n-1$ merges. The distance between points is given; the distance between clusters, called the **linkage**, has to be chosen. For clusters $A$ and $B$ common choices are

$$
d_\text{single}(A,B)=\min_{a\in A,\,b\in B} d(a,b), \qquad
d_\text{complete}(A,B)=\max_{a\in A,\,b\in B} d(a,b),
$$

and average linkage, the mean of all the distances between a point of $A$ and a point of $B$. Ward's method instead merges the pair that increases the within-cluster sum of squares least, which makes it the closest relative of k-means.

The history is drawn as a **dendrogram**: a tree whose leaves are the points and whose joints are placed at the height of the merge. Cutting it at height $h$ keeps the merges below $h$ and gives a clustering.

## Six numbers, two trees

Take the points $0, 1, 3, 8, 12, 19$ on a line.

With **single linkage** the distance between neighbouring groups is the gap between them. The gaps are $1, 2, 5, 4, 7$. The merges are therefore $\{0,1\}$ at $1$, then $\{0,1,3\}$ at $2$, $\{8,12\}$ at $4$, $\{0,1,3,8,12\}$ at $5$, and everything at $7$.

With **complete linkage** the first three merges create the same groups, but $\{0,1,3\}$ now has height $3$, the distance from $0$ to $3$. For the next step compare the remaining groups: $\{0,1,3\}$ and $\{8,12\}$ are $12$ apart, from $0$ to $12$, while $\{8,12\}$ and $\{19\}$ are $11$ apart. So $19$ joins $\{8,12\}$ at height $11$, and the last merge is at $19$.

![Dendrograms of the same six numbers under single and complete linkage, with the merge distance at each joint. Asked for two clusters, single linkage isolates the value 19, while complete linkage groups it with 8 and 12.](../../../figures/machine-learning/classical-models/linkage-dendrograms.svg)

Cut to leave two clusters, the trees disagree: $\{0,1,3,8,12\},\{19\}$ against $\{0,1,3\},\{8,12,19\}$. Neither answer is an error. Single linkage asks whether one can walk through a cluster in small steps, and complete linkage asks for a small diameter.

## Why the tree does not cross itself

A dendrogram makes sense if merge heights never decrease. For single and complete linkage this can be proved. Suppose $A$ and $B$ are merged at distance $h$, the smallest at that moment. For any other cluster $C$, both $d(A,C)$ and $d(B,C)$ are at least $h$. After the merge,

$$
d_\text{single}(A\cup B,C)=\min\big(d(A,C),d(B,C)\big)\ge h,
$$

and complete linkage has the maximum in the same place, which is also at least $h$. Distances between clusters not involved are unchanged. So the next merge is at height $h$ or more. Average linkage gives a weighted mean of the two numbers, and the argument still holds. It can fail for other choices, such as the distance between centroids.

The update formula also saves work, because the new distances come from the old ones. Storing all pairwise distances takes memory of order $n^2$, which limits the method to moderate $n$. Single linkage has a further interpretation: treat the points as vertices of a complete graph weighted by distance. Kruskal's algorithm for the [minimum spanning tree](../../algorithms-and-data-structures/graph-algorithms/minimum-spanning-trees.md) then joins components in the order of the single-linkage merges, up to ties.

## Following dense regions

**DBSCAN** has two parameters, a radius $\varepsilon$ and a count $m$, often called minPts. The neighbourhood of a point consists of all data points within distance $\varepsilon$, itself included.

- A **core point** has at least $m$ points in its neighbourhood.
- A **border point** is not core but lies within $\varepsilon$ of a core point.
- Any other point is **noise**.

Join two core points whenever they are within $\varepsilon$ of each other. The connected components of this graph are the cores of the clusters, and each border point is attached to the cluster of a core point near it. An implementation starts at an unvisited core point, collects its neighbours, and continues the search from those that are core. Border points are collected but not expanded.

## Thirteen points by hand

Let $\varepsilon=1.5$ and $m=4$. The points are the square $(1,1),(1,2),(2,1),(2,2)$ with $(3,3)$; the square $(5,4),(5,5),(6,4),(6,5)$ with $(7,6)$ and $(7,3)$; and the separate points $(8,1)$ and $(2,5)$.

Within a unit square the distances are $1$ and $\sqrt2\approx1.41$, both below $1.5$, so each corner sees at least four points and is core. The point $(3,3)$ is $\sqrt2$ from $(2,2)$ and at least $\sqrt5\approx2.24$ from everything else. It sees two points, itself and one core point, and is a border point. The same holds for $(7,6)$ and $(7,3)$. The point $(8,1)$ is $\sqrt5$ from its nearest neighbour $(7,3)$ and is noise, as is $(2,5)$. The distance from $(3,3)$ to $(5,4)$ is also $\sqrt5$, so the two groups remain separate. The result is two clusters, with five and six points, and two noise points. The number two was not supplied.

![The thirteen points with the number of points in each neighbourhood. Blue circles with a thick rim are core points, joined when they are within 1.5 of a neighbour; white circles are border points and dashed squares are noise.](../../../figures/machine-learning/classical-models/dbscan-roles.svg)

The limiting cases show the role of $\varepsilon$. If it is smaller than every distance and $m\ge2$, all points are noise. If it exceeds the largest distance and $m\le n$, all points form one cluster. With $m=1$ or $m=2$ every group is a component of the graph joining points within $\varepsilon$, which is what single linkage gives when the tree is cut just above $\varepsilon$; for $m=2$ the isolated points are called noise.

Larger $m$ is the improvement over single linkage. A thin row of stray points between two groups makes single linkage merge them, an effect known as chaining. For DBSCAN such points usually have too few neighbours to be core, so they do not form a bridge.

## Common mistakes

- **Reading a dendrogram from left to right.** Only the height of the joint that connects two leaves gives their merge distance. The two branches at any joint can be exchanged, so adjacent leaves need not be similar.
- **Forgetting the units.** Both methods depend on distances, so a column with large numbers dominates. See [preparing data for learning](../learning-foundations/feature-engineering.md).
- **Using one $\varepsilon$ for unequal densities.** A radius that suits a sparse cluster may fuse two dense ones, and a smaller radius turns the sparse one into noise. No single value may work.
- **Taking noise as an error label.** It means only that few points are nearby at the chosen scale.
- **Assuming that the output is unique.** Core points and noise are determined by the data and parameters, but a border point near cores of two clusters goes to one or the other according to the order of processing. Ties in distance can also change a hierarchical tree.

## Choosing among the methods

Compact groups of similar spread and a known number suit k-means. A hierarchy is informative when groups contain subgroups, as in classifications of species, and $n$ is moderate. DBSCAN suits irregular shapes and outliers when densities are similar and the dimension is low. In high dimension distances tend to become alike, and "dense" loses much of its meaning. Every method here returns some grouping even when no real one exists, so stability under small changes of the data or parameters is worth checking. Another alternative, clusters with soft membership, is developed in the page on Gaussian mixtures.
