---
id: calculus/functions-and-numbers/hyperbolic-functions
title: "Hyperbolic functions"
summary: "Hyperbolic sine and cosine from the exponential, their identities, inverses and the shape of a hanging chain."
prerequisites: [calculus/functions-and-numbers/exponential-and-logarithmic-functions]
tags: [exponential, functions, catenary]
aliases: [Funzioni iperboliche, "Seno e coseno iperbolico", Catenaria]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "File ch-approximate.tex, exercises on the hyperbolic sine and cosine: definitions, derivatives, bijectivity of sinh and the identity between the squares."
  - title: "Hyperbolic functions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyperbolic_functions"
    license: "CC-BY-SA-4.0"
    note: "Even and odd parts of the exponential, Osborn's rule, and the graph of cosh as the shape of a uniform hanging chain."
---

Take the exponential curve and its mirror image in the vertical axis. Their average is a symmetric, bowl-shaped curve; half their difference is an increasing curve through the origin. These are the hyperbolic cosine and the hyperbolic sine. They are nothing more than combinations of two exponentials, yet they deserve names of their own, for two reasons. Their algebra copies that of the cosine and sine almost word for word, with a hyperbola in place of the circle. And the bowl is the shape taken by a chain hanging from two points.

The page uses the rules for [exponentials and logarithms](exponential-and-logarithmic-functions.md); the sections on the hyperbola and on the hanging chain also use derivatives and an integral.

## Definitions and first properties

For every real $x$ define

$$
\cosh x=\frac{e^x+e^{-x}}{2},\qquad
\sinh x=\frac{e^x-e^{-x}}{2},\qquad
\tanh x=\frac{\sinh x}{\cosh x}.
$$

The quotient makes sense for all $x$ because $\cosh x$ is a sum of positive terms. Exchanging $x$ with $-x$ shows that $\cosh$ is even and $\sinh$ is odd; they are the even and odd parts of the exponential, and

$$
e^x=\cosh x+\sinh x,\qquad e^{-x}=\cosh x-\sinh x .
$$

Multiplying these two relations gives the basic identity

$$
\cosh^2x-\sinh^2x=e^xe^{-x}=1 .
$$

It follows that $\cosh x\ge1$, with equality at $x=0$ alone. It also follows that $|\tanh x|<1$, since $\sinh^2x<\cosh^2x$. The hyperbolic sine is strictly increasing, because $e^x$ and $-e^{-x}$ both are. It takes every real value, as the formula for its inverse below will confirm. For large positive $x$ the term $e^{-x}$ is negligible and both functions are close to $e^x/2$: at $x=3$ they are $10.0677$ and $10.0179$, while $e^3/2=10.0428$ lies midway between them.

![Left: hyperbolic cosine and sine approach $e^x/2$ (dotted) from above and below for large $x$. Right: a hanging chain with parameter $a=1$ compared with the parabola $1+x^2/2$ that has the same lowest point and the same curvature there; the chain rises faster.](../../../figures/calculus/functions-and-numbers/hyperbolic-graphs-and-chain.svg)

## Addition formulas

**Proposition.** For all real $x,y$,

$$
\sinh(x+y)=\sinh x\cosh y+\cosh x\sinh y,\qquad
\cosh(x+y)=\cosh x\cosh y+\sinh x\sinh y .
$$

*Proof.* Write $c,s$ for $\cosh x,\sinh x$ and $C,S$ for $\cosh y,\sinh y$. Then

$$
e^{x+y}=(c+s)(C+S)=(cC+sS)+(sC+cS),
$$

$$
e^{-(x+y)}=(c-s)(C-S)=(cC+sS)-(sC+cS).
$$

Half the sum of the two lines is $\cosh(x+y)=cC+sS$, and half the difference is $\sinh(x+y)=sC+cS$. $\square$

With $y=x$ we get $\sinh2x=2\sinh x\cosh x$ and $\cosh2x=\cosh^2x+\sinh^2x$. Compare with the [trigonometric functions](trigonometric-functions.md), where $\cos 2x=\cos^2x-\sin^2x$: the sign changes in front of a product of two sines. This pattern, known as Osborn's rule, helps to recall an identity, but the proof always goes back to the exponentials.

## Why "hyperbolic"

The point $(\cos t,\sin t)$ runs along the circle $X^2+Y^2=1$. The identity above says that $(\cosh t,\sinh t)$ lies on the hyperbola $X^2-Y^2=1$, on the branch with $X>0$. It covers that whole branch, because $\sinh t$ takes every real value $Y$ and then $X=\sqrt{1+Y^2}$ is determined.

The parameter $t$ is not an angle, but it measures an area as the angle does. On the unit circle the sector from angle 0 to $t$ has area $t/2$. For $t>0$, let $A(t)$ be the area bounded by the segment from the origin to $(1,0)$, the hyperbola, and the segment from $(\cosh t,\sinh t)$ back to the origin. It is a triangle minus the region under the hyperbola:

$$
A(t)=\frac12\cosh t\sinh t-\int_1^{\cosh t}\sqrt{X^2-1}\,\dd X .
$$

