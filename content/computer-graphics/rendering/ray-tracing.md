---
id: computer-graphics/rendering/ray-tracing
title: Ray tracing
summary: Following light backwards from the eye, with intersections, shadows, mirrors and a tree of boxes to skip most objects.
prerequisites: [computer-graphics/rendering/shading-and-reflection-models, discrete-mathematics/graph-theory/trees]
tags: [computer-graphics, rendering, geometry]
aliases: [tracciamento dei raggi]
references:
  - title: "Ray Tracing in One Weekend"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingInOneWeekend.html
    license: CC0-1.0
    note: Checked the ray and sphere intersection, and the shadow acne remedy.
  - title: "Ray Tracing: The Next Week"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingTheNextWeek.html
    license: CC0-1.0
    note: Checked bounding volume hierarchies, the slab method and the median split.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light leaves a lamp, bounces around a room, and a tiny part of it enters the eye. Simulating all of it from the lamp would waste nearly all the work on light that never arrives. Ray tracing runs the path backwards. For each pixel, send a ray from the eye through that pixel, find the first object it meets, and ask what light that point sends back along the ray. The question may need further rays: one towards each lamp to see whether it is blocked, and one in the mirror direction if the surface is shiny. Shadows and reflections, which need special tricks in a rasteriser, come from the same operation repeated: find the nearest hit along a ray.

## Rays and the nearest hit

A ray with origin $\vec o$ and direction $\vec d$ is the set of points

$$
\vec p(t) = \vec o + t\,\vec d, \qquad t > 0
$$

If $\vec d$ has length 1, $t$ is the distance travelled. Each kind of object needs a routine that returns the smallest positive $t$ at which the ray meets it, or reports a miss. The visible object is the one with the smallest $t$ of all.

For a sphere with centre $\vec c$ and radius $R$, substitute the ray into $|\vec p-\vec c|^2 = R^2$. With $\vec m = \vec c-\vec o$ and $|\vec d| = 1$ this becomes

$$
t^2 - 2ht + q = 0, \qquad h = \vec d\cdot\vec m, \quad q = |\vec m|^2 - R^2
$$

so $t = h \pm\sqrt{h^2 - q}$. A negative value under the root means that the line misses the sphere, zero means that it touches it, and a positive value gives an entry and an exit point. The smaller root is the one wanted if it is positive. If it is not, and the larger one is, the origin lies inside the sphere and the larger root is the exit.

## Colour from more rays

At the hit point $\vec p$ with unit normal $\vec n$, the colour is assembled from three parts.

**Direct light.** For each lamp, shoot a **shadow ray** from $\vec p$ towards it. If something opaque is hit before the lamp, that lamp contributes nothing. Otherwise add its term from the [reflection model](shading-and-reflection-models.md). Hits beyond the lamp do not count, so the search is limited to $t$ smaller than the lamp's distance.

**Mirror reflection.** The direction $\vec d$ points into the surface. Reversing its normal component gives

$$
\vec d' = \vec d - 2(\vec d\cdot\vec n)\,\vec n
$$

Trace the ray from $\vec p$ along $\vec d'$ with the same procedure and add its colour, scaled by the reflectance.

**Refraction.** For glass, a ray also continues into the material, bent according to Snell's law, unless total internal reflection occurs.

The procedure calls itself, so it needs a stopping rule. If every hit spawned both a reflected and a refracted ray, the number of rays per pixel, shadow rays not counted, could reach $1 + 2 + \dots + 2^k = 2^{k+1}-1$ after $k$ bounces. Programs limit the depth, and drop rays whose scaled contribution has become negligible.

## A worked example

Work in the plane $x = 0$ and write points as $(y, z)$. The eye is at $(0, 0)$ and looks along $\vec d = (0, 1)$. A sphere has centre $(0.6, 5)$ and radius $1$. Then $h = 5$ and $q = 0.36 + 25 - 1 = 24.36$, so $h^2 - q = 0.64$ and $t = 5 \pm 0.8$. The first hit is at $t = 4.2$, the point $\vec p = (0, 4.2)$, with normal

$$
\vec n = \frac{\vec p-\vec c}{R} = (-0.6, -0.8)
$$

A lamp stands at $(-4, 1.2)$. The vector from $\vec p$ to it is $(-4, -3)$, of length 5, so $\vec l = (-0.8, -0.6)$ and $\vec n\cdot\vec l = 0.48+0.48 = 0.96$: strong light, if nothing blocks it. But a small sphere with centre $(-2, 2.7)$ and radius $0.5$ sits exactly halfway. The shadow ray enters it at $t = 2.5 - 0.5 = 2 < 5$, and $\vec p$ is in shadow. For the mirror ray, $\vec d\cdot\vec n = -0.8$, so $\vec d' = (0, 1) + 1.6\,(-0.6, -0.8) = (-0.96, -0.28)$, which has length 1 as it must.

