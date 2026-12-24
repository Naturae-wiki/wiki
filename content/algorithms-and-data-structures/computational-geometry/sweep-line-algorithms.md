---
id: algorithms-and-data-structures/computational-geometry/sweep-line-algorithms
title: Sweep line algorithms
summary: Solving geometric problems by moving a line across the plane and updating an ordered structure at a finite list of events, as for crossings of segments.
prerequisites: [algorithms-and-data-structures/computational-geometry/convex-hull, algorithms-and-data-structures/data-structures/balanced-search-trees, algorithms-and-data-structures/data-structures/heaps-and-priority-queues]
tags: [algorithms, computational-geometry]
aliases: [algoritmi sweep line, linea di scansione, plane sweep]
references:
  - title: "Search for a pair of intersecting segments"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/intersecting_segments.md
    license: CC-BY-SA-4.0
    note: Checked the neighbour tests at insertion and removal, the order of tied events and the O(n log n) bound.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many questions about objects in the plane become simpler when they are asked about a line. Imagine a vertical line that starts to the left of all the data and moves to the right. At each moment it cuts only some of the objects, and it cuts them in a definite order from bottom to top. If that order changes only at a finite number of positions, an algorithm need not follow the motion: it can jump from one such position to the next, repair the order, and look for the answer near the place that changed. A two-dimensional problem has become a one-dimensional structure that evolves in time.

## Events and status

A sweep line algorithm has two parts. The **events** are the positions at which something can change, processed from left to right. If all of them are known beforehand, a sorted list is enough; if some are discovered during the sweep, they are kept in a [priority queue](../data-structures/heaps-and-priority-queues.md). The **status** describes what the line meets between two consecutive events, usually as an ordered set in a [balanced search tree](../data-structures/balanced-search-trees.md), so that insertion, removal and finding a neighbour take $O(\log n)$ time each.

Correctness always rests on an invariant: after every event, the status is right for all positions up to the next event, and everything the answer needs to the left of the line has been recorded.

The smallest instance needs a status that is a single number. Given the closed intervals $[1,4]$, $[2,6]$, $[5,7]$, how many overlap at most? Sort the endpoints, add 1 at a left end and subtract 1 at a right end. The counter takes the values 1, 2, 1, 2, 1, 0, so the answer is 2. The cost is the sorting, $O(n \log n)$, although there may be a number of overlapping pairs quadratic in $n$.

## Do any two segments cross?

Let there be $n$ closed segments, and ask whether some two of them share a point. Testing all $n(n-1)/2$ pairs takes $\Theta(n^2)$ time. The sweep below, due to Shamos and Hoey, takes $O(n \log n)$. To keep the argument clean, assume that no segment is vertical, that no two endpoints have the same $x$, and that no three segments pass through one point.

The events are the $2n$ endpoints. The status holds the segments that meet the line, ordered by the height $y$ at which they meet it. Two rules are enough:

1. At a left endpoint, insert the segment and test it against the neighbour just above and the neighbour just below.
2. At a right endpoint, remove the segment and test against each other the two segments that were on either side of it.

If a test succeeds, report the pair and stop. If the events run out, report that there is no crossing.

## Why testing neighbours is enough

Every reported pair has been tested, so a positive answer is right. The question is whether a crossing can be missed. Suppose that crossings exist, and let $p$ be the leftmost common point, belonging to segments $s$ and $t$ (if several have the same $x$, take any).

To the left of $p$ no two segments meet. Two segments that do not meet keep their vertical order for as long as both are on the line, because their heights are continuous functions of $x$ and could not exchange order without being equal somewhere. So the order stored in the tree is correct, without any reordering, until the line reaches $p$.

First let $p$ lie strictly inside the $x$ range of both, or at the right end of one. Look at the line just before $p$, after the last event preceding it. The heights of $s$ and $t$ approach the same value. A third segment between them on the whole of this last stretch would be squeezed to the same point $p$, which the assumption of no triple points excludes. So $s$ and $t$ are neighbours in the status on this stretch. They became neighbours at some earlier event, and only two kinds of event create a new adjacent pair: the insertion of one of them next to the other, or the removal of the segment that separated them. In both cases the rules test exactly this pair.

If instead $p$ is the left endpoint of $s$, then $s$ is inserted at the height of $t$, hence next to it, and rule 1 tests the pair. The algorithm therefore finds a crossing whenever there is one.

An insertion makes at most two tests and a removal at most one, so there are at most $3n$ tests of constant cost. Sorting and the $2n$ tree updates cost $O(n \log n)$, which is the total.

## A worked example

Take five segments:

