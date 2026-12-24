---
id: calculus/multivariable-calculus/partial-derivatives
title: "Partial derivatives"
summary: "Rates of change with the other variables held fixed, and when mixed derivatives can be taken in either order."
prerequisites: [calculus/multivariable-calculus/functions-of-several-variables, calculus/derivatives/differentiation-rules]
tags: [multivariable-calculus, derivatives, mixed-derivatives]
aliases: [derivate parziali, teorema di Schwarz, derivate miste]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-several-vars-ders.tex: definition of partial derivative, partials without continuity (exercise), equality of mixed partials for C^2 functions."
---

If a quantity depends on several others, the simplest question we can ask is what happens when just one of them changes. Freeze all the variables except one: what remains is an ordinary function of one variable, and its derivative is a partial derivative. No new rule of calculation is needed. What is new is the information that these derivatives do not contain, since they look along the axes and nowhere else, and the fact that when we differentiate twice we can ask whether the order matters.

## Definition

Let $U$ be an open subset of $\mathbb{R}^2$, $f:U\to\mathbb{R}$ a [function of two variables](functions-of-several-variables.md) and $(a,b)$ a point of $U$. The partial derivatives of $f$ at $(a,b)$ are the limits, when they exist and are finite,

$$
\frac{\partial f}{\partial x}(a,b)=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}{h},
\qquad
\frac{\partial f}{\partial y}(a,b)=\lim_{h\to0}\frac{f(a,b+h)-f(a,b)}{h}.
$$

Since $U$ is open, the points $(a+h,b)$ and $(a,b+h)$ belong to $U$ for small $h$. We also write $f_x$ and $f_y$. With $n$ variables there are $n$ partial derivatives, and in $\partial f/\partial x_j$ just the variable $x_j$ moves.

By definition $f_x(a,b)$ is the ordinary derivative at $x=a$ of the function $x\mapsto f(x,b)$. So the [differentiation rules](../derivatives/differentiation-rules.md) for sums, products, quotients and compositions apply directly, with the other variables treated as constants. Geometrically, cut the graph with the vertical plane $y=b$: the cut is a curve, and $f_x(a,b)$ is the slope of its tangent. The plane $x=a$ gives $f_y(a,b)$ in the same way.

## A worked example

Let $f(x,y)=x^3y^2-4xy+y$, and take the point $(2,1)$, where $f=8-8+1=1$. With $y$ constant and then with $x$ constant,

$$
f_x=3x^2y^2-4y,\qquad f_y=2x^3y-4x+1,
$$

so that $f_x(2,1)=12-4=8$ and $f_y(2,1)=16-8+1=9$. We can check with small steps: $f(2.01,1)=1.080601$ gives the quotient $8.0601$, and $f(2,1.01)=1.0908$ gives $9.08$, both close to the exact values.

These numbers have a concrete reading. Starting from $(2,1)$, a small step of $x$ alone changes $f$ by about eight times the step, and a small step of $y$ alone by about nine times the step. The derivatives are again functions of both variables: the slope along $x$ changes if we move along $y$, and the reverse. For instance, at $(2,0)$ we have $f_x=0$, while at $(2,1)$ we have $f_x=8$.

![The two slices of $f(x,y)=x^3y^2-4xy+y$ through the point $(2,1)$, with their tangents of slope 8 and 9: these slopes are the partial derivatives.](../../../figures/calculus/multivariable-calculus/two-slices-and-tangents.svg)

Now differentiate again. The second derivatives are

$$
f_{xx}=6xy^2,\qquad f_{yy}=2x^3,\qquad (f_x)_y=6x^2y-4,\qquad (f_y)_x=6x^2y-4 .
$$

The two mixed derivatives, obtained in opposite orders, are the same function, with value $20$ at $(2,1)$. For polynomials this can be verified on each monomial. The next section shows that it is a general fact, under a hypothesis of continuity.

## Mixed derivatives in either order

**Theorem (Schwarz).** Let $U\subset\mathbb{R}^2$ be open and let $f:U\to\mathbb{R}$ have first derivatives $f_x,f_y$ and mixed derivatives $f_{xy}=(f_x)_y$, $f_{yx}=(f_y)_x$ at all points of $U$. If $f_{xy}$ and $f_{yx}$ are continuous at $(a,b)$, then $f_{xy}(a,b)=f_{yx}(a,b)$.

*Proof.* Take $s,t>0$ so small that the rectangle $[a,a+s]\times[b,b+t]$ lies in $U$, and combine the values of $f$ at its four corners:

$$
\Delta=f(a+s,b+t)-f(a+s,b)-f(a,b+t)+f(a,b).
$$

