---
id: calculus/derivatives/derivatives-of-elementary-functions
title: "Derivatives of elementary functions"
summary: "The derivatives of powers, exponentials, logarithms and trigonometric functions and the limits they rest on."
prerequisites: [calculus/derivatives/differentiation-rules, calculus/functions-and-numbers/exponential-and-logarithmic-functions, calculus/functions-and-numbers/trigonometric-functions]
tags: [derivative, exponential, trigonometric-functions]
aliases: [derivate delle funzioni elementari, derivate fondamentali, limiti notevoli]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "Sections 2.1, 2.2, 2.4 and 2.6: rules for powers, exponentials, sine, cosine, tangent and logarithm (stated there; the proofs here are ours)."
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section 5.4 (ch-riemann.tex): the logarithm has derivative 1/x, the exponential is its own derivative, addition laws."
---

The rules of differentiation take a complicated function apart, but they must end somewhere: we need the derivatives of the basic pieces. For the sine and the exponential no algebra makes the difference quotient simplify, as it does for a power. What helps is their addition laws. They carry the question from an arbitrary point to the point zero, so that the slopes at zero decide the slope everywhere. For the sine that slope is 1 because angles are measured in radians; for the exponential it is 1 because the base is the number e. These are the reasons for preferring that unit and that base.

## The limit behind the sine

**Claim.** With $h$ in radians, $\displaystyle\lim_{h\to0}\frac{\sin h}{h}=1$ and $\displaystyle\lim_{h\to0}\frac{1-\cos h}{h}=0$.

*Proof.* Let $0<h<\pi/2$. In the unit circle compare three regions, each contained in the next: the triangle $OAP$, the circular sector $OAP$, and the right triangle $OAT$.

![The three regions for an angle $h$ in the unit circle: triangle $OAP$ with area $\frac12\sin h$, sector $OAP$ with area $\frac12h$, triangle $OAT$ with area $\frac12\tan h$.](../../../figures/calculus/derivatives/sine-limit-three-areas.svg)

Their areas give $\frac12\sin h<\frac12h<\frac12\tan h$. The first inequality says $\sin h/h<1$; the second, multiplied by $2\cos h/h>0$, says $\cos h<\sin h/h$. So

$$
\cos h<\frac{\sin h}{h}<1 .
$$

The three quantities do not change when $h$ is replaced by $-h$, so this holds for $0<|h|<\pi/2$. For the same $h$,

$$
0<1-\cos h=\frac{1-\cos^2h}{1+\cos h}=\frac{\sin^2h}{1+\cos h}<h^2 ,
$$

because $1+\cos h>1$ and $|\sin h|<|h|$. Hence $\cos h\to1$, and the squeeze theorem for [limits of functions](../limits-and-continuity/limits-of-functions.md) gives the first limit. Dividing the last inequality by $|h|$ shows that $|(1-\cos h)/h|<|h|$, which gives the second. $\blacksquare$

## Sine, cosine and tangent

For every real $x$, the addition formula of the [trigonometric functions](../functions-and-numbers/trigonometric-functions.md) gives

$$
\frac{\sin(x+h)-\sin x}{h}=\cos x\,\frac{\sin h}{h}-\sin x\,\frac{1-\cos h}{h}\longrightarrow\cos x ,
$$

$$
\frac{\cos(x+h)-\cos x}{h}=-\sin x\,\frac{\sin h}{h}-\cos x\,\frac{1-\cos h}{h}\longrightarrow-\sin x .
$$

Thus $(\sin x)'=\cos x$ and $(\cos x)'=-\sin x$. The quotient rule, where $\cos x\neq0$, yields

$$
(\tan x)'=\frac{\cos x\cdot\cos x-\sin x\cdot(-\sin x)}{\cos^2x}=\frac{1}{\cos^2x}=1+\tan^2x .
$$

## The exponential

From the page on [exponential and logarithmic functions](../functions-and-numbers/exponential-and-logarithmic-functions.md) we take three facts, stated there and not proved here: $e^x=\lim_{n\to\infty}(1+x/n)^n$, $e^{x+y}=e^xe^y$ and $e^x>0$. Fix $x$. For integers $n>|x|$ we have $x/n>-1$, so Bernoulli's inequality gives $(1+x/n)^n\geq1+n\cdot x/n=1+x$. In the limit,

$$
e^x\geq1+x\qquad\text{for every real }x .
$$

Used at $-h$, for $h<1$, this says $1/e^h\geq1-h>0$, hence $e^h\leq1/(1-h)$. Both bounds together, after subtracting $1$, are

$$
h\leq e^h-1\leq\frac{h}{1-h}\qquad(h<1).
$$

Divide by $h$. For $0<h<1$ the quotient $(e^h-1)/h$ lies between $1$ and $1/(1-h)$; for $h<0$ the inequalities reverse, and it lies between the same two numbers. Both tend to $1$, so

$$
\lim_{h\to0}\frac{e^h-1}{h}=1,\qquad \frac{e^{x+h}-e^x}{h}=e^x\,\frac{e^h-1}{h}\longrightarrow e^x .
$$

Therefore $(e^x)'=e^x$. For another base $a>0$, write $a^x=e^{x\ln a}$; the chain rule from [differentiation rules](./differentiation-rules.md) gives $(a^x)'=a^x\ln a$.

## Logarithm and real powers