```python
from math import sqrt

def dot(a, b): return sum(x * y for x, y in zip(a, b))

def hit(o, d, c, R, t_min=1e-4):
    m = [ci - oi for ci, oi in zip(c, o)]
    h = dot(d, m)
    disc = h * h - (dot(m, m) - R * R)
    if disc < 0:
        return None
    for t in (h - sqrt(disc), h + sqrt(disc)):
        if t > t_min:
            return t
    return None

t = hit((0, 0), (0, 1), (0.6, 5), 1)
p = (0, t)
print(round(t, 6), round(hit(p, (-0.8, -0.6), (-2, 2.7), 0.5), 6))
```

```output
4.2 2.0
```

![The worked example in the plane x = 0. The eye ray hits the large sphere at t = 4.2; the shadow ray towards the lamp is blocked by the small sphere; the mirror ray leaves with equal angles about the normal.](../../../figures/computer-graphics/rendering/ray-tracing.svg)

## Skipping most objects

Testing every ray against every one of $N$ objects costs $N$ tests per ray, and an image needs millions of rays. The remedy is to enclose groups of objects in simple boxes: a ray that misses the box misses everything inside it. Boxes within boxes form a [tree](../../discrete-mathematics/graph-theory/trees.md), the **bounding volume hierarchy**. Each leaf holds one or a few objects, and each internal node stores a box that encloses the boxes of its children.

The boxes have sides parallel to the axes, because the test is then short. Such a box is the common part of one slab per axis, for example $x_0 \le x \le x_1$. If $d_x \ne 0$ the ray is inside that slab for $t$ between $(x_0-o_x)/d_x$ and $(x_1-o_x)/d_x$, taken in increasing order. The ray meets the box when the intervals of all axes, and the allowed range of $t$, have a common part. That happens when the largest of the lower ends does not exceed the smallest of the upper ends. If $d_x = 0$, the slab is either always satisfied or never, according to $o_x$.

Take a plane ray from $(0,0)$ with direction $(1, 0.5)$, left unnormalised. For the box $[2,6]\times[2,3]$ the intervals are $[2,6]$ and $[4,6]$, with common part $[4,6]$: a hit. For $[2,3]\times[2,3]$ they are $[2,3]$ and $[4,6]$, which are disjoint: a miss.

To traverse the tree, test the node's box, and if it is hit visit both children, the nearer first when possible. Once a hit at distance $t$ is known, any box entered later than $t$ can be skipped. The two children may overlap, so finding a hit in one does not by itself excuse the other.

A simple construction sorts the objects along an axis, gives half to each child, and repeats. The tree then has about $\log_2 N$ levels, 20 for a million objects. If a ray enters only a few boxes per level, the number of tests grows like $\log N$. This is typical behaviour for well-separated objects, not a guarantee: if the ray enters every box before its first hit, all $N$ leaves are visited. The tree changes only the speed. Any grouping gives the same image, provided every box really encloses its contents.

## Common mistakes

The computed hit point is slightly off the surface because of [rounding](../../numerical-analysis/core-algorithms/rounding-errors.md). A shadow ray that starts just inside the sphere hits the same sphere again at a tiny $t$, and the image is covered with dark speckles, known as shadow acne. Ignoring hits below a small threshold, as `t_min` does above, or shifting the origin along the normal, cures it. The threshold must suit the scale of the scene.

The formulas for the sphere above assume a unit direction. With an unnormalised one, the quadratic has a leading coefficient $|\vec d|^2$. Also, a shadow ray may stop at the first opaque hit it finds, whereas a camera ray must find the nearest.

## What this method leaves out

The mirror and refraction rays follow single directions, and shadow rays aim at point lamps. As a result, shadows have sharp edges, and a matt surface receives only light that comes straight from a lamp. The glow that a red wall casts on a white floor is missing. [Path tracing](path-tracing-and-the-rendering-equation.md) keeps the ray machinery and the hierarchy but chooses directions at random, so as to include light arriving from everywhere.

Compared with the [depth buffer](hidden-surface-removal.md), the loops are exchanged. A rasteriser takes each triangle and finds its pixels, while a ray tracer takes each pixel and finds its object. For camera rays from a single viewpoint, both find the same visible surfaces. Ray tracing can also ask about visibility between any two points, which is exactly what shadows and reflections need.
