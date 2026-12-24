---
id: algorithms-and-data-structures/computational-geometry/convex-hull
title: Convex hull
summary: The smallest convex region around a set of points, found by sorting and turning.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/merge-sort, geometry/vector-algebra/cross-product]
tags: [computational-geometry, algorithms, sorting]
aliases: [inviluppo convesso, involucro convesso]
references:
  - title: "Convex Hull construction"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/convex-hull.md
    license: CC-BY-SA-4.0
    note: Checked Graham's scan, the monotone chain algorithm, the orientation test and the O(N log N) bound.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Drive nails into a board and stretch a rubber band around them all. When it is released it snaps tight against the outermost nails and forms a polygon; the nails inside do not touch it. That polygon is the boundary of the convex hull. It is a useful summary of a point set: two objects whose hulls do not meet cannot collide, and the two points of a set that are farthest apart are both corners of its hull. An algorithm cannot stretch a band, but it can walk around the points in order and insist on turning always the same way.

## Definition

A region of the plane is **convex** if, for any two of its points, it contains the whole segment between them. The **convex hull** of a finite set $S$ is the intersection of all convex regions that contain $S$. An intersection of convex regions is convex, because a segment between two common points lies in each region. So the hull is itself convex, contains $S$, and is contained in every other convex region that does: it is the smallest.

If the points do not all lie on one line, the hull is a convex polygon whose corners belong to $S$. To compute the hull means to list these corners in order around the boundary, here anticlockwise, leaving out the points that lie in the interior or in the middle of a side. If all the points are on one line the hull shrinks to a segment, and a single point is its own hull.

## The orientation test

The geometric work is done by one test. For points $o$, $a$, $b$ compute the third component of the [cross product](../../geometry/vector-algebra/cross-product.md) of $a - o$ and $b - o$:

$$
\text{turn}(o, a, b) = (a_x - o_x)(b_y - o_y) - (a_y - o_y)(b_x - o_x).
$$

It is positive if the path from $o$ to $a$ to $b$ turns left, negative if it turns right, and zero if the points are collinear. Its absolute value is twice the area of the triangle. No angles, divisions or square roots are needed, so with integer coordinates the result is exact.

A polygon traversed anticlockwise that goes round once is convex when it turns left at each corner. This suggests the algorithm: build the chain of corners step by step, and when a new point produces a turn that is not to the left, delete corners until it does.

## The monotone chain algorithm

Sort the points by $x$, and by $y$ among equal $x$. The first point $p$ and the last point $q$ in this order are corners of the hull, and they split its boundary into a **lower chain** from $p$ to $q$ and an **upper chain** from $q$ back to $p$.

To build the lower chain, read the points in sorted order and keep a stack. Before pushing a new point $c$, look at the top two entries $a$, $b$. While $\text{turn}(a, b, c) \le 0$, pop $b$. Then push $c$. The upper chain is obtained by the same procedure on the points in reverse order. Join the two chains, dropping the last point of each because it is the first of the other.

```python
def turn(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def half(points):
    chain = []
    for c in points:
        while len(chain) >= 2 and turn(chain[-2], chain[-1], c) <= 0:
            chain.pop()
        chain.append(c)
    return chain[:-1]

def convex_hull(points):
    points = sorted(set(points))
    if len(points) <= 2:
        return points
    return half(points) + half(points[::-1])

S = [(0, 1), (1, 0), (1, 3), (2, 2), (3, 1), (3, 4), (4, 0), (5, 3)]
print(convex_hull(S))
```

```output
[(0, 1), (1, 0), (4, 0), (5, 3), (3, 4), (1, 3)]
```

## Why it is correct

First, a popped point is not a corner of the lower chain. When $b$ is popped, the points $a$, $b$, $c$ come in sorted order and do not turn left, so $b$ lies on or above the segment from $a$ to $c$. (If all three have the same $x$, they are collinear and $b$ lies between the other two.) The segment belongs to the hull, so $b$ is not a corner on its lower side.

