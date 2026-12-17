---
id: analysis/variational-and-asymptotic-methods/calculus-of-variations
title: "Calculus of variations"
summary: "Finding functions that make an integral functional stationary."
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [variational-methods, functionals, optimisation]
aliases: [calcolo delle variazioni]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Ordinary calculus finds the numbers at which a function is stationary. The calculus of variations finds the functions at which a quantity defined by an integral is stationary. It is the mathematics behind the principle of least action, Fermat's principle in optics and the shape of soap films.

## Functionals

A functional $J[y]$ assigns a number to each function $y(x)$ in some class. The typical case is

$$
J[y]=\int_{x_1}^{x_2}F\big(x,\,y(x),\,y'(x)\big)\,\dd x ,
$$

where $F$ is a given function of three arguments and the prime is $\dd/\dd x$. The competing functions are required to take fixed values at the ends, $y(x_1)=y_1$ and $y(x_2)=y_2$. For example, the length of a curve joining two points is the functional with $F=\sqrt{1+y'^2}$.

## The first variation

Let $y$ be a candidate and let $\eta(x)$ be any smooth function with $\eta(x_1)=\eta(x_2)=0$. Consider the family $y_\varepsilon(x)=y(x)+\varepsilon\,\eta(x)$, with $\varepsilon$ a small number. Then $J[y_\varepsilon]$ is an ordinary function of $\varepsilon$, and $y$ makes $J$ stationary when

$$
\delta J\equiv\frac{\dd}{\dd\varepsilon}J[y+\varepsilon\eta]\Big|_{\varepsilon=0}=0\quad\text{for every admissible }\eta .
$$

Writing out the derivative gives $\delta J=\int\big(F_y\,\eta+F_{y'}\,\eta'\big)\,\dd x$, with $F_y=\partial F/\partial y$ and $F_{y'}=\partial F/\partial y'$. The requirement that this vanish for all $\eta$ is turned into a differential equation by the [Euler-Lagrange equation](euler-lagrange-equation.md). Stationary does not mean minimum: as for functions, one must check second variations or use extra arguments to decide.

## Worked example: a curve against a straight line

Compare two curves joining $(0,0)$ and $(1,1)$ in the plane, using $J[y]=\int_0^1\sqrt{1+y'^2}\,\dd x$.

- The line $y=x$ has $y'=1$, so $J=\sqrt2\approx1.4142$.
- The parabola $y=x^2$ has $y'=2x$ and $J=\int_0^1\sqrt{1+4x^2}\,\dd x=\tfrac12\sqrt5+\tfrac14\operatorname{arsinh}2\approx1.118+0.361=1.4789$.

The parabola is longer. If we deform the line by $y=x+\varepsilon\sin(\pi x)$, which keeps the end points, then $J(\varepsilon)$ is smallest at $\varepsilon=0$: the first-order term vanishes and $J=\sqrt2+O(\varepsilon^2)$. For small $\varepsilon$, $\delta J=0$ is exactly the statement that the straight line is stationary.

## Where it is used

In mechanics the functional is the action $S=\int L\,\dd t$ and the stationary curves are the actual motions. In optics, light follows paths that make the optical path length stationary. In field theory and elasticity the same method applies to functionals of fields in several variables. Variational formulations are also the basis of the Rayleigh-Ritz method for eigenvalues, where trial functions with free parameters make $J$ an ordinary function to optimise. Constraints on the competing functions are handled with [Lagrange multipliers](lagrange-multipliers.md).
