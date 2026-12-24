---
id: calculus/integrals/integration-by-substitution
title: "Integration by substitution"
summary: "The chain rule read backwards: changing the variable of an integral together with its limits."
prerequisites: [calculus/integrals/fundamental-theorem-of-calculus, calculus/derivatives/derivatives-of-elementary-functions]
tags: [calculus, integration, techniques]
aliases: ["Integrazione per sostituzione", "Cambiamento di variabile negli integrali"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Chapter on the Riemann integral, subsection Change of variables: theorem, proof and the warning example with a discontinuous substitution"
---

An integral adds up strips of height times width. If the horizontal axis is stretched or squeezed, the widths of the strips change, and the heights must be corrected by the local stretching factor if the areas are to stay the same. Integration by substitution is the bookkeeping for this. It lets us trade a complicated integrand for a simpler one by renaming a whole expression as a new variable, provided that three things change together: the function, the differential and the limits.

## The theorem

**Theorem.** Let $g:[a,b]\to\mathbb{R}$ be continuously differentiable, and let $f$ be continuous on an interval $J$ that contains every value $g(x)$, $x\in[a,b]$. Then

$$
\int_a^b f\bigl(g(x)\bigr)\,g'(x)\,\dd x=\int_{g(a)}^{g(b)}f(u)\,\dd u .
$$

*Proof.* The integrand on the left is continuous, because $f$, $g$ and $g'$ are, so both integrals exist. Fix the base point $g(a)\in J$ and define

$$
F(y)=\int_{g(a)}^{y}f(u)\,\dd u ,\qquad y\in J .
$$

By the [fundamental theorem of calculus](fundamental-theorem-of-calculus.md), $F'(y)=f(y)$ on $J$, since $f$ is continuous. (For $y$ to the left of $g(a)$, start the integral from a point further left: this changes $F$ by a constant only.) The chain rule gives

$$
\frac{\dd}{\dd x}F\bigl(g(x)\bigr)=F'\bigl(g(x)\bigr)\,g'(x)=f\bigl(g(x)\bigr)\,g'(x).
$$

So $F\circ g$ is an antiderivative of the left-hand integrand on $[a,b]$. Applying the fundamental theorem again,

$$
\int_a^b f\bigl(g(x)\bigr)g'(x)\,\dd x=F\bigl(g(b)\bigr)-F\bigl(g(a)\bigr)=\int_{g(a)}^{g(b)}f(u)\,\dd u-0 . \qquad\blacksquare
$$

The function $g$ need **not** be one-to-one. It may go up and come back; the pieces covered twice in opposite directions cancel by themselves. For indefinite integrals the same calculation reads: if $F'=f$, then $\int f(g(x))g'(x)\,\dd x=F(g(x))+C$.

![The substitution $u=x^2$ carries the left region to the right one. Strips of equal colour correspond, and each pair has the same area although widths and heights differ.](../../../figures/calculus/integrals/substitution-matching-strips.svg)

## Using it from left to right

Here we recognise an inner function whose derivative is also present. The recipe is to set $u=g(x)$, replace $g'(x)\,\dd x$ by $\dd u$, and replace the limits $a,b$ by $g(a),g(b)$.

**Example.** Compute $\displaystyle\int_0^2\frac{2x}{1+x^2}\,\dd x$.

Put $u=x^2$, so $\dd u=2x\,\dd x$. When $x=0$, $u=0$; when $x=2$, $u=4$. With $f(u)=1/(1+u)$,

$$
\int_0^2\frac{2x}{1+x^2}\,\dd x=\int_0^4\frac{\dd u}{1+u}=\bigl[\ln(1+u)\bigr]_0^4=\ln5\approx1.609 .
$$

This is the pair of regions in the figure. The strip $1\le x\le1.5$ on the left goes to $1\le u\le2.25$ on the right, and both have area $\ln(3.25/2)\approx0.486$. As a check by differentiation, $\ln(1+x^2)$ has derivative $2x/(1+x^2)$.

**Example with a constant to adjust.** For $\int_0^1 x\,e^{-3x^2}\,\dd x$ put $u=-3x^2$, $\dd u=-6x\,\dd x$, so $x\,\dd x=-\tfrac16\dd u$. The limits become $0$ and $-3$:

$$
\int_0^1 x\,e^{-3x^2}\,\dd x=-\frac16\int_0^{-3}e^u\,\dd u=-\frac16\bigl(e^{-3}-1\bigr)=\frac{1-e^{-3}}6\approx0.158 .
$$

The new lower limit is larger than the upper one. That is correct, and the limits should stay in that order: the lower limit in $u$ is the image of the lower limit in $x$.

**Example with a turning point.** With $u=x^2$ and $f(u)=u$,

$$
\int_{-1}^{2}x^2\cdot2x\,\dd x=\int_1^4u\,\dd u=\frac{16-1}{2}=\frac{15}2 .
$$

The left side is $\bigl[x^4/2\bigr]_{-1}^{2}=8-\tfrac12=\tfrac{15}2$. The substitution is not one-to-one on $[-1,2]$, yet the theorem applies, because we read $g(x)=x^2$ from $x$ to $u$ and did not have to invert it.

## Choosing the new variable

No rule finds a good substitution every time, but some habits help. Look for an expression that sits inside another function, such as an exponent, the content of a root or a denominator, and ask whether its derivative appears as a factor, up to a constant. If it does, that expression is a natural candidate for $u$. If only a constant is missing, multiply and divide by it.

The simplest case is a linear inner function, $u=px+q$ with $p\ne0$. Its derivative is the constant $p$, so it is available for any continuous $f$:

$$
\int_a^b f(px+q)\,\dd x=\frac1p\int_{pa+q}^{pb+q}f(u)\,\dd u .
$$

For example, $\int_0^1(2x+1)^3\,\dd x=\tfrac12\int_1^3u^3\,\dd u=\tfrac12\cdot\tfrac{81-1}{4}=10$. The formula has a plain meaning: compressing a graph horizontally by a factor $2$ halves the area below it. Expanding the cube gives the same value, $2+4+3+1=10$, at the cost of more work.

If a first attempt leaves an unwanted $x$ behind, it may still be possible to express that $x$ through $u$. When this leads to something worse than the original integral, the choice was poor rather than wrong, and another inner expression should be tried. A substitution never changes the value of the integral when the hypotheses hold; it changes how easy that value is to see.

## Using it from right to left

Sometimes the integral is given in the simple form and a *more* complicated variable removes a root. We then choose $x=g(t)$ ourselves, and we must find $\alpha,\beta$ with $g(\alpha)=a$ and $g(\beta)=b$. The hypotheses are those of the theorem: $g$ continuously differentiable between $\alpha$ and $\beta$, and $f$ continuous on an interval containing all the values $g(t)$ taken there.

**Example: a quarter of the unit disc.** For $\int_0^1\sqrt{1-x^2}\,\dd x$ put $x=\sin t$ with $0\le t\le\pi/2$. Then $\dd x=\cos t\,\dd t$, and $\sqrt{1-\sin^2t}=|\cos t|=\cos t$ since the cosine is non-negative there. Hence

$$
\int_0^1\sqrt{1-x^2}\,\dd x=\int_0^{\pi/2}\cos^2t\,\dd t=\int_0^{\pi/2}\frac{1+\cos2t}{2}\,\dd t=\Bigl[\frac t2+\frac{\sin2t}4\Bigr]_0^{\pi/2}=\frac\pi4 .
$$

This agrees with the area of a quarter of a disc of radius $1$. The sign of the cosine matters: over $\pi/2\le t\le\pi$ one would have $|\cos t|=-\cos t$.

## Two consequences

**Odd functions.** Let $f$ be continuous on $[-a,a]$ with $f(-x)=-f(x)$. Put $u=-x$, $\dd u=-\dd x$:

$$
\int_{-a}^{0}f(x)\,\dd x=-\int_{a}^{0}f(-u)\,\dd u=\int_0^a f(-u)\,\dd u=-\int_0^a f(u)\,\dd u ,
$$

so $\int_{-a}^a f=0$, without any antiderivative. For instance $\int_{-2}^{2}x^3\cos x\,\dd x=0$.

**The logarithm turns products into sums.** If $\ln x$ is defined as $\int_1^x\dd t/t$ for $x>0$, then for $p,q>0$ the substitution $t=pu$ gives

$$
\int_p^{pq}\frac{\dd t}t=\int_1^q\frac{p\,\dd u}{pu}=\ln q ,
$$

and adding $\int_1^p\dd t/t=\ln p$ yields $\ln(pq)=\ln p+\ln q$.

## When the hypotheses fail

Consider $I=\displaystyle\int_{-1}^1\frac{\dd x}{1+x^2}$, whose value is $\arctan1-\arctan(-1)=\pi/2$. Try $x=1/u$, so $\dd x=-\dd u/u^2$. The endpoints $x=\pm1$ go to $u=\pm1$, and

$$
\frac{1}{1+1/u^2}\cdot\Bigl(-\frac1{u^2}\Bigr)=-\frac1{1+u^2}.
$$

It looks as if $I=-I$, hence $I=0$, although the integrand is positive. The error is that $x=1/u$ is not defined at $u=0$, let alone continuously differentiable on $[-1,1]$. No amount of correct algebra repairs that: the hypotheses must hold on the *whole* interval.

A related trap comes from inverting. In $\int_{-1}^1x^2\,\dd x=\tfrac23$, setting $u=x^2$ gives limits $1$ and $1$, which suggests $0$. But the integrand must first be written as $f(u)\,2x\,\dd x$, which forces $x=\sqrt u$ on one half of the interval and $x=-\sqrt u$ on the other. No single $f$ works, so the interval has to be split at $0$.

## Common mistakes and what comes next

- **Keeping the old limits.** In the first example, $\int_0^2\dd u/(1+u)=\ln3$ is not the answer. Either change the limits or return to $x$ before inserting them.
- **Dropping the factor $g'(x)$.** The integral $\int e^{x^2}\,\dd x$ does not become $\int e^u\,\dd u$. The missing $2x$ is not a constant and cannot be moved outside.
- **Mixing variables.** After the change, no $x$ may remain in the integrand.

Any candidate antiderivative can be tested by [differentiating it](../derivatives/derivatives-of-elementary-functions.md). When the integrand is a product with no inner function to exploit, try [integration by parts](integration-by-parts.md); for quotients of polynomials see [integration of rational functions](integration-of-rational-functions.md). In several variables the factor $g'$ is replaced by a Jacobian determinant, as in [change of variables in multiple integrals](../multivariable-calculus/change-of-variables-in-multiple-integrals.md).
