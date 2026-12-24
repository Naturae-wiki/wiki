---
id: computer-graphics/images/image-resampling-and-antialiasing
title: Image resampling and antialiasing
summary: Resizing and rotating images by reconstructing a continuous picture, smoothing it to suit the new grid and sampling again, without jagged edges or false patterns.
prerequisites: [computer-graphics/images/image-filtering, analysis/fourier-analysis-and-transforms/sampling-theorem]
tags: [computer-graphics, images, sampling]
aliases: [ricampionamento di immagini, antialiasing, interpolazione bilineare]
references:
  - title: "Ray Tracing in One Weekend: Antialiasing"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingInOneWeekend.html
    license: CC0-1.0
    note: Checked point sampling, the distant checkerboard and averaging several samples over a square around the pixel.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Enlarging, shrinking or rotating an image asks for its brightness at places where nobody measured it. The new grid does not line up with the old one, so each new pixel falls somewhere between old pixels. The way to think about this is to imagine the continuous picture that the old samples stand for, and to sample that picture again on the new grid. Two things can go wrong. A poor guess at what lies between the samples gives blocks or blur. And if the new grid is coarser than the old, detail that it cannot represent does not simply vanish: it reappears as a pattern that was never there, unless it is removed first.

## Three steps

Resampling consists of **reconstruction**, which turns samples into a function of continuous position, **prefiltering**, which removes detail too fine for the new grid, and **sampling** at the new positions. When the new grid is at least as fine as the old in every direction, prefiltering is unnecessary and the work reduces to interpolation.

The coordinates need care. A common convention treats pixel $i$ as an interval of width 1 with its centre at $i + \tfrac12$. If an image of width $W$ is resized to width $W'$, the centre of new pixel $i'$ corresponds to the old position

$$
x = \left(i' + \tfrac12\right)\frac{W}{W'} - \tfrac12,
$$

measured in old pixel indices. Going from 4 pixels to 2, the new pixel 0 lies at $x = \tfrac12 \cdot 2 - \tfrac12 = 0.5$, halfway between old pixels 0 and 1. The simpler formula $x = i' W/W'$ would give 0, and the picture would shift by half an old pixel.

## Interpolation between pixels

**Nearest neighbour** takes the value of the closest old pixel. It is fast and introduces no new values, which is right for images whose pixels are labels rather than brightness. Enlarged pictures look like blocks.

**Bilinear interpolation** mixes the four surrounding pixels. Let the point be a fraction $u$ of the way from column $x_0$ to the next and $v$ from row $y_0$ to the next, with $0 \le u, v \le 1$. Interpolating linearly along both rows and then between them gives

$$
f = (1-u)(1-v)\,I_{00} + u(1-v)\,I_{10} + (1-u)v\,I_{01} + uv\,I_{11},
$$

where $I_{10}$ is the pixel one column to the right. The weights are not negative and add up to 1, so the result stays between the smallest and the largest of the four. For $I_{00} = 10$, $I_{10} = 50$, $I_{01} = 30$, $I_{11} = 90$ and $u = 0.25$, $v = 0.5$, the two rows give $10 + 0.25 \cdot 40 = 20$ and $30 + 0.25 \cdot 60 = 45$, and halfway between is $32.5$.

**Bicubic interpolation** uses a $4 \times 4$ neighbourhood and a smooth curve. The usual kernels have some negative weights, so edges look crisper, but values can overshoot the input range and must be clamped.

## Why shrinking creates false patterns

Consider one row of an image with brightness $\cos(2\pi \cdot \tfrac38 n)$ around a mean grey, which is $\tfrac38$ of a cycle per pixel. The [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) allows frequencies below $\tfrac12$ cycle per pixel, so this pattern is represented correctly. Now halve the width by keeping every second pixel. With $n = 2m$ the kept values are

$$
\cos\left(2\pi \cdot \tfrac34 m\right) = \cos\left(2\pi m - 2\pi \cdot \tfrac14 m\right) = \cos\left(2\pi \cdot \tfrac14 m\right).
$$

The step uses that $m$ is an integer and that the cosine is even. The frequency $\tfrac34$ is too high for the new grid, and the samples are identical to those of a pattern with $\tfrac14$ cycle per new pixel, or $\tfrac18$ per old pixel. The stripes have become three times as wide. This is **aliasing**, and in two dimensions it produces the moiré patterns seen on shrunken pictures of brickwork or cloth.

