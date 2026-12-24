---
id: calculus/derivatives/differentiation-rules
title: "Differentiation rules"
summary: "Sum, product, quotient and chain rules, proved from the definition and combined on real examples."
prerequisites: [calculus/derivatives/derivative]
tags: [derivative, product-rule, chain-rule]
aliases: [regole di derivazione, derivata del prodotto, derivata della funzione composta]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section 4.1 (ch-der.tex): linearity, product and quotient rules, identity behind the product rule, chain rule with its proof."
---

Most functions met in practice are assembled from a few simple ones by adding, multiplying, dividing and composing. If we know how fast each part changes, we should be able to work out how fast the whole changes, without returning to the limit each time. The differentiation rules do this. The sum behaves as one would guess. The product does not: when both sides of a rectangle grow, the area gains one strip along each side, so two terms appear. For a composition, rates multiply: if one gear turns three times as fast as a second, and the second twice as fast as a third, the first turns six times as fast as the third.

Throughout, $I$ is an interval, $c$ is a point of $I$, and $f,g\colon I\to\mathbb{R}$ are functions with a [derivative](./derivative.md) at $c$, unless something else is stated.

## Sums and constant multiples

**Rule.** For real numbers $\alpha,\beta$, the function $\alpha f+\beta g$ is differentiable at $c$ and

$$
(\alpha f+\beta g)'(c)=\alpha f'(c)+\beta g'(c).
$$

*Proof.* For $x\neq c$ the difference quotient of $\alpha f+\beta g$ is

$$
\alpha\,\frac{f(x)-f(c)}{x-c}+\beta\,\frac{g(x)-g(c)}{x-c}.
$$

Both fractions have a limit as $x\to c$, so by the rules for [limits of functions](../limits-and-continuity/limits-of-functions.md) the sum tends to $\alpha f'(c)+\beta g'(c)$. $\blacksquare$

## Products and quotients

**Product rule.** The function $fg$ is differentiable at $c$ and

$$
(fg)'(c)=f'(c)\,g(c)+f(c)\,g'(c).
$$

*Proof.* Subtract and add $f(x)g(c)$:

$$
f(x)g(x)-f(c)g(c)=f(x)\bigl(g(x)-g(c)\bigr)+\bigl(f(x)-f(c)\bigr)g(c).
$$

Divide by $x-c\neq0$:

$$
\frac{f(x)g(x)-f(c)g(c)}{x-c}=f(x)\,\frac{g(x)-g(c)}{x-c}+\frac{f(x)-f(c)}{x-c}\,g(c).
$$

Because $f$ is differentiable at $c$ it is continuous there, so $f(x)\to f(c)$. The two fractions tend to $g'(c)$ and $f'(c)$, and the rule follows. $\blacksquare$

![A rectangle with sides $f$ and $g$ that grow by $\Delta f$ and $\Delta g$. The area gains two strips, which give the two terms of the product rule, and a small corner $\Delta f\,\Delta g$.](../../../figures/calculus/derivatives/product-rule-rectangle.svg)

In the figure the corner has area $\Delta f\,\Delta g$. Divided by $x-c$ it is $\dfrac{\Delta f}{x-c}\,\Delta g$, a factor with a finite limit times a factor that tends to zero, so it leaves no trace in the derivative.

**Quotient rule.** If in addition $g(c)\neq0$, then $f/g$ is defined near $c$, is differentiable at $c$, and

$$
\left(\frac fg\right)'(c)=\frac{f'(c)g(c)-f(c)g'(c)}{g(c)^2}.
$$

*Proof.* Since $g$ is continuous at $c$ and $g(c)\neq0$, we have $g(x)\neq0$ for all $x\in I$ close enough to $c$. For those $x\neq c$,

