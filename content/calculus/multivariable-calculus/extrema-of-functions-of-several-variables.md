---
id: calculus/multivariable-calculus/extrema-of-functions-of-several-variables
title: "Extrema of functions of several variables"
summary: "Critical points classified by the Hessian matrix as minima, maxima or saddles."
prerequisites: [calculus/multivariable-calculus/partial-derivatives, algebra/linear-algebra/quadratic-forms, calculus/derivatives/taylors-theorem]
tags: [multivariable-calculus, hessian, critical-points, optimisation]
aliases: [massimi e minimi in più variabili, matrice hessiana, punti di sella]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "David Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 7.2 (section7-2.xml): the Hessian, its eigenvalues and the second derivative test for critical points."
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-several-vars-ders.tex, exercises: relative extrema are critical points; Peano surface; second derivative test in two variables."
---

On a smooth landscape the summits and the bottoms of the valleys have something in common: the ground there is level. But a mountain pass is level too, and it is neither a summit nor a bottom. So the search for maxima and minima has two steps. First we find the points where all the first derivatives vanish. Then we look at the second derivatives, which tell us whether the surface near the point is shaped like a bowl, a dome or a saddle.

## Extrema and critical points

Let $U\subset\mathbb{R}^n$ be open, $f:U\to\mathbb{R}$ and $a\in U$. The point $a$ is a **local minimum** if $f(x)\ge f(a)$ for all $x\in U$ in some ball around $a$, and a strict one if $f(x)>f(a)$ for those $x\neq a$. Reversing the inequalities gives a local maximum. If all the [partial derivatives](partial-derivatives.md) of $f$ at $a$ exist and are zero, $a$ is a **critical point**.

**Theorem.** If $a$ is a local extremum and the partial derivatives of $f$ at $a$ exist, then $a$ is a critical point.

*Proof.* Let $e_j$ be the $j$-th vector of the standard basis. The function $t\mapsto f(a+te_j)$ of one variable is defined for small $|t|$ and has a local extremum at $t=0$, so its derivative there is zero by the one-variable result. That derivative is $\partial f/\partial x_j(a)$. $\blacksquare$

The converse is false. The function $x^2-y^2$ has a critical point at the origin, with a minimum along the $x$ axis and a maximum along the $y$ axis. A critical point that has, in every ball around it, both points with $f>f(a)$ and points with $f<f(a)$ is called a **saddle**.

## Second-order approximation

Suppose now that $f$ has continuous second derivatives in $U$, that is, $f$ is of class $C^2$. The **Hessian matrix** is

$$
H(x)=\left(\frac{\partial^2f}{\partial x_i\,\partial x_j}(x)\right)_{i,j=1,\dots,n},
$$

symmetric because the mixed derivatives of a $C^2$ function do not depend on the order. Fix a ball around $a$ contained in $U$ and a vector $h\neq0$ with $a+h$ in the ball, and set $\varphi(t)=f(a+th)$ for $0\le t\le1$. By the chain rule

$$
\varphi'(t)=\sum_i\frac{\partial f}{\partial x_i}(a+th)\,h_i,\qquad
\varphi''(t)=\sum_{i,j}\frac{\partial^2f}{\partial x_i\,\partial x_j}(a+th)\,h_ih_j=h^TH(a+th)\,h .
$$

[Taylor's theorem](../derivatives/taylors-theorem.md) with Lagrange remainder gives $\varphi(1)=\varphi(0)+\varphi'(0)+\tfrac12\varphi''(\theta)$ for some $\theta$ between $0$ and $1$. At a critical point $\varphi'(0)=0$, so

$$
f(a+h)-f(a)=\tfrac12\,h^TH(a+\theta h)\,h .
$$

Near $a$ the sign of $f(a+h)-f(a)$ is therefore governed by a [quadratic form](../../algebra/linear-algebra/quadratic-forms.md).

## The second derivative test

**Theorem.** Let $f$ be of class $C^2$ in the open set $U$, let $a$ be a critical point and let $H=H(a)$.

1. If all the eigenvalues of $H$ are positive, $a$ is a strict local minimum.
2. If all the eigenvalues are negative, $a$ is a strict local maximum.
3. If there are both positive and negative eigenvalues, $a$ is a saddle.

*Proof.* Let $\lambda$ be the smallest eigenvalue of $H$. Written in principal axes, the quadratic form satisfies $h^THh\ge\lambda|h|^2$ for every $h$. Next we compare $H(a+\theta h)$ with $H$. Let $E=H(a+\theta h)-H$, with entries $E_{ij}$. Since $|h_i|\le|h|$,

$$
|h^TEh|\le\sum_{i,j}|E_{ij}|\,|h_i|\,|h_j|\le\Bigl(\sum_{i,j}|E_{ij}|\Bigr)|h|^2 .
$$

The second derivatives are continuous at $a$, so for every $\varepsilon>0$ the last sum is less than $\varepsilon$ when $|h|$ is small enough.

In case 1 we have $\lambda>0$. Taking $\varepsilon=\lambda/2$, for small $h\neq0$

$$
f(a+h)-f(a)=\tfrac12h^THh+\tfrac12h^TEh\ \ge\ \tfrac12\Bigl(\lambda-\tfrac{\lambda}{2}\Bigr)|h|^2=\tfrac{\lambda}{4}|h|^2>0 .
$$

Case 2 follows by applying case 1 to $-f$, whose Hessian is $-H$. In case 3 let $v$ be a unit eigenvector with eigenvalue $\mu\neq0$. For $h=tv$ we have $h^THh=\mu t^2$, and with $\varepsilon=|\mu|/2$ the correction is at most half as large, so $f(a+tv)-f(a)$ has the sign of $\mu$ for small $t\neq0$. Choosing one positive and one negative eigenvalue gives points of both kinds arbitrarily close to $a$. $\blacksquare$

For two variables no eigenvalue needs to be computed. Their product is $\det H=f_{xx}f_{yy}-f_{xy}^2$. If $\det H<0$ the signs are opposite: saddle. If $\det H>0$ the signs are equal, and $f_{xx}f_{yy}>f_{xy}^2\ge0$, so $f_{xx}$ and $f_{yy}$ have the same sign as each other and as the sum of the eigenvalues, $f_{xx}+f_{yy}$. So $f_{xx}>0$ gives a minimum and $f_{xx}<0$ a maximum. If $\det H=0$ the test is silent.

## A worked example

Let $f(x,y)=x^3+y^3-3xy$. The critical points solve $3x^2-3y=0$ and $3y^2-3x=0$, that is $y=x^2$ and $x=y^2$. Substituting, $x=x^4$, so $x=0$ or $x=1$: the points are $(0,0)$ and $(1,1)$. The Hessian is

$$
H(x,y)=\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}.
$$

