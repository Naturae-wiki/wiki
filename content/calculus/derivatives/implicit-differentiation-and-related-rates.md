---
id: calculus/derivatives/implicit-differentiation-and-related-rates
title: "Implicit differentiation and related rates"
summary: "Differentiating a relation without solving it, the derivative of an inverse, and quantities that change together."
prerequisites: [calculus/derivatives/derivatives-of-elementary-functions]
tags: [derivative, implicit-differentiation, related-rates]
aliases: [derivazione implicita, derivata della funzione inversa, tassi di variazione collegati]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "Sections 2.7 (implicit differentiation, circle) and 3.1 (related rates, differentiate before inserting values)."
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section 4.4 (ch-der.tex), first lemma: derivative of the inverse of a strictly monotone function, with proof."
---

Two quantities are often linked by an equation in which neither is given directly in terms of the other: the coordinates of a point on a circle, the height and the foot of a sliding ladder, the depth and the volume of water in a tank. To find how one changes with the other, it looks necessary to solve the equation first. Often that is awkward, sometimes impossible with elementary formulas, and usually it is not needed. If two expressions are equal at every moment, their rates of change are equal too. So we differentiate the equation as it stands, treating the unknown quantity as a function we have not written down, and obtain a relation between the rates.

## Differentiating a relation

Suppose $y$ is a function of $x$, differentiable on an open interval, and that $x$ and $y(x)$ satisfy an equation for every $x$ in that interval. Both sides are then the same function of $x$, so their derivatives agree. Wherever $y$ appears, the chain rule from the [differentiation rules](./differentiation-rules.md) produces a factor $y'$, for example

$$
\frac{\dd}{\dd x}\,y^3=3y^2y',\qquad \frac{\dd}{\dd x}(xy)=y+xy' .
$$

The new equation is of first degree in $y'$, so solving it for $y'$ is easy even when solving the original one for $y$ is not.

**The circle.** From $x^2+y^2=25$ we get $2x+2y\,y'=0$, and where $y\neq0$

$$
y'=-\frac xy .
$$

At $(3,4)$ the slope is $-\frac34$. As a check, the upper half is $y=\sqrt{25-x^2}$, with derivative $-x/\sqrt{25-x^2}$, which at $x=3$ is $-\frac34$. The radius to $(3,4)$ has slope $\frac43$, and the product $-\frac34\cdot\frac43=-1$ confirms that tangent and radius are perpendicular. The formula also covers the lower half: at $(3,-4)$ it gives $+\frac34$.

## Worked example: a curve that is hard to solve

Consider the folium $x^3+y^3=6xy$. Differentiating,

$$
3x^2+3y^2y'=6y+6xy'\quad\Longrightarrow\quad(3y^2-6x)\,y'=6y-3x^2,
$$

so, where $y^2\neq2x$,

$$
y'=\frac{2y-x^2}{y^2-2x}.
$$

The point $(3,3)$ lies on the curve, since $27+27=54=6\cdot9$. There $y'=(6-9)/(9-6)=-1$. This agrees with symmetry: exchanging $x$ and $y$ leaves the equation unchanged, so the curve is symmetric about the line $y=x$. The reflection fixes $(3,3)$ and therefore maps the tangent there to itself, which leaves only the slopes $1$ and $-1$. The point $\bigl(\frac43,\frac83\bigr)$ is also on the curve, because both sides equal $\frac{64}{3}$, and there

$$
y'=\frac{\frac{16}{3}-\frac{16}{9}}{\frac{64}{9}-\frac{8}{3}}=\frac{32/9}{40/9}=\frac45 .
$$

![The folium $x^3+y^3=6xy$ with its tangents at $(3,3)$, slope $-1$, and at $(4/3,8/3)$, slope $4/5$. At the origin the curve crosses itself.](../../../figures/calculus/derivatives/folium-implicit-tangents.svg)

At the origin the formula reads $0/0$. The curve passes through that point twice, so near it the curve is not the graph of one function, and no single slope can be expected.

The method *assumes* that a differentiable function $y(x)$ exists. The equation $x^2+y^2=-1$ can be differentiated formally, again giving $y'=-x/y$, but no real point satisfies it and the result describes nothing. The [implicit function theorem](../multivariable-calculus/implicit-and-inverse-function-theorems.md) gives a sufficient condition for the function to exist; for a polynomial equation such as the folium, it is enough that the coefficient multiplying $y'$ is not zero at the point of the curve considered.

## The derivative of an inverse

**Theorem.** Let $f\colon I\to J$ be a strictly monotone function from an interval $I$ onto an interval $J$, with inverse $g\colon J\to I$. If $f$ is differentiable at $x_0$ and $f'(x_0)\neq0$, then $g$ is differentiable at $y_0=f(x_0)$ and

