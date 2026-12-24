---
id: calculus/derivatives/lhopitals-rule
title: "L'Hôpital's rule"
summary: "Limits of the form zero over zero or infinity over infinity from the ratio of derivatives, and when it fails."
prerequisites: [calculus/derivatives/mean-value-theorem, calculus/derivatives/derivatives-of-elementary-functions]
tags: [derivatives, limits]
aliases: [Regola di de l'Hôpital, Teorema di de l'Hôpital, Forme indeterminate]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "L'Hôpital's rule"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/L%27H%C3%B4pital%27s_rule"
    license: "CC-BY-SA-4.0"
    note: "General hypotheses, the case where only the denominator must diverge, failure when the limit of the ratio of derivatives does not exist, Stolz's counterexample."
  - title: "Active Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "Section 3.2: the zero over zero case at a point from the tangent lines, and limits involving infinity."
---

When numerator and denominator of a fraction both tend to zero, their limits do not decide what the fraction does: it is a race between two vanishing quantities. What matters is how fast each one vanishes, and speed is what a derivative measures. L'Hôpital's rule makes this precise: under suitable hypotheses the ratio of the functions has the same limit as the ratio of their derivatives. The same holds when the denominator grows without bound.

The rule is an implication with conditions, not an identity, and most errors come from skipping the conditions.

## The simple case at a point

Suppose $f(a)=g(a)=0$, both functions are [differentiable](derivative.md) at $a$, and $g'(a)\ne0$. Then for $x\neq a$ close to $a$
$$
\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{\dfrac{f(x)-f(a)}{x-a}}{\dfrac{g(x)-g(a)}{x-a}}\longrightarrow\frac{f'(a)}{g'(a)}\qquad(x\to a).
$$
The denominator $g(x)$ is not zero near $a$, because its difference quotient tends to $g'(a)\neq0$. This uses nothing beyond the definition of derivative: near $a$ each function can be replaced by its tangent line. For example $(e^x-1)/\sin x\to 1/1=1$ as $x\to0$.

The definition is no longer enough when $g'(a)=0$, when $a$ is infinite, or when the functions diverge. These need the general rule.

## The general rule

**Theorem.** Let $f,g$ be differentiable on an open interval $(a,b)$, where $a$ may be $-\infty$, with $g'(x)\ne0$ for every $x\in(a,b)$. Suppose that as $x\to a^+$ either

- (i) $f(x)\to0$ and $g(x)\to0$, or
- (ii) $|g(x)|\to+\infty$.

If $f'(x)/g'(x)\to L$ as $x\to a^+$, with $L$ a real number or $\pm\infty$, then also $f(x)/g(x)\to L$.

The statement for $x\to b^-$ is the mirror image, and a two-sided limit follows from the two one-sided ones. In case (ii) nothing is assumed about $f$, although the rule is usually quoted for infinity over infinity.

Read the hypotheses in order before each use: the form of the limit, a denominator whose derivative does not vanish near the point (the point itself is excluded), and a ratio of derivatives that really has a limit. The last one is only known at the end of the computation. A chain of equalities written with the rule is therefore provisional, and it becomes valid, read backwards, when the final limit turns out to exist.

