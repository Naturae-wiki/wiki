---
id: computer-graphics/rendering/line-and-triangle-rasterisation
title: Line and triangle rasterisation
summary: Deciding which pixels a line or triangle covers, with Bresenham's integer decision variable, edge functions and barycentric coordinates.
prerequisites: [computer-graphics/images/digital-images-and-colour, geometry/vector-algebra/cross-product]
tags: [computer-graphics, rasterisation, algorithms]
aliases: [rasterizzazione, algoritmo di Bresenham, coordinate baricentriche]
references:
  - title: "Bresenham's line algorithm"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bresenham%27s_line_algorithm
    license: CC-BY-SA-4.0
    note: Checked the initial value and updates of the decision variable, the slope conditions and the dates.
  - title: "Ray Tracing: The Next Week"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingTheNextWeek.html
    license: CC0-1.0
    note: Checked that planar coordinates of a point are ratios of cross products.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A line has no thickness and a triangle has perfectly sharp sides, but a screen has only little cells that take one colour each. Rasterisation is the decision, cell by cell, of what to switch on. For a line the question is which cells lie closest to it. For a triangle it is which cells have their centre inside. Both answers have to be computed for enormous numbers of pixels, so the interest lies in making each decision with very little arithmetic, usually by updating the result for the neighbouring pixel instead of starting again.

## Lines: one decision per column

Take a line from $(x_0, y_0)$ to $(x_1, y_1)$ with integer end points, where here pixels are identified with integer points. Let $\Delta x = x_1 - x_0$ and $\Delta y = y_1 - y_0$, and assume $0 \le \Delta y \le \Delta x$ with $\Delta x > 0$. The line advances at least as fast in $x$ as in $y$, so one pixel per column gives a line without gaps. The obvious program computes $y_0 + (x - x_0)\Delta y/\Delta x$ in each column and rounds it. **Bresenham's algorithm** gives the closest pixel using integer additions and comparisons.

Suppose the pixel $(x, y)$ has just been drawn. In the next column the line is at height

$$
y^* = y_0 + \frac{\Delta y}{\Delta x}(x + 1 - x_0),
$$

and the candidates are $y$ and $y + 1$. The upper one is closer when $y^* - y > \tfrac12$. Multiply that inequality by $2\Delta x$, which is positive, and collect everything on one side:

$$
D = 2\Delta y\,(x + 1 - x_0) - 2\Delta x\,(y - y_0) - \Delta x > 0 .
$$

All terms are integers. At the start, $x = x_0$ and $y = y_0$ give $D = 2\Delta y - \Delta x$. Moving on by one column adds $2\Delta y$, and raising $y$ by one subtracts $2\Delta x$. The multiplications disappear from the loop:

```python
def line(x0, y0, x1, y1):
    """Needs 0 <= y1 - y0 <= x1 - x0."""
    dx, dy = x1 - x0, y1 - y0
    d, y, pixels = 2 * dy - dx, y0, []
    for x in range(x0, x1 + 1):
        pixels.append((x, y))
        if d > 0:
            y += 1
            d -= 2 * dx
        d += 2 * dy
    return pixels

print(line(0, 0, 7, 3))
```

```output
[(0, 0), (1, 0), (2, 1), (3, 1), (4, 2), (5, 2), (6, 3), (7, 3)]
```

**By hand.** Here $\Delta x = 7$ and $\Delta y = 3$, so $D$ starts at $6 - 7 = -1$. It changes by $+6$ when the next pixel is at the same height and by $6 - 14 = -8$ when it is one higher.

| $x$ | $y$ drawn | $D$ | next step |
|---|---|---|---|
| 0 | 0 | −1 | same height |
| 1 | 0 | 5 | up |
| 2 | 1 | −3 | same height |
| 3 | 1 | 3 | up |
| 4 | 2 | −5 | same height |
| 5 | 2 | 1 | up |
| 6 | 3 | −7 | same height |
| 7 | 3 | −1 | end |

The exact heights $3x/7$ are $0, 0.43, 0.86, 1.29, 1.71, 2.14, 2.57, 3$, and rounding them gives the same column of $y$ values. When $D = 0$ the line passes exactly halfway between the candidates, and either choice is equally close. Lines in other directions are reduced to this case by swapping $x$ and $y$ or by counting down instead of up. Jack Bresenham devised the method at IBM in 1962 to drive a pen plotter, and it was published in 1965.

## Triangles: three edge functions

For filled shapes treat a pixel as a unit square with its centre at half-integer coordinates, with $y$ growing downwards. A triangle has corners $A$, $B$ and $C$. For an edge from $P$ to $Q$ define the **edge function**

$$
E_{PQ}(X) = (Q_x - P_x)(X_y - P_y) - (Q_y - P_y)(X_x - P_x),
$$

the third component of the [cross product](../../geometry/vector-algebra/cross-product.md) of $Q - P$ and $X - P$. It is zero when $X$ lies on the line through $P$ and $Q$, and its sign tells on which side $X$ lies. Its absolute value is twice the area of the triangle $PQX$.

Assume that the corners are ordered so that $E_{AB}(C) > 0$; if it is negative, swap two of them, and if it is zero the triangle has no area. Then $X$ is strictly inside exactly when $E_{BC}(X)$, $E_{CA}(X)$ and $E_{AB}(X)$ are all positive, because a triangle is the overlap of the three half-planes on the inner sides of its edges.

