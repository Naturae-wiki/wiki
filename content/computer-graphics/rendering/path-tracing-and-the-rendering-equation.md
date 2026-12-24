---
id: computer-graphics/rendering/path-tracing-and-the-rendering-equation
title: Path tracing and the rendering equation
summary: Full light transport written as an integral equation and estimated by averaging random paths.
prerequisites: [computer-graphics/rendering/ray-tracing, numerical-analysis/core-algorithms/monte-carlo-methods]
tags: [computer-graphics, rendering, monte-carlo]
aliases: [equazione del rendering, illuminazione globale]
references:
  - title: "Ray Tracing: The Rest of Your Life"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingTheRestOfYourLife.html
    license: CC0-1.0
    note: Checked the reflection integral, the Lambertian BRDF (albedo over pi), the cosine density and the Monte Carlo estimate. Russian roulette is not in this source.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a real room the ceiling is bright even if every lamp points at the floor, because the floor passes light on. Each surface is lit by all the others, which are in turn lit by it. This circular statement can be written as one equation, whose unknown is the light leaving every point in every direction. Path tracing solves it by random sampling: follow a path from the eye, choose a random direction at each bounce, collect the light that the path meets, and average many such paths.

## Radiance and the equation

The quantity carried along a ray is **radiance** $L$: power per unit area perpendicular to the ray and per unit solid angle, in $\mathrm{W\,m^{-2}\,sr^{-1}}$. In empty space it is constant along a ray, which is why it can be handed from the surface where a ray ends to the point where it began.

Let $\vec x$ be a surface point with normal $\vec n$, $\omega_o$ the direction towards the viewer and $\omega_i$ a direction from which light arrives, both pointing away from the surface. For opaque surfaces and one wavelength, the **rendering equation** is

$$
L_o(\vec x, \omega_o) = L_e(\vec x, \omega_o) + \int_{\Omega} f(\vec x, \omega_i, \omega_o)\, L_i(\vec x, \omega_i)\,\cos\theta_i\,\dd\omega_i
$$

