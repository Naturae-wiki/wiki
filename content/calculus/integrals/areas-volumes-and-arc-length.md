---
id: calculus/integrals/areas-volumes-and-arc-length
title: "Areas, volumes and arc length"
summary: "Slicing a shape into thin pieces to get areas between curves, volumes of revolution and lengths of curves."
prerequisites: [calculus/integrals/fundamental-theorem-of-calculus]
tags: [integrals, geometry, solids-of-revolution]
aliases: ["Aree, volumi e lunghezza di un arco", Solidi di rotazione, Rettificazione delle curve]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Calculus, sections 6.1 and 6.2: area, length and volume with definite integrals"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "Files source/sec-6-1-area.xml and sec-6-2-volume.xml: area between curves, slices in x or y, disk and washer methods, arc length formula."
---

To measure a shape with a curved boundary, cut it into thin slices. Each slice is nearly a figure we already know: a rectangle, a flat cylinder, a straight segment. Add the slices, then make them thinner. The sums approach an integral, and the integral can be computed with an antiderivative. The method is always the same; what needs care is choosing slices whose error really disappears in the limit.

## Area between two curves

Let $f$ and $g$ be continuous on $[a,b]$ with $f(x)\le g(x)$. Cut the region between the graphs at the points $a=x_0<x_1<\dots<x_n=b$. A slice of width $\Delta x_i=x_i-x_{i-1}$ is close to a rectangle of height $g(\xi_i)-f(\xi_i)$, where $\xi_i$ is any point of $[x_{i-1},x_i]$. The sum of the rectangles is a [Riemann sum](riemann-integral.md) of the continuous function $g-f$, so in the limit

$$
\text{Area}=\int_a^b\big(g(x)-f(x)\big)\,\dd x .
$$

The curves may lie below the $x$ axis; only the difference matters. If they cross, the integrand is $|g-f|$, and the interval must be split at the crossings.

When a region is described more simply by $x$ as a function of $y$, cut horizontally. If $p(y)\le x\le q(y)$ for $c\le y\le d$, the area is $\int_c^d\big(q(y)-p(y)\big)\,\dd y$.

## Volumes by slices

Suppose a solid lies between the planes $x=a$ and $x=b$, and the plane perpendicular to the $x$ axis at $x$ cuts it in a region of area $A(x)$, a continuous function. A slice of thickness $\Delta x_i$ has volume about $A(\xi_i)\,\Delta x_i$, which leads to

$$
V=\int_a^bA(x)\,\dd x .
$$

We state this general formula without proof.

For a **solid of revolution** the step from slices to integral can be checked completely. Let $r\ge0$ be continuous on $[a,b]$, and rotate the region under its graph about the $x$ axis. On $[x_{i-1},x_i]$ let $m_i$ and $M_i$ be the least and greatest values of $r$. The slice of the solid contains a cylinder of radius $m_i$ and lies inside one of radius $M_i$, so

$$
\sum_i\pi m_i^2\,\Delta x_i\le V\le\sum_i\pi M_i^2\,\Delta x_i .
$$

These are the lower and upper sums of the continuous function $\pi r^2$. Both tend to its integral as the slices get thin, and $V$ is trapped between them:

$$
V=\pi\int_a^br(x)^2\,\dd x .
$$

If the region lies between two graphs $0\le r(x)\le R(x)$, subtract the inner solid. The slices are rings, or washers, and $V=\pi\int_a^b\big(R(x)^2-r(x)^2\big)\,\dd x$.

**Shells.** Now rotate about the $y$ axis the region $0\le y\le h(x)$, $a\le x\le b$, with $a\ge0$ and $h\geq0$ continuous. The part over $[x_{i-1},x_i]$ becomes a hollow cylinder. Its base has area $\pi(x_i^2-x_{i-1}^2)=2\pi\bar x_i\,\Delta x_i$, where $\bar x_i$ is the midpoint. Its volume lies between those of shells with heights equal to the minimum and the maximum of $h$ on that interval, so by the intermediate value theorem it equals $2\pi\bar x_i\,h(\xi_i)\,\Delta x_i$ for some $\xi_i$ in the interval. Replacing $\bar x_i$ by $\xi_i$ changes the sum by at most $2\pi(b-a)\,\delta\max h$, where $\delta$ is the greatest slice width, and this tends to $0$. Therefore

$$
V=2\pi\int_a^bx\,h(x)\,\dd x .
$$

## One region, three numbers

Take the region between $y=x^2$ and $y=x$ for $0\le x\le1$.

