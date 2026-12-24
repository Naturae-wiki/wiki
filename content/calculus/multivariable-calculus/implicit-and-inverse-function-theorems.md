---
id: calculus/multivariable-calculus/implicit-and-inverse-function-theorems
title: "Implicit and inverse function theorems"
summary: "When an equation can be solved locally for some of its variables, and when a map can be inverted near a point."
prerequisites: [calculus/multivariable-calculus/total-derivative-and-jacobian, algebra/linear-algebra/determinants]
tags: [implicit-function, inverse-function, jacobian]
aliases: [teorema della funzione implicita, teorema del Dini, teorema della funzione inversa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Volume II, file ch-several-vars-ders.tex: statements of the inverse and implicit function theorems and the derivative formulas."
---
An equation in two unknowns usually describes a curve, and a small piece of that curve usually looks like the graph of a function, even when no formula for the function can be found. The implicit function theorem says when this is guaranteed: it is enough that the linear approximation of the equation can be solved. The inverse function theorem says the same about maps. If the best linear approximation of a map at a point is invertible, then the map itself is invertible near that point.

Both results turn a hard nonlinear question into a question of linear algebra, answered by one [determinant](../../algebra/linear-algebra/determinants.md). The price is the word *local*: they speak about some neighbourhood of a point, and by themselves do not say how large it is.

## The two statements

"Of class $C^1$" means that all partial derivatives exist and are continuous. The matrix of partial derivatives is the [Jacobian matrix](total-derivative-and-jacobian.md).

**Inverse function theorem.** Let $U\subset\mathbb R^n$ be open, $f:U\to\mathbb R^n$ of class $C^1$, and $p\in U$ a point with $\det f'(p)\ne 0$. Then there are open sets $V\ni p$, $V\subset U$, and $W\ni f(p)$ such that $f$ maps $V$ one-to-one onto $W$. The inverse $g:W\to V$ is of class $C^1$, and

$$
g'(f(x)) = \big(f'(x)\big)^{-1}\qquad\text{for every } x\in V.
$$

**Implicit function theorem.** Let $U\subset\mathbb R^{n+m}$ be open and write its points as $(x,y)$ with $x\in\mathbb R^n$, $y\in\mathbb R^m$. Let $F:U\to\mathbb R^m$ be of class $C^1$ with $F(a,b)=0$, and suppose that the square matrix $F_y(a,b)$, of the derivatives of $F$ with respect to the $m$ variables $y$, is invertible. Then there are open sets $W\ni a$ and $W'\ni b$, with $W\times W'\subset U$, such that for each $x\in W$ the equation $F(x,y)=0$ has exactly one solution $y=g(x)$ in $W'$. The function $g$ is of class $C^1$, $g(a)=b$, and

$$
g'(a) = -\,F_y(a,b)^{-1}\,F_x(a,b).
$$

There are as many equations as unknowns to solve for: $m$ equations determine $m$ of the variables in terms of the others. The formula for $g'$ need not be memorised. Differentiate $F(x,g(x))=0$ with the chain rule to get $F_x+F_y\,g'=0$, and solve.

## Proof for one equation in two unknowns

Take $n=m=1$. Let $F$ be $C^1$ near $(a,b)$, with $F(a,b)=0$ and $F_y(a,b)\neq0$. Replacing $F$ by $-F$ if necessary, assume $F_y(a,b)>0$.

*A good rectangle.* By continuity of the partial derivatives there are $r,s>0$ and constants $c>0$, $M$ such that $F_y\ge c$ and $|F_x|\le M$ on the closed rectangle $|x-a|\le r$, $|y-b|\le s$.

*Existence and uniqueness.* The function $y\mapsto F(a,y)$ is strictly increasing on $[b-s,b+s]$ and vanishes at $b$. So $F(a,b-s)<0<F(a,b+s)$. By continuity in $x$ there is $\delta\in(0,r]$ such that $F(x,b-s)<0<F(x,b+s)$ whenever $|x-a|<\delta$. For each such $x$ the [intermediate value theorem](../limits-and-continuity/intermediate-and-extreme-value-theorems.md) gives a zero of $F(x,\cdot)$ between $b-s$ and $b+s$. It is unique, because $F(x,\cdot)$ is strictly increasing there. Call it $g(x)$.

*Differentiability.* Take $x$ and $x+h$ in the interval, with $h\ne0$, and put $k=g(x+h)-g(x)$. The function $\varphi(t)=F(x+th,\,g(x)+tk)$ satisfies $\varphi(0)=\varphi(1)=0$, so by Rolle's theorem (a case of the [mean value theorem](../derivatives/mean-value-theorem.md)) there is $\theta\in(0,1)$ with $\varphi'(\theta)=0$. That is,

$$
F_x(P)\,h+F_y(P)\,k=0,\qquad P=(x+\theta h,\;g(x)+\theta k),
$$

