---
id: analysis/integral-equations/volterra-equations
title: "Volterra equations"
summary: "Integral equations with a variable upper limit, equivalent to initial value problems."
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [integral-equations, volterra, initial-value-problems]
aliases: [equazioni di Volterra]
references:
  - title: "Volterra integral equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Volterra_integral_equation"
    license: "CC-BY-SA-4.0"
    note: "First and second kind, reduction of the first to the second kind, Laplace transform for convolution kernels, applications."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A stretched rubber band remembers how it was pulled, and a bank balance contains the interest on all past balances. In both cases the present value of a quantity depends on its own history, and on nothing that lies in the future. A **Volterra equation** is the integral equation of such a process: the unknown function sits inside an integral that runs from a starting point up to *now*. This one-way structure makes it far better behaved than the [Fredholm equation](fredholm-equations.md), where everything depends on everything. A Volterra equation of the second kind can always be solved by moving forward step by step, just like a differential equation with initial conditions, and in many cases it *is* such an equation in another form.

## Definition

Let $f(x)$ be a given continuous function on $0\le x\le X$, and let the **kernel** $K(x,t)$ be continuous for $0\le t\le x\le X$. The Volterra equation of the **second kind** for the unknown $\varphi$ is

$$
\varphi(x)=f(x)+\lambda\int_0^xK(x,t)\,\varphi(t)\,\dd t ,
$$

where $\lambda$ is a constant. The equation of the **first kind** has the unknown only inside the integral:

$$
f(x)=\int_0^xK(x,t)\,\varphi(t)\,\dd t .
$$

The kernel $K(x,t)$ is the weight with which the value at the earlier point $t$ acts at $x$. In the second kind $\lambda K\,\dd t$ must be dimensionless. Setting $x=0$ makes the integral vanish, so $\varphi(0)=f(0)$: the initial condition is built in.

A Volterra equation is a Fredholm equation whose kernel is zero for $t>x$. In the language of matrices the kernel is triangular, and a triangular system is solved one row at a time.

![Left: the square of values of t and x. A Volterra kernel acts only in the shaded triangle where t is smaller than x, so the value at x uses only the past. Right: solution cos x (solid) of the worked example and partial sums of its Neumann series at orders 1, 3 and 6. Each follows the exact curve further before leaving it.](../../../figures/analysis/integral-equations/causal-domain-and-iterates.svg)

## Why a solution always exists

Substitute the equation into itself again and again, starting from $f$. This gives the Neumann series $\varphi=T_0+T_1+T_2+\cdots$, with

$$
T_0=f,\qquad T_n(x)=\lambda\int_0^xK(x,t)\,T_{n-1}(t)\,\dd t .
$$

Let $M$ be the maximum of $|K|$ and $B$ the maximum of $|f|$. We show by induction that

$$
|T_n(x)|\le B\,\frac{(|\lambda|Mx)^n}{n!}.
$$

For $n=0$ this is $|f|\le B$. If it holds for $n-1$, then

$$
|T_n(x)|\le|\lambda|M\int_0^xB\,\frac{(|\lambda|Mt)^{n-1}}{(n-1)!}\,\dd t=B\,\frac{(|\lambda|Mx)^n}{n!}.
$$

The factorial wins against any power, so the series converges for **every** $\lambda$, and its sum is bounded by $B\,e^{|\lambda|Mx}$. The factorial comes from the ordering $x>t_1>t_2>\dots>0$ of the points in the nested integrals: only one ordering in $n!$ is allowed. In a Fredholm equation all orderings count, there is no factorial, and convergence is limited to small $\lambda$.

The solution is also unique. The difference $d$ of two continuous solutions satisfies $d=\lambda\int_0^xK\,d\,\dd t$. Applying the same estimate $n$ times gives $|d|\le D\,(|\lambda|Mx)^n/n!$, with $D$ the maximum of $|d|$, for every $n$. Letting $n\to\infty$ gives $d=0$. So the homogeneous equation has no non-zero solutions, and there are no characteristic values.

## Equivalence with initial value problems

Take $y''=g(x)$ with $y(0)=y_0$ and $y'(0)=v_0$. Integrating twice gives $y=y_0+v_0x+\int_0^x\big(\int_0^sg(t)\,\dd t\big)\dd s$. The double integral covers the triangle $0<t<s<x$. Doing the $s$ integral first, from $t$ to $x$, produces a factor $x-t$:

$$
y(x)=y_0+v_0x+\int_0^x(x-t)\,g(t)\,\dd t .
$$

If the right-hand side of the differential equation contains the unknown, $g=-q(x)\,y$, this becomes a Volterra equation of the second kind,

$$
y(x)=y_0+v_0x-\int_0^x(x-t)\,q(t)\,y(t)\,\dd t ,
$$

and both initial conditions are already inside it. To go back, differentiate with the Leibniz rule

$$
\frac{\dd}{\dd x}\int_0^xH(x,t)\,\dd t=H(x,x)+\int_0^x\frac{\partial H}{\partial x}\,\dd t .
$$

