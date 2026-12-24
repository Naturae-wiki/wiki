---
id: computer-graphics/rendering/bezier-curves-and-splines
title: Bézier curves and splines
summary: Smooth curves controlled by a few points, drawn by repeated interpolation and joined into splines.
prerequisites: [geometry/vector-algebra/vector-functions-of-a-scalar]
tags: [computer-graphics, geometry, interpolation]
aliases: [curve di Bézier, spline]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Conversion Between Cubic Bezier Curves and Catmull-Rom Splines
    author: Soroosh Tayebi Arasteh, Adam Kalisz
    url: https://arxiv.org/abs/2011.08232
    license: CC-BY-4.0
    note: 'Sections 2-3: control points, curve need not pass through them, de Casteljau''s algorithm, Bernstein polynomials (Eq. 1), Catmull-Rom splines.'
---

A designer drawing the outline of a letter wants a smooth curve that can be bent by dragging a few points, and a program wants a curve that is quick to compute and easy to store. A Bézier curve answers both needs. It starts at the first control point, ends at the last one, and is pulled towards those in between without usually passing through them. The construction uses one operation, linear interpolation between two points, applied again and again. Longer shapes are built by joining several such curves into a spline.

## Repeated interpolation

For points $\vec a$ and $\vec b$ and a number $t$ between 0 and 1, the point

$$
(1-t)\,\vec a + t\,\vec b
$$

lies on the segment between them, a fraction $t$ of the way along. **De Casteljau's algorithm** starts from control points $\vec p_0, \dots, \vec p_n$, interpolates each neighbouring pair with the same $t$, and obtains $n$ points. It repeats the step on the new list until one point is left. That point is $\vec B(t)$, and as $t$ runs from 0 to 1 it traces the curve, of **degree** $n$.

For the cubic case, take $\vec p_0 = (0,0)$, $\vec p_1 = (0,4)$, $\vec p_2 = (4,4)$, $\vec p_3 = (8,0)$ and $t = \tfrac12$, so that every step takes a midpoint:

| step | points |
|---|---|
| 0 | $(0,0)$, $(0,4)$, $(4,4)$, $(8,0)$ |
| 1 | $(0,2)$, $(2,4)$, $(6,2)$ |
| 2 | $(1,3)$, $(4,3)$ |
| 3 | $(2.5,3)$ |

So $\vec B(\tfrac12) = (2.5, 3)$. The program does the same for any degree and any $t$.

```python
def lerp(a, b, t):
    return tuple((1 - t) * x + t * y for x, y in zip(a, b))

def bezier(points, t):
    while len(points) > 1:
        points = [lerp(a, b, t) for a, b in zip(points, points[1:])]
    return points[0]

P = [(0, 0), (0, 4), (4, 4), (8, 0)]
print(bezier(P, 0), bezier(P, 0.5), bezier(P, 1))
```

```output
(0, 0) (2.5, 3.0) (8, 0)
```