Second, what remains is the lower chain. The final stack runs from $p$ to $q$ in sorted order and turns left at each intermediate point, so it is the graph of a convex function, apart from a possible vertical last side. No point of $S$ lies below it. This is an invariant of the loop: a pushed point is on the chain, and replacing the sides $ab$ and $bc$ by $ac$ when $b$ is on or above $ac$ moves the chain down or leaves it in place, so points that were on or above it still are. A chain with corners in $S$, convex, from $p$ to $q$ and with no point below it is the lower boundary of the hull. The upper chain follows by turning the picture through $180^\circ$.

## A run by hand

In the example the eight points are already sorted. The first three, $(0,1)$, $(1,0)$ and $(1,3)$, turn left, since $1\cdot 2 - (-1)\cdot 1 = 3$, and all stay on the stack. The next is $(2,2)$: the turn at $(1,3)$ is $0\cdot 2 - 3\cdot 1 = -3$, so $(1,3)$ is popped. The next is $(3,1)$: the turn at $(2,2)$ is $1\cdot 1 - 2\cdot 2 = -3$, and $(2,2)$ is popped in turn. Then $(3,4)$ makes a left turn at $(3,1)$ and is pushed.

![The lower chain of the example at three moments, with the points in sorted order. Left: before the point (4, 0) is added the stack holds four points. Centre: (4, 0) causes right turns at (3, 4) and then at (3, 1), both marked with a cross and popped. Right: the finished hull, with the lower chain solid and the upper chain dashed.](../../../figures/algorithms-and-data-structures/computational-geometry/convex-hull-chain.svg)

The point $(4,0)$ does more damage. The turn at $(3,4)$ is $0\cdot(-1) - 3\cdot 1 = -3$, so that point goes; now $(3,1)$ is on top, with turn $2\cdot 0 - 1\cdot 3 = -3$, and it goes too. At $(1,0)$ the turn is $1\cdot(-1) - (-1)\cdot 4 = 3$, so the popping stops. After $(5,3)$ the lower chain is $(0,1), (1,0), (4,0), (5,3)$. The reverse pass gives $(5,3), (3,4), (1,3), (0,1)$. The hull has six corners, and the points $(2,2)$ and $(3,1)$ lie inside.

## Cost and a lower bound

Sorting $n$ points takes $O(n \log n)$ time, for instance by [merge sort](../searching-and-sorting/merge-sort.md). The scan looks like a nested loop but is linear: in each pass a point is pushed once and popped at most once, and each turn computed either pops a point or ends the inner loop. The total is $O(n \log n)$, and it is $O(n)$ if the points arrive sorted.

In general the logarithm cannot be avoided by methods that use comparisons of this kind. Given numbers $x_1, \dots, x_n$, place the points $(x_i, x_i^2)$ on a parabola. All distinct ones are corners of the hull, and listing them in order around it, starting from the leftmost, sorts the numbers. A hull algorithm faster than $n \log n$ would therefore give an equally fast sort, against the [lower bound for comparison sorting](../searching-and-sorting/lower-bound-for-comparison-sorting.md), whose argument extends to algebraic tests of bounded degree such as the turn.

The bound is for the worst case over inputs of size $n$. When the hull has only $h$ corners, the gift wrapping method, which searches all points for the next corner each time, costs $O(nh)$ and is faster if $h$ is much smaller than $\log n$.

## Common mistakes

With the test $\text{turn} < 0$ instead of $\le 0$, collinear points on the sides are kept. That may be wanted, but then the case in which all points are collinear needs separate treatment, because both passes return the same points. Duplicates must be removed first, since a repeated point gives a zero turn that says nothing about direction.

With floating-point coordinates, the turn of three nearly collinear points can have the wrong computed sign, and the output may be slightly non-convex. Exact integers avoid the problem, provided that the products fit the integer type.

A last error is to replace the hull by the bounding box, or to sort by $x$ alone. Points sharing the smallest $x$ then come in arbitrary order, and the scan may start from one that is not a corner.
