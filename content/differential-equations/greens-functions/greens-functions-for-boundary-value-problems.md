---
id: differential-equations/greens-functions/greens-functions-for-boundary-value-problems
title: "Green's functions for boundary value problems"
summary: "Constructing the Green's function that satisfies given boundary conditions and solves inhomogeneous problems."
prerequisites: [differential-equations/greens-functions/greens-functions-for-differential-operators, differential-equations/partial-differential-equations/boundary-and-initial-conditions]
tags: [green-functions, boundary-value-problems, ode]
aliases: [funzioni di Green per problemi al contorno]
references:
  - title: "Green's function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Green%27s_function"
    license: "CC-BY-SA-4.0"
    note: "Conditions on the Sturm–Liouville Green's function (continuity, slope jump, homogeneous equation away from the source) and role of the kernel of L."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Press a fingertip on a guitar string and it takes the shape of a V: two straight pieces, each tied to one end of the string, meeting at the finger. Any other load, such as the weight of the string itself, is a row of small presses, so its shape is a sum of many small Vs. This is the picture of a **Green's function for a boundary value problem**: the response to a point source, built from two solutions that each respect one end, joined at the source. The boundary conditions are built into it once, and after that every load is handled by an integral. This page gives the recipe for second-order equations on an interval, applies it to a string, and explains when no such function exists.

## The problem

On the interval $a<x<b$, consider

$$
Lu=u''+p(x)\,u'+q(x)\,u=f(x),
$$

where $u$ is the unknown, $f$ the given source, $p$ and $q$ given continuous functions, and primes denote $\dd/\dd x$. At each end one homogeneous condition is imposed, for example $u(a)=0$ and $u(b)=0$. The [Green's function](greens-functions-for-differential-operators.md) $G(x,x')$ is the response at $x$ to a unit source at $x'$:

$$
L_xG(x,x')=\delta(x-x'),\qquad G\text{ satisfies both end conditions in }x .
$$

The solution is then $u(x)=\int_a^bG(x,x')\,f(x')\,\dd x'$. It satisfies the end conditions automatically, because $G$ does for every $x'$. If $x$ is a length, $G$ is also a length, since $u''=f$ makes $[u]=[f][L]^2$.

## The construction

Away from $x'$ the source is zero, so $G$ solves the homogeneous equation on each side.