| Segment | from | to | height at $x$ |
|---|---|---|---|
| A | $(0,0)$ | $(10,5)$ | $x/2$ |
| B | $(1,6)$ | $(9,5)$ | $6-(x-1)/8$ |
| C | $(3,4)$ | $(11,0)$ | $5.5-x/2$ |
| D | $(2,2)$ | $(4,3)$ | $1+x/2$ |
| E | $(7,0)$ | $(8,1)$ | $x-7$ |

The sweep goes as follows, with the status listed from bottom to top.

| $x$ | event | status after | tests |
|---|---|---|---|
| 0 | A begins | A | none |
| 1 | B begins | A B | A with B |
| 2 | D begins | A D B | D with A, D with B |
| 3 | C begins | A D C B | C with D, C with B |
| 4 | D ends | A C B | A with C: they cross |

At $x=3$ the heights are $1.5$, $2.5$, $4$ and $5.75$, which confirms the order. Segments A and C were both present from $x=3$ on, but D kept them apart, and the pair was tested only when D disappeared. The crossing itself is further right: $x/2 = 5.5 - x/2$ gives $x = 5.5$, $y = 2.75$. The algorithm detects it before the line arrives there, and never looks at E.

![Five segments with the sweep line drawn at x = 4, where D ends. Removing D makes A and C neighbours, so they are tested and their crossing at (5.5, 2.75), still to the right of the line, is found.](../../../figures/algorithms-and-data-structures/computational-geometry/sweep-segments.svg)

## The algorithm in code

The test for two segments uses the sign of the cross product, as in the construction of the [convex hull](convex-hull.md): the segments meet if the endpoints of each lie on opposite sides of the other. The version below needs the general position assumed above, extended to exclude three collinear endpoints.

```python
from bisect import bisect

def side(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

def cross(s, t):
    return (side(*s, t[0]) * side(*s, t[1]) < 0 and
            side(*t, s[0]) * side(*t, s[1]) < 0)

def height(s, x):
    (x0, y0), (x1, y1) = s
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def find_crossing(segs):
    events = sorted((p[0], end, name) for name, s in segs.items()
                    for end, p in enumerate(s))
    status = []
    for x, end, name in events:
        if end == 0:
            i = bisect(status, height(segs[name], x),
                       key=lambda m: height(segs[m], x))
            pairs = [(name, m) for m in status[max(i-1, 0):i+1]]
            status.insert(i, name)
        else:
            i = status.index(name)
            status.pop(i)
            pairs = [(status[i-1], status[i])] if 0 < i < len(status) else []
        for a, b in pairs:
            if cross(segs[a], segs[b]):
                return x, a, b

segs = {"A": ((0, 0), (10, 5)), "B": ((1, 6), (9, 5)), "C": ((3, 4), (11, 0)),
        "D": ((2, 2), (4, 3)), "E": ((7, 0), (8, 1))}
print(find_crossing(segs))
```

```output
(4, 'A', 'C')
```

A Python list keeps the code short, but inserting into it and searching it for a name take linear time. The $O(n \log n)$ bound needs a balanced tree in which each segment remembers its node.

## Reporting all the crossings

To list all $k$ crossings instead of stopping at the first, the line must continue past them, and there the order does change: the two segments exchange places. The Bentley-Ottmann algorithm therefore treats each crossing as an event. When a test finds a crossing to the right of the line, it is put in the priority queue, unless it is already there; when the line reaches it, the crossing is reported, the two segments are swapped, and each is tested against its new outer neighbour. There are $2n + k$ events, each with a constant number of operations of logarithmic cost, for a total of $O((n+k)\log n)$.

This is a gain only if $k$ is not too large. When nearly all pairs cross, $k$ is of order $n^2$ and the sweep costs $\Theta(n^2 \log n)$, more than testing every pair. An algorithm whose time depends on the size of the result in this way is called **output-sensitive**.

## Common mistakes

Ties need care. When a segment ends at the same $x$ at which another begins, the insertion must be processed first, otherwise two segments that share only that endpoint are never in the status together. Vertical segments have no single height; since the insertion comes before the removal, any height on them can be used, but detecting all crossings with them takes extra work.

A second mistake is to store fixed heights as keys in the tree. The heights change while the line moves; what stays fixed is the order. The comparison must evaluate both segments at the current $x$.

The third is rounding. Computed crossing points are rarely exact in floating point, and in the Bentley-Ottmann algorithm a crossing placed slightly on the wrong side of an endpoint can leave the status in the wrong order. With integer coordinates, the detection algorithm can be done entirely in exact arithmetic.

## Where this leads

Building the convex hull by scanning points sorted by $x$ is already a sweep, with a stack as the status. The same scheme computes areas of unions of rectangles, locates points in planar subdivisions, and gives one of the standard ways to build the [Voronoi diagram](voronoi-diagrams-and-delaunay-triangulation.md) in $O(n \log n)$ time. The [closest pair of points](closest-pair-of-points.md) can also be found by a sweep, though its usual presentation divides the plane instead.
