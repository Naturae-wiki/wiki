---
id: calculus/integrals/fundamental-theorem-of-calculus
title: "Fundamental theorem of calculus"
summary: "Differentiation and integration undo each other, so areas can be computed from antiderivatives."
prerequisites: [calculus/integrals/riemann-integral, calculus/derivatives/mean-value-theorem]
tags: [calculus, integration, derivative]
aliases: ["Teorema fondamentale del calcolo integrale", "Teorema di Torricelli-Barrow"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Chapter on the Riemann integral, section Fundamental theorem of calculus: both forms with proofs, and the examples with a discontinuous integrand"
---

Imagine sweeping a vertical line to the right under a curve and recording the area passed so far. When the line advances a little, the area grows by a thin strip whose width is the advance and whose height is the current value of the function. So the rate at which area accumulates is the height of the curve. Turned around, this says that if we know a quantity whose rate of change is the given function, the total area is just the change in that quantity. Two problems that look unrelated, slopes and areas, are inverse to each other.

## The two statements

Throughout, $a<b$ and "integrable" means [Riemann integrable](riemann-integral.md) on $[a,b]$; such functions are bounded by definition. An *antiderivative* of $f$ is a function $F$ with $F'=f$.

**Theorem 1 (derivative of the integral).** Let $f:[a,b]\to\mathbb{R}$ be integrable and put

$$
F(x)=\int_a^x f(t)\,\dd t ,\qquad x\in[a,b].
$$

Then $F$ is continuous on $[a,b]$. If $f$ is continuous at a point $c\in[a,b]$, then $F$ is differentiable at $c$ and $F'(c)=f(c)$ (a one-sided derivative if $c$ is an endpoint).

**Theorem 2 (integral of the derivative).** Let $G:[a,b]\to\mathbb{R}$ be continuous on $[a,b]$ and differentiable on $(a,b)$, and let $f$ be an integrable function on $[a,b]$ with $G'(x)=f(x)$ for all $x\in(a,b)$. Then

$$
\int_a^b f(x)\,\dd x=G(b)-G(a).
$$

The right-hand side is often written $\bigl[G(x)\bigr]_a^b$. Theorem 1 produces antiderivatives of continuous functions; Theorem 2 uses any antiderivative, however it was found, to compute an integral. Different books number the two parts in opposite orders.

![Left: the shaded area is $F(x)$, and the thin strip between $x$ and $x+h$ has area $F(x+h)-F(x)$, close to $h\,f(x)$. Right: the graph of $F$, with tangent of slope $f(x)$ at the same $x$.](../../../figures/calculus/integrals/area-function-and-its-slope.svg)

## Proof that the area function has slope f

*Continuity.* Since $f$ is bounded, choose $M$ with $|f|\le M$ on $[a,b]$. For $x<y$, additivity of the integral gives $F(y)-F(x)=\int_x^y f$, and the bounds $-M\le f\le M$ give

$$
|F(y)-F(x)|\le M(y-x).
$$

So $F$ is continuous.

*Derivative.* Let $f$ be continuous at $c$ and let $\varepsilon>0$. There is $\delta>0$ such that $f(c)-\varepsilon<f(t)<f(c)+\varepsilon$ for every $t\in[a,b]$ with $|t-c|<\delta$. Take $h$ with $0<h<\delta$ and $c+h\le b$. Integrating the inequality from $c$ to $c+h$,

$$
\bigl(f(c)-\varepsilon\bigr)h\le\int_c^{c+h}f(t)\,\dd t\le\bigl(f(c)+\varepsilon\bigr)h .
$$

The middle term is $F(c+h)-F(c)$. Dividing by $h>0$,

$$
\left|\frac{F(c+h)-F(c)}{h}-f(c)\right|\le\varepsilon .
$$

If instead $-\delta<h<0$ and $c+h\ge a$, integrate over $[c+h,c]$, whose length is $-h=|h|$. This gives

$$
\bigl(f(c)-\varepsilon\bigr)|h|\le F(c)-F(c+h)\le\bigl(f(c)+\varepsilon\bigr)|h| .
$$

Since $\bigl(F(c)-F(c+h)\bigr)/|h|$ is the same number as $\bigl(F(c+h)-F(c)\bigr)/h$, the previous estimate holds again. As $\varepsilon$ was arbitrary, $F'(c)=f(c)$. $\blacksquare$

## Proof that the integral is the change of an antiderivative

Let $a=x_0<x_1<\dots<x_n=b$ be any partition. On each piece $G$ satisfies the hypotheses of the [mean value theorem](../derivatives/mean-value-theorem.md), so there is $c_i\in(x_{i-1},x_i)$ with

$$
G(x_i)-G(x_{i-1})=G'(c_i)(x_i-x_{i-1})=f(c_i)\,\Delta x_i .
$$

If $m_i$ and $M_i$ are the infimum and supremum of $f$ on that piece, then $m_i\le f(c_i)\le M_i$. Multiply by $\Delta x_i$ and add over $i$. The differences of $G$ telescope, leaving

$$
L(P,f)=\sum_{i=1}^n m_i\,\Delta x_i\ \le\ G(b)-G(a)\ \le\ \sum_{i=1}^n M_i\,\Delta x_i=U(P,f).
$$

This holds for every partition, so the fixed number $G(b)-G(a)$ is at least the supremum of the lower sums and at most the infimum of the upper sums. Because $f$ is integrable, those two numbers both equal $\int_a^b f$, and so does $G(b)-G(a)$. $\blacksquare$

Notice where each hypothesis worked: differentiability inside and continuity at the ends feed the mean value theorem, and integrability closes the gap between the sums.

## Worked examples

**An area.** For $\int_1^4 \dfrac{\dd x}{\sqrt{x}}$ take $G(x)=2\sqrt{x}$, since $G'(x)=1/\sqrt{x}$. The integral is $2\sqrt4-2\sqrt1=2$. As a check, the integrand lies between $1/2$ and $1$ on an interval of length $3$, so the value must lie between $1.5$ and $3$.

**A variable upper limit.** Let $H(x)=\int_0^{x^2}\cos t\,\dd t$. With $F(y)=\int_0^y\cos t\,\dd t$ we have $H(x)=F(x^2)$, and the chain rule with Theorem 1 gives

$$
H'(x)=F'(x^2)\cdot 2x=2x\cos(x^2).
$$

Directly, $H(x)=\sin(x^2)$, whose derivative is the same. Forgetting the factor $2x$ is a frequent slip.

**An antiderivative without a formula.** The function $e^{-t^2}$ is continuous, so $F(x)=\int_0^x e^{-t^2}\,\dd t$ is an antiderivative on every interval, although it cannot be written with elementary functions. Its values are found numerically: $F(1)\approx0.7468$. In the same spirit one may *define* $\ln x$ as $\int_1^x \dd t/t$ for $x>0$.

**A total change.** A point moves on a line with velocity $w(t)=4-2t$ (in metres per second, $t$ in seconds) from $t=0$ to $t=3$. Its position $s$ satisfies $s'=w$, so Theorem 2 gives the displacement

$$
s(3)-s(0)=\int_0^3(4-2t)\,\dd t=\bigl[4t-t^2\bigr]_0^3=12-9=3 ,
$$

that is, $3$ metres. The distance travelled is different, because the point turns back at $t=2$: it covers $4$ metres forwards and then $1$ metre backwards, $5$ in all, which is the integral of $|w|$. The theorem always returns the net change of the antiderivative, with contributions of opposite sign cancelling. To find a total amount regardless of sign, first locate the points where the integrand changes sign, then add the absolute values of the separate integrals.

## When the hypotheses fail

**A jump in the integrand.** Let $f(t)=-1$ for $t<0$ and $f(t)=1$ for $t\ge0$, on $[-1,1]$. The function $F(x)=\int_0^x f$ equals $|x|$: it is continuous, as Theorem 1 promises, but has a corner at the jump. Continuity of $f$ at $c$ is sufficient, not necessary. If $g$ is zero except for $g(0)=1$, then $\int_0^x g=0$ for all $x$; the derivative at $0$ exists, but it is $0$ and not $g(0)$.

**A gap in the interval.** The function $G(x)=-1/x$ has derivative $1/x^2$ for $x\ne0$. Writing

$$
\int_{-1}^{1}\frac{\dd x}{x^2}=\Bigl[-\frac1x\Bigr]_{-1}^{1}=-1-1=-2
$$

is wrong, and visibly so, as a positive function cannot have a negative integral. Here $G$ is not continuous on $[-1,1]$, and $1/x^2$ is unbounded, so there is no Riemann integral at all. Even as an [improper integral](improper-integrals.md) it diverges.

**A derivative that is not integrable.** Let $G(x)=x^2\sin(1/x^2)$ for $x\ne0$ and $G(0)=0$. Then $G$ is differentiable everywhere, with $G'(0)=0$ because $|G(h)/h|\le|h|$. But for $x\neq0$

$$
G'(x)=2x\sin\frac1{x^2}-\frac2x\cos\frac1{x^2},
$$

which is unbounded near $0$. So $G'$ is not Riemann integrable on $[0,1]$, and the integrability hypothesis in Theorem 2 cannot be dropped.

## Where it leads

If $F$ and $G$ are two antiderivatives of the same function on an interval, then $(F-G)'=0$ there, and the mean value theorem makes $F-G$ constant. That is the "$+C$" of indefinite integrals; on a domain made of separate intervals the constant may differ from one to the next.

Reading differentiation rules backwards now gives integration techniques: the chain rule becomes [integration by substitution](integration-by-substitution.md), and the product rule becomes [integration by parts](integration-by-parts.md). In higher dimensions the same principle, that the integral of a derivative depends on boundary values, reappears for [line integrals](../multivariable-calculus/line-integrals.md) of gradients.
