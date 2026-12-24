---
id: algorithms-and-data-structures/computational-geometry/closest-pair-of-points
title: Closest pair of points
summary: Finding the two nearest of n points without comparing all pairs, by divide and conquer and a packing argument for the strip around the dividing line.
prerequisites: [algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem, algorithms-and-data-structures/computational-geometry/convex-hull]
tags: [algorithms, computational-geometry, divide-and-conquer]
aliases: [coppia di punti più vicina, coppia più vicina]
references:
  - title: "Finding the nearest pair of points"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/nearest_points.md
    license: CC-BY-SA-4.0
    note: Checked the strip, the constant number of candidates per point, the O(n log n) recurrence, the lower bound and the grid method.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Given $n$ points in the plane, which two are nearest to each other? The direct answer measures all $n(n-1)/2$ distances. For points on a line there is a shortcut: sort them, and the nearest two are adjacent. In the plane no single order has this property, since two points with almost equal $x$ can be far apart in $y$. The idea that rescues the shortcut is that points cannot crowd together: once we know that all points on one side of a line are at least $\delta$ apart, only a few of them fit in a small box. This turns a search over pairs into a short scan.

## The problem and the recursive plan

Let the points be $p_1, \dots, p_n$ with $n \ge 2$, and let the distance be Euclidean. We look for

$$
\delta^* = \min_{i \ne j} |p_i - p_j|
$$

and a pair that attains it. The minimum can be found on squared distances, which avoids square roots and keeps integer input exact.

Follow the pattern of [divide and conquer](../foundations/divide-and-conquer-and-the-master-theorem.md). Sort the points by $x$ and cut the list in the middle, with a vertical line $x = m$ through the last point of the left half. Solve each half recursively, obtaining smallest distances $\delta_L$ and $\delta_R$, and set $\delta = \min(\delta_L, \delta_R)$. The answer is either $\delta$ or the distance of a pair with one point in each half. There are about $n^2/4$ such mixed pairs, so if we measured them all the recurrence would be $T(n) = 2T(n/2) + \Theta(n^2)$, which is $\Theta(n^2)$ again. The gain must come from the combining step.

## Why the combining step is linear

A mixed pair matters only if its distance is less than $\delta$. Then each of its points is at a horizontal distance less than $\delta$ from the line $x = m$, because the segment that joins them crosses or touches that line. So only the points of the **strip** $|x - m| < \delta$ are candidates. This alone does not help in the worst case, since all the points may lie in the strip. The second restriction is vertical.

**Claim.** Take a point $p$ of the strip at height $y$. The strip contains at most 7 other points with height between $y$ and $y + \delta$.

**Proof.** These points lie in a rectangle of width $2\delta$ and height $\delta$, with its base at height $y$. The line $x = m$ divides it into two squares of side $\delta$, one for the points of the left half and one for those of the right half. Divide each into four squares of side $\delta/2$. Two points in the same small square are at most its diagonal apart, which is

$$
\frac{\delta}{2}\sqrt 2 = \frac{\delta}{\sqrt 2} < \delta .
$$

But two points of the same half are at least $\delta_L$ or $\delta_R$ apart, hence at least $\delta$. So each small square holds at most one point of its own half, and the rectangle holds at most 8 in all, including $p$. $\blacksquare$

List the strip by increasing $y$. For each point, compare it with those that follow it, and stop as soon as the difference in height reaches $\delta$. By the claim each point is compared with at most 7 others. Every mixed pair closer than $\delta$ is seen, from its lower point. The scan is linear, provided that the strip is already sorted by $y$.

![Eight points divided by the vertical line x = 5. The best distance within a half is the square root of 13, about 3.61, which fixes the width of the shaded strip. Only the five points inside the strip are compared again, and the pair (5, 4), (6, 5) across the line is the closest.](../../../figures/algorithms-and-data-structures/computational-geometry/closest-pair-strip.svg)

## Cost

If the strip is sorted from scratch at every level, the combining step costs $O(n \log n)$ and the recurrence gives $O(n \log^2 n)$. The extra logarithm disappears if each call returns its points sorted by $y$: the caller merges two sorted lists in linear time, as [merge sort](../searching-and-sorting/merge-sort.md) does, and picks out the strip in order. Then

$$
T(n) = 2T(n/2) + \Theta(n), \qquad T(n) = \Theta(n \log n),
$$

and the initial sorting by $x$ is within the same bound.

