---
id: mechanics/nonlinear-dynamics-and-chaos/fractals
title: Fractals
summary: Sets with structure on every scale, often self-similar, whose size is measured by a box-counting or Hausdorff dimension that need not be an integer, as for chaotic attractors.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/strange-attractors]
tags: [fractals, chaos, dimension]
aliases: [frattali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Look at a circle through a stronger and stronger lens and it soon looks like a straight line. Look at a coastline and new bays and headlands keep appearing. A **fractal is a set that shows detail at every scale, so that no magnification makes it look smooth**. Length and area describe such sets badly: a length may come out infinite and an area zero. The useful question is instead how fast the detail multiplies as one looks more closely, and the answer is a number, the *dimension*, that need not be whole. In dynamics fractals appear as cross-sections of [strange attractors](strange-attractors.md); elsewhere they describe aggregates, clusters and rough surfaces.

## Dimension by counting boxes

Cover the set with a grid of boxes of side $\epsilon$ and let $N(\epsilon)$ be the number of boxes that contain some part of it. Halve $\epsilon$. A smooth curve then needs $2$ times as many boxes, a flat patch $4 = 2^2$ times, a solid $8 = 2^3$ times. The exponent is the dimension. In general, if $N\approx C\epsilon^{-D}$, taking logarithms gives $\ln N\approx\ln C + D\ln(1/\epsilon)$, and dividing by $\ln(1/\epsilon)$ makes the constant irrelevant as $\epsilon\to0$:

$$
D_0 = \lim_{\epsilon\to0}\frac{\ln N(\epsilon)}{\ln(1/\epsilon)} .
$$

This is the **box-counting dimension**, defined when the limit exists. $N$ and $D_0$ are pure numbers, and $\epsilon$ is measured in units of some fixed length. Changing that unit only changes $C$, so the dimension does not depend on the size of the object.

The **Hausdorff dimension** is a refinement that allows covers by pieces of different sizes. It is never larger than $D_0$, and equals it for the self-similar sets below. The two can differ: the rational numbers in $[0, 1]$ have box dimension $1$, since every box contains some, but Hausdorff dimension $0$.

## Self-similar sets

Suppose a set consists of $m$ copies of itself, each reduced by a factor $r < 1$, that do not overlap except perhaps at their edges. Reduce the boxes along with the copies. Covering one copy with boxes of side $r\epsilon$ takes as many boxes as covering the whole set with side $\epsilon$. For $m$ copies, up to edge effects,

$$
N(r\epsilon) = m\,N(\epsilon) .
$$

Insert $N = C\epsilon^{-D}$. The left side is $C\,r^{-D}\epsilon^{-D}$, so $r^{-D} = m$ and

$$
D = \frac{\ln m}{\ln(1/r)} .
$$

If the copies have different ratios $r_1,\dots,r_m$, the same argument gives $N(\epsilon) = \sum_iN(\epsilon/r_i)$, and hence **Moran's equation** $\sum_ir_i^{D} = 1$. A rigorous proof has to control the overlaps.

| Set | $m$ | $r$ | $D$ |
|---|---|---|---|
| segment | $2$ | $1/2$ | $1$ |
| filled square | $4$ | $1/2$ | $2$ |
| Cantor middle-thirds set | $2$ | $1/3$ | $0.631$ |
| Koch curve | $4$ | $1/3$ | $1.262$ |
| Sierpinski triangle | $3$ | $1/2$ | $1.585$ |

The first two lines are a check: ordinary shapes keep their ordinary dimension.

## Two classic constructions

**Cantor set.** Remove the open middle third of $[0, 1]$, then the middle third of each remaining piece, and so on. After $k$ steps there are $2^k$ intervals of length $3^{-k}$, with total length $(2/3)^k\to0$. What is left has zero length, but it is not empty and not even countable: it contains every number that can be written in base three without the digit $1$.

**Koch curve.** Replace the middle third of a segment by the other two sides of an equilateral triangle, and repeat on every segment. Each step turns $3$ parts into $4$, so the length after $k$ steps is $(4/3)^k$ times the original. It has no limit, although the curve stays inside a small region.

## Worked example: measuring a dimension

**Exact case.** For the Cantor set choose $\epsilon = 3^{-k}$. One box covers each interval of step $k$, so $N = 2^k$. With $k = 5$, $N = 32$ boxes of side $1/243$, and $\ln32/\ln243 = 3.466/5.493 = 0.631$, the predicted value.

**Numerical case.** In most cases one must count.

![Box counting. Left: the boxes of side 1/8 and of side 1/32 that the Koch curve enters. Right: number of boxes against $1/\epsilon$ on logarithmic axes. For the Koch curve (circles) each point is averaged over 40 positions of the grid; the segment (squares) and the Cantor set (triangles) lie on lines of smaller slope. The slope is the dimension.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/box-counting-koch.svg)

For the Koch curve the averaged counts are $17.6$ boxes at $\epsilon = 1/8$ and $3094$ at $1/512$. A straight line fitted to all points in this range has slope $1.25$, close to the exact $\ln4/\ln3 = 1.262$. A single grid gives less regular numbers: the two on the left, $14$ and $90$, taken alone would suggest $\ln(90/14)/\ln4 = 1.34$. Reliable estimates need many scales, and preferably many grids.

**A chaotic attractor.** The same count on three million points of the Hénon attractor, with $x$ and $y$ in their natural units, gives $63$ boxes at $\epsilon = 1/8$ and $4555$ at $1/256$, an average slope of $1.24$. Published values of its box dimension are about $1.26$ to $1.28$: convergence is slow.

## Fractals in dynamics

Why should mechanics produce such sets? A chaotic flow stretches a region and folds it back. Each fold multiplies the number of layers while contraction thins them, which is the recipe $m$ copies, ratio $r$. If a map makes two thinner copies with ratios $r_1$ and $r_2$, Moran's equation gives the dimension across the layers directly.

A trajectory does not visit all parts of an attractor equally often. Let $P_i$ be the fraction of time it spends in box $i$. The **generalised dimensions**

$$
D_q = \lim_{\epsilon\to0}\frac{1}{q - 1}\,\frac{\ln\sum_iP_i^{\,q}}{\ln\epsilon}
$$

weight the boxes by this fraction. For $q = 0$ each occupied box counts as $1$ and $D_0$ returns. The limit $q\to1$ gives the information dimension, and $D_2$ is the correlation dimension, popular with experimental data because it can be found from distances between pairs of points. If all boxes are equally likely, $P_i = 1/N$, the sum is $N^{1-q}$ and every $D_q$ equals $D_0$. If the values differ, the set is called **multifractal**.

Fractals also form the boundaries between basins of attraction, where a tiny change of the start decides the final state, and the sets of phase-space points left over by broken tori in [Hamiltonian chaos](hamiltonian-chaos.md).

## Common mistakes and connections

- **"Fractal means non-integer dimension."** Usually, not always. The boundary of the Mandelbrot set has dimension $2$.
- **"Every fractal is exactly self-similar."** Coastlines, or clusters grown by diffusing particles (dimension about $1.71$ in the plane), are similar to their parts only on average.
- **Forgetting the range of scales.** A real object is fractal between two lengths: a coastline is not one below the size of a grain of sand. Quote the range with the dimension.
- **Counting with too little data.** When boxes are smaller than the spacing of the points, $N$ stops growing at the number of points and the slope falls to zero.

The concept extends the study of [strange attractors](strange-attractors.md), whose dimension can also be estimated from [Lyapunov exponents](lyapunov-exponents.md). The [Duffing oscillator](duffing-oscillator.md) gives a fractal [Poincaré section](poincare-sections.md) in a mechanical system.
