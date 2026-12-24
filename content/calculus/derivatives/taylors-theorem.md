---
id: calculus/derivatives/taylors-theorem
title: "Taylor's theorem"
summary: "Approximating a function near a point by a polynomial, with an explicit bound on the error."
prerequisites: [calculus/derivatives/mean-value-theorem, calculus/derivatives/derivatives-of-elementary-functions]
tags: [derivatives, approximation]
aliases: [Formula di Taylor, Teorema di Taylor, Resto di Lagrange]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section 'Taylor's theorem' (ch-der.tex): Taylor polynomial, theorem with Lagrange remainder and its proof, limits of the approximation, second derivative test."
---

The tangent line is the straight line that best follows a function near a point, because it has the same value and the same slope there. If we also match the bending, we get a parabola that hugs the graph more closely; matching one more derivative gives a cubic, and so on. Polynomials can be computed with sums and products alone, so this is a practical way to evaluate functions like the sine or the exponential. An approximation is useful only if we know how wrong it can be, and that is what Taylor's theorem supplies.

## The Taylor polynomial

Let $f$ be $n$ times differentiable at a point $a$. Which polynomial $P$ of degree at most $n$ has the same value and the same first $n$ derivatives as $f$ at $a$? Write it in powers of $x-a$:
$$
P(x)=c_0+c_1(x-a)+c_2(x-a)^2+\dots+c_n(x-a)^n .
$$
Differentiate $k$ times and put $x=a$. Terms of degree below $k$ have disappeared, terms of degree above $k$ still contain a factor $x-a$ and vanish, and the term of degree $k$ leaves $k!\,c_k$. So the condition $P^{(k)}(a)=f^{(k)}(a)$ says exactly $c_k=f^{(k)}(a)/k!$. The answer exists and is unique; it is the *Taylor polynomial* of order $n$ at $a$:
$$
P_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k .
$$
Here $f^{(0)}=f$ and $0!=1$. Using the [derivatives of the elementary functions](derivatives-of-elementary-functions.md) at $a=0$:
$$
e^x:\ \sum_{k=0}^n\frac{x^k}{k!},\qquad \sin x:\ x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots,\qquad \cos x:\ 1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots
$$

![The sine (thick) and its Taylor polynomials at 0 of order 1, 3, 5 and 7. Each higher order follows the curve further from the origin.](../../../figures/calculus/derivatives/taylor-polynomials-of-sine.svg)

## The theorem with Lagrange's remainder

**Theorem.** Let $I$ be an interval, $n\ge0$ an integer, and $f:I\to\mathbb R$ a function whose first $n$ derivatives exist and are continuous on $I$ and whose derivative $f^{(n+1)}$ exists at every interior point of $I$. Let $a,x\in I$ with $x\neq a$. Then there is a point $c$ strictly between $a$ and $x$ such that
$$
f(x)=P_n(x)+\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.
$$

For $n=0$ this is the [mean value theorem](mean-value-theorem.md), $f(x)=f(a)+f'(c)(x-a)$. The last term is the *remainder in Lagrange's form*. It looks like the next term of the polynomial, with the derivative taken at the unknown point $c$ instead of at $a$; $c$ depends on $x$, on $a$ and on $n$. The point $x$ may lie on either side of $a$, and the formula keeps the same shape. Other expressions for the remainder exist, for instance as an integral, but this one is enough for most estimates.

*Proof.* Fix $a$ and $x$, and let $M$ be the number defined by
$$
f(x)=P_n(x)+M(x-a)^{n+1},
$$
which is possible because $x\ne a$. We must show that $M=f^{(n+1)}(c)/(n+1)!$ for some $c$ between $a$ and $x$. Consider the function of $s$
$$
g(s)=f(s)-P_n(s)-M(s-a)^{n+1}.
$$
The derivatives of $f$ and $P_n$ up to order $n$ agree at $a$, and those of $(s-a)^{n+1}$ up to order $n$ are zero at $a$. Therefore
$$
g(a)=g'(a)=\dots=g^{(n)}(a)=0,
$$
and $g(x)=0$ by the choice of $M$.

Now use Rolle's theorem repeatedly. Since $g(a)=g(x)=0$, there is $x_1$ strictly between $a$ and $x$ with $g'(x_1)=0$. Since $g'(a)=g'(x_1)=0$, there is $x_2$ strictly between $a$ and $x_1$ with $g''(x_2)=0$. Each step uses one more derivative that vanishes at $a$. The last step starts from $g^{(n)}(a)=g^{(n)}(x_n)=0$ and gives $c=x_{n+1}$ strictly between $a$ and $x_n$ with $g^{(n+1)}(c)=0$. The continuity of the first $n$ derivatives, and the existence of the next one inside, are what Rolle's theorem requires.

