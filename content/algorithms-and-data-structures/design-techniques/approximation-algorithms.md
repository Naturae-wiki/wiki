---
id: algorithms-and-data-structures/design-techniques/approximation-algorithms
title: Approximation algorithms
summary: Fast algorithms for hard problems with a guaranteed ratio to the optimum.
prerequisites: [theory-of-computation/computational-complexity/np-completeness, algorithms-and-data-structures/design-techniques/greedy-algorithms]
tags: [algorithms, optimisation, np-hardness]
aliases: [algoritmi di approssimazione, algoritmi approssimati]
references:
  - title: "Approximation algorithm"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Approximation_algorithm
    license: CC-BY-SA-4.0
    note: Checked the ratio for minimisation and maximisation, the factor 2 for vertex cover, 3/2 for metric tours, and approximation schemes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many optimisation problems are [NP-hard](../../theory-of-computation/computational-complexity/np-completeness.md): unless $\mathrm P = \mathrm{NP}$, no polynomial-time algorithm finds the best solution of every instance. The delivery vans must leave in the morning all the same. An approximation algorithm gives up the word "best" and keeps the rest. It runs in polynomial time on every instance, and it comes with a theorem saying that its solution is never worse than the optimum by more than a stated factor. The theorem is what separates it from a rule of thumb that has merely worked so far.

## The guarantee

Consider a minimisation problem in which every solution has a positive cost. Let $\mathrm{OPT}(I)$ be the least cost for the instance $I$, and $A(I)$ the cost of the solution returned by the algorithm $A$. The algorithm is a **$\rho$-approximation**, with $\rho \ge 1$, if it runs in polynomial time and, for every instance,

$$
A(I) \le \rho \cdot \mathrm{OPT}(I) .
$$

For a maximisation problem the condition is $A(I) \ge \mathrm{OPT}(I)/\rho$. Some authors quote the number $1/\rho$ in that case, so "a $\tfrac12$-approximation" and "a 2-approximation" for a maximum mean the same.

There is an apparent obstacle: how can one compare with an optimum that cannot be computed? The way out is a **lower bound**. Find a quantity $L$ that is easy to reason about and satisfies $L \le \mathrm{OPT}$, then show $A \le \rho L$. The optimum itself never has to be known. Both proofs below have this shape.

## Vertex cover within a factor of 2

A **vertex cover** of a graph is a set of vertices that contains at least one end of every edge: guards at crossroads who together watch every street. Finding the smallest one is NP-hard. The algorithm goes through the edges and, whenever it meets one that is not covered yet, takes *both* its ends.

```python
def cover(edges):
    chosen = set()
    for u, v in edges:
        if u not in chosen and v not in chosen:
            chosen |= {u, v}
    return chosen

edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 5)]
print(cover(edges))
print(cover([(2, 5)] + edges[:5]))
```

```output
{1, 2, 3, 4, 5, 6}
{2, 3, 4, 5}
```

**Theorem.** The set returned is a vertex cover with at most $2\,\mathrm{OPT}$ vertices.

*Proof.* It is a cover, since an edge is passed over only if one of its ends is already chosen, and vertices are never removed. Let $M$ be the set of edges whose ends were taken. No two of them share a vertex, because the second would have been covered already. Any vertex cover, the smallest included, must contain an end of each edge of $M$, and these ends are all different. So $\mathrm{OPT} \ge |M|$. The algorithm returns $2|M|$ vertices, and $2|M| \le 2\,\mathrm{OPT}$. $\blacksquare$

On the example, the first order takes the edges 1–2, 3–4 and 5–6, and hence all six vertices. Three are enough, for instance 1, 3 and 5, and the three disjoint edges prove that two are not. The factor 2 is attained, so the analysis cannot be improved for this algorithm. The second order starts with the edge 2–5 and returns four vertices, which shows that a good run is possible but not promised.

![Two instances where the guarantees are attained. Panel (a): the algorithm takes both ends of the three thick edges, six vertices in all, while three suffice; chosen vertices are shaded with a thick rim. Panel (b): with six jobs of length 1 followed by one of length 3, list scheduling finishes at time 5 and the best schedule at time 3.](../../../figures/algorithms-and-data-structures/design-techniques/approximation-examples.svg)

Taking both ends looks wasteful, and one is tempted to pick the vertex that covers the most uncovered edges instead. This [greedy](greedy-algorithms.md) rule is often good, but there are graphs on which its ratio exceeds any constant, growing like the logarithm of the number of vertices (a known result, quoted here without proof). The wasteful rule has the better guarantee because each step also contributes to the lower bound.

## Scheduling on identical machines

There are $m$ identical machines and jobs of lengths $p_1, \dots, p_n > 0$. Each job runs on one machine without interruption, and the aim is to finish the last job as early as possible. The problem is NP-hard even for $m = 2$, since it includes the question whether a list of numbers can be split into two parts of equal sum.