$$
g'(y_0)=\frac{1}{f'(x_0)}=\frac{1}{f'\bigl(g(y_0)\bigr)}.
$$

*Proof.* First, $g$ is [continuous](../limits-and-continuity/continuity.md) at $y_0$. Say $f$ is increasing (otherwise replace $f$ by $-f$), and let $\varepsilon>0$ be small. If $x_0\pm\varepsilon$ belong to $I$, then $f(x_0-\varepsilon)<y_0<f(x_0+\varepsilon)$, and every $y\in J$ between these two values has $|g(y)-x_0|<\varepsilon$, because $g$ is increasing too. If $x_0$ is an endpoint of $I$, one side is enough.

For $y\in J$, $y\neq y_0$, put $x=g(y)$. Then $x\neq x_0$, because $f(x)=y\neq y_0=f(x_0)$, and

$$
\frac{g(y)-g(y_0)}{y-y_0}=\frac{x-x_0}{f(x)-f(x_0)}=\left(\frac{f(x)-f(x_0)}{x-x_0}\right)^{-1}.
$$

As $y\to y_0$, continuity gives $x=g(y)\to g(y_0)=x_0$. The fraction in brackets tends to $f'(x_0)\neq0$, so its reciprocal tends to $1/f'(x_0)$. $\blacksquare$

Once differentiability is known, the formula itself is an implicit differentiation: from $f(g(y))=y$ we get $f'(g(y))\,g'(y)=1$.

**Arctangent.** Let $y=\arctan x$, so $\tan y=x$ with $-\pi/2<y<\pi/2$. From the [derivatives of elementary functions](./derivatives-of-elementary-functions.md), $(\tan y)'=1+\tan^2y$, which is never zero. Hence

$$
(\arctan x)'=\frac{1}{1+\tan^2y}=\frac{1}{1+x^2}.
$$

**Arcsine.** Let $y=\arcsin x$ with $-1<x<1$, so $\sin y=x$ and $-\pi/2<y<\pi/2$. There $\cos y>0$, hence $\cos y=\sqrt{1-x^2}$ and

$$
(\arcsin x)'=\frac{1}{\cos y}=\frac{1}{\sqrt{1-x^2}}.
$$

The hypothesis $f'(x_0)\neq0$ cannot be dropped. The function $f(x)=x^3$ is strictly increasing with $f'(0)=0$, and its inverse, the cube root, has difference quotient $y^{1/3}/y=1/y^{2/3}$ at $0$, which is unbounded: no derivative there.

## Related rates

When several quantities depend on time, differentiate the equation that links them with respect to time $t$. A reliable order is: name the variables, write a relation valid at *every* moment, differentiate, and insert the values of the chosen instant last.

**A sliding ladder.** A ladder $5\unit{m}$ long leans against a vertical wall. Its foot, at distance $x$ from the wall, is pulled away at $0.5$ metres per second. How fast does the top, at height $y$, descend when $x=3\unit{m}$? At every moment $x^2+y^2=25$ in square metres, so

$$
2x\,\frac{\dd x}{\dd t}+2y\,\frac{\dd y}{\dd t}=0,\qquad \frac{\dd y}{\dd t}=-\frac xy\,\frac{\dd x}{\dd t}.
$$

When $x=3$ the height is $y=4$, and $\dd y/\dd t=-\frac34\cdot0.5=-0.375$ metres per second. The minus sign says that the top moves down. One second later $x=3.5$ and $y=\sqrt{12.75}\approx3.571$, an average descent of about $0.429$ metres per second, slightly faster because the ratio $x/y$ has grown. As $y\to0$ the formula gives an unbounded speed. No real ladder does that; the assumption that the top stays on the wall while the foot keeps a constant speed must fail before then.

**A conical tank.** Water enters a cone with its vertex at the bottom at $2$ cubic metres per minute. The radius of the water surface is always half the depth $h$, so

$$
V=\frac{\pi}{3}\left(\frac h2\right)^2h=\frac{\pi h^3}{12},\qquad \frac{\dd V}{\dd t}=\frac{\pi h^2}{4}\,\frac{\dd h}{\dd t}.
$$

At depth $3\unit{m}$ the level rises at $\dfrac{4\cdot2}{9\pi}=\dfrac{8}{9\pi}\approx0.283$ metres per minute. The factor $\pi h^2/4$ is the area of the water surface, as one would expect: rate of volume equals area times rate of rise.

## Common mistakes

- **Forgetting the factor $y'$.** The derivative of $y^2$ with respect to $x$ is $2y\,y'$, not $2y$.
- **Inserting numbers too early.** Setting $x=3$ and $y=4$ in the ladder equation before differentiating leaves $25=25$, and the rates disappear.
- **Using a point off the curve.** The formula for $y'$ returns a number at $(1,1)$ for the folium, but $1+1\neq6$, so that number is not the slope of the curve there.
- **Losing signs.** A quantity that decreases has a negative rate; put the sign in when the data are written down.

## Where it leads

The derivatives of the [inverse trigonometric functions](../functions-and-numbers/inverse-trigonometric-functions.md) reappear in the [integration of rational functions](../integrals/integration-of-rational-functions.md), where the arctangent is one of the basic answers. With several variables, differentiating a constraint becomes a statement about gradients, the starting point of [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md).