Here $L_e$ is the emitted radiance, $\Omega$ is the hemisphere above the surface and $\theta_i$ is the angle between $\omega_i$ and $\vec n$. The cosine is the same factor as in [Lambert's law](shading-and-reflection-models.md). The function $f$, the **bidirectional reflectance distribution function** (BRDF), describes the material and has unit $\mathrm{sr^{-1}}$, which cancels the $\mathrm{sr}$ of $\dd\omega_i$, so that every term is a radiance.

What makes it an equation rather than a formula is that $L_i(\vec x, \omega_i)$ is the outgoing radiance $L_o$ of the first surface seen from $\vec x$ in direction $\omega_i$. The unknown stands on both sides.

For a Lambertian surface $f$ is a constant. In spherical coordinates the cosine integrates to

$$
\int_\Omega\cos\theta\,\dd\omega = \int_0^{2\pi}\!\!\int_0^{\pi/2}\cos\theta\sin\theta\,\dd\theta\,\dd\phi = 2\pi\cdot\tfrac12 = \pi
$$

so a surface that reflects a fraction $\rho$ (the **albedo**) of the arriving power must have $f = \rho/\pi$.

## A case with an exact solution

Consider a closed cavity whose walls all emit the same radiance $E$ in every direction and are Lambertian with the same albedo $\rho < 1$. By symmetry of the conditions, look for a solution with the same radiance $L$ everywhere. The integral becomes $(\rho/\pi)\,L\,\pi = \rho L$, so $L = E + \rho L$ and

$$
L = \frac{E}{1-\rho} = E + \rho E + \rho^2 E + \dots
$$

The series has a physical meaning: its terms are light that was emitted straight towards us, light reflected once, light reflected twice, and so on. For $E = 1$ and $\rho = 0.5$ the exact value is $2$. A program that keeps at most five reflections returns $1 + 0.5 + 0.25 + 0.125 + 0.0625 + 0.03125 = 1.96875$. This "furnace test" is a standard check for renderers, because an error in the factor $\pi$ or in the cosine shows up at once.

## Estimating one bounce

[Monte Carlo integration](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) replaces the integral by an average. Draw $\omega_i$ from a density $p$ on the hemisphere and compute

$$
X = \frac{f\,L_i\cos\theta_i}{p(\omega_i)}
$$

Its expected value is the integral, because $p$ cancels when we average, as long as $p > 0$ wherever the integrand is not zero. The choice of $p$ affects only the noise.

Two choices are common. The uniform density is $p = 1/(2\pi)$. The cosine density is $p = \cos\theta/\pi$, and for a Lambertian surface it turns the estimate into $X = \rho L_i$, with both the cosine and $\pi$ gone.

**Example.** Let a white surface ($\rho = 1$) lie under a sky with $L_i = \cos\theta$, brightest overhead. The exact reflected radiance is

$$
\frac1\pi\int_0^{2\pi}\!\!\int_0^{\pi/2}\cos^2\theta\sin\theta\,\dd\theta\,\dd\phi = 2\cdot\frac13 = \frac23
$$

With uniform sampling, $X = 2\cos^2\theta$, and $\cos\theta$ is uniform on $[0,1]$. So $\langle X^2\rangle = 4/5$ and the variance is $4/5 - 4/9 = 16/45 \approx 0.356$. With cosine sampling, $X = \cos\theta$, and $c = \cos\theta$ has density $2c$. So $\langle X^2\rangle = 1/2$ and the variance is $1/2 - 4/9 = 1/18 \approx 0.056$. The second method needs $6.4$ times fewer samples for the same error.

![Root mean square error of the estimated reflected radiance against the number of samples, both on logarithmic scales. Dots are simulations, lines are the predicted standard deviations; both fall as one over the square root of N, with cosine sampling lower.](../../../figures/computer-graphics/rendering/path-tracing-and-the-rendering-equation.svg)

## Whole paths and how to end them

To estimate $L_i$ itself, trace a ray in the direction $\omega_i$ and apply the same estimate where it lands. One sample therefore follows a single path, not a branching tree of rays. The program carries a **throughput** $\beta$, the product of the factors $f\cos\theta/p$ met so far, and at each surface adds $\beta L_e$ to the result.

Stopping after a fixed number of bounces loses the tail of the series, as seen above. **Russian roulette** stops without that systematic error. At each bounce continue with probability $q$, and if the path continues divide $\beta$ by $q$. If $Y$ is the value of the rest of the path, the expected value is $q\cdot(Y/q) + (1-q)\cdot 0 = Y$, so the average is unchanged. Making $q$ close to the albedo keeps the throughput from growing, and kills paths that carry little.

The program simulates the cavity, where every ray lands on a wall that looks the same. With cosine sampling each bounce multiplies $\beta$ by $\rho$.

```python
import random

def path(E, rho, q):
    total, beta = 0.0, 1.0
    while True:
        total += beta * E
        if random.random() >= q:
            return total
        beta *= rho / q

random.seed(1)
n = 200_000
for q in (0.5, 0.8):
    print(q, round(sum(path(1, 0.5, q) for _ in range(n)) / n, 2))
```

```output
0.5 2.0
0.8 2.0
```

Both agree with $E/(1-\rho) = 2$, although no path has a prescribed length. With $q = 0.5$ a path has 2 wall contacts on average, with $q = 0.8$ it has 5.

## Noise and light sources

An image is made by averaging $N$ independent paths per pixel. The standard deviation falls as $1/\sqrt N$, so halving the grain takes four times as many paths. The noise is worst when the lamps are small, since a random path rarely hits them, and those that do carry a large value.

The remedy is to sample the lamps on purpose. At each non-mirror hit, choose a random point $\vec y$ on a lamp, test its visibility with a shadow ray, and add its contribution directly. A small lamp area $\dd A$ at distance $r$, whose normal makes an angle $\theta_y$ with the connecting line, covers the solid angle

$$
\dd\omega = \frac{\cos\theta_y}{r^2}\,\dd A
$$

and this factor converts a density per area into a density per solid angle. It fails as $r \to 0$, where the estimate can become very large; bright isolated pixels often come from such cases.

## Common mistakes

If lamps are sampled directly, a random bounce that happens to reach a lamp must not add its emission again, unless the two estimates are combined with weights that sum to 1. Counting both makes the scene too bright. Forgetting to divide $\beta$ by $q$ makes it too dark. Perfect mirrors have a single outgoing direction rather than a density, so light sampling cannot be used there: the path follows the reflected ray, and any lamp it meets does count.

Averages must be taken on linear radiance values, before the conversion to stored pixel values. Noise should not be confused with bias either: more paths remove the first but not an error caused by a bounce limit.

## Limits and connections

The equation as written treats light as rays between opaque surfaces. It leaves out diffraction and interference, fluorescence, fog and light that travels below the surface of skin or marble; fog and subsurface light can be added with further integrals. Paths traced from the eye are also inefficient for light focused by a glass onto a table, because the path must find the lamp by chance after leaving a matt surface.

Path tracing uses the intersection tests and bounding boxes of [ray tracing](ray-tracing.md) unchanged. Ordinary ray tracing with point lamps and mirrors keeps a subset of these paths: those whose bounces before the last shaded surface are all perfect reflections or refractions.
