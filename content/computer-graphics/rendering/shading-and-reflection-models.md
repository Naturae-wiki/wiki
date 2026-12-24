---
id: computer-graphics/rendering/shading-and-reflection-models
title: Shading and reflection models
summary: Computing the colour of a surface from light, normal and viewer, with the Lambert, Phong and Blinn-Phong models.
prerequisites: [computer-graphics/rendering/hidden-surface-removal, geometry/vector-algebra/dot-product]
tags: [computer-graphics, rendering, light]
aliases: [modelli di illuminazione, modello di Phong]
references:
  - title: "Ray Tracing in One Weekend"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingInOneWeekend.html
    license: CC0-1.0
    note: Checked the Lambertian cosine distribution, mirror reflection and Schlick's approximation. The Phong and Blinn-Phong formulas are not in this source.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Once we know which surface a pixel shows, we need its colour. That depends on how much light arrives, how the surface is tilted, and how the material sends light towards the viewer. A lit sheet of matt paper looks about equally bright from every viewing angle, while a polished ball shows a small bright spot that moves as you move your head. A reflection model captures such behaviour in a formula that uses a few unit vectors and a few material constants. The models here are local: they consider light that travels straight from a lamp to the surface and then to the eye, and ignore light bounced from other objects.

## The vectors

At the surface point take four unit vectors, all pointing away from it: the normal $\vec n$, the direction $\vec l$ to the light, the direction $\vec v$ to the viewer, and the mirror direction $\vec r$ of the light. Because the vectors have length 1, a [dot product](../../geometry/vector-algebra/dot-product.md) of two of them is the cosine of the angle between them.

To find $\vec r$, split $\vec l$ into a part along the normal, $(\vec n\cdot\vec l)\,\vec n$, and a remainder lying in the surface. Mirror reflection keeps the first part and reverses the second:

$$
\vec r = (\vec n\cdot\vec l)\,\vec n - \left(\vec l - (\vec n\cdot\vec l)\,\vec n\right) = 2(\vec n\cdot\vec l)\,\vec n - \vec l
$$

## Diffuse reflection

Consider a beam of parallel light with cross-section $S$. If it strikes a surface at angle $\theta$ from the normal, the same power is spread over the larger area $S/\cos\theta$, so each unit of area receives a fraction $\cos\theta = \vec n\cdot\vec l$ of what it would get head on. An ideal matt surface, called **Lambertian**, then looks equally bright from all directions above it. Its reflected light is therefore

$$
I_\text{diff} = k_d\,L\,\max(0, \vec n\cdot\vec l)
$$

where $L$ is the strength of the light and $k_d$, between 0 and 1, is the diffuse coefficient, one value for each colour channel. The maximum is needed because a negative dot product means that the light is behind the surface, where it contributes nothing. The viewer $\vec v$ does not appear.

The cosine can seem to be used twice, since a Lambertian surface also sends less power per unit solid angle at grazing angles, again in proportion to a cosine. But a viewer at a grazing angle sees more surface area within each pixel, by the inverse of that cosine, and the two effects cancel.

## Highlights: Phong and Blinn-Phong

A glossy surface sends extra light into directions close to $\vec r$. The Phong model describes this with a power of a cosine:

$$
I = k_a L_a + L\left[k_d \max(0, \vec n\cdot\vec l) + k_s \max(0, \vec r\cdot\vec v)^{p}\right]
$$

The specular term is dropped when $\vec n\cdot\vec l \le 0$. The coefficient $k_s$ sets the strength of the highlight, and the exponent $p$ its sharpness: a large $p$ makes the power fall quickly as the viewer leaves the mirror direction. The first term, $k_a L_a$, is a constant ambient light, a crude substitute for all the light that arrives after several bounces. With several lamps, the bracket is added up over the lamps, each with its own $L$ and $\vec l$.

The Blinn-Phong variant replaces $\vec r\cdot\vec v$ by $\vec n\cdot\vec h$, where

$$
\vec h = \frac{\vec l + \vec v}{|\vec l + \vec v|}
$$

is the halfway vector. If the viewer stands exactly in the mirror direction then $\vec h = \vec n$, and both models peak. When $\vec l$, $\vec v$ and $\vec n$ lie in one plane, the angle between $\vec n$ and $\vec h$ is half the angle between $\vec r$ and $\vec v$. For small angles $\alpha$, $\cos^p\alpha \approx e^{-p\alpha^2/2}$, so halving the angle must be balanced by making the exponent about four times larger.

![Reflection at a point, with the light at about 37 degrees from the normal. The dashed half circle is the diffuse reflection, equal in all directions; the solid lobe is the Phong term with exponent 10, centred on the mirror direction r, and its length towards v is small.](../../../figures/computer-graphics/rendering/shading-and-reflection-models.svg)

