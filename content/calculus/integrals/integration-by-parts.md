---
id: calculus/integrals/integration-by-parts
title: "Integration by parts"
summary: "The product rule read backwards, moving a derivative from one factor to the other, with reduction formulas."
prerequisites: [calculus/integrals/fundamental-theorem-of-calculus, calculus/derivatives/derivatives-of-elementary-functions]
tags: [calculus, integration, techniques]
aliases: ["Integrazione per parti"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Calculus"
    author: "M. Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "Section 5.4, Integration by Parts: derivation from the product rule, choice of the factors, repeated and cyclic use, definite integrals"
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Chapter on the Riemann integral, exercises on the fundamental theorem: statement for continuously differentiable functions"
---

There is no general rule for the integral of a product, but there is a useful trade. If one factor is easy to integrate and the other becomes simpler when differentiated, we can move the derivative from the first onto the second. The price is a boundary term and a minus sign. The hope is that the integral left over is easier than the one we started with, or is a smaller version of the same one.

## The formula

**Theorem.** Let $u,v:[a,b]\to\mathbb{R}$ be continuously differentiable. Then

$$
\int_a^b u(x)\,v'(x)\,\dd x=\bigl[u(x)\,v(x)\bigr]_a^b-\int_a^b u'(x)\,v(x)\,\dd x ,
$$

where $\bigl[uv\bigr]_a^b=u(b)v(b)-u(a)v(a)$.

*Proof.* The product rule says

$$
(uv)'=u'v+uv' .
$$

The functions $u'v$ and $uv'$ are continuous, being products of continuous functions, so they are integrable and so is their sum. By the [fundamental theorem of calculus](fundamental-theorem-of-calculus.md) applied to the antiderivative $uv$, and by linearity,

$$
u(b)v(b)-u(a)v(a)=\int_a^b(uv)'\,\dd x=\int_a^b u'v\,\dd x+\int_a^b uv'\,\dd x .
$$

Moving the first integral to the other side gives the claim. $\blacksquare$

With $\dd u=u'\,\dd x$ and $\dd v=v'\,\dd x$, the indefinite version is the familiar $\int u\,\dd v=uv-\int v\,\dd u$. Any antiderivative $v$ of $v'$ will do: replacing $v$ by $v+k$ changes the boundary term by $k\bigl(u(b)-u(a)\bigr)$ and the last integral by the same amount, so the right-hand side is unaffected.

![The case $u=\ln x$, $v=x$ from 1 to $e$. The two shaded regions fill the rectangle of area $uv=e$: the area under the curve is $e$ minus the area to its left.](../../../figures/calculus/integrals/parts-as-two-areas.svg)

## Choosing the factors

A guideline: call $u$ the factor that gets simpler when differentiated, and $v'$ the factor that can be integrated without becoming worse. Polynomials, logarithms and inverse trigonometric functions are usually good choices for $u$; exponentials, sines and cosines are good for $v'$. The [table of derivatives](../derivatives/derivatives-of-elementary-functions.md) decides most cases.

**A polynomial factor.** For $\int_0^1x\,e^x\,\dd x$ take $u=x$ and $v'=e^x$, so $u'=1$ and $v=e^x$:

$$
\int_0^1x\,e^x\,\dd x=\bigl[x\,e^x\bigr]_0^1-\int_0^1e^x\,\dd x=e-(e-1)=1 .
$$

The opposite choice, $u=e^x$ and $v'=x$, leads to $\int \tfrac12x^2e^x\,\dd x$, which is harder than the original. The formula is still true; it just does not help. The guideline is therefore a matter of economy, and a quick look at the new integral before doing any detailed work tells whether the choice was good. For a polynomial of degree $n$ in place of $x$, the step is repeated $n$ times, since each differentiation lowers the degree by one.

**An invisible factor.** The logarithm alone is a product with $v'=1$. With $u=\ln x$ and $v=x$,

$$
\int_1^e\ln x\,\dd x=\bigl[x\ln x\bigr]_1^e-\int_1^ex\cdot\frac1x\,\dd x=e-(e-1)=1 .
$$

The figure shows the same computation as geometry. The rectangle with corners at the origin and $(e,1)$ has area $e$. The curve splits it into the region below the graph and the region to its left; the latter has area $\int_0^1e^y\,\dd y=e-1$. What remains is $1$.

**Going round in a circle.** Let $J=\int_0^{\pi/2}e^x\cos x\,\dd x$. Take $u=\cos x$, $v'=e^x$, then in the new integral $u=\sin x$, $v'=e^x$:

$$
J=\bigl[e^x\cos x\bigr]_0^{\pi/2}+\int_0^{\pi/2}e^x\sin x\,\dd x
=-1+\bigl[e^x\sin x\bigr]_0^{\pi/2}-J=-1+e^{\pi/2}-J .
$$

The original integral has come back with a minus sign, so we solve for it: $J=\tfrac12\bigl(e^{\pi/2}-1\bigr)\approx1.905$. If the roles were swapped at the second step, the result would be the useless identity $J=J$.

## Reduction formulas

When the leftover integral is the same as the original with a smaller parameter, one application proves a formula for infinitely many integrals.

**Powers times the exponential.** Let $I_n=\int_0^1x^ne^x\,\dd x$ for $n=0,1,2,\dots$ For $n\ge1$, take $u=x^n$ and $v'=e^x$:

$$
I_n=\bigl[x^ne^x\bigr]_0^1-n\int_0^1x^{n-1}e^x\,\dd x=e-n\,I_{n-1},\qquad I_0=e-1 .
$$

Hence $I_1=1$, $I_2=e-2\approx0.718$, $I_3=6-2e\approx0.563$. A check: on $[0,1]$ we have $x^n\le x^ne^x\le e\,x^n$, so $I_n$ must lie between $1/(n+1)$ and $e/(n+1)$. For $n=3$ these bounds are $0.25$ and $0.680$, as required.

**Powers of the sine.** Let $W_n=\int_0^{\pi/2}\sin^nx\,\dd x$. For $n\ge2$ write $\sin^nx=\sin^{n-1}x\cdot\sin x$ and take $u=\sin^{n-1}x$, $v=-\cos x$. The boundary term is zero, because $\cos(\pi/2)=0$ and $\sin0=0$ with $n-1\ge1$. So

$$
W_n=(n-1)\int_0^{\pi/2}\sin^{n-2}x\,\cos^2x\,\dd x .
$$

Now replace $\cos^2x$ by $1-\sin^2x$, which turns the right side into $(n-1)(W_{n-2}-W_n)$. Solving for $W_n$,

$$
W_n=\frac{n-1}{n}\,W_{n-2},\qquad W_0=\frac\pi2,\quad W_1=1 .
$$

For example,

$$
W_4=\frac34\cdot\frac12\cdot\frac\pi2=\frac{3\pi}{16}\approx0.589,\qquad W_5=\frac45\cdot\frac23\cdot1=\frac8{15}\approx0.533 .
$$

The values decrease with $n$, as they must, since $0\le\sin x\le1$ on this interval. Even indices keep a factor $\pi$, odd ones are rational. A second check comes from the average: $\sin^2x$ and $\cos^2x$ have the same integral over this interval by symmetry, and they add up to $1$, so $W_2$ must be half of $\pi/2$. The formula gives $\tfrac12W_0=\pi/4$, in agreement.

## A theoretical use: Taylor's remainder

Let $f$ be twice continuously differentiable on an interval containing $a$ and $x$. The fundamental theorem says $f(x)=f(a)+\int_a^xf'(t)\,\dd t$. Integrate by parts in the variable $t$, with $u=f'(t)$ and $v'=1$, but choose the antiderivative $v=t-x$ instead of $v=t$. This is allowed, since $x$ is a constant here, and it makes the boundary term vanish at $t=x$:

$$
\int_a^xf'(t)\,\dd t=\bigl[f'(t)(t-x)\bigr]_{t=a}^{t=x}-\int_a^x(t-x)f''(t)\,\dd t=f'(a)(x-a)+\int_a^x(x-t)f''(t)\,\dd t .
$$

