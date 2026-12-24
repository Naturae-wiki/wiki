---
id: computer-graphics/rendering/texture-mapping
title: Texture mapping
summary: Wrapping images on surfaces with texture coordinates, correct perspective and filtering.
prerequisites: [computer-graphics/rendering/shading-and-reflection-models, computer-graphics/images/image-resampling-and-antialiasing]
tags: [computer-graphics, rendering, interpolation]
aliases: [mappatura delle texture, applicazione di texture]
references:
  - title: "Ray Tracing: The Next Week"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingTheNextWeek.html
    license: CC0-1.0
    note: Checked texture coordinates in the unit square and the longitude and latitude map of a sphere. Perspective correction and mipmaps are not in this source.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A brick wall could be modelled with a polygon for every brick, but it is far cheaper to draw one flat rectangle and look its colours up in a picture of bricks. Texture mapping does this: every point of a surface is given a position in an image, and shading reads the material's colour from there. Two questions decide the quality of the result. Which image position belongs to a given pixel, when the surface is seen in perspective? And which colour should be returned when one pixel covers a fraction of an image element, or thousands of them?

## Texture coordinates

A texture is a grid of $W\times H$ colour samples, called **texels**. Positions in it are described by coordinates $(u, v)$ that run from 0 to 1 across the image, so that they do not depend on its resolution. A texture coordinate function assigns a pair $(u, v)$ to each surface point.

For some shapes there is a formula. On a unit sphere, one can use the longitude $\phi \in [0, 2\pi)$ and the angle $\theta \in [0, \pi]$ from the bottom pole:

$$
u = \frac{\phi}{2\pi}, \qquad v = \frac{\theta}{\pi}
$$

This squeezes a whole row of texels into a point at each pole. For a triangle mesh, each vertex stores its own pair $(u, v)$, usually prepared by an artist who cuts the surface open and flattens it. Points inside a triangle get the [barycentric](line-and-triangle-rasterisation.md) combination of the values at the corners, measured on the triangle in space.

## Why linear interpolation on the screen fails

The words "in space" matter. Perspective makes equal steps along a receding surface look shorter as they get farther away, so equal steps on the screen are not equal steps on the surface.

Let an attribute $u$ vary linearly over a plane in space. In camera coordinates, with the image plane at distance 1, a point seen at screen position $(x, y)$ with depth $z$ is $(xz, yz, z)$. Linearity means $u = aX + bY + cZ + e$ for some constants, hence

$$
\frac{u}{z} = ax + by + c + \frac{e}{z}
$$

The page on [hidden surface removal](hidden-surface-removal.md) shows that $1/z$ is itself linear in $(x, y)$ on a plane that does not pass through the eye. Therefore $u/z$ is linear on the screen too. That gives the perspective-correct rule: interpolate $u/z$ and $1/z$ with the ordinary screen weights, then divide. For an edge with end values $(u_0, z_0)$ and $(u_1, z_1)$ and screen fraction $s$,

$$
u(s) = \frac{(1-s)\,u_0/z_0 + s\,u_1/z_1}{(1-s)/z_0 + s/z_1}
$$

If $z_0 = z_1$ the depths cancel and the rule reduces to $(1-s)u_0 + s u_1$, as it should for a surface parallel to the image plane.

**Example.** A floor stretches from $z_0 = 1$, where $u_0 = 0$, to $z_1 = 4$, where $u_1 = 1$. Halfway across the screen, $u/z$ is $(0 + 0.25)/2 = 0.125$ and $1/z$ is $(1 + 0.25)/2 = 0.625$. So $u = 0.125/0.625 = 0.2$. The middle of the picture shows a point only one fifth of the way along the floor, at depth $1/0.625 = 1.6$. Naive interpolation would have returned $0.5$.

```python
def correct(s, u0=0, z0=1, u1=1, z1=4):
    return ((1 - s) * u0 / z0 + s * u1 / z1) / ((1 - s) / z0 + s / z1)

for s in (0, 0.25, 0.5, 0.75, 1):
    print(s, round(correct(s), 3))
```

```output
0 0.0
0.25 0.077
0.5 0.2
0.75 0.429
1 1.0
```

