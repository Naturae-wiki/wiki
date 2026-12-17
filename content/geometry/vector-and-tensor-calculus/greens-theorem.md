---
id: geometry/vector-and-tensor-calculus/greens-theorem
title: Green's theorem
summary: The planar case of Stokes' theorem relating a line integral around a closed curve to a double integral over its interior.
prerequisites: [geometry/vector-and-tensor-calculus/stokes-theorem]
tags: [vector-calculus, integral-theorems, plane]
aliases: [teorema di Green, formule di Gauss-Green]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Green's theorem links a line integral around a closed curve in the plane with a double integral over the region it encloses. It is [Stokes' theorem](stokes-theorem.md) applied to a flat surface, and it also yields a handy formula for areas.

## Statement

Let $D$ be a region of the $xy$ plane bounded by a piecewise smooth, simple closed curve $C$ traversed counterclockwise, and let $P(x,y)$ and $Q(x,y)$ have continuous first partial derivatives on $D$ and $C$. Then

$$
\oint_C (P\,\dd x+Q\,\dd y)=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\dd x\,\dd y
$$

This is Stokes' theorem for the field $\vec A=P\,\uI+Q\,\uJ$ and the surface $D$ with normal $\uK$: the integrand on the right is the $\uK$ component of $\nabla\times\vec A$.

## Divergence form

For a planar field $\vec F=(F_x,F_y)$ choose $P=-F_y$ and $Q=F_x$. Along $C$ the outward normal is $\vers n\,\dd s=(\dd y,-\dd x)$, so $\vec F\cdot\vers n\,\dd s=F_x\dd y-F_y\dd x=P\,\dd x+Q\,\dd y$, and the theorem becomes the flux form

$$
\oint_C\vec F\cdot\vers n\,\dd s=\iint_D\nabla\cdot\vec F\;\dd x\,\dd y
$$

which is the two-dimensional divergence theorem.

## Area formula

Choose $P=-y/2$ and $Q=x/2$. Then $\partial_xQ-\partial_yP=1$, and the double integral is the area of $D$:

$$
\text{Area}(D)=\frac12\oint_C(x\,\dd y-y\,\dd x)
$$

This is the principle behind the mechanical planimeter.

**Example.** Compute $\oint_C(x^2y\,\dd x+x\,\dd y)$ where $C$ is the counterclockwise boundary of the unit square $0\le x,y\le1$. Here $P=x^2y$, $Q=x$, so $\partial_xQ-\partial_yP=1-x^2$. The double integral is $\int_0^1\!\!\int_0^1(1-x^2)\,\dd x\,\dd y=1-\tfrac13=\tfrac23$. Direct check: on the bottom edge ($y=0$) $\dd y=0$ and $P=0$, giving $0$; on the right edge ($x=1$) $\dd x=0$ and $Q=1$, giving $\int_0^1\dd y=1$; on the top edge ($y=1$, $x$ from 1 to 0) the integral is $\int_1^0x^2\,\dd x=-\tfrac13$; on the left edge ($x=0$) both terms vanish. The total is $0+1-\tfrac13+0=\tfrac23$.

**Limiting case.** If $\partial_xQ=\partial_yP$ throughout $D$, the field is curl-free in the plane and the circulation vanishes for every loop in $D$, so $P\,\dd x+Q\,\dd y$ is an exact differential on a simply connected domain.

**Check of the area formula.** For the circle $x=R\cos\varphi$, $y=R\sin\varphi$: $x\,\dd y-y\,\dd x=R^2\,\dd\varphi$, so the area is $\frac12\cdot2\pi R^2=\pi R^2$, as expected.
