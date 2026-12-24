---
id: differential-equations/ordinary-differential-equations/wronskian
title: Wronskian
summary: A determinant that tests linear independence of solutions of a linear ODE and enters reduction of order.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes]
tags: [ode, linear-independence, reduction-of-order]
aliases: [wronskiano]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Wronskian is a determinant built from solutions of a linear ODE and their derivatives. It tells whether a set of solutions is linearly independent, and it can be computed, up to a constant factor, from the equation alone, without knowing the solutions. It is used throughout the theory of [second-order linear ODEs](second-order-linear-odes.md).

## Definition

For two differentiable functions $y_1(x)$ and $y_2(x)$ the Wronskian is

$$
W(y_1,y_2)(x)=\begin{vmatrix}y_1&y_2\\y_1'&y_2'\end{vmatrix}=y_1y_2'-y_2y_1'
$$

For $n$ functions it is the $n\times n$ determinant whose rows are the functions and their derivatives up to order $n-1$. If $y_1,y_2$ have dimensions $[Y]$ and $x$ has $[X]$, then $W$ has dimensions $[Y]^2[X]^{-1}$.

## Independence of solutions

Let $y_1,y_2$ solve $y''+p(x)y'+q(x)y=0$ on an interval where $p,q$ are continuous. Then either $W\equiv0$ (the solutions are linearly dependent) or $W\neq0$ at every point (they are independent and form a basis of the solution space). In contrast, for arbitrary functions $W\equiv0$ does not imply dependence; the dichotomy relies on both being solutions of the same ODE.

## Abel's identity

Differentiating $W$ and substituting $y_i''=-py_i'-qy_i$ gives $W'=-p\,W$, hence

$$
W(x)=W(x_0)\exp\!\left(-\int_{x_0}^xp(t)\,\dd t\right)
$$

So $W$ is determined, up to a constant, by $p$ alone. If $p=0$ the Wronskian is constant, as for the oscillator equation $y''+\omega^2y=0$.

## Reduction of order

If one solution $y_1$ is known, a second one follows from Abel's identity. Since $W=y_1^2\,(y_2/y_1)'$, we get

$$
y_2(x)=y_1(x)\int\frac{W(x)}{y_1(x)^2}\,\dd x=y_1(x)\int\frac{\exp(-\int p\,\dd x)}{y_1(x)^2}\,\dd x
$$

**Example 1.** For $y_1=\cos\omega x$ and $y_2=\sin\omega x$, $W=\cos\omega x\cdot\omega\cos\omega x+\sin\omega x\cdot\omega\sin\omega x=\omega$. It is non-zero (and constant, as expected since $p=0$), so the two are independent.

**Example 2.** The equation $x^2y''-2xy'+2y=0$ for $x>0$ has the solution $y_1=x$ (check: $0-2x+2x=0$). In standard form $p=-2/x$, so $W=C\exp(\int2/x\,\dd x)=Cx^2$. Taking $C=1$, $y_2=x\int x^2/x^2\,\dd x=x\cdot x=x^2$. Check: $x^2\cdot2-2x\cdot2x+2x^2=0$. The Wronskian of $x$ and $x^2$ is $x\cdot2x-x^2\cdot1=x^2$, as predicted.

**Counter-example.** The functions $y_1=x^2$ and $y_2=x|x|$ have $W\equiv0$ but are not proportional; they cannot be solutions of one such linear ODE with continuous coefficients near $x=0$.