- Its area is $\int_0^1(x-x^2)\,\dd x=\tfrac12-\tfrac13=\tfrac16$.
- Rotated about the $x$ axis, it gives $\pi\int_0^1(x^2-x^4)\,\dd x=\pi\left(\tfrac13-\tfrac15\right)=\tfrac{2\pi}{15}\approx0.419$.
- Rotated about the $y$ axis, shells of height $x-x^2$ give $2\pi\int_0^1(x^2-x^3)\,\dd x=2\pi\left(\tfrac13-\tfrac14\right)=\tfrac\pi6\approx0.524$.

The second solid is larger because, on average, the region lies farther from the $y$ axis than from the $x$ axis. The last value can be checked with washers. At height $y$ the region runs from $x=y$ to $x=\sqrt y$, so $V=\pi\int_0^1(y-y^2)\,\dd y=\tfrac\pi6$, as before.

![Left: the region between $y=x^2$ and $y=x$ with one vertical slice. Right: the curve $y=x^{3/2}$ from $0$ to $4$ and an inscribed polygon with two sides; the polygon is shorter than the curve.](../../../figures/calculus/integrals/slices-and-inscribed-polygon.svg)

## Arc length

What is the length of a curve? Straight segments have a length, so inscribe polygons. For the graph of $f$ on $[a,b]$ and a partition as above, let

$$
\ell=\sum_{i=1}^n\sqrt{(x_i-x_{i-1})^2+\big(f(x_i)-f(x_{i-1})\big)^2}
$$

be the length of the polygon with vertices on the graph. The **length** $L$ of the graph is the supremum of $\ell$ over all partitions, if it is finite.

**Theorem.** If $f$ has a continuous derivative on $[a,b]$, then

$$
L=\int_a^b\sqrt{1+f'(x)^2}\,\dd x .
$$

**Proof.** By the [mean value theorem](../derivatives/mean-value-theorem.md), $f(x_i)-f(x_{i-1})=f'(\xi_i)\,\Delta x_i$ for some $\xi_i$ between $x_{i-1}$ and $x_i$. So

$$
\ell=\sum_i\sqrt{1+f'(\xi_i)^2}\;\Delta x_i ,
$$

a Riemann sum of a continuous function. Call $J$ the integral of that function. As the greatest width tends to $0$, $\ell\to J$. Hence polygons come as close to $J$ as we like, and $L\ge J$. Conversely, take any polygon, of length $\ell_0$, and keep adding vertices so that the greatest width tends to $0$. By the triangle inequality adding a vertex never shortens a polygon, so all the new lengths are at least $\ell_0$; they tend to $J$, so $\ell_0\le J$. This holds for every polygon, thus $L\le J$. $\blacksquare$

**Example.** For $y=x^{3/2}$ on $[0,4]$ we have $y'=\tfrac32\sqrt x$, and

$$
L=\int_0^4\sqrt{1+\tfrac94x}\,\dd x=\frac{8}{27}\left[\left(1+\tfrac94x\right)^{3/2}\right]_0^4=\frac8{27}\left(10\sqrt{10}-1\right)\approx9.073 .
$$

The straight segment between the end points $(0,0)$ and $(4,8)$ measures $\sqrt{80}\approx8.944$. The inscribed polygon with two equal steps in $x$ measures about $9.009$, and with four steps about $9.045$: both below $L$, and rising towards it.

## When the hypotheses fail

**Not every approximation will do.** Follow the segment from $(0,0)$ to $(1,1)$ with a staircase of $n$ equal steps. The staircase gets as close to the segment as we wish, yet its length is $2$ for every $n$, while the segment has length $\sqrt2$. The steps have the wrong direction, and length depends on direction. This is why the definition uses polygons with vertices *on* the curve.

**A continuous graph can have infinite length.** Let $f(0)=0$ and $f(x)=x\cos(\pi/x)$ for $0<x\le1$. At $x=1/k$ the value is $(-1)^k/k$. The polygon through the points with $k=1,\dots,n$ has length at least $\sum_{k=1}^{n-1}\left(\frac1k+\frac1{k+1}\right)$. These sums are unbounded, because the harmonic [series](../series/infinite-series.md) diverges.

## Common mistakes and where this leads

- Squaring a difference: the washer formula has $R^2-r^2$, not $(R-r)^2$. In the example the wrong version gives $\pi/30$ instead of $2\pi/15$.
- Integrating $g-f$ across a crossing, so that areas cancel.
- Using horizontal slices with limits in $x$. The variable, the limits and the thickness must belong to the same slicing.
- Expecting an elementary antiderivative for a length. The root often prevents it, and lengths are then computed numerically.

If the range is unbounded, the same formulas become [improper integrals](improper-integrals.md). Regions and solids with less symmetry need [multiple integrals](../multivariable-calculus/multiple-integrals.md), and weighting the length of a curve by a function gives [line integrals](../multivariable-calculus/line-integrals.md).