From the definitions, $\cosh't=\sinh t$ and $\sinh't=\cosh t$. The derivative of the integral is $\sqrt{\cosh^2t-1}\,\sinh t=\sinh^2t$, by the [fundamental theorem of calculus](../integrals/fundamental-theorem-of-calculus.md) and the chain rule. Hence

$$
A'(t)=\frac12(\sinh^2t+\cosh^2t)-\sinh^2t=\frac12(\cosh^2t-\sinh^2t)=\frac12 .
$$

Since $A(0)=0$, we find $A(t)=t/2$, as for the circle.

## Inverse functions

To solve $\sinh x=y$ for a given real $y$, put $w=e^x>0$. The equation $w-1/w=2y$ becomes

$$
w^2-2yw-1=0,\qquad w=y\pm\sqrt{y^2+1}.
$$

Since $\sqrt{y^2+1}>|y|$, the root with the minus sign is negative and must be discarded. The other is positive, so there is exactly one solution for each $y$:

$$
\operatorname{arsinh}y=\ln\left(y+\sqrt{y^2+1}\right),\qquad y\in\mathbb{R}.
$$

The hyperbolic cosine is even, so it must be restricted to $x\ge0$ before inverting. The same computation with $w+1/w=2y$ has two positive roots, with product 1; the one that is at least 1 gives $x\ge0$:

$$
\operatorname{arcosh}y=\ln\left(y+\sqrt{y^2-1}\right),\qquad y\ge1.
$$

For $|y|<1$, solving $(w^2-1)/(w^2+1)=y$ gives $w^2=(1+y)/(1-y)$, that is

$$
\operatorname{artanh}y=\frac12\ln\frac{1+y}{1-y}.
$$

**Example.** For $y=3/4$ we get $\sqrt{y^2+1}=5/4$ and $\operatorname{arsinh}(3/4)=\ln2\approx0.6931$. Check: $\sinh(\ln2)=(2-1/2)/2=3/4$.

## The hanging chain

A uniform, perfectly flexible chain hangs at rest under gravity from two points at the same height, not touching anything else. Let $\lambda$ be its mass per unit length, $g$ the acceleration of gravity, and $y(x)$ its shape, with the lowest point at $x=0$. Consider the piece from the lowest point to a point $x>0$, of length $s(x)$. Three forces act on it: a horizontal pull $T_0$ at the bottom, the weight $\lambda gs$, and the tension at the upper end, directed along the chain. Balancing horizontal and vertical components, the slope at the upper end is

$$
y'(x)=\frac{\lambda g\,s(x)}{T_0}=\frac{s(x)}{a},\qquad a=\frac{T_0}{\lambda g}.
$$

The length satisfies $s'=\sqrt{1+y'^2}$. Hence the slope $p=y'$ obeys

$$
p'=\frac1a\sqrt{1+p^2},\qquad p(0)=0 .
$$

Write $p(x)=\sinh u(x)$, which is possible since $\sinh$ is a bijection of the real line. Then $\cosh u\cdot u'=\frac1a\cosh u$, so $u'=1/a$ and $u=x/a$. Therefore $y'=\sinh(x/a)$, and one integration gives

$$
y(x)=a\cosh\frac{x}{a}+\text{constant},\qquad s(x)=a\sinh\frac{x}{a}.
$$

The left half follows by symmetry. The parameter $a$ is a length that compares the horizontal pull with the weight of a unit of chain: pulling harder makes $a$ larger and the curve flatter. If the supports are a distance $d$ apart, the total length is $L=2a\sinh(d/(2a))$. This decreases strictly as $a$ grows, because $\sinh(v)/v$ increases for $v>0$, so $d$ and $L$ determine $a$. The mass and the gravity enter through $a$ alone, hence uniform chains of different materials with the same length and the same supports hang in the same shape. The curve is called a **catenary**.

**Example.** Two supports are 20 m apart and $a=20$ m. The ends are at $x=\pm10$ m, so the sag is $20(\cosh0.5-1)\approx2.553$ m and the chain is $40\sinh0.5\approx20.844$ m long. The parabola $x^2/(2a)$ would give a sag of $2.5$ m. For small $x/a$ the two agree closely, which explains why a taut chain looks like a parabola.

## Common mistakes

- **Copying signs from trigonometry.** Here $\cosh^2x-\sinh^2x=1$, with a minus, and $\cosh'x=+\sinh x$.
- **Expecting periodicity or bounds.** On the real line $\sinh$ and $\cosh$ are unbounded and not periodic.
- **Calling every hanging cable a catenary.** If the load is uniform per unit of horizontal distance, as for a heavy level deck hung from a light cable, the slope is proportional to $x$ and the curve is a parabola.

## Where it leads

Hyperbolic substitutions simplify integrals containing $\sqrt{1+x^2}$, as in [integration by substitution](../integrals/integration-by-substitution.md). With [complex numbers](complex-numbers.md) the analogy with trigonometry becomes an identity, $\cosh x=\cos(ix)$. The catenary returns in the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md).
