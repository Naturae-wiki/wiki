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

A fractal is a set that shows detailed structure at arbitrarily small scales, so that magnifying it never makes it look smooth. Many fractals are self-similar: parts of them are scaled copies of the whole. Their size is captured not by length, area or volume but by a dimension that can take non-integer values. Fractals appear in dynamics as the cross-sections of [strange attractors](strange-attractors.md), as basin boundaries and as the Cantor sets of surviving KAM tori, and elsewhere in physics as aggregates, percolation clusters and turbulent interfaces.

## Box-counting dimension

Cover a bounded set $S\subset\mathbb{R}^d$ with a grid of cubes of side $\epsilon$ and let $N(\epsilon)$ be the number of cubes that contain points of $S$. For a smooth curve $N\propto\epsilon^{-1}$, for a surface $N\propto\epsilon^{-2}$. This suggests the definition

$$
D_0 = \lim_{\epsilon\to 0}\frac{\ln N(\epsilon)}{\ln(1/\epsilon)},
$$

the **box-counting dimension**, when the limit exists (otherwise one uses the upper and lower limits). It is not changed by rescaling the set, since a constant factor in $N$ disappears in the limit. The **Hausdorff dimension** is a more refined definition that allows covers by sets of different sizes; it is never larger than the box-counting dimension and coincides with it for the strictly self-similar sets below. In practice $D_0$ is estimated from the slope of $\ln N$ against $\ln(1/\epsilon)$ over the range of scales where the data are reliable.

## Self-similar sets

Suppose a set is the union of $m$ copies of itself, each scaled down by factors $r_1,\dots,r_m < 1$, with the copies overlapping at most on negligible sets (the open-set condition). Then its dimension $D$ solves Moran's equation

$$
\sum_{i=1}^m r_i^{D} = 1,
$$

a result stated here without proof. When all ratios equal $r$ this gives $D = \ln m/\ln(1/r)$. Classic examples:

- **Cantor middle-thirds set:** remove the open middle third of $[0,1]$ and repeat on each remaining piece. It consists of $m = 2$ copies scaled by $r = 1/3$, so $D = \ln 2/\ln 3 = 0.6309$. It is uncountable but has total length zero.
- **Koch curve:** $m = 4$ copies scaled by $1/3$, $D = \ln 4/\ln 3 = 1.2619$. Its length grows by $4/3$ at each construction step and is infinite in the limit, while the area it encloses stays finite.
- **Sierpinski triangle:** $m = 3$ copies scaled by $1/2$, $D = \ln 3/\ln 2 = 1.5850$.

Random fractals such as diffusion-limited aggregates (dimension close to $1.71$ in the plane) or critical percolation clusters (exactly $91/48\approx 1.896$ in two dimensions, a result of the theory of critical phenomena) are self-similar only in a statistical sense.

## Worked example: counting boxes on the Cantor set

After $k$ steps the construction of the Cantor set leaves $2^k$ intervals of length $3^{-k}$. Choosing $\epsilon = 3^{-k}$, each interval is covered by one box (the endpoints can be aligned with the grid), so $N(\epsilon) = 2^k$ and

$$
\frac{\ln N}{\ln(1/\epsilon)} = \frac{k\ln 2}{k\ln 3} = 0.6309
$$

for every $k$, as Moran's equation predicts. With $k = 5$: $N = 32$ boxes of side $1/243$. **Limiting cases:** if the middle piece removed has zero length the construction leaves the whole interval, two copies scaled by $1/2$, and $D = \ln 2/\ln 2 = 1$; if the remaining pieces shrink to points, $r\to 0$ and $D\to 0$.

## Fractals in dynamics and generalised dimensions

The Cantor structure of a chaotic attractor comes from repeated stretching and folding: each application of the flow or map multiplies the number of layers, while contraction thins them. On an attractor, trajectories do not visit all parts equally often, so one defines a family of generalised (Rényi) dimensions $D_q$, weighting each box by the probability $P_i$ that a long trajectory lies in it: $D_q = \lim_{\epsilon\to 0}\frac{1}{q-1}\frac{\ln\sum_i P_i^q}{\ln\epsilon}$. Here $D_0$ is the box-counting dimension, $D_1$ (taken as a limit $q\to 1$) is the information dimension and $D_2$ the correlation dimension, which the Grassberger–Procaccia algorithm estimates from time series. If the $D_q$ differ, the set is called multifractal. For the Hénon attractor $D_0\approx 1.26$, consistent with the Kaplan–Yorke estimate from its [Lyapunov exponents](lyapunov-exponents.md).
