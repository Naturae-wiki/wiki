---
id: calculus/multivariable-calculus/multiple-integrals
title: "Multiple integrals"
summary: "Integrating over regions of the plane and of space by iterated single integrals, and swapping their order."
prerequisites: [calculus/integrals/fundamental-theorem-of-calculus, calculus/multivariable-calculus/functions-of-several-variables]
tags: [double-integrals, triple-integrals, fubini]
aliases: [integrali multipli, integrali doppi e tripli, teorema di Fubini]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Volume II, ch-multivar-int.tex: integral over rectangles, Fubini theorem, integration over Jordan measurable sets."
---
A single integral adds up the values of a function along an interval. A double integral adds them up over a region of the plane: cut the region into tiny pieces, multiply the value of the function on each piece by the area of the piece, and sum. If the function is the height of a roof, the result is the volume under the roof. If it is a density, the result is a mass.

The definition is a limit of sums, and is hardly ever used to compute. What makes multiple integrals practical is that they reduce to single integrals done one after the other. Slice the solid, find the area of each slice, then add the areas. Fubini's theorem says that this is legitimate, and that the direction of the slices does not matter.

## The integral over a rectangle

Let $R=[a,b]\times[c,d]$ and let $f:R\to\mathbb R$ be bounded. Divide $[a,b]$ into intervals of lengths $\Delta x_i$ and $[c,d]$ into intervals of lengths $\Delta y_j$. This splits $R$ into small rectangles $R_{ij}$. Let $m_{ij}$ and $M_{ij}$ be the infimum and supremum of $f$ on $R_{ij}$. The lower and upper sums of this partition are

$$
L=\sum_{i,j} m_{ij}\,\Delta x_i\Delta y_j,\qquad U=\sum_{i,j} M_{ij}\,\Delta x_i\Delta y_j .
$$

The function is **integrable** if exactly one number $I$ satisfies $L\le I\le U$ for every partition, and then $I=\iint_R f\,\dd A$. This copies the [Riemann integral](../integrals/riemann-integral.md) in one variable. As there, continuous functions on a closed rectangle are integrable: they are uniformly continuous, so on a fine enough partition $M_{ij}-m_{ij}<\varepsilon$, and $U-L<\varepsilon\,(b-a)(d-c)$.

The integral is linear in $f$, it respects inequalities, and it is additive over regions that overlap at most along their edges. In three variables, boxes replace rectangles and volumes replace areas.

## Fubini's theorem for continuous functions

**Theorem.** If $f$ is continuous on $R=[a,b]\times[c,d]$, then

$$
\iint_R f\,\dd A=\int_a^b\left(\int_c^d f(x,y)\,\dd y\right)\dd x=\int_c^d\left(\int_a^b f(x,y)\,\dd x\right)\dd y .
$$

