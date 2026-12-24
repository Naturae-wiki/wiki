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

Walk once around a field, noting your position as you go, and you can work out the field's area without ever stepping inside. **Green's theorem** explains why. It says that a line integral around a closed curve in the plane equals a double integral over the region inside it. It is the two-dimensional version of the fundamental theorem of calculus, which gets the integral of a derivative over an interval from the values at its two ends: here the "ends" of a region are its boundary curve. The theorem is also the flat case of [Stokes' theorem](stokes-theorem.md), but it can be proved directly, with one-variable calculus only, and that proof shows best what is going on.

## Statement

Let $D$ be a bounded region of the $xy$ plane whose boundary $C$ is a simple closed curve: piecewise smooth, and not crossing itself. Travel along $C$ **counterclockwise**, so that $D$ stays on the left. Let $P(x,y)$ and $Q(x,y)$ be functions with continuous first partial derivatives on $D$ and $C$. Then

$$
\oint_C (P\,\dd x+Q\,\dd y)=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\dd x\,\dd y .
$$

If $P$ and $Q$ are the components of a plane vector field $\vec A=P\,\uI+Q\,\uJ$, the left-hand side is its circulation around $C$ and the integrand on the right is the $\uK$ component of its [curl](curl.md). When $x$ and $y$ are lengths, both sides have the units of $\vec A$ times a length.

## Proof

Suppose first that every line parallel to an axis crosses $D$ in a single segment, as for a disc or a rectangle. The terms with $P$ and with $Q$ can be treated separately.

**The term with $P$.** Let $D$ extend from $x=a$ to $x=b$, bounded below by the curve $y_1(x)$ and above by $y_2(x)$. Integrate over thin vertical strips, one of which is shown in panel (a):

$$
-\iint_D\frac{\partial P}{\partial y}\,\dd x\,\dd y=-\int_a^b\big[P(x,y_2(x))-P(x,y_1(x))\big]\,\dd x .
$$

Now compute $\oint_CP\,\dd x$. Counterclockwise, the lower curve is travelled from $a$ to $b$ and the upper one from $b$ back to $a$:

$$
\oint_CP\,\dd x=\int_a^bP(x,y_1(x))\,\dd x+\int_b^aP(x,y_2(x))\,\dd x .
$$

Reversing the limits of the second integral changes its sign and gives the same expression as before. Any vertical pieces of $C$ contribute nothing, since $\dd x=0$ on them.

![(a) A thin vertical strip meets the boundary twice: on the lower curve, travelled to the right, and on the upper curve, travelled to the left. This difference of direction produces the minus sign in the theorem. (b) The area as a sum of thin triangles with a corner at the origin $O$. Steps on the far side, counterclockwise about $O$, add area (solid outline, plus sign); steps on the near side take away the part outside the curve (dashed outline, minus sign).](../../../figures/geometry/vector-and-tensor-calculus/greens-theorem-strip-and-sector.svg)

**The term with $Q$.** Use horizontal strips, from the left curve $x_1(y)$ to the right curve $x_2(y)$, with $y$ between $c$ and $d$:

$$
\iint_D\frac{\partial Q}{\partial x}\,\dd x\,\dd y=\int_c^d\big[Q(x_2(y),y)-Q(x_1(y),y)\big]\,\dd y=\oint_CQ\,\dd y .
$$

This time there is no minus sign, because counterclockwise travel goes up on the right-hand side and down on the left. Adding the two results proves the theorem for these regions. Other regions are cut into such pieces. Each cut is travelled twice, in opposite directions, and its contributions cancel.

## Worked example: both sides on a square

Compute $\oint_C(x^2y\,\dd x+x\,\dd y)$ around the unit square $0\le x,y\le1$. With $P=x^2y$ and $Q=x$, the integrand on the right is $1-x^2$, and

$$
\int_0^1\!\!\int_0^1(1-x^2)\,\dd x\,\dd y=1-\tfrac13=\tfrac23 .
$$

Directly, side by side:

- bottom ($y=0$, $x$ from $0$ to $1$): $P=0$ and $\dd y=0$, giving $0$;
- right ($x=1$, $y$ from $0$ to $1$): $\dd x=0$ and $Q=1$, giving $1$;
- top ($y=1$, $x$ from $1$ to $0$): $\int_1^0x^2\,\dd x=-\tfrac13$;
- left ($x=0$): $\dd x=0$ and $Q=0$, giving $0$.

The sum is $1-\tfrac13=\tfrac23$, as before.

## Area from the boundary

Choose $P=-y/2$ and $Q=x/2$. Then $\partial_xQ-\partial_yP=\tfrac12+\tfrac12=1$, and the double integral is just the area of $D$:

$$
\text{Area}(D)=\frac12\oint_C(x\,\dd y-y\,\dd x) .
$$

Geometrically, $\tfrac12(x\,\dd y-y\,\dd x)$ is the signed area of the thin triangle from the origin to a short step $(\dd x,\dd y)$ along the curve. Panel (b) shows how the positive and negative triangles leave exactly the area inside. For a circle, $x=R\cos\varphi$ and $y=R\sin\varphi$ give $x\,\dd y-y\,\dd x=R^2\,\dd\varphi$, hence $\tfrac12\cdot2\pi R^2=\pi R^2$, as it should be.

**A plot of land.** On a straight side from $(x_1,y_1)$ to $(x_2,y_2)$, set $x=x_1+t(x_2-x_1)$, $y=y_1+t(y_2-y_1)$ with $t$ from $0$ to $1$. The products with $t$ cancel, and

$$
\int(x\,\dd y-y\,\dd x)=x_1(y_2-y_1)-y_1(x_2-x_1)=x_1y_2-x_2y_1 .
$$

A surveyor measures the corners $(0,0)$, $(40,0)$, $(50,30)$ and $(10,40)$, in metres and in counterclockwise order. The four sides give $0$, $40\cdot30-50\cdot0=1200$, $50\cdot40-10\cdot30=1700$ and $0$. The area is $\tfrac12(1200+1700)=1450\unit{m^2}$. This is the *shoelace formula*, used by mapping and drawing programs for any polygon. The mechanical planimeter, which measures an area by tracing its outline, rests on the same theorem.

## Flux form

The theorem has a second reading. For a plane field $\vec F=F_x\,\uI+F_y\,\uJ$, set $P=-F_y$ and $Q=F_x$. A step $(\dd x,\dd y)$ along $C$, turned clockwise by a right angle, gives the outward normal: $\vers n\,\dd s=(\dd y,-\dd x)$, with $\dd s$ the length of the step. Hence $\vec F\cdot\vers n\,\dd s=F_x\,\dd y-F_y\,\dd x=P\,\dd x+Q\,\dd y$, and

$$
\oint_C\vec F\cdot\vers n\,\dd s=\iint_D\left(\frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}\right)\dd x\,\dd y .
$$