Set $\varphi(x)=f(x,b+t)-f(x,b)$. Then $\Delta=\varphi(a+s)-\varphi(a)$. The function $\varphi$ is differentiable on $[a,a+s]$, with $\varphi'(x)=f_x(x,b+t)-f_x(x,b)$, so by the [mean value theorem](../derivatives/mean-value-theorem.md) there is $\xi$ between $a$ and $a+s$ with

$$
\Delta=s\,\bigl[f_x(\xi,b+t)-f_x(\xi,b)\bigr].
$$

The function $y\mapsto f_x(\xi,y)$ is differentiable on $[b,b+t]$, with derivative $f_{xy}(\xi,y)$. Applying the mean value theorem again, there is $\eta$ between $b$ and $b+t$ with $\Delta=st\,f_{xy}(\xi,\eta)$.

Now group the same four terms the other way. With $\psi(y)=f(a+s,y)-f(a,y)$ we have $\Delta=\psi(b+t)-\psi(b)$, and the same two steps, with the roles of the variables exchanged, give a point $(\xi',\eta')$ of the rectangle with $\Delta=st\,f_{yx}(\xi',\eta')$. Dividing by $st$,

$$
f_{xy}(\xi,\eta)=f_{yx}(\xi',\eta').
$$

Let $s,t\to0^+$. Both points lie in the rectangle, so they tend to $(a,b)$, and by continuity the two sides tend to $f_{xy}(a,b)$ and $f_{yx}(a,b)$. $\blacksquare$

With more variables, the theorem applies to any two of them while the others stay fixed. If all the derivatives up to order $k$ are continuous, repeated exchanges show that any derivative of order up to $k$ depends on how many times we differentiate in each variable, not on the order.

The proof also gives a numerical recipe: $\Delta/(st)$ approximates the mixed derivative. In the example, at $(2,1)$ with $s=t=0.01$, we get about $20.24$, against the exact value $20$.

## When the order does matter

The continuity hypothesis cannot simply be removed. Let

$$
f(x,y)=xy\,\frac{x^2-y^2}{x^2+y^2}\quad\text{for }(x,y)\neq(0,0),\qquad f(0,0)=0 .
$$

For $y\neq0$ we have $f(0,y)=0$, and

$$
f_x(0,y)=\lim_{h\to0}\frac{f(h,y)}{h}=\lim_{h\to0}y\,\frac{h^2-y^2}{h^2+y^2}=-y .
$$

This holds for $y=0$ too, because $f(h,0)=0$. In the same way $f_y(x,0)=\lim_{h\to0}x\,\dfrac{x^2-h^2}{x^2+h^2}=x$ for $x\neq0$, and $f_y(0,0)=0$. Differentiating these two functions at the origin gives

$$
f_{xy}(0,0)=-1,\qquad f_{yx}(0,0)=+1 .
$$

Both mixed derivatives exist and they are different. By the theorem, they cannot both be continuous at the origin. Away from the origin $f$ is a quotient of polynomials, all its derivatives are continuous, and the two orders agree.

## What partial derivatives do not say

The function equal to $xy/(x^2+y^2)$ away from the origin and to $0$ at the origin vanishes on both axes, so both its partial derivatives at the origin are $0$. But it takes the value $1/2$ on the line $y=x$, so it is not even continuous there. The existence of partial derivatives at a point is therefore weaker than differentiability in one variable, which implies continuity.

A bound on them near the point is enough to recover continuity. Suppose that $|f_x|\le M$ and $|f_y|\le M$ in a disc centred at $(a,b)$. For $(a+h,b+k)$ in the disc, the point $(a+h,b)$ is also in the disc, and

$$
f(a+h,b+k)-f(a,b)=\bigl[f(a+h,b+k)-f(a+h,b)\bigr]+\bigl[f(a+h,b)-f(a,b)\bigr].
$$

By the mean value theorem in each bracket, the absolute value is at most $M|k|+M|h|$, which tends to $0$ with $h$ and $k$.

## Common mistakes and where it leads

- *Forgetting what is held fixed.* If $x=r\cos\theta$, then $\partial x/\partial r=\cos\theta$ at fixed $\theta$. But from $r^2=x^2+y^2$ we get $\partial r/\partial x=x/r=\cos\theta$ at fixed $y$. The two are not reciprocals, because different variables are held fixed.
- *Reading $\partial f/\partial x$ as a fraction.* The previous point shows how this fails.
- *Assuming that partial derivatives control all directions.* This is true with extra hypotheses, discussed in [total derivative and Jacobian matrix](total-derivative-and-jacobian.md).

Collected in a vector, the first derivatives form the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md). The second derivatives form a matrix, symmetric by Schwarz's theorem when they are continuous, which decides the nature of the [critical points](extrema-of-functions-of-several-variables.md). Equations between partial derivatives describe waves, heat and many other phenomena.
