---
id: calculus/functions-and-numbers/trigonometric-functions
title: "Trigonometric functions"
summary: "Sine, cosine and tangent from the unit circle, with radians, periodicity and the addition formulas."
prerequisites: [calculus/functions-and-numbers/functions-and-graphs]
tags: [trigonometry, functions]
aliases: [Funzioni trigonometriche, Funzioni goniometriche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Prelude to Calculus"
    author: "M. Boelkins"
    url: "https://github.com/active-calculus/prep"
    license: "CC-BY-SA-4.0"
    note: "Sections on the unit circle, the sine and cosine functions and the tangent function: definitions, radians, period, special values. The addition formulas are proved on this page."
---

Walk around a circle of radius 1 at a steady pace and note, at each moment, how far you are to the right of the centre and how far above it. These two numbers swing back and forth between $-1$ and $1$, and after a full lap they start again. As functions of the distance walked, they are the cosine and the sine. Right triangles give the same ratios, but for acute angles; the circle gives a value for every real number, which is what calculus needs.

This page uses the language of [functions and graphs](functions-and-graphs.md).

## Radians and the unit circle

An angle at the centre of a circle of radius $r$ that cuts off an arc of length $s$ measures

$$
t=\frac{s}{r}
$$

**radians**. The ratio does not depend on the size of the circle. On the unit circle the angle in radians and the arc length are the same number. A full turn is $2\pi$, a right angle is $\pi/2$, and one radian is $180/\pi\approx 57.3$ degrees.

**Definition.** Let $t$ be a real number. Start at $(1,0)$ on the circle $x^2+y^2=1$ and travel a distance $|t|$ along it, counterclockwise if $t\ge 0$ and clockwise if $t<0$. The coordinates of the point reached are $(\cos t,\sin t)$. Where $\cos t\neq 0$, set

$$
\tan t=\frac{\sin t}{\cos t}.
$$

Geometrically, $\tan t$ is the slope of the line from the origin to the point. For $0<t<\pi/2$, drop the perpendicular from the point to the horizontal axis: this gives a right triangle with hypotenuse 1 and legs $\cos t$ and $\sin t$. Scaling it, in any right triangle with acute angle $t$ the sine is opposite over hypotenuse, the cosine adjacent over hypotenuse, and the tangent opposite over adjacent.

![Left: the point at arc length $t$ on the unit circle has coordinates $\cos t$ and $\sin t$ (here $t=1$). Right: the two coordinates plotted against $t$ over one period, with the same value $t=1$ marked.](../../../figures/calculus/functions-and-numbers/unit-circle-to-graphs.svg)

## What the circle gives at once

Several properties can be read from the definition.

- **Pythagorean identity.** The point lies on the circle, so $\cos^2 t+\sin^2 t=1$. In particular both values lie in $[-1,1]$.
- **Period.** A further lap returns to the same point, so $\cos(t+2\pi)=\cos t$ and $\sin(t+2\pi)=\sin t$. No smaller positive number $p$ is a period. For the cosine we would need $\cos p=\cos0=1$, which happens only at the point $(1,0)$, that is, at multiples of $2\pi$. For the sine we would need $\sin(\pi/2+p)=1$, which happens only at the point $(0,1)$, so again $p$ would be a multiple of $2\pi$.
- **Parity.** Going clockwise instead of counterclockwise reflects the point in the horizontal axis, so $\cos(-t)=\cos t$ and $\sin(-t)=-\sin t$.
- **Half turn.** Adding $\pi$ leads to the opposite point, so both functions change sign. Their quotient does not, hence $\tan(t+\pi)=\tan t$: the tangent has period $\pi$.

The tangent is undefined at $t=\pi/2+k\pi$ with $k$ an integer. Near those points the cosine is close to 0 while the sine is close to $\pm1$, so the graph has vertical asymptotes.

Three exact values come from two triangles, half of a square and half of an equilateral triangle:

| $t$ | $\pi/6$ | $\pi/4$ | $\pi/3$ |
|---|---|---|---|
| $\cos t$ | $\sqrt3/2$ | $\sqrt2/2$ | $1/2$ |
| $\sin t$ | $1/2$ | $\sqrt2/2$ | $\sqrt3/2$ |
| $\tan t$ | $1/\sqrt3$ | $1$ | $\sqrt3$ |

These values extend to the other quadrants by symmetry. For instance $5\pi/6=\pi-\pi/6$ is the mirror image of $\pi/6$ in the vertical axis, so its sine is still $1/2$ and its cosine becomes $-\sqrt3/2$.

## The addition formulas

How does the position after travelling $a+b$ depend on the positions after $a$ and after $b$? The coordinates do not add up, but a simple rule combines them. The proof compares one distance measured in two positions of the plane.

**Theorem.** For all real $a$ and $b$,

$$
\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b,
\qquad
\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b .
$$

*Proof.* Take the points $P=(\cos a,\sin a)$ and $Q=(\cos b,\sin b)$. The square of their distance is

$$
(\cos a-\cos b)^2+(\sin a-\sin b)^2 = 2-2(\cos a\cos b+\sin a\sin b),
$$

where the Pythagorean identity was used twice. Now rotate the plane about the origin by the angle $-b$. The point $Q$ goes to $(1,0)$ and $P$ goes to $(\cos(a-b),\sin(a-b))$. The square of the distance is now

$$
(\cos(a-b)-1)^2+\sin^2(a-b)=2-2\cos(a-b).
$$

Rotations preserve distances, so the two expressions are equal and

$$
\cos(a-b)=\cos a\cos b+\sin a\sin b .
$$

Replacing $b$ by $-b$ and using parity gives the formula for $\cos(a+b)$.

For the sine, put $a=\pi/2$ in the formula for $\cos(a-b)$. Since $\cos(\pi/2)=0$ and $\sin(\pi/2)=1$, it reads $\cos(\pi/2-b)=\sin b$ for every $b$. Writing $\pi/2-b$ in place of $b$ gives also $\cos b=\sin(\pi/2-b)$. Therefore

$$
\begin{aligned}
\sin(a+b)&=\cos\left(\left(\tfrac{\pi}{2}-a\right)-b\right)\\
&=\cos\left(\tfrac{\pi}{2}-a\right)\cos b+\sin\left(\tfrac{\pi}{2}-a\right)\sin b\\
&=\sin a\cos b+\cos a\sin b .
\end{aligned}
$$

Replacing $b$ by $-b$ gives $\sin(a-b)$. $\square$

Setting $b=a$ yields the double-angle formulas $\sin 2a=2\sin a\cos a$ and $\cos 2a=\cos^2a-\sin^2a$. Dividing the sine formula by the cosine formula, and then numerator and denominator by $\cos a\cos b$, gives

$$
\tan(a+b)=\frac{\tan a+\tan b}{1-\tan a\tan b},
$$

valid when $\cos a$, $\cos b$ and $\cos(a+b)$ are all different from zero.

## Worked examples

**An exact value.** Since $5\pi/12=\pi/4+\pi/6$ (75 degrees),

$$
\sin\frac{5\pi}{12}=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}+\frac{\sqrt2}{2}\cdot\frac12=\frac{\sqrt6+\sqrt2}{4}\approx 0.9659,
\qquad
\cos\frac{5\pi}{12}=\frac{\sqrt6-\sqrt2}{4}\approx 0.2588 .
$$