In the algebraic decision tree model, where the program branches on the signs of polynomials in the coordinates, this cannot be improved by more than a constant factor. The reason is a reduction: to decide whether $n$ numbers $a_1, \dots, a_n$ are all distinct, find the closest pair among the points $(a_i, 0)$ and see whether its distance is zero. Deciding distinctness needs $\Omega(n \log n)$ operations in this model, so the closest pair does too.

## A worked example

Take the eight points, already sorted by $x$,

$$
(0,3),\ (2,7),\ (3,1),\ (5,4)\ \big|\ (6,5),\ (8,1),\ (9,8),\ (12,4).
$$

In the left half the six squared distances are 20, 13, 26, 37, 18 and 13, so $\delta_L^2 = 13$. In the right half they are 20, 18, 37, 50, 25 and 25, so $\delta_R^2 = 18$. Hence $\delta = \sqrt{13} \approx 3.61$.

The dividing line is $x = 5$, and the strip runs from $1.39$ to $8.61$. It contains five points; by increasing $y$ they are

$$
(3,1),\ (8,1),\ (5,4),\ (6,5),\ (2,7).
$$

Start from $(3,1)$: the squared distance to $(8,1)$ is 25 and to $(5,4)$ is 13, neither below 13; the next point is 4 higher, more than $\delta$, so stop. From $(8,1)$: to $(5,4)$ it is 18; the next is again 4 higher. From $(5,4)$: to $(6,5)$ it is $1 + 1 = 2$, a new minimum, and $\delta$ drops to $\sqrt 2 \approx 1.41$. The next point is 3 higher, so stop. From $(6,5)$: the next point is 2 higher, so stop. The closest pair is $(5,4)$ and $(6,5)$, at distance $\sqrt 2$. The combining step measured 4 distances, against $4 \times 4 = 16$ mixed pairs.

## The algorithm in code

The function returns the smallest squared distance, a pair that attains it, and the points sorted by $y$.

```python
from heapq import merge

def closest(points):
    def solve(p):                       # p is sorted by x
        if len(p) == 1:
            return (float("inf"), None), p
        half = len(p) // 2
        m = p[half - 1][0]
        left, by_y1 = solve(p[:half])
        right, by_y2 = solve(p[half:])
        best = min(left, right, key=lambda b: b[0])
        by_y = list(merge(by_y1, by_y2, key=lambda q: q[1]))
        strip = [q for q in by_y if (q[0] - m) ** 2 < best[0]]
        for i, a in enumerate(strip):
            for b in strip[i + 1:i + 8]:
                if (b[1] - a[1]) ** 2 >= best[0]:
                    break
                d2 = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
                if d2 < best[0]:
                    best = (d2, (a, b))
        return best, by_y
    return solve(sorted(points))[0]

print(closest([(0, 3), (2, 7), (3, 1), (5, 4), (6, 5), (8, 1), (9, 8), (12, 4)]))
print(closest([(1, 1), (4, 5), (1, 1)]))
```

```output
(2, ((5, 4), (6, 5)))
(0, ((1, 1), (1, 1)))
```

The second call is a limiting case: if a point is repeated, the smallest distance is zero, the strip becomes empty at every later level, and the answer is still right.

## Common mistakes

The bound of 7 compares a point with those that follow it in the order of $y$. Comparing with the next 7 in the order of $x$, or in a strip that has not been sorted, has no justification and misses pairs.

The packing argument needs the recursion to have been completed first. It is the knowledge that each half is $\delta$-separated that limits the number of points in the box; in an arbitrary set, any number of points can fit there.

It is tempting to reuse the [convex hull](convex-hull.md). The *farthest* pair is always formed by two hull vertices (or can be chosen so), but the closest pair may well be in the interior, as in the example above, where $(5,4)$ and $(6,5)$ are both interior points. The hull says nothing about it.

Finally, the constant 7 is a bound, not a typical count. In practice the test on the height stops the inner loop much earlier, and it is that test, not the constant, that should be written first.

## Other methods and extensions

The lower bound does not apply to programs that may round coordinates down to integers and use [hash tables](../data-structures/hash-tables.md). Randomised methods that place the points in a grid whose cells have a side close to the smallest distance, and compare points in the same or adjacent cells, run in expected linear time.

The recursive method extends to any fixed dimension, with a packing constant that grows exponentially with the dimension. To find the nearest neighbour of *every* point in the plane, a richer structure is better: the [Delaunay triangulation](voronoi-diagrams-and-delaunay-triangulation.md) joins each point to its nearest neighbour, so its edges contain the closest pair. A [sweep line](sweep-line-algorithms.md) also solves the problem in $O(n \log n)$ time, keeping in a search tree the points less than $\delta$ behind the line.