where $P$ lies in the rectangle, since a rectangle contains the segment between any two of its points. Hence $|k|\le (M/c)\,|h|$. So $k\to0$ as $h\to0$, which means that $g$ is continuous, and therefore $P\to(x,g(x))$. Dividing by $h$ and letting $h\to0$,

$$
g'(x)=-\frac{F_x(x,g(x))}{F_y(x,g(x))}.
$$

The right-hand side is continuous in $x$, so $g$ is $C^1$. $\blacksquare$

## How the two theorems imply each other

The general inverse function theorem is not proved here. The usual proof solves $f(x)=y$ by a fixed-point iteration, showing that a suitable map is a contraction. Once it is known, the implicit theorem follows in a few lines. Define

$$
\Phi(x,y)=(x,\,F(x,y)),\qquad
\Phi'(a,b)=\begin{pmatrix} I & 0\\ F_x & F_y\end{pmatrix},\qquad
\det\Phi'(a,b)=\det F_y(a,b)\ne0 .
$$

So $\Phi$ has a local $C^1$ inverse, which must leave the first block of variables unchanged: $\Phi^{-1}(x,z)=(x,H(x,z))$. Near $(a,b)$ the equation $F(x,y)=0$ says $\Phi(x,y)=(x,0)$, which is the same as $y=H(x,0)$. Thus $g(x)=H(x,0)$.

Conversely, applying the implicit theorem to $F(y,x)=f(x)-y$ and solving for $x$ gives the local inverse of $f$. The formula for its derivative comes from the chain rule applied to $g(f(x))=x$, which gives $g'(f(x))\,f'(x)=I$.

## Worked examples

**A curve with a loop.** Let $F(x,y)=x^3+y^3-3xy$. Then $F_x=3x^2-3y$ and $F_y=3y^2-3x$. At $(\tfrac32,\tfrac32)$ we have $F=\tfrac{27}{4}-\tfrac{27}{4}=0$ and $F_x=F_y=\tfrac94$. So $y$ is a function of $x$ nearby, with slope $-1$. A numerical check: solving the cubic at $x=1.51$ gives $y\approx1.48944$, and the tangent line predicts $1.49$.

![The curve $x^3+y^3=3xy$. At A it is locally a graph over $x$. At B the tangent is vertical and $F_y=0$; at the origin both partial derivatives vanish and two branches cross.](../../../figures/calculus/multivariable-calculus/folium-implicit-function.svg)

The hypothesis fails where $F_y=0$, that is $x=y^2$. Substituting gives $y^6=2y^3$, so $y=0$ or $y=\sqrt[3]{2}$. At $B=(\sqrt[3]4,\sqrt[3]2)\approx(1.587,1.260)$ the curve turns back: there are two values of $y$ just to the left and none nearby to the right. There $F_x\neq0$, so one can still solve for $x$ in terms of $y$. At the origin both derivatives vanish, and no piece of the curve around the origin is a graph in either direction.

This example also shows what the theorem adds. The cubic can be solved for $y$ by a formula, but the formula is clumsy and does not say at a glance which root to follow. The theorem picks out one branch near the chosen point, guarantees that it is smooth, and gives its slope from two partial derivatives.

**Locally but not globally invertible.** Let $f(x,y)=(x^2-y^2,\,2xy)$. Its Jacobian determinant is $4x^2+4y^2$, nonzero away from the origin. So $f$ is invertible near every point other than the origin. Yet $f(-x,-y)=f(x,y)$, so it is not one-to-one on the plane without the origin. At $(1,2)$, where $f=(-3,4)$,

$$
f'(1,2)=\begin{pmatrix}2&-4\\4&2\end{pmatrix},\qquad
g'(-3,4)=\frac1{20}\begin{pmatrix}2&4\\-4&2\end{pmatrix}.
$$

## Common mistakes and where it leads

- **Reading the condition as necessary.** The equation $y^3-x^3=0$ has $F_y=0$ at the origin, but it is solved by $y=x$. A zero determinant only means that the theorem is silent.
- **Forgetting continuity of the derivative.** Let $f(x)=x+2x^2\sin(1/x)$ and $f(0)=0$. Then $f'(0)=1$, but for $x\neq 0$ we have $f'(x)=1+4x\sin(1/x)-2\cos(1/x)$, which equals $-1$ at $x=1/(2\pi k)$ and $3$ at $x=1/((2k+1)\pi)$. So $f$ is not monotonic, hence not invertible, in any neighbourhood of $0$.
- **Solving for the wrong variables.** The block that must be invertible is the one of the variables you want to express.

The one-variable computation is the subject of [implicit differentiation](../derivatives/implicit-differentiation-and-related-rates.md). The theorems justify Lagrange multipliers for constrained extrema, show that level sets of regular equations are [manifolds](../../geometry/differential-geometry/manifolds.md), and lie behind the [change of variables in multiple integrals](change-of-variables-in-multiple-integrals.md).