![The same eight-band texture along an edge whose depth goes from 1 to 4. Interpolating on the screen gives bands of equal width; the perspective-correct rule makes the near bands wide and the far bands narrow.](../../../figures/computer-graphics/rendering/texture-mapping.svg)

## Magnification: between the texels

When the camera is close, one texel covers many pixels, and the lookup position falls between texel centres. Taking the nearest texel shows square blocks. **Bilinear filtering** blends the four surrounding texels instead. Texel $(i, j)$ has its centre at $((i+\tfrac12)/W, (j+\tfrac12)/H)$, so compute $x = uW - \tfrac12$ and $y = vH - \tfrac12$, take $i = \lfloor x\rfloor$, $j = \lfloor y\rfloor$, and use the fractional parts $\alpha = x - i$ and $\beta = y - j$ as weights:

$$
c = (1-\beta)\left[(1-\alpha)c_{i,j} + \alpha\, c_{i+1,j}\right] + \beta\left[(1-\alpha)c_{i,j+1} + \alpha\, c_{i+1,j+1}\right]
$$

Take a $4\times4$ texture and $(u, v) = (0.4, 0.3)$. Then $x = 1.1$ and $y = 0.7$, so $i = 1$, $j = 0$, $\alpha = 0.1$ and $\beta = 0.7$. Suppose the four grey values are $c_{1,0} = 10$, $c_{2,0} = 30$, $c_{1,1} = 50$ and $c_{2,1} = 90$. The two rows give $0.9\times10 + 0.1\times30 = 12$ and $0.9\times50 + 0.1\times90 = 54$, and the result is $0.3\times12 + 0.7\times54 = 41.4$. The weights are non-negative and add to 1, so the answer lies between the smallest and the largest of the four values.

Near the border, one of the four indices can fall outside the grid. The address rule then decides: clamping repeats the edge texel, and wrapping continues on the opposite side, which suits a pattern made to tile.

## Minification and mipmaps

When the surface is far away, one pixel covers many texels. Reading one or four of them undersamples the texture, and the result is [aliasing](../images/image-resampling-and-antialiasing.md): moiré patterns, and shimmering when the camera moves. The right value is an average over the pixel's footprint, which would be expensive to compute at each lookup.

A **mipmap** prepares averages in advance. Level 0 is the texture, and each further level halves the width and the height by averaging $2\times2$ blocks, down to a single texel (take a square texture whose side is a power of two). If the footprint of a pixel is about $\rho$ texels wide, with $\rho \ge 1$, the texels of level

$$
\lambda = \log_2 \rho
$$

are about as large as the pixel. A footprint of 8 texels gives level 3. Since $\lambda$ is seldom a whole number, **trilinear filtering** makes a bilinear lookup in each of the two nearest levels and blends the two results. That is eight texel reads, however large the footprint is.

The extra memory is modest. Each level has a quarter of the texels of the previous one, so the total is less than

$$
1 + \frac14 + \frac1{16} + \dots = \frac{1}{1-\frac14} = \frac43
$$

times the original. For a $256\times256$ texture, the nine levels hold $87\,381$ texels, compared with $65\,536$ for the first alone, a ratio of $1.3333$.

The weak point is that mipmap texels are square. A floor seen at a shallow angle has a long thin footprint. If the level is chosen by the long side, the image is blurred across the short one; if by the short side, it aliases along the long one. **Anisotropic filtering** takes several lookups along the long direction, at the finer level, and averages them.

## Common mistakes

Forgetting the half-texel shift moves the image by half a texel and breaks the match between mipmap levels. Interpolating $u$ on the screen makes textures bend visibly along the diagonal between the two triangles of a square. Averaging texels that are stored with a nonlinear brightness curve makes distant surfaces too dark, so colour textures should be decoded before filtering. Textures that hold normals or roughness are data rather than colours and must not be decoded that way.

The lookup result need not be a colour. A normal map perturbs the vector $\vec n$ in the [reflection model](shading-and-reflection-models.md), so that a flat polygon is lit as if it were rough, although its silhouette stays flat. In [ray tracing](ray-tracing.md) texture coordinates are computed at the hit point in space, so no perspective correction is needed, but the footprint of each ray still has to be estimated if the texture is to be filtered.