## A worked example

Let $\vec n = (0, 0, 1)$, $\vec l = (0.6, 0, 0.8)$ and $\vec v = (0, 0, 1)$, with $k_a = 0.1$, $k_d = 0.6$, $k_s = 0.3$, $L = L_a = 1$ and $p = 10$ (values chosen for illustration). Then $\vec n\cdot\vec l = 0.8$ and

$$
\vec r = 2(0.8)(0, 0, 1) - (0.6, 0, 0.8) = (-0.6, 0, 0.8), \qquad \vec r\cdot\vec v = 0.8
$$

The diffuse term is $0.6\times0.8 = 0.48$. The specular term is $0.3\times0.8^{10} = 0.3\times0.1074 = 0.0322$. With the ambient term the total is $0.1 + 0.48 + 0.0322 = 0.612$.

For Blinn-Phong, $\vec l+\vec v = (0.6, 0, 1.8)$ has length $\sqrt{3.6}$, so $\vec n\cdot\vec h = 1.8/\sqrt{3.6} = \sqrt{0.9} = 0.949$. The program compares exponents.

```python
from math import sqrt

def dot(a, b): return sum(x * y for x, y in zip(a, b))
def unit(a): return tuple(x / sqrt(dot(a, a)) for x in a)

def shade(n, l, v, p, blinn, ka=0.1, kd=0.6, ks=0.3):
    nl = dot(n, l)
    if nl <= 0:
        return ka
    if blinn:
        c = dot(n, unit(tuple(a + b for a, b in zip(l, v))))
    else:
        c = dot(tuple(2 * nl * a - b for a, b in zip(n, l)), v)
    return ka + kd * nl + ks * max(0, c) ** p

n, l, v = (0, 0, 1), (0.6, 0, 0.8), (0, 0, 1)
print(round(shade(n, l, v, 10, False), 3))
print(round(shade(n, l, v, 10, True), 3), round(shade(n, l, v, 40, True), 3))
```

```output
0.612
0.757 0.616
```

With the same exponent, Blinn-Phong gives a wider and here much brighter highlight. With four times the exponent, the two models nearly agree. As a limiting check, move the viewer to $\vec v = \vec r$: both cosines become 1 and both totals become $0.1 + 0.48 + 0.3 = 0.88$, whatever the exponent.

## Where the formula is evaluated

A triangle mesh usually approximates a curved surface, and there are three common places to apply the model. **Flat shading** uses one normal per triangle, and the facets are visible. **Gouraud shading** evaluates the model at the vertices and interpolates the resulting colours, which is smooth and cheap but can miss a highlight that falls inside a triangle. **Phong shading** interpolates the normals across the triangle, rescales them to unit length, and evaluates the model at each pixel. It shares a name with the Phong reflection model but is a separate idea: either can be used without the other.

For a small lamp radiating uniformly, $L$ should fall as the inverse square of the distance, since its power spreads over a sphere of area $4\pi d^2$. For a very distant source such as the sun, $L$ and $\vec l$ are practically constant over a scene.

## Limits of these models

The constants of the Phong model are chosen by eye. Nothing prevents the reflected light from exceeding the incoming light, so physically based renderers use reflection functions that respect energy conservation. A Lambertian surface that reflects a fraction $\rho$ of the incoming power has the constant reflection function $\rho/\pi$, a fact used in [path tracing](path-tracing-and-the-rendering-equation.md).

Real reflectance also grows towards grazing angles. For a non-metal, Schlick's approximation is

$$
R(\theta) \approx R_0 + (1-R_0)(1-\cos\theta)^5, \qquad R_0 = \left(\frac{1-\eta}{1+\eta}\right)^2
$$

with $\eta$ the refractive index relative to the surrounding air. Glass with $\eta = 1.5$ has $R_0 = 0.04$. At $60^\circ$ from the normal the formula gives $0.04 + 0.96/32 = 0.07$, and at $80^\circ$ about $0.41$, which is why a window seen edge-on looks like a mirror.

## Common mistakes

Vectors that are not normalised make the dot products meaningless as cosines, and a high exponent magnifies the error. Interpolated normals must be rescaled for the same reason. Omitting the clamp at zero lets lamps behind a surface subtract light. Adding colours that are stored in a nonlinear encoding is another error: light adds linearly, so stored values must be decoded first, as explained in [digital images and colour](../images/digital-images-and-colour.md). Finally, none of these formulas knows about shadows. Whether the lamp is visible from the point must be tested separately, for example with the shadow rays of [ray tracing](ray-tracing.md).

The coefficients need not be constant over a surface: [texture mapping](texture-mapping.md) reads $k_d$ from an image.