So $f(x)$ equals its tangent-line approximation plus an explicit error. For $f(t)=e^t$, $a=0$ and $x=1$, the error is $\int_0^1(1-t)e^t\,\dd t=(e-1)-1=e-2$, using the first example above; and indeed $e=1+1+(e-2)$. When $f$ has more continuous derivatives, further integrations by parts produce the higher terms of [Taylor's theorem](../derivatives/taylors-theorem.md) with its remainder in integral form.

## When the hypotheses fail

The proof needs $uv$ to be an antiderivative on the whole interval. On $[-1,1]$ let $u(x)=x+2$, and let $v(x)=0$ for $x<0$ and $v(x)=1$ for $x\ge0$. Away from $0$ we have $v'=0$, so one might put $\int uv'=0$. But

$$
\bigl[uv\bigr]_{-1}^{1}-\int_{-1}^1u'v\,\dd x=3-\int_0^1\dd x=2 .
$$

The two sides differ by $2$, which is $u(0)$ times the jump of $v$. The function $v$ is not continuous at $0$, and its jump was lost when we wrote $v'=0$. Splitting the interval at the jump, and using the one-sided values of $v$ there, restores the balance.

## Common mistakes and what comes next

- **Losing the constant.** With $u=1/x$ and $v=x$, on $x>0$, the indefinite formula gives $\int\frac{\dd x}x=1+\int\frac{\dd x}x$. This does not prove $0=1$: each side is defined up to a constant. With limits, the boundary term $\bigl[1\bigr]_a^b$ is $0$ and the paradox disappears.
- **Forgetting the boundary term**, or evaluating it at one end alone. It vanishes in the sine example for a reason that must be checked each time.
- **Sign errors on repetition.** Keep the second application inside brackets, so the outer minus sign reaches every term.
- **Overlooking a simpler way.** For $\int x\,e^{x^2}\,\dd x$, [integration by substitution](integration-by-substitution.md) finishes in one line.

After a reduction formula or two, many products become routine; quotients of polynomials need the separate method of [partial fractions](integration-of-rational-functions.md). On unbounded intervals, the boundary term becomes a limit, treated under [improper integrals](improper-integrals.md).