**Proof.** Put $G(x)=\int_c^d f(x,y)\,\dd y$. First, $G$ is continuous, so that its integral makes sense. Given $\varepsilon>0$, uniform continuity provides $\delta>0$ with $|f(x,y)-f(x',y)|<\varepsilon$ for all $y$ whenever $|x-x'|<\delta$. Then $|G(x)-G(x')|\le\varepsilon(d-c)$.

Now take any partition. For $x$ in the $i$-th interval, split $G(x)$ into integrals over the intervals of the $y$ axis. On the $j$-th one, $m_{ij}\le f(x,y)\le M_{ij}$. Therefore

$$
\sum_j m_{ij}\,\Delta y_j\;\le\;G(x)\;\le\;\sum_j M_{ij}\,\Delta y_j .
$$

Integrate this over the $i$-th interval, which multiplies the outer terms by $\Delta x_i$, and sum over $i$:

$$
L\;\le\;\int_a^b G(x)\,\dd x\;\le\;U .
$$

This holds for every partition, and since $f$ is integrable the one number with this property is $\iint_R f\,\dd A$. So the first equality holds. Exchanging the roles of $x$ and $y$ in the argument gives the second. $\blacksquare$

The theorem extends to integrable functions that are not continuous, if the inner integral is read as a lower or an upper integral where it does not exist. That version is not proved here.

## Regions that are not rectangles

For a bounded region $D$, extend $f$ by zero outside $D$ and integrate over a rectangle containing $D$. This works when $f$ is continuous on the closed region $D$ and the boundary is thin, meaning that it can be covered by finitely many rectangles of arbitrarily small total area. Boundaries made of finitely many graphs of continuous functions on closed intervals are of this kind.

Suppose $D$ lies between two graphs: $a\le x\le b$ and $\varphi_1(x)\le y\le\varphi_2(x)$, with $\varphi_1\le\varphi_2$ continuous. The extended function may jump at the boundary, so the general version of Fubini's theorem quoted above is needed. For fixed $x$ the function of $y$ is continuous on $[\varphi_1(x),\varphi_2(x)]$ and zero outside, so its inner integral exists, and

$$
\iint_D f\,\dd A=\int_a^b\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\dd y\,\dd x .
$$

If $D$ can also be described by $c\le y\le d$ and $\psi_1(y)\le x\le\psi_2(y)$, the other order gives the same number. The practical work is to read the limits off a drawing. The inner limits say where a line parallel to the inner axis enters and leaves the region, and may depend on the outer variable. The outer limits are constants.

![The region between $y=x^2$ and $y=x$. Left: vertical slices, $y$ from $x^2$ to $x$. Right: horizontal slices, $x$ from $y$ to $\sqrt y$.](../../../figures/calculus/multivariable-calculus/two-orders-of-integration.svg)

## Worked examples

**Both orders agree.** Integrate $xy$ over the region of the figure. With vertical slices,

$$
\int_0^1\int_{x^2}^{x}xy\,\dd y\,\dd x=\int_0^1\frac{x\,(x^2-x^4)}{2}\,\dd x=\frac12\left(\frac14-\frac16\right)=\frac1{24}.
$$

With horizontal slices,

$$
\int_0^1\int_{y}^{\sqrt y}xy\,\dd x\,\dd y=\int_0^1\frac{y\,(y-y^2)}{2}\,\dd y=\frac12\left(\frac13-\frac14\right)=\frac1{24}.
$$

**Swapping makes it possible.** The integral $\int_0^1\int_x^1 e^{-y^2}\dd y\,\dd x$ starts with an antiderivative that is not an elementary function. The region is the triangle $0\le x\le y\le1$. Taking horizontal slices instead,

$$
\int_0^1\int_0^y e^{-y^2}\,\dd x\,\dd y=\int_0^1 y\,e^{-y^2}\,\dd y=\frac{1-e^{-1}}2\approx0.316 .
$$

A quick check of the size: the triangle has area $\tfrac12$ and the integrand lies between $e^{-1}\approx0.368$ and $1$, so the answer must lie between $0.184$ and $0.5$.

**A volume.** The tetrahedron $x,y,z\ge0$, $x+y+z\le1$ has volume

$$
\int_0^1\int_0^{1-x}\int_0^{1-x-y}\dd z\,\dd y\,\dd x=\int_0^1\frac{(1-x)^2}{2}\,\dd x=\frac16,
$$

in agreement with one third of the base area $\tfrac12$ times the height $1$.

## When the order does matter

The hypotheses are not decoration. On the unit square consider

$$
f(x,y)=\frac{x^2-y^2}{(x^2+y^2)^2},
$$

which is unbounded near the origin. For $x>0$, since $\partial_y\big(y/(x^2+y^2)\big)=f$, the inner integral in $y$ from $0$ to $1$ equals $1/(1+x^2)$, and the outer one gives $\pi/4$. Exchanging the names of the variables changes the sign of $f$, so the other order gives $-\pi/4$. Both iterated integrals exist and they differ. The positive and negative parts are each infinite, and the order decides how they cancel. For unbounded functions the safe criterion is that the integral of $|f|$ is finite, or that $f\ge0$.

## Common mistakes and where it leads

- **Variable limits on the outside.** After integration the result must be a number. If a variable survives, a limit is in the wrong place.
- **Swapping the integral signs without redrawing.** In the triangle example, exchanging the signs alone would give $\int_x^1\int_0^1$, which is meaningless.
- **Splitting products too freely.** $\iint g(x)h(y)\,\dd A$ is the product of two single integrals on a rectangle, but in general not on other regions.

Each inner step uses the [fundamental theorem of calculus](../integrals/fundamental-theorem-of-calculus.md), with the other variables held constant, on [functions of several variables](functions-of-several-variables.md). Discs and balls are easier after a [change of variables](change-of-variables-in-multiple-integrals.md). Curved surfaces need [surface integrals](surface-integrals.md), and [Green's theorem](../../geometry/vector-and-tensor-calculus/greens-theorem.md) connects a double integral with an integral along the boundary.