This is the [divergence theorem](divergence-theorem.md) in two dimensions: the flux out of the curve equals the total [divergence](divergence.md) inside it.

## Holes and other limits

If $D$ has a hole, its boundary has two parts, and the rule "region on the left" sends the outer curve counterclockwise and the inner one **clockwise**. With both included, the theorem still holds.

This matters for the pair $P=-y/(x^2+y^2)$, $Q=x/(x^2+y^2)$. Away from the origin $\partial_xQ=\partial_yP$, so the double integral vanishes, but around the unit circle $P\,\dd x+Q\,\dd y=\dd\varphi$ and the line integral is $2\pi$. The functions are not defined at the origin, so the theorem does not apply to the full disc. Applied to the ring between two loops around the origin, it says instead that both give the same value.

When $\partial_xQ=\partial_yP$ holds throughout a region *without* holes, every closed line integral vanishes. Then $P\,\dd x+Q\,\dd y$ is an exact differential: the change of some function $f(x,y)$.

## Common mistakes

- **Going round clockwise.** The sign flips; a "negative area" from the shoelace formula means that the corners were listed clockwise.
- **Swapping the terms.** The derivatives are crossed, $\partial_xQ-\partial_yP$. The sum $\partial_xP+\partial_yQ$ belongs to the flux form.
- **Self-crossing curves.** A figure of eight encloses one lobe counterclockwise and the other clockwise, so the area formula subtracts one from the other.
- **Open curves.** The path must be closed. If it is not, add a segment that closes it and subtract its contribution.

## Connections

Green's theorem is [Stokes' theorem](stokes-theorem.md) for a flat surface with normal $\uK$, and it is the step on which the proof for curved surfaces relies. In complex analysis, combined with the [Cauchy–Riemann equations](../../analysis/complex-analysis/cauchy-riemann-equations.md), it gives a proof of the [Cauchy integral theorem](../../analysis/complex-analysis/cauchy-integral-theorem-and-formula.md).
