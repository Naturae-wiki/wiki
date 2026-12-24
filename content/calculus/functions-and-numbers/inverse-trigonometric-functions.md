---
id: calculus/functions-and-numbers/inverse-trigonometric-functions
title: "Inverse trigonometric functions"
summary: "Arcsine, arccosine and arctangent: restricting the domain to undo a periodic function, and picking the right branch."
prerequisites: [calculus/functions-and-numbers/trigonometric-functions]
tags: [trigonometry, functions]
aliases: [Funzioni trigonometriche inverse, Funzioni goniometriche inverse, "Arcoseno, arcocoseno e arcotangente"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Prelude to Calculus"
    author: "M. Boelkins"
    url: "https://github.com/active-calculus/prep"
    license: "CC-BY-SA-4.0"
    note: "Section 'Inverses of trigonometric functions': restricted domains, definitions, domains and ranges of arccosine, arcsine and arctangent. The identities and general solutions are proved here."
---

"The sine of an angle is one half: which angle is it?" The question has infinitely many correct answers: 30 degrees, 150 degrees, 390 degrees and so on. A function must give one answer. The inverse trigonometric functions are built by agreeing in advance on a stretch of angles in which each value occurs exactly once, and always answering from that stretch. The other solutions are not lost: they are recovered from the first by the symmetries of the circle, and choosing among them is up to whoever is solving the problem.

The page relies on the definitions and symmetries of the [trigonometric functions](trigonometric-functions.md).

## Restricting the domain

A function has an inverse when no output is taken twice. The sine takes each value in $[-1,1]$ infinitely often, so on the whole real line it has no inverse. On $[-\pi/2,\pi/2]$, instead, the point $(\cos t,\sin t)$ climbs the right half of the unit circle from bottom to top. Its height increases strictly from $-1$ to $1$ and takes each value in between once. For the cosine, which has the same value at $t$ and $-t$, that interval is of no use; the upper half of the circle, $[0,\pi]$, works. The tangent is the slope of the line from the origin to the point: as $t$ goes from $-\pi/2$ to $\pi/2$, ends excluded, this slope increases strictly and takes every real value once.

**Definition.**

- For $-1\le y\le 1$, $\arcsin y$ is the number $t\in[-\pi/2,\pi/2]$ with $\sin t=y$.
- For $-1\le y\le 1$, $\arccos y$ is the number $t\in[0,\pi]$ with $\cos t=y$.
- For any real $y$, $\arctan y$ is the number $t\in(-\pi/2,\pi/2)$ with $\tan t=y$.

The names say that the output is an arc of the unit circle, that is, an angle in radians. The arcsine and the arctangent are increasing and odd; the arccosine is decreasing. The values of the arctangent approach $\pm\pi/2$ as $y\to\pm\infty$ without reaching them.

![The three inverse functions with the standard choice of values. The arcsine and arccosine live on the interval from $-1$ to $1$; the arctangent is defined for every real number and stays between the dashed lines at $-\pi/2$ and $\pi/2$.](../../../figures/calculus/functions-and-numbers/inverse-trigonometric-graphs.svg)

The intervals are a convention, called the **principal branch**. One could invert the sine on $[\pi/2,3\pi/2]$ equally well and get a different function, $\pi-\arcsin y$.

## Undoing in one direction only

Two compositions must be kept apart. By definition

$$
\sin(\arcsin y)=y\qquad\text{for every }y\in[-1,1],
$$

but $\arcsin(\sin x)=x$ holds exactly when $x\in[-\pi/2,\pi/2]$. Outside that interval the result is another angle with the same sine. For example $x=3$ radians is beyond $\pi/2\approx1.571$, and

$$
\arcsin(\sin 3)=\pi-3\approx0.1416,
$$

because $\sin(\pi-3)=\sin3$ and $\pi-3$ lies in the permitted interval.

## Finding every solution

**Proposition.** Let $k$ range over the integers.

1. If $|y|\le1$, the solutions of $\sin x=y$ are $x=\arcsin y+2k\pi$ and $x=\pi-\arcsin y+2k\pi$.
2. If $|y|\le1$, the solutions of $\cos x=y$ are $x=\pm\arccos y+2k\pi$.
3. For every real $y$, the solutions of $\tan x=y$ are $x=\arctan y+k\pi$.

*Proof.* (1) The points of the unit circle at height $y$ have horizontal coordinate $\pm\sqrt{1-y^2}$, so there are at most two, mirror images in the vertical axis. One is at angle $\alpha=\arcsin y$, and its mirror image is at $\pi-\alpha$, since $\cos(\pi-\alpha)=-\cos\alpha$ and $\sin(\pi-\alpha)=\sin\alpha$. Two real numbers give the same point of the circle exactly when they differ by a multiple of $2\pi$. (2) The argument is the same with the points at horizontal coordinate $y$, which are mirror images in the horizontal axis, at angles $\pm\arccos y$. (3) The tangent has period $\pi$, and each real number is $k\pi$ plus an element of the half-open interval $(-\pi/2,\pi/2]$. At $\pi/2$ the tangent is undefined, and inside the interval it takes the value $y$ once, at $\arctan y$. $\square$

When $y=\pm1$ the two families in (1) coincide.

**Example.** Solve $\sin 2\theta=0.8$ for $0<\theta<\pi/2$. Here $2\theta$ runs over $(0,\pi)$, so both families contribute:

$$
2\theta=\arcsin0.8\approx0.9273
\qquad\text{or}\qquad
2\theta=\pi-\arcsin0.8\approx2.2143 .
$$

Thus $\theta\approx0.4636$ or $\theta\approx1.1071$, about $26.57$ and $63.43$ degrees. Pressing the inverse-sine key and halving finds the first alone. The two answers add up to $\pi/2$, as the symmetry $\sin2\theta=\sin(\pi-2\theta)$ predicts.

## Two useful identities

**Complement.** For $|y|\le1$,

$$
\arcsin y+\arccos y=\frac{\pi}{2}.
$$

*Proof.* Let $t=\arcsin y$. Then $\cos(\pi/2-t)=\sin t=y$. Since $-\pi/2\le t\le\pi/2$, the number $\pi/2-t$ lies in $[0,\pi]$. It is therefore the number that the definition calls $\arccos y$. $\square$

**Removing the trigonometric function.** For $|y|\le1$,

$$
\cos(\arcsin y)=\sqrt{1-y^2}.
$$

*Proof.* With $t=\arcsin y$ we have $\cos^2t=1-\sin^2t=1-y^2$. On $[-\pi/2,\pi/2]$ the cosine is not negative, so the positive square root is the right one. $\square$

Both proofs use the chosen interval in an essential way. On the branch $[\pi/2,3\pi/2]$ the second identity would have a minus sign.

## The angle of a point in the plane

A point $(x,y)\ne(0,0)$ makes an angle $\theta$ with the positive horizontal axis, and $\tan\theta=y/x$ when $x\neq0$. It is tempting to write $\theta=\arctan(y/x)$, but the quotient does not distinguish $(x,y)$ from $(-x,-y)$. With angles counted in $(-\pi,\pi]$, the correct rule is

$$
\theta=
\begin{cases}
\arctan(y/x) & x>0,\\
\arctan(y/x)+\pi & x<0,\ y\ge0,\\
\arctan(y/x)-\pi & x<0,\ y<0,\\
\pi/2 & x=0,\ y>0,\\
-\pi/2 & x=0,\ y<0.
\end{cases}
$$

Many programming languages offer it as a function of two arguments, often named `atan2(y, x)`.

**Example.** For $(-1,\sqrt3)$ the quotient is $-\sqrt3$ and $\arctan(-\sqrt3)=-\pi/3$, which points into the fourth quadrant. Adding $\pi$ gives $\theta=2\pi/3$. Check: $\cos(2\pi/3)=-1/2$ and $\sin(2\pi/3)=\sqrt3/2$, and multiplying by the distance from the origin, 2, returns the point.

The same care is needed in sums. The tangent addition formula suggests

$$
\arctan a+\arctan b=\arctan\frac{a+b}{1-ab},
$$

and this is true when $ab<1$. For $a=2$, $b=3$ the right side is $\arctan(-1)=-\pi/4$, while the left side is a sum of positive numbers. It equals $3\pi/4$: the two differ by $\pi$, one period of the tangent.

## Common mistakes

- **Confusing inverse and reciprocal.** The notation $\sin^{-1}y$ for the arcsine does not mean $1/\sin y$. At $y=0.5$ the first is about $0.524$ and the second about $2.086$.
- **Stopping at the calculator's answer.** It is one solution; the problem may ask for another, or for all of them.
- **Asking for impossible values.** $\arcsin 2$ is not a real number, since no real angle has sine 2.
- **Forgetting the unit.** The value $\arctan1=\pi/4\approx0.785$ is in radians; a calculator in degree mode shows 45.

## Where it leads

The derivatives of these functions are algebraic, as shown under [implicit differentiation](../derivatives/implicit-differentiation-and-related-rates.md), and so the arctangent and arcsine appear as antiderivatives in the [integration of rational functions](../integrals/integration-of-rational-functions.md) and of square roots. The angle of a point in the plane becomes the argument of a [complex number](complex-numbers.md). There the choice of branch cannot be made continuously all around the origin, a fact taken up in [branch cuts and Riemann surfaces](../../analysis/complex-analysis/branch-cuts-and-riemann-surfaces.md).