- At $(0,0)$ we get $\det H=-9<0$: a saddle, with eigenvalues $3$ and $-3$.
- At $(1,1)$ we get $\det H=36-9=27>0$ and $f_{xx}=6>0$: a local minimum, with eigenvalues $3$ and $9$ and value $f(1,1)=-1$.

A check near the saddle: $f(0.1,0.1)=-0.028$ and $f(0.1,-0.1)=0.03$, one on each side of $f(0,0)=0$. Near the minimum, $f(1.1,1)=-0.969$ and $f(1.1,1.1)=-0.968$, both above $-1$.

![Level curves of $x^3+y^3-3xy$: closed curves around the local minimum $(1,1)$, and the zero level crossing itself at the saddle $(0,0)$.](../../../figures/calculus/multivariable-calculus/minimum-and-saddle-contours.svg)

The minimum is not global, since $f(-3,0)=-27$. On a closed and bounded set, instead, a continuous function does reach a largest and a smallest value, a fact we use here without proof. They are found by comparing interior critical points with the boundary. On the square $0\le x\le2$, $0\le y\le2$ the interior has the single critical point $(1,1)$, with value $-1$. On the side $y=0$ the function is $x^3$, from $0$ to $8$. On the side $x=2$ it is $8+y^3-6y$, equal to $8$ and $4$ at the ends, with a minimum $8-4\sqrt2\approx2.34$ at $y=\sqrt2$. The other two sides are the same by symmetry. So the minimum on the square is $-1$ at $(1,1)$ and the maximum is $8$, at $(2,0)$ and $(0,2)$, where the partial derivatives are not both zero.

## When the test is silent

If $H$ has a zero eigenvalue and the others do not have opposite signs, the second derivatives do not decide. At the origin $x^2+y^4$ and $x^2-y^4$ have the same Hessian, with eigenvalues $2$ and $0$. The first has a strict minimum; the second is negative on the $y$ axis and has a saddle.

Checking along straight lines does not settle the matter. Take $f(x,y)=(x-y^2)(2y^2-x)=-x^2+3xy^2-2y^4$. Along each line through the origin, $f$ has a local maximum at the origin: the leading term is a negative multiple of $t^2$, or of $t^4$ on the $y$ axis. But on the parabola $x=\tfrac32y^2$ we find $f=\tfrac12y^2\cdot\tfrac12y^2=\tfrac14y^4>0$, so the origin is a saddle.

## Common mistakes and where it leads

- *Looking at $f_{xx}$ and $f_{yy}$ alone.* For $x^2+y^2-3xy$ both are positive, but $\det H=4-9=-5$: a saddle.
- *Thinking that a unique critical point which is a local minimum must be the global one.* It is true for differentiable functions of one variable on an interval, but not in the plane. The function $x^2+y^2(1+x)^3$ has the origin as its only critical point, a strict local minimum, yet at $x=-3$ it equals $9-8y^2$, which is unbounded below.
- *Forgetting the boundary, or points where $f$ is not differentiable.* The function $\sqrt{x^2+y^2}$ has its minimum at the origin, where its partial derivatives do not exist.

When the variables are tied by an equation, the condition on the first derivatives changes: see [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md). When the critical points cannot be found by hand, one can move downhill step by step, as in [gradient descent](../../machine-learning/learning-foundations/gradient-descent.md). If the Hessian is positive semidefinite everywhere on a convex domain, the function is convex and every critical point is a global minimum, which is the starting point of *convex functions* in optimisation.