**Proof of (i), $a$ finite.** Set $f(a)=g(a)=0$; this makes both functions continuous on $[a,b)$. For $x\in(a,b)$ we have $g(x)\ne0$, since $g(x)=0=g(a)$ would give, by Rolle's theorem, a zero of $g'$ in $(a,x)$. Cauchy's form of the [mean value theorem](mean-value-theorem.md) on $[a,x]$ gives $c\in(a,x)$ with
$$
\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(c)}{g'(c)}.
$$
As $x\to a^+$ the point $c$, squeezed between $a$ and $x$, also tends to $a$, so the right-hand side tends to $L$. $\blacksquare$

**Proof of (i), $a=-\infty$.** We may take $b<0$. Put $x=1/t$, so that $t\to0^-$. By the chain rule the functions $F(t)=f(1/t)$ and $G(t)=g(1/t)$ have derivatives $-f'(1/t)/t^2$ and $-g'(1/t)/t^2$. The factors $-1/t^2$ cancel in the ratio, $F'/G'\to L$, and the finite case applies, in its mirror image because $t\to0$ from the left. $\blacksquare$

**Proof of (ii), $L$ finite.** Let $0<\varepsilon<1$. Choose $x_0\in(a,b)$ such that $|f'(c)/g'(c)-L|<\varepsilon$ for all $c\in(a,x_0)$, and keep it fixed. For $x\in(a,x_0)$, Rolle's theorem again shows $g(x)\neq g(x_0)$, and Cauchy's theorem gives $c\in(x,x_0)$ with
$$
f(x)-f(x_0)=\frac{f'(c)}{g'(c)}\bigl(g(x)-g(x_0)\bigr).
$$
Subtract $L\bigl(g(x)-g(x_0)\bigr)$ from both sides, move the constants to the right and divide by $g(x)$, which is not zero for $x$ near $a$:
$$
\left|\frac{f(x)}{g(x)}-L\right|\le\frac{|f(x_0)-L\,g(x_0)|}{|g(x)|}+\varepsilon\left(1+\frac{|g(x_0)|}{|g(x)|}\right).
$$
As $x\to a^+$, $|g(x)|\to\infty$ while $x_0$ stays put, so both fractions with $|g(x)|$ below the line tend to $0$. For $x$ close enough to $a$ the right-hand side is less than $3\varepsilon$. $\blacksquare$

The case (ii) with $L=\pm\infty$ is proved by a similar estimate, which we leave out.

## Worked examples

**Zero over zero.** As $x\to0$,
$$
\lim_{x\to0}\frac{1-\cos x}{x^2}=\lim_{x\to0}\frac{\sin x}{2x}=\frac12 .
$$
At $x=0.1$ the original ratio is $0.49958$ and the ratio of derivatives is $0.49917$: different numbers with the same limit. The hypotheses hold: both functions vanish at $0$, and $2x\ne0$ for $x\neq0$. The second limit is itself of the form zero over zero; a second use of the rule, or the known limit of $\sin x/x$, settles it.

**Infinity over infinity.** As $x\to+\infty$, $\dfrac{\ln x}{x}$ has the same limit as $\dfrac{1/x}{1}$, which is $0$. At $x=100$ the ratio is $0.046$, at $x=10^4$ it is $0.00092$.

**Other forms.** Products and powers must first become quotients. As $x\to0^+$,
$$
x\ln x=\frac{\ln x}{1/x},\qquad \frac{1/x}{-1/x^2}=-x\to0,
$$
so $x\ln x\to0$. Then $x^x=e^{x\ln x}\to e^0=1$, by continuity of the [exponential](../functions-and-numbers/exponential-and-logarithmic-functions.md). At $x=0.01$, $x^x\approx0.955$. The choice of which factor to move below the line matters. Writing $x/(1/\ln x)$ instead leads to the ratio of derivatives $-x(\ln x)^2$, which is more complicated than the product we started from.

## When it fails

**The ratio of derivatives has no limit.** The rule is then silent, and the original limit may still exist. As $x\to+\infty$,
$$
\frac{x+\sin x}{x}=1+\frac{\sin x}{x}\to1,\qquad\text{but}\qquad\frac{(x+\sin x)'}{(x)'}=1+\cos x
$$
oscillates between $0$ and $2$ for ever.

![Left: both ratios for $(1-\cos x)/x^2$ meet at one half. Right: $(x+\sin x)/x$ tends to 1 while the ratio of derivatives keeps oscillating.](../../../figures/calculus/derivatives/lhopital-works-and-is-silent.svg)

**The form is not indeterminate.** As $x\to0$, $(x+1)/(x+2)\to1/2$, but the ratio of derivatives is $1$. Neither (i) nor (ii) holds. Direct substitution was enough, and it should be the first thing to try.

**The derivative of the denominator keeps vanishing.** This example is due to Stolz. Let $f(x)=x+\sin x\cos x$ and $g(x)=f(x)\,e^{\sin x}$, as $x\to+\infty$. Both diverge, and $f/g=e^{-\sin x}$ has no limit. Now $f'=2\cos^2x$ and $g'=e^{\sin x}\cos x\,\bigl(2\cos x+f(x)\bigr)$, so after cancelling $\cos x$
$$
\frac{f'(x)}{g'(x)}=\frac{2\cos x}{e^{\sin x}\bigl(2\cos x+f(x)\bigr)}\to0 .
$$
The cancellation hides that $g'$ is zero whenever $\cos x=0$, however far out we go, so $f'/g'$ is not even defined on any interval $(M,+\infty)$. The hypothesis $g'\neq0$ is violated, and the conclusion is false.

**It goes round in circles.** For $\sqrt{x^2+1}/x$ as $x\to+\infty$, the ratio of derivatives is $x/\sqrt{x^2+1}$, the reciprocal; a second application returns the start. Dividing by $x$ gives $\sqrt{1+1/x^2}\to1$ at once.

## Common mistakes

- Differentiating the quotient $f/g$ with the quotient rule. The rule uses $f'/g'$.
- Applying it again without checking that the new ratio is still indeterminate.
- Proving $\sin x/x\to1$ with it. The derivative of sine at $0$ *is* that limit, so the argument is circular as a proof, though a valid reminder.
- Concluding that $f/g$ has no limit because $f'/g'$ has none.

## Where it leads

Repeated use of the rule at a point amounts to comparing the first non-zero terms of two expansions, and [Taylor's theorem](taylors-theorem.md) often does it in one step. Comparisons of growth such as $\ln x$ against $x$ are used constantly in [convergence tests](../series/convergence-tests.md) and [improper integrals](../integrals/improper-integrals.md).