The polynomial $P_n$ has degree at most $n$, so its derivative of order $n+1$ is zero, and that of $(s-a)^{n+1}$ is $(n+1)!$. Hence
$$
0=g^{(n+1)}(c)=f^{(n+1)}(c)-(n+1)!\,M,
$$
which is the claim. $\blacksquare$

## The error bound

We do not know $c$, but we often know a bound for the derivative. If $|f^{(n+1)}|\le M_{n+1}$ at all points strictly between $a$ and $x$, then
$$
|f(x)-P_n(x)|\le\frac{M_{n+1}}{(n+1)!}\,|x-a|^{n+1}.
$$
If the bound holds on a whole neighbourhood of $a$, the error divided by $(x-a)^n$ tends to $0$ as $x\to a$: it is smaller than the last power kept. If the distance from $a$ is halved, the bound shrinks by a factor $2^{n+1}$.

**Example: a value of the sine.** Take $x=0.5$, in radians, and $P_3(0.5)=0.5-0.125/6=0.4791667$. The term of order 4 is zero, so $P_3=P_4$ and we may use the theorem with $n=4$. The fifth derivative is $\cos$, bounded by 1:
$$
|\sin 0.5-0.4791667|\le\frac{0.5^5}{5!}\approx2.604\times10^{-4}.
$$
The true value is $0.4794255$, so the error is $2.589\times10^{-4}$, just inside the bound.

**Example: how many terms for $e$?** With $f=e^x$, $a=0$, $x=1$, the remainder is $e^c/(n+1)!$ with $0<c<1$, hence positive and less than $3/(n+1)!$, using $e<3$. We want an error below $10^{-5}$. For $n=8$ the bound is $3/9!\approx8.3\times10^{-6}$, which is enough, while for $n=7$ it is $3/8!\approx7.4\times10^{-5}$. The sum is
$$
1+1+\frac12+\frac16+\dots+\frac1{8!}=2.7182788,
$$
and the actual error is about $3.06\times10^{-6}$, positive as predicted.

## Limits of the approximation

**A missing derivative.** Let $f(x)=x|x|$, so $f'(x)=2|x|$ is continuous, but $f''(0)$ does not exist. Take $n=1$, $a=-1$, $x=1$. Then $f(-1)=-1$ and $f'(-1)=2$, so $P_1(1)=-1+2\cdot2=3$. The remainder is $f(1)-P_1(1)=-2$, and the formula would need $\frac{f''(c)}{2}\cdot4=-2$, that is $f''(c)=-1$. But $f''$ takes only the values $-2$ and $2$. One missing point is enough to break the theorem.

**More terms are not always better.** For $f(x)=\ln(1+x)$ at $a=0$ the polynomials are $x-\frac{x^2}2+\frac{x^3}3-\cdots$. At $x=2$ the true value is $1.0986$, but $P_5(2)=5.07$, $P_{10}(2)=-64.8$ and $P_{20}(2)\approx-34\,360$. The theorem is not contradicted. Here $|f^{(n+1)}(c)|=n!/(1+c)^{n+1}$, so at $x=2$ the remainder has size $\frac{1}{n+1}\left(\frac{2}{1+c}\right)^{n+1}$, and nothing forces it to be small when $c<1$. For a fixed order the approximation improves as $x\to a$; for a fixed $x$ and growing order it may not.

## Common mistakes

- Treating $c$ as a fixed or known number. Only a bound over the whole interval is legitimate.
- Bounding the derivative at $a$ alone, instead of between $a$ and $x$.
- Using degrees in trigonometric expansions; the derivative formulas hold in radians.
- Expanding in powers of $x$ when $a\neq0$. The coefficients at $a$ go with powers of $x-a$.
- Confusing the theorem, a statement about a finite polynomial with an error term, with an infinite series.

## Where it leads

If the remainder tends to $0$ as $n\to\infty$, the function is the sum of its [Taylor series](../series/taylor-series.md); this must be proved case by case. With $f'(a)=0$ and $n=1$ the formula shows how the sign of the second derivative decides between [maxima and minima](maxima-minima-and-curve-sketching.md), and its version in more variables classifies [extrema of functions of several variables](../multivariable-calculus/extrema-of-functions-of-several-variables.md). Limits of quotients that need [L'Hôpital's rule](lhopitals-rule.md) several times become short: since $\sin x=x-x^3/6$ up to an error of at most $|x|^5/120$, the ratio $(x-\sin x)/x^3$ tends to $1/6$.