The edge function is linear in the position. One pixel to the right changes $E_{PQ}$ by $-(Q_y - P_y)$, and one pixel down changes it by $Q_x - P_x$. After the first pixel, each test costs three additions and three sign checks. The tests at different pixels are independent as well, which suits hardware that handles many pixels at once.

## Worked example

Let $A = (1, 1)$, $B = (9, 3)$ and $C = (4, 8)$. Then $E_{AB}(C) = 8 \cdot 7 - 2 \cdot 3 = 50$, twice the area of 25 square pixels. For the pixel centre $X = (4.5, 3.5)$:

$$
\begin{aligned}
E_{BC}(X) &= (-5)(0.5) - (5)(-4.5) = 20, \\
E_{CA}(X) &= (-3)(-4.5) - (-7)(0.5) = 17, \\
E_{AB}(X) &= (8)(2.5) - (2)(3.5) = 13 .
\end{aligned}
$$

All are positive, so the pixel is inside, and they add up to 50, since the three smaller triangles fill the large one. Moving one pixel to the right changes them by $-5$, $+7$ and $-2$, to 15, 24 and 11.

Only pixels in the bounding box of the triangle need testing. For columns 1 to 8 and rows 1 to 7 there are 56 centres, of which 23 are drawn under the rule of the next section.

![The triangle with corners A, B and C on the pixel grid. Filled dots mark centres that are drawn, small rings mark centres outside, and crosses mark five centres exactly on the edge from B to C, which are left to the neighbouring triangle.](../../../figures/computer-graphics/rendering/triangle-coverage.svg)

## Shared edges

Surfaces are meshes in which most edges belong to two triangles. If a centre lies exactly on a shared edge and both triangles accept it, the pixel is drawn twice, which shows when surfaces are transparent. If both reject it, there is a hole. The usual remedy is the **top-left rule**: accept a centre with $E = 0$ only if the edge is a left edge, or a horizontal edge along the top.

With our orientation and $y$ downwards, a left edge is one that runs upwards, $Q_y < P_y$, and a top edge has $Q_y = P_y$ and $Q_x > P_x$. The neighbour traverses the shared edge in the opposite direction, so what is a left or top edge for one triangle is neither for the other, and exactly one of them accepts the centre.

```python
def covered(a, b, c, w, h):
    def edge(p, q, x, y):
        return (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0])

    def accepts(p, q, x, y):
        e = edge(p, q, x, y)
        top_left = q[1] < p[1] or (q[1] == p[1] and q[0] > p[0])
        return e > 0 or (e == 0 and top_left)

    return {(i, j) for i in range(w) for j in range(h)
            if all(accepts(p, q, i + 0.5, j + 0.5) for p, q in ((b, c), (c, a), (a, b)))}

A, B, C, F = (1, 1), (9, 3), (4, 8), (9, 8)
first, second = covered(A, B, C, 10, 10), covered(B, F, C, 10, 10)
print(len(first), len(second), len(first & second))
```

```output
23 15 0
```

The second triangle shares the edge from $B$ to $C$. No pixel belongs to both, and the five centres on the edge went to the second one, for which it is a left edge.

## Barycentric coordinates

Dividing the edge functions by their sum gives three weights,

$$
\alpha = \frac{E_{BC}(X)}{E_{AB}(C)}, \qquad \beta = \frac{E_{CA}(X)}{E_{AB}(C)}, \qquad \gamma = \frac{E_{AB}(X)}{E_{AB}(C)},
$$

with $\alpha + \beta + \gamma = 1$ and $X = \alpha A + \beta B + \gamma C$. They are the **barycentric coordinates** of $X$. The weight $\alpha$ is 1 at $A$ and 0 along the opposite edge $BC$, and it varies linearly in between. A quantity known at the corners, such as a colour channel, is therefore spread linearly over the triangle by $\alpha q_A + \beta q_B + \gamma q_C$.

For the pixel above the weights are $0.4$, $0.34$ and $0.26$. As a check, the $x$ coordinate is $0.4 \cdot 1 + 0.34 \cdot 9 + 0.26 \cdot 4 = 4.5$. If the corners carry intensities 100, 200 and 0, the pixel gets $40 + 68 + 0 = 108$.

## Common mistakes

**Interpolating texture coordinates directly after perspective.** Equal steps on the screen are not equal steps on a slanted surface. If $w$ is the depth used in the perspective divide, $q/w$ and $1/w$ do vary linearly on the screen, so one interpolates both and divides.

**Mixing pixel conventions.** Lines above use integer pixel positions and triangles use centres at half-integers. Confusing them shifts a shape by half a pixel.

**Comparing rounded values with zero.** With floating point corners, the two triangles may compute slightly different values on a shared edge, and cracks appear. Renderers therefore round corners to a fine fixed grid and evaluate the edge functions in exact integer arithmetic.

**Expecting smooth edges.** One yes or no per pixel gives staircases. Testing several points per pixel and averaging the results is the usual cure.

## Connections

The colours written to the grid follow the conventions of [digital images and colour](../images/digital-images-and-colour.md). The corners come from geometric transformations and projection. The interpolated depth is what visibility methods compare, and the interpolated normals and texture coordinates feed shading.