Put $x=\ln u$ in $e^x\geq1+x$ to get $\ln u\leq u-1$ for $u>0$. Apply this to $1/u$ and change sign: $\ln u\geq1-1/u$. Now let $x,c>0$ with $x\neq c$, and use both bounds with $u=x/c$:

$$
\frac{x-c}{x}\leq\ln x-\ln c\leq\frac{x-c}{c}.
$$

After division by $x-c$, the difference quotient of the logarithm lies between $1/x$ and $1/c$, in one order or the other. As $x\to c$ both tend to $1/c$. Hence

$$
(\ln x)'=\frac1x\qquad(x>0).
$$

For $x<0$ the chain rule gives $(\ln(-x))'=-1/(-x)=1/x$, so $(\ln|x|)'=1/x$ on both sides of zero.

For a real exponent $a$ and $x>0$, the power is $x^a=e^{a\ln x}$. By the chain rule

$$
(x^a)'=e^{a\ln x}\cdot\frac ax=a\,x^{a-1}.
$$

With $a=\frac12$ this is $1/(2\sqrt x)$, the result found directly from the definition of the [derivative](./derivative.md). In summary:

| Function | Derivative | Where |
| --- | --- | --- |
| $x^a$, $a$ real | $a\,x^{a-1}$ | $x>0$ (all $x$ if $a$ is an integer $\geq1$, all $x\neq0$ if $a$ is a negative integer) |
| $e^x$ | $e^x$ | all $x$ |
| $a^x$, $a>0$ | $a^x\ln a$ | all $x$ |
| $\ln\lvert x\rvert$ | $1/x$ | $x\neq0$ |
| $\sin x$ | $\cos x$ | all $x$ |
| $\cos x$ | $-\sin x$ | all $x$ |
| $\tan x$ | $1/\cos^2x$ | $\cos x\neq0$ |

## Why radians and why the base e

The computations above have a common structure. The addition law turns the difference quotient at $x$ into an expression that contains $x$ outside the limit and only slopes at zero inside it. For a general base, the same step gives

$$
\frac{a^{x+h}-a^x}{h}=a^x\,\frac{a^h-1}{h},
$$

so the derivative of every exponential is proportional to the exponential itself, and the constant of proportionality is the slope of the graph at $x=0$. We found that this constant is $\ln a$. It is about $0.693$ for base $2$ and about $1.099$ for base $3$; it equals $1$ exactly when $a=e$. Choosing the base $e$ removes the constant from every later formula.

Radians play the same role for the sine. The proof used the fact that a sector of angle $h$ in the unit circle has area $h/2$, which is true when $h$ is the length of the arc. With any other unit the sector area carries a conversion factor, the slope of the sine at zero is that factor instead of $1$, and one more copy of it appears at each differentiation.

The signs in the trigonometric formulas also have a simple pattern. Differentiating the sine repeatedly gives $\cos x$, $-\sin x$, $-\cos x$ and then $\sin x$ again, so the derivatives repeat with period four. In particular, the second derivative of the sine is the sine with its sign changed, and the same is true of the cosine.

## Worked examples and checks

**The two limits in numbers.** At $h=0.1$ we have $\sin h/h=0.998334$, between $\cos0.1=0.995004$ and $1$. Also $(e^{0.1}-1)/0.1=1.051709$, between $1$ and $1/0.9=1.111111$.

**A product.** For $f(x)=x^2e^{-x}$ the product and chain rules give

$$
f'(x)=2x\,e^{-x}-x^2e^{-x}=x(2-x)\,e^{-x}.
$$

It vanishes at $0$ and $2$, is positive between them and negative outside. At $x=1$ it equals $e^{-1}\approx0.3679$. The symmetric quotient $\bigl(f(1.01)-f(0.99)\bigr)/0.02$ gives $0.3679$ as well, to four decimals.

**Variable base and exponent.** The function $x^x$ with $x>0$ is neither a power nor an exponential with fixed base. Writing it as $e^{x\ln x}$ we find

$$
(x^x)'=x^x\left(\ln x+x\cdot\frac1x\right)=x^x(\ln x+1),
$$

which at $x=2$ is $4(\ln2+1)\approx6.7726$. The power rule alone would give $x\cdot x^{x-1}=x^x$, that is $4$, and the exponential rule alone $4\ln2\approx2.7726$. The true value is the sum of the two, one contribution for each place where $x$ appears.

## Common mistakes

- **Degrees.** If $x$ is in degrees, the function is $\sin(\pi x/180)$ and its derivative is $\frac{\pi}{180}\cos(\pi x/180)$. The slope at $0$ is about $0.01745$ instead of $1$.
- **Mixing powers and exponentials.** The derivative of $2^x$ is $2^x\ln2$, not $x\,2^{x-1}$. The power rule needs a constant exponent.
- **Proving the sine limit with L'Hôpital's rule.** The rule requires the derivative of the sine, which was obtained from this very limit; the argument is circular.
- **Sign of the cosine.** Just to the right of $0$ the cosine decreases, so its derivative cannot be positive there: it is $-\sin x$, not $\sin x$.

## Where it leads

The inverse trigonometric functions are differentiated in [implicit differentiation and related rates](./implicit-differentiation-and-related-rates.md). The table read from right to left is a first list of antiderivatives for the [fundamental theorem of calculus](../integrals/fundamental-theorem-of-calculus.md). The fact that $e^x$ equals its own derivative also makes its [Taylor series](../series/taylor-series.md) especially simple.
