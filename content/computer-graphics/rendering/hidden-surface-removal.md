---
id: computer-graphics/rendering/hidden-surface-removal
title: Hidden surface removal
summary: Showing only what is in front, with depth buffers, sorting and binary space partitions.
prerequisites: [computer-graphics/rendering/line-and-triangle-rasterisation, computer-graphics/rendering/geometric-transformations-in-graphics]
tags: [computer-graphics, rendering, algorithms]
aliases: [rimozione delle superfici nascoste, z-buffer]
references:
  - title: "Z-buffering"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Z-buffering
    license: CC-BY-SA-4.0
    note: Checked the depth test, the denser precision near the near plane, z-fighting and the comparison with the painter's algorithm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Rasterisation tells us which pixels a triangle covers, but several triangles usually cover the same pixel. If they are opaque, the pixel must show the one closest to the camera. Hidden surface removal is the job of finding that one. It can be done pixel by pixel, by remembering the smallest distance seen so far, or object by object, by drawing the scene in an order in which nearer things paint over farther ones. The first approach is the depth buffer, used by practically every graphics processor. The second needs a good order, and a binary space partition is a data structure that supplies one.

## The depth buffer

Keep, beside the colour image, a second array $D$ with one number per pixel. Every entry starts at the largest possible depth. When a triangle covers pixel $(x, y)$ with depth $d$ and colour $c$, compare:

```text
if d < D[x, y]:
    D[x, y] = d
    image[x, y] = c
```

After any number of triangles, $D[x, y]$ is the minimum of the depths offered to that pixel, and the image holds the colour that came with it. This follows by induction: it is true before the first triangle, and each step replaces the stored pair exactly when the new depth is smaller. A minimum does not depend on the order in which the numbers arrive, so opaque triangles may be drawn in any order, provided that no two depths tie. Triangles that cut through one another need no special treatment, because the decision is made separately at each pixel.

The cost is one comparison for each covered pixel of each triangle, plus the memory for $D$. Nothing has to be sorted. Order still affects speed: if near objects are drawn first, many later fragments fail the test, and a renderer that tests before shading can skip their colour computation.

## A worked scanline

Take one row of eight pixels. Surface A covers all of them and slopes away from the viewer, with depth $0.20 + 0.10x$ at pixel $x$. Surface B covers pixels 2 to 7 at constant depth $0.45$. The two surfaces intersect somewhere between pixels 2 and 3.

```python
A = {x: 0.20 + 0.10 * x for x in range(8)}
B = {x: 0.45 for x in range(2, 8)}

def draw(surfaces):
    depth, image = [1.0] * 8, ["."] * 8
    for name, surface in surfaces:
        for x, d in surface.items():
            if d < depth[x]:
                depth[x], image[x] = d, name
    return "".join(image), [round(d, 2) for d in depth]

print(*draw([("A", A), ("B", B)]))
print(*draw([("B", B), ("A", A)]))
```

```output
AAABBBBB [0.2, 0.3, 0.4, 0.45, 0.45, 0.45, 0.45, 0.45]
AAABBBBB [0.2, 0.3, 0.4, 0.45, 0.45, 0.45, 0.45, 0.45]
```

At pixel 2, A has depth $0.40 < 0.45$ and stays. At pixel 3 it has $0.50$, so B wins from there on. Drawing B first gives the same image: this time A overwrites B at pixel 2 and fails the test at pixels 3 to 7.

![Depth buffer on one row of eight pixels. The sloping surface A is drawn first, then the constant surface B replaces it only where its depth is smaller, from pixel 3 onwards.](../../../figures/computer-graphics/rendering/hidden-surface-removal.svg)

## Which depth is stored

Let $z$ be the distance from the camera measured along the viewing axis, and let the near and far planes be at $z = n$ and $z = f$. The perspective division of [homogeneous coordinates](geometric-transformations-in-graphics.md) does not produce $z$ itself but a value of the form $a + b/z$. Asking for $0$ at the near plane and $1$ at the far plane fixes the constants:

$$
d = \frac{f}{f-n}\left(1 - \frac{n}{z}\right)
$$