![Upper plot: a fine pattern of 3/8 cycle per pixel. The large dots are the samples kept when the width is halved, and they lie on the dashed curve, a pattern three times as wide that is not in the image. Lower plot: after smoothing with weights 1/4, 1/2, 1/4 the same kept samples have an amplitude of about 0.15, so the false pattern nearly disappears.](../../../figures/computer-graphics/images/downsampling-alias.svg)

Once the samples have been taken, no later processing can tell whether the wide stripes were real. The fine pattern has to be removed before.

## Prefiltering

Blur first, then drop pixels. The effect of the kernel $(\tfrac14, \tfrac12, \tfrac14)$ on a cosine of frequency $f$ is found by adding the two neighbours:

$$
\tfrac14\cos\bigl(2\pi f(n-1)\bigr) + \tfrac14\cos\bigl(2\pi f(n+1)\bigr) = \tfrac12 \cos(2\pi f)\cos(2\pi f n),
$$

so the output is the input multiplied by $\tfrac12\bigl(1 + \cos 2\pi f\bigr)$. At $f = 0$ the factor is 1, at $f = \tfrac12$ it is 0, and at our $f = \tfrac38$ it is $\tfrac12(1 - 0.7071) \approx 0.146$.

```python
from math import cos, pi

row = [cos(2 * pi * 3 * n / 8) for n in range(16)]
smooth = [(row[n - 1] + 2 * row[n] + row[(n + 1) % 16]) / 4 for n in range(16)]
wide = [cos(2 * pi * m / 4) for m in range(8)]
print(all(abs(row[2 * m] - wide[m]) < 1e-9 for m in range(8)))
print(round(max(row[::2]), 3), round(max(smooth[::2]), 3))
```

```output
True
1.0 0.146
```

The pattern that cannot be shown is replaced by nearly uniform grey, which is what an observer sees from far away. The filter also weakens detail that the new grid could hold: at $f = \tfrac18$ the factor is $0.854$. An ideal filter would cut exactly at the new limit, but its kernel is the infinitely long sinc function, and shortened versions of it produce ripples beside sharp edges. Practical filters are compromises between leftover aliasing, blur and ripples.

The blur must grow with the reduction. For shrinking by a factor $s$, the average of each $s \times s$ block is the simplest adequate choice, called **area averaging**. Bilinear interpolation alone is not a substitute: it reads four pixels however large $s$ is, so shrinking by 8 ignores most of the image. When many sizes are needed quickly, as for textures in a game, programs store a **mipmap**, a series of copies each half the size of the one before. Along each axis the copies halve, so their pixel counts fall by a factor of 4, and all the extra copies together take less than $\tfrac14 + \tfrac1{16} + \dots = \tfrac13$ of the original storage.

## Rotating an image

It is tempting to loop over the old pixels, rotate each position and write the value there. After rounding, some new pixels receive two values and others none, which leaves holes. The remedy is **inverse mapping**: loop over the new pixels, apply the inverse rotation to find the source position, and interpolate there. Each new pixel then gets exactly one value, or a background colour if the source position lies outside the image.

A rotation does not change the scale, so interpolation without prefiltering is usually acceptable. Each bilinear pass blurs slightly, however, so ten rotations by $9°$ give a softer picture than one by $90°$, which can be done exactly by moving pixels. It is better to combine the transformations and resample once.

## Antialiasing drawn shapes

A drawn shape has an abrupt boundary, and an abrupt step contains arbitrarily high frequencies, so testing only the centre of each pixel causes aliasing at any resolution. It appears as staircases along slanted edges and as thin lines that break up.

The equivalent of prefiltering is to average the shape over the area of the pixel. A pixel that is 30 per cent covered by white over black should emit about 30 per cent of the light. **Supersampling** estimates this coverage by testing several points. With a $4 \times 4$ grid of test points, a pixel in which 5 points fall inside gets $5/16 \approx 31$ per cent. There are 17 possible levels. More samples in one spot would add nothing, because they must be spread over the pixel to measure its area.

The mixture is one of light, so averaging belongs in linear values, before the encoding described in [digital images and colour](digital-images-and-colour.md).

## Common mistakes

**Blurring after shrinking.** By then the false pattern is ordinary data at a permitted frequency.

**Resizing up expecting new detail.** Interpolation invents no information. Enlarging gives a smoother picture, not a more detailed one.

**Interpolating labels.** Averaging region numbers 1 and 3 gives 2, a different region. Nearest neighbour is the safe choice there.

**One scale for both axes.** An image squeezed only horizontally needs smoothing only horizontally.

## Connections

[Image filtering](image-filtering.md) supplies the kernels and this page explains when they are obligatory. Line and triangle rasterisation decides coverage at sample points, and texture mapping resamples an image for each visible surface.