$$
\frac{1}{x-c}\left(\frac1{g(x)}-\frac1{g(c)}\right)=-\frac{1}{g(x)g(c)}\cdot\frac{g(x)-g(c)}{x-c}\longrightarrow-\frac{g'(c)}{g(c)^2}.
$$

This is the derivative of $1/g$. Now apply the product rule to $f\cdot(1/g)$:

$$
\left(\frac fg\right)'(c)=\frac{f'(c)}{g(c)}-\frac{f(c)g'(c)}{g(c)^2},
$$

and put the two terms over the common denominator $g(c)^2$. $\blacksquare$

**Powers.** The product rule gives $(x^n)'=nx^{n-1}$ for every integer $n\ge1$. For $n=1$ the quotient $(x-c)/(x-c)=1$ gives derivative 1. If the formula holds for $n$, then $(x^{n}\cdot x)'=nx^{n-1}\cdot x+x^n=(n+1)x^n$, which is the formula for $n+1$. Together with linearity this differentiates every polynomial term by term. The quotient rule extends it to negative integers, for $x\neq0$: $(1/x^n)'=-nx^{n-1}/x^{2n}=-nx^{-n-1}$.

## The chain rule

**Theorem.** Let $I,J$ be intervals, let $g\colon I\to J$ be differentiable at $c$ and let $f\colon J\to\mathbb{R}$ be differentiable at $d=g(c)$. Then $f\circ g$ is differentiable at $c$ and

$$
(f\circ g)'(c)=f'\bigl(g(c)\bigr)\,g'(c).
$$

It is tempting to write the difference quotient as

$$
\frac{f(g(x))-f(g(c))}{g(x)-g(c)}\cdot\frac{g(x)-g(c)}{x-c}
$$

and take limits. The trouble is that $g(x)-g(c)$ may vanish for some $x\neq c$ as close to $c$ as we like, for instance when $g$ is constant. The proof avoids the division.

*Proof.* Define a function $u$ on $J$ by

$$
u(y)=\frac{f(y)-f(d)}{y-d}\quad\text{for }y\neq d,\qquad u(d)=f'(d).
$$

Because $f$ is differentiable at $d$, $u(y)\to f'(d)=u(d)$, so $u$ is continuous at $d$. Moreover

$$
f(y)-f(d)=u(y)\,(y-d)\qquad\text{for every }y\in J,
$$

including $y=d$, where both sides are $0$. Put $y=g(x)$ and divide by $x-c\neq0$:

$$
\frac{f(g(x))-f(g(c))}{x-c}=u\bigl(g(x)\bigr)\,\frac{g(x)-g(c)}{x-c}.
$$

As $x\to c$, $g(x)\to d$ because $g$ is continuous at $c$, and so $u(g(x))\to u(d)=f'(d)$. The last fraction tends to $g'(c)$. $\blacksquare$

With $y=g(x)$ and $z=f(y)$ the rule reads $\dfrac{\dd z}{\dd x}=\dfrac{\dd z}{\dd y}\,\dfrac{\dd y}{\dd x}$. This is easy to remember, provided one recalls that $\dd z/\dd y$ is evaluated at $y=g(x)$.

## Longer products and longer chains

The rules can be applied repeatedly. For three functions, group the first two and use the product rule twice:

$$
(fgk)'=(fg)'k+(fg)k'=f'gk+fg'k+fgk'.
$$

Each factor is differentiated in turn while the others stay as they are. With $f=g=k=x$ this gives $3x^2$, in agreement with the formula for powers.

For a composition of three functions, apply the chain rule from the outside inwards. The derivative of $f(g(k(x)))$ is

$$
f'\bigl(g(k(x))\bigr)\,g'\bigl(k(x)\bigr)\,k'(x),
$$

one factor for each layer, and each derivative is evaluated at whatever stands inside that layer. To decide which rule to use first, ask which operation would be carried out last when computing a value of the function by hand. If the last step is a multiplication, begin with the product rule; if it is the application of an outer function such as a root or a power, begin with the chain rule. Then treat each part in the same way until only functions with known derivatives remain.

## Worked examples

**A quotient.** For $q(x)=\dfrac{x}{x^2+1}$,

$$
q'(x)=\frac{1\cdot(x^2+1)-x\cdot2x}{(x^2+1)^2}=\frac{1-x^2}{(x^2+1)^2}.
$$

At $x=2$ this is $-3/25=-0.12$. As a check, $q(2)=0.4$ and $q(2.01)=0.398802$ to six decimals, so the difference quotient with step $0.01$ is about $-0.1198$.

**A root of a square.** Let $D(x)=\sqrt{x^2+9}$, the distance from the point $(x,0)$ to $(0,3)$. The outer function is $\sqrt y$, with derivative $1/(2\sqrt y)$ for $y>0$, and the inner one is $x^2+9\geq9$. Hence

$$
D'(x)=\frac{1}{2\sqrt{x^2+9}}\cdot2x=\frac{x}{\sqrt{x^2+9}},\qquad D'(4)=\frac45 .
$$

For large positive $x$ the derivative tends to $1$, as it should: far away, one step along the axis adds almost one step of distance.

**Rules combined.** For $h(x)=x\,(x^2+1)^3$ the product rule comes first, because the last operation performed is a multiplication; the chain rule handles the cube:

$$
h'(x)=(x^2+1)^3+x\cdot3(x^2+1)^2\cdot2x=(x^2+1)^2(7x^2+1).
$$

At $x=1$ this is $4\cdot8=32$. Expanding gives $h(x)=x^7+3x^5+3x^3+x$, whose derivative at $1$ is $7+15+9+1=32$, the same number.

## Common mistakes

- **Multiplying the derivatives.** In general $(fg)'\neq f'g'$. With $f(x)=g(x)=x$ the product is $x^2$, with derivative $2x$, while $f'g'=1$.
- **Changing the sign of the quotient rule.** The numerator begins with the derivative of the *numerator*. Testing on $1/x$ must give $-1/x^2$.
- **Losing the inner derivative.** The derivative of $(3x+1)^5$ is $15(3x+1)^4$, not $5(3x+1)^4$.
- **Reading the rules backwards.** They say that the result is differentiable if the parts are. The parts can fail while the result does not: $|x|$ has no derivative at $0$, yet $|x|\cdot|x|=x^2$ has one.

## Where it leads

With the [derivatives of elementary functions](./derivatives-of-elementary-functions.md) these rules differentiate every formula built from those functions, at the points where the hypotheses hold. The chain rule is the engine of [implicit differentiation and related rates](./implicit-differentiation-and-related-rates.md). Read backwards, the product rule becomes [integration by parts](../integrals/integration-by-parts.md) and the chain rule becomes [integration by substitution](../integrals/integration-by-substitution.md).