Check: the squares are $(8+2\sqrt{12})/16$ and $(8-2\sqrt{12})/16$, and they add up to 1.

**Adding a sine and a cosine.** Write $f(t)=3\sin t+4\cos t$ as one wave. We look for $R>0$ and $\varphi$ with

$$
R\sin(t+\varphi)=R\cos\varphi\,\sin t+R\sin\varphi\,\cos t .
$$

This requires $R\cos\varphi=3$ and $R\sin\varphi=4$. Squaring and adding gives $R=5$; then $\cos\varphi=0.6$ and $\sin\varphi=0.8$, so $\varphi\approx0.9273$. Hence $f(t)=5\sin(t+\varphi)$. Its maximum is 5, not $3+4=7$, because the two terms do not peak at the same moment. As a check, $f(0)=4$ and $5\sin\varphi=5\cdot0.8=4$.

The same steps work for any combination $A\sin t+B\cos t$ with $A$ and $B$ not both zero: the amplitude is $\sqrt{A^2+B^2}$, and $\varphi$ is the angle of the point $(A,B)$ seen from the origin.

## Common mistakes

- **Treating the sine as linear.** In general $\sin(a+b)\neq\sin a+\sin b$. With $a=b=\pi/2$ the left side is $\sin\pi=0$ and the right side is 2.
- **Degrees in a radian formula.** A calculator in radian mode returns $\sin 30\approx-0.988$, not $0.5$. The formula $s=rt$ for the arc length also needs $t$ in radians.
- **Losing a sign with the Pythagorean identity.** From $\sin t=0.6$ follows $\cos t=0.8$ or $\cos t=-0.8$; the quadrant decides.
- **Reading $\sin^{-1}$ as a reciprocal.** It usually denotes the inverse function, while $\sin^2t$ means $(\sin t)^2$.

## Where it leads

Recovering an angle from its sine requires a choice, which is the subject of [inverse trigonometric functions](inverse-trigonometric-functions.md). In radians the slope of the sine at 0 is 1, and this gives the clean rules on the page on [derivatives of elementary functions](../derivatives/derivatives-of-elementary-functions.md); in degrees every derivative would carry a factor $\pi/180$. The addition formulas are exactly the rule for multiplying two [complex numbers](complex-numbers.md) of modulus 1. Sums of sines and cosines with different frequencies build general periodic functions, as in [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md).