The simplest case is $\varphi=1+\int_0^x\varphi\,\dd t$. Differentiating gives $\varphi'=\varphi$ with $\varphi(0)=1$, so $\varphi=e^x$, and the Neumann series $1+x+x^2/2+\cdots$ is the exponential series.

## Worked example

Solve

$$
\varphi(x)=1-\int_0^x(x-t)\,\varphi(t)\,\dd t .
$$

By the result above with $q=1$, $y_0=1$, $v_0=0$, this is $\varphi''=-\varphi$ with $\varphi(0)=1$ and $\varphi'(0)=0$, so $\varphi=\cos x$.

**By iteration.** $T_1=-\int_0^x(x-t)\,\dd t=-x^2/2$, then $T_2=\int_0^x(x-t)\,t^2/2\,\dd t=x^4/24$: the Taylor series of the cosine. At $x=2$ the partial sums are $1,\,-1,\,-0.3333,\,-0.4222,\,-0.4159$, against the exact $\cos2=-0.4161$. At $x=5$ they swing to $-11.5$ and $+14.5$ before settling towards $\cos5=0.2837$. The series converges everywhere, but, as the figure shows, more slowly the further one goes.

**By marching.** A computer would rather step forward. Divide the axis into steps $h$ and use the trapezoidal rule. Here the kernel vanishes at $t=x$, so each new value depends only on known ones. With $h=0.5$:

- $\varphi(0)=1$;
- $\varphi(0.5)=1-0.5\,\big[\tfrac12(0.5)(1)\big]=0.875$, exact $0.8776$;
- $\varphi(1)=1-0.5\,\big[\tfrac12(1)(1)+(0.5)(0.875)\big]=0.5313$, exact $0.5403$.

Continuing to $x=2$ gives $-0.4355$, an error of $0.019$. Halving the step twice reduces the error to $0.0048$ and $0.0012$, by a factor of four each time, as expected of the trapezoidal rule.

## Memory that depends only on elapsed time

Often the influence of the past depends only on how long ago it was: $K(x,t)=k(x-t)$. The integral is then a [convolution](../fourier-analysis-and-transforms/convolution.md), which the [Laplace transform](../fourier-analysis-and-transforms/laplace-transform.md) turns into a product. With a tilde for transforms and $s$ for the transform variable, $\tilde\varphi=\tilde f+\lambda\tilde k\tilde\varphi$, so

$$
\tilde\varphi(s)=\frac{\tilde f(s)}{1-\lambda\,\tilde k(s)} .
$$

**Check on the example:** $\tilde f=1/s$, $\tilde k=1/s^2$ and $\lambda=-1$ give $\tilde\varphi=\dfrac{1/s}{1+1/s^2}=\dfrac{s}{s^2+1}$, the transform of $\cos x$.

## The first kind

If $K$ is smooth and $K(x,x)\ne0$, differentiating the first-kind equation gives $f'(x)=K(x,x)\,\varphi(x)+\int_0^x\partial_xK\,\varphi\,\dd t$, and dividing by $K(x,x)$ turns it into one of the second kind. Two warnings apply: $f(0)=0$ is required, since the integral vanishes at $x=0$, and differentiating measured data amplifies noise.

A famous case where the kernel is singular at $t=x$ is **Abel's equation**, with its solution:

$$
f(x)=\int_0^x\frac{\varphi(t)}{\sqrt{x-t}}\,\dd t,\qquad
\varphi(x)=\frac1\pi\frac{\dd}{\dd x}\int_0^x\frac{f(t)}{\sqrt{x-t}}\,\dd t .
$$

Test it with $\varphi=1$: the first formula gives $f=2\sqrt x$, the integral in the second is then $\pi x$, and its derivative divided by $\pi$ is $1$. Abel met this equation in finding the shape of a slide from the time of descent. A close relative recovers the radial profile of a round plasma or star from measurements along lines of sight.

## Common mistakes and limits

- **Dropping the boundary term.** Differentiating the integral gives $K(x,x)\varphi(x)$ as well as the integral of $\partial_xK$.
- **Adding initial conditions afterwards.** They are already contained in $f$.
- **Assuming that "always converges" means "converges quickly".** For large $|\lambda|Mx$ many terms are needed, with strong cancellation; marching is better.
- **Extending the theorem too far.** The proof is for linear equations with a bounded kernel. A non-linear equation such as $\varphi=1+\int_0^x\varphi^2\,\dd t$ has the solution $1/(1-x)$, which blows up at $x=1$.

## Connections

This page needs only [first-order differential equations](../../differential-equations/ordinary-differential-equations/first-order-odes.md); its companion for fixed limits is the page on [Fredholm equations](fredholm-equations.md). Writing an initial value problem in integral form is also the starting point of [numerical integration of ordinary differential equations](../../numerical-analysis/differential-equations/numerical-integration-of-odes.md). In physics, Volterra equations describe viscoelastic materials, whose stress depends on the strain history, and population models in which births today depend on births in the past.