![De Casteljau's construction for the cubic of the example at t = 1/2. The control polygon is grey, the points of the first step are blue, those of the second step ochre, and the final red point lies on the curve; the last segment is tangent to it.](../../../figures/computer-graphics/rendering/bezier-curves-and-splines.svg)

## The formula

Expanding the steps for three points gives $(1-t)\left[(1-t)\vec p_0 + t\vec p_1\right] + t\left[(1-t)\vec p_1 + t\vec p_2\right]$, which is $(1-t)^2\vec p_0 + 2t(1-t)\vec p_1 + t^2\vec p_2$. In general

$$
\vec B(t) = \sum_{i=0}^{n}\binom{n}{i}\,t^i(1-t)^{n-i}\,\vec p_i
$$

To see why, think of each step as a choice: moving from a point to its left parent contributes a factor $1-t$, and to its right parent a factor $t$. The final point reaches $\vec p_i$ after $n$ choices of which exactly $i$ were to the right. There are $\binom ni$ such sequences, each with weight $t^i(1-t)^{n-i}$.

The weights are called **Bernstein polynomials**. For the cubic at $t = \tfrac12$ they are $\tfrac18, \tfrac38, \tfrac38, \tfrac18$. The example gives $x = \tfrac38\cdot4 + \tfrac18\cdot8 = 2.5$ and $y = \tfrac38(4+4) = 3$, as before.

## Properties that make them useful

**Convex hull.** For $0 \le t \le 1$ the weights are non-negative, and by the binomial theorem they add up to $(t + 1 - t)^n = 1$. The point $\vec B(t)$ is therefore a weighted average of the control points, and the curve stays inside their convex hull. A program can use this to discard a curve quickly: if the box around the control points is off the screen, so is the curve.

**Affine invariance.** Since the weights add to 1, moving, rotating or scaling the control points and then drawing gives the same curve as drawing first and transforming afterwards. This does not extend to perspective projection, which divides by the depth.

**End tangents.** Differentiating the sum and grouping terms gives another Bézier curve, of degree $n-1$:

$$
\vec B'(t) = n\sum_{i=0}^{n-1}\binom{n-1}{i}t^i(1-t)^{n-1-i}\,(\vec p_{i+1}-\vec p_i)
$$

At the ends, $\vec B'(0) = n(\vec p_1-\vec p_0)$ and $\vec B'(1) = n(\vec p_n-\vec p_{n-1})$. If the first two control points differ, the curve leaves $\vec p_0$ heading for $\vec p_1$. This is what the handles in drawing programs show. In the middle, the derivative is $n$ times the difference of the last two points of the construction: in the example $3\,[(4,3)-(1,3)] = (9, 0)$, a horizontal tangent.

## Drawing by subdivision

The triangle of points computed by de Casteljau contains more than $\vec B(t)$. Its left edge, $(0,0), (0,2), (1,3), (2.5,3)$ in the example, is the control polygon of the part of the curve before $t$, and its right edge, $(2.5,3), (4,3), (6,2), (8,0)$, that of the part after it.

This leads to a simple drawing method. If all the control points lie close to the segment from the first to the last, draw that segment. Otherwise split at $t = \tfrac12$ and treat each half in the same way. By the convex hull property, if all control points lie within a distance $\varepsilon$ of the segment, so does the curve. Flat parts are finished quickly and tight bends get more segments. For smooth curves the distance drops by a factor of about 4 at each split, so few levels are needed.

## Joining curves

A single curve through a complicated outline would need a high degree, and since the Bernstein weights are positive for $0 < t < 1$, moving any control point would change the whole curve. A **spline** instead joins pieces of low degree, usually cubic.

Let one cubic end with $\vec p_2, \vec p_3$ and the next begin with $\vec q_0 = \vec p_3$ and $\vec q_1$, each with its parameter running from 0 to 1. The velocity is continuous ($C^1$) when $3(\vec q_1-\vec q_0) = 3(\vec p_3-\vec p_2)$, that is

$$
\vec q_1 = 2\vec p_3 - \vec p_2
$$

so that the joint is the midpoint of its two handles. If the handles merely lie on one line on opposite sides of the joint, with unequal lengths, the direction is continuous but the speed jumps ($G^1$). A drawn line then looks equally free of corners, but an object moving along it would change speed suddenly.

Continuing the example, $\vec p_3 = (8,0)$ and $\vec p_2 = (4,4)$ require $\vec q_1 = (12, -4)$.

## B-splines

A **uniform cubic B-spline** builds the smooth joints in. From a list of points $\vec c_0, \vec c_1, \dots$, each four consecutive ones define a cubic piece, whose Bézier control points are

$$
\frac{\vec c_0+4\vec c_1+\vec c_2}{6},\quad \frac{2\vec c_1+\vec c_2}{3},\quad \frac{\vec c_1+2\vec c_2}{3},\quad \frac{\vec c_1+4\vec c_2+\vec c_3}{6}
$$

The next piece uses $\vec c_1,\dots,\vec c_4$. Its first point is $(\vec c_1+4\vec c_2+\vec c_3)/6$, the same as the last point here. The velocity at the end of this piece is three times the last difference, $(\vec c_3-\vec c_1)/2$, and the corresponding formula at the start of the next piece gives the same vector. The second derivatives agree as well, both being $\vec c_1-2\vec c_2+\vec c_3$, so the spline is $C^2$. Moving one point changes at most four pieces, which is the local control that a single high-degree curve lacks. The price is that the curve generally passes near the points and not through them. When it must pass through given data, other splines are used, as in [interpolation](../../numerical-analysis/core-algorithms/interpolation.md).

## Common mistakes and limits

The parameter $t$ is not a fraction of the arc length. In the example $|\vec B'(0)| = 12$, but $|\vec B'(\tfrac12)| = 9$, so equally spaced values of $t$ give unequally spaced points. Constant speed needs the arc length to be computed numerically and inverted.

A polynomial Bézier curve cannot be an exact circular arc: $x(t)^2 + y(t)^2 = 1$ for all $t$ would make the leading terms of $x^2$ and $y^2$, both with positive coefficients, cancel, which is impossible unless $x$ and $y$ are constant. The approximation is nevertheless very good. For a quarter of the unit circle, take $(1,0), (1,k), (k,1), (0,1)$ and choose $k$ so that the midpoint lies on the circle. The condition $(4 + 3k)/8 = 1/\sqrt2$ gives $k = \tfrac43(\sqrt2-1) \approx 0.5523$.

```python
from math import sqrt, hypot

k = 4 / 3 * (sqrt(2) - 1)
arc = [(1, 0), (1, k), (k, 1), (0, 1)]
radii = [hypot(*bezier(arc, i / 1000)) for i in range(1001)]
print(round(k, 4), round(max(radii) - 1, 6))
```

```output
0.5523 0.000273
```

The radius is wrong by less than 0.03 per cent. Exact circles need rational curves, in which each control point also has a weight.

Finally, a Bézier curve in the plane is only an outline. To appear on a screen, its line segments, or the region they enclose, still have to be [rasterised](line-and-triangle-rasterisation.md). The same idea with two parameters gives curved surface patches, whose [normals](shading-and-reflection-models.md) come from the cross product of the two partial derivatives.