1. Let $u_1$ solve $Lu_1=0$ with the condition at $a$. For $x<x'$, $G=A\,u_1(x)$.
2. Let $u_2$ solve $Lu_2=0$ with the condition at $b$. For $x>x'$, $G=B\,u_2(x)$.
3. At $x'$, $G$ is continuous: $A\,u_1(x')=B\,u_2(x')$.
4. At $x'$, the slope jumps by $1$: $B\,u_2'(x')-A\,u_1'(x')=1$.

Step 4 comes from integrating $G''+pG'+qG=\delta$ over a tiny interval around $x'$. The terms $pG'$ and $qG$ stay finite and contribute nothing in the limit; $G''$ integrates to the change of slope; the delta gives $1$.

Step 3 is satisfied by $A=c\,u_2(x')$ and $B=c\,u_1(x')$. Step 4 then reads $c\,(u_1u_2'-u_1'u_2)=1$. The bracket is the [Wronskian](../ordinary-differential-equations/wronskian.md) $W$ of the two solutions, evaluated at $x'$. Hence

$$
G(x,x')=\frac{u_1(x_<)\,u_2(x_>)}{W(x')},\qquad x_<=\min(x,x'),\quad x_>=\max(x,x').
$$

The constants multiplying $u_1$ and $u_2$ cancel between the numerator and $W$, so any normalization will do. The formula requires $W\ne0$, which means that $u_1$ and $u_2$ are not proportional.

## The loaded string

A string of length $\ell$ is stretched with tension $\mathcal T$, in $\mathrm N$. A downward force per unit length $f(x)$, in $\mathrm{N/m}$, produces a small downward deflection $u(x)$ obeying $\mathcal T\,u''=-f$, with $u(0)=u(\ell)=0$.

For the operator $\dd^2/\dd x^2$ the homogeneous solutions are straight lines: $u_1=x$ vanishes at $0$ and $u_2=x-\ell$ vanishes at $\ell$. Their Wronskian is $x\cdot1-1\cdot(x-\ell)=\ell$, so

$$
G(x,x')=-\frac{x_<\,(\ell-x_>)}{\ell}.
$$

Check the jump: the slope is $-(\ell-x')/\ell$ on the left and $x'/\ell$ on the right, and the difference is $1$. The deflection is

$$
u(x)=-\frac1{\mathcal T}\int_0^\ell G(x,x')\,f(x')\,\dd x' .
$$

**Numbers.** Take $\ell=1.2\unit{m}$, $\mathcal T=80\unit{N}$ and a force $F=6\unit{N}$ at $x'=0.3\unit{m}$. Under the load,

$$
u(0.3)=\frac{F}{\mathcal T}\cdot\frac{0.3\times0.9}{1.2}\unit{m}=\frac{6}{80}\times0.225\unit{m}=16.9\unit{mm}.
$$

**Force check.** The slopes of the two pieces are $0.05625$ and $-0.01875$. The vertical pulls of the tension are $80\times0.05625=4.5\unit{N}$ on the short side and $80\times0.01875=1.5\unit{N}$ on the long side. They add up to the $6\unit{N}$ of the load: the jump condition is the balance of forces at the point of contact.

**Uniform load.** Spread the same $6\unit{N}$ evenly, $f=5\unit{N/m}$. Splitting the integral at $x'=x$,

$$
u(x)=\frac{f}{\mathcal T\ell}\left[(\ell-x)\int_0^xx'\,\dd x'+x\int_x^\ell(\ell-x')\,\dd x'\right]=\frac{f}{2\mathcal T}\,x(\ell-x).
$$

This is a parabola with $u''=-f/\mathcal T$ and zeros at both ends, as required. Its deepest point is $f\ell^2/(8\mathcal T)=11.25\unit{mm}$.

![Left: a string of length 1.2 m under a load of 6 N at 0.3 m. The solid shape consists of two straight solutions, one fitting the left end and one the right end, joined under the load; their continuations are dashed. Right: a load at 0.3 m (solid) deflects the point 0.6 m by 11.25 mm, exactly as much as the same load at 0.6 m (dashed) deflects the point 0.3 m.](../../../figures/differential-equations/greens-functions/loaded-string-greens-function.svg)

## Reciprocity

In the right panel of the figure, loading one point and looking at another gives the same number as the reverse. For the string this is visible in the formula, which does not change when $x$ and $x'$ are exchanged. The general reason is self-adjointness. Suppose $\int(u\,Lv-v\,Lu)\,\dd x=0$ for all functions meeting the end conditions, as in [Sturm–Liouville problems](../ordinary-differential-equations/sturm-liouville-problems.md). Insert $u=G(x,x_1)$ and $v=G(x,x_2)$, both real:

$$
\int_a^b\left[G(x,x_1)\,\delta(x-x_2)-G(x,x_2)\,\delta(x-x_1)\right]\dd x=G(x_2,x_1)-G(x_1,x_2)=0 .
$$

If $p\ne0$, the operator $L$ as written is not self-adjoint and $G$ is not symmetric. Multiplying the equation by $P=\exp\int p\,\dd x$ gives the self-adjoint form $(Pu')'+Pqu=Pf$, whose Green's function $G(x,x')/P(x')$ is symmetric.

## Boundary values that are not zero

If the ends are held at $u(a)=\alpha$ and $u(b)=\beta$, write $u=v+w$. Here $w$ solves $Lw=0$ with the given end values, and $v$ solves $Lv=f$ with zero ones. For the string with ends displaced by $\alpha$ and $\beta$,

$$
u(x)=\alpha\left(1-\frac x\ell\right)+\beta\,\frac x\ell-\frac1{\mathcal T}\int_0^\ell G(x,x')\,f(x')\,\dd x' .
$$

The same function $G$ serves for all end values. In more dimensions $w$ becomes a surface integral, derived in [Green's functions in electrostatics](../../electromagnetism/boundary-value-problems/greens-functions-in-electrostatics.md).

## When no Green's function exists

Consider $u''+k^2u=f$ on $[0,\ell]$ with zero ends, the shape of a string driven at a fixed frequency. Here $u_1=\sin kx$, $u_2=\sin k(x-\ell)$ and $W=k\sin k\ell$, so

$$
G(x,x')=\frac{\sin kx_<\,\sin k(x_>-\ell)}{k\sin k\ell}.
$$

As $k\to0$ this returns the static result. When $k\ell=n\pi$ the denominator vanishes: the driving frequency matches a normal mode, and $u_1$ and $u_2$ are the same function up to a factor. In general, $G$ exists exactly when the homogeneous problem has only the solution $u=0$.

If a nonzero $u_0$ satisfies $Lu_0=0$ and both end conditions, with $L$ self-adjoint, then $\int u_0f\,\dd x=\int u_0\,Lu\,\dd x=\int u\,Lu_0\,\dd x=0$. A solution therefore requires $f$ to be orthogonal to $u_0$, and then it is not unique. For $u''=f$ with $u'=0$ at both ends, $u_0=1$ and the condition is $\int f\,\dd x=0$: an insulated rod has a steady temperature only if heating and cooling balance. In that case one uses a *modified* Green's function, with $G''=\delta(x-x')-1/\ell$, where the unit source is compensated by a uniform sink.

## Common mistakes

- **Applying one end condition to the wrong side.** $u_1$, which fits the left end, is used to the *left* of the source.
- **Forgetting the leading coefficient.** For $a_2(x)\,u''+\dots=f$ the slope jumps by $1/a_2(x')$. Divide the equation by $a_2$ first, including $f$.
- **Evaluating $W$ at $x$.** It belongs at the source point $x'$, which matters when $p\ne0$.
- **Expecting symmetry always.** It needs a self-adjoint operator with matching end conditions. In an initial value problem, with both conditions at one end, $G$ is zero before the source and is not symmetric.

## Connections

The construction extends [Green's functions for differential operators](greens-functions-for-differential-operators.md) to a finite interval, using the conditions classified in [boundary and initial conditions](../partial-differential-equations/boundary-and-initial-conditions.md). In two and three dimensions there is no such general recipe, but simple shapes yield to the [method of images](method-of-images.md). Moving part of $Lu$ to the right-hand side before applying $G$ turns a differential equation into a [Fredholm integral equation](../../analysis/integral-equations/fredholm-equations.md) that already contains the boundary conditions.