**List scheduling** takes the jobs in the given order and assigns each to a machine that becomes free first.

**Theorem.** List scheduling finishes at a time at most $\left(2 - \tfrac1m\right)\mathrm{OPT}$.

*Proof.* Two lower bounds hold: $\mathrm{OPT} \ge \tfrac1m\sum_j p_j$, because the work has to be shared among $m$ machines, and $\mathrm{OPT} \ge p_j$ for each $j$, because a job cannot be split. Let $k$ be a job that finishes last, and $s$ its starting time. No machine was free before $s$, or $k$ would have started earlier. So the $m$ machines did at least $ms$ units of work on jobs other than $k$, which gives $ms \le \sum_j p_j - p_k$. The finishing time is

$$
s + p_k \le \frac1m \sum_j p_j + \left(1 - \frac1m\right) p_k \le \mathrm{OPT} + \left(1 - \frac1m\right)\mathrm{OPT} . \qquad \blacksquare
$$

**By hand.** With $m = 3$ and lengths 1, 1, 1, 1, 1, 1, 3, the six short jobs fill the machines up to time 2, and the long one runs from 2 to 5. The optimum is 3: the long job alone, and three short ones on each of the other machines. The ratio is $\tfrac53 = 2 - \tfrac13$, exactly the bound.

For $m = 1$ the bound is 1, as it should be: on one machine every order without pauses finishes at the same time. The bad case also suggests a remedy. If the jobs are first sorted from longest to shortest, the long job is placed first and the result is 3. With sorting, the guarantee is known to improve to $\tfrac43 - \tfrac1{3m}$, which we do not prove here.

## When no ratio is possible

The yes or no versions of NP-complete problems stand or fall together: a polynomial algorithm for one gives one for all. Under approximation the corresponding optimisation problems behave very differently. In the **travelling salesman problem**, distances are given between every two of $n$ cities, and the shortest closed tour visiting each city once is sought.

**Theorem.** If $\mathrm P \neq \mathrm{NP}$, no $\rho$-approximation exists for the travelling salesman problem with arbitrary distances, for any constant $\rho$.

*Proof.* Suppose there is one; we may round $\rho$ up to an integer. We use it to decide whether a graph with $n \ge 3$ vertices has a Hamiltonian cycle, an NP-complete problem. Let the vertices be cities. Give two cities the distance 1 if they are joined by an edge and $\rho n + 1$ otherwise. If the graph has a Hamiltonian cycle, a tour of length $n$ exists, and the algorithm returns one of length at most $\rho n$. If not, every tour uses at least one non-edge and is longer than $\rho n$. Comparing the answer with $\rho n$ decides the question in polynomial time, which contradicts $\mathrm P \neq \mathrm{NP}$. $\blacksquare$

The huge distances violate the triangle inequality. If the distances satisfy it, as distances on a map do, the proof breaks down, and an algorithm with ratio $\tfrac32$ is known. The extra assumption, not a cleverer algorithm for the same problem, makes the difference.

At the other extreme are problems with a **polynomial-time approximation scheme**: for each fixed $\varepsilon > 0$, a polynomial algorithm with ratio $1 + \varepsilon$. The knapsack problem has one. The price is a running time that grows as $\varepsilon$ shrinks. Vertex cover lies in between. No polynomial algorithm with a constant ratio below 2 is known, and none exists if a statement called the unique games conjecture is true together with $\mathrm P \ne \mathrm{NP}$.

## Common mistakes

**Carrying a ratio through a reduction.** The vertices outside a cover form an independent set, one without internal edges, so a *smallest* cover gives a *largest* independent set. In the example the optimum for both is 3. But the cover with six vertices, within a factor 2, leaves an independent set with no vertices at all. Reductions that preserve exact solutions need not preserve ratios.

**Taking the ratio for the typical error.** It is a bound for the worst instance. On a given instance the lower bound from the proof often gives better information: a cover with $2|M|$ vertices is accompanied by the certificate $\mathrm{OPT} \ge |M|$.

**Calling a tested heuristic an approximation algorithm.** Being within 5% of the optimum on a hundred examples is useful to know, but it says nothing about the next one.

**Confusing ratio and difference.** A ratio of 2 allows an excess of 3 when the optimum is 3, and of 3000 when it is 3000.

## Where this fits

NP-completeness explains why the exact problem is probably out of reach; this page describes one of the ways to go on. The others are exact search with pruning, as in [branch and bound](backtracking-and-branch-and-bound.md), and restricting the instances. Lower bounds for harder cases often come from [linear programming](linear-programming.md): dropping the requirement that the solution be made of whole numbers can improve the optimum but never make it worse, and gives a bound that can be computed in polynomial time.