There is a geometric reason to like $1/z$. A point seen at screen position $(x, y)$ with depth $z$ has camera coordinates $(xz, yz, z)$, with the image plane at distance 1. If it lies on the plane $AX + BY + CZ = E$ with $E \ne 0$, then dividing by $Ez$ gives

$$
\frac{1}{z} = \frac{Ax + By + C}{E}
$$

So $1/z$, and therefore $d$, varies linearly across the screen, and the [barycentric interpolation](line-and-triangle-rasterisation.md) of the vertex values is exact. Interpolating $z$ in the same way would be wrong for a triangle that is tilted in depth.

The price is uneven precision. With $n = 1$ and $f = 100$, a point at $z = 2$ already has $d = 0.505$, so half of the range is spent on the first unit of distance. Differentiating, a step $\Delta d$ in the stored value corresponds to

$$
\Delta z \approx \frac{(f-n)\,z^2}{f\,n}\,\Delta d
$$

For a 16-bit integer buffer, $\Delta d = 1/65535$. At $z = 100$ this gives $\Delta z \approx 0.15$. Moving the near plane to $n = 0.1$ makes it about $1.5$, ten times worse. As a check, set $z = n$ with $f$ much larger than $n$: the formula gives $\Delta z \approx n\,\Delta d$, which is very fine resolution right in front of the camera.

Two nearly coincident surfaces whose separation is comparable with $\Delta z$ receive stored depths that tie or swap from pixel to pixel. The result is a flickering stitched pattern called z-fighting. Useful remedies are a near plane pushed as far out as the scene allows, more bits, and a small deliberate offset for things such as decals on a wall.

## Painting from back to front

The painter's algorithm sorts the polygons by distance and draws the farthest first, with no depth test. It fails when no correct order exists: three long triangles can overlap in a cycle, each partly in front of the next. It also has no obviously right sorting key, since comparing the nearest vertices or the centres can give the wrong answer for large polygons.

A **binary space partition** (BSP) tree repairs both problems for a static scene. Choose a polygon and extend it to a plane. Put the polygons on one side in one subtree and those on the other side in a second subtree, cutting in two any polygon that crosses the plane, and repeat. For an eye on one side of a plane, nothing on the far side can hide anything on the near side: a line of sight crosses the plane at most once, so it meets the near things first. Hence a correct back-to-front order is, at each node, the far subtree, then the node's polygon, then the near subtree. This visits each of the $m$ stored pieces once, in $O(m)$ time, for any position of the eye.

For a small plan view, let wall P lie on the line $x = 4$, wall Q on $y = 3$ to its left, and wall R on $y = 2$ to its right. Wall S runs from $(3, 5)$ to $(6, 5)$, so the line of P cuts it into S1 on the left and S2 on the right. In the tree P is the root. Q heads its left subtree, with S1 on the side $y > 3$, and R heads its right subtree, with S2 on the side $y > 2$. For an eye at $(1, 1)$, the far side of P is the right side, and there $y > 2$ is far from the eye: draw S2, then R. Next comes P, and then the left side: S1, then Q. The order is S2, R, P, S1, Q. An eye at $(7, 1)$ reuses the same tree and gets S1, Q, P, S2, R.

The cost of a BSP tree lies in building it and in the cuts, which can increase the number of polygons, and a moving object invalidates the part of the tree it belongs to.

## Discarding whole triangles early

Some triangles can be rejected before rasterisation. If the scene consists of closed opaque solids with the camera outside them, any triangle whose outward normal points away from the viewer lies on the far side of its solid and is hidden by it. **Back-face culling** drops it, by looking at the sign of its area on the screen. This removes work but is not a complete solution, because front-facing triangles can still hide one another.

## Common mistakes

Forgetting to clear the depth buffer between frames leaves old small depths behind, and new geometry vanishes. Sending semi-transparent surfaces through the ordinary depth test in arbitrary order is also wrong: a sheet of glass drawn first records its depth and then blocks the objects behind it. The usual compromise draws opaque objects first, then transparent ones from back to front, testing depth without writing it. Culling should be switched off for open sheets such as leaves, which are meant to be seen from both sides.

Once each pixel knows its nearest surface, [shading](shading-and-reflection-models.md) computes its colour. [Ray tracing](ray-tracing.md) solves the same visibility problem the other way round, looping over pixels first and searching for the nearest object along each ray.
