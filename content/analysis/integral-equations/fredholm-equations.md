---
id: analysis/integral-equations/fredholm-equations
title: "Fredholm equations"
summary: "Integral equations with fixed limits of integration, of the first and second kind."
prerequisites: [analysis/distributions-and-function-spaces/hilbert-spaces]
tags: [integral-equations, fredholm, kernels]
aliases: [equazioni di Fredholm]
references:
  - title: "Fredholm integral equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fredholm_integral_equation"
    license: "CC-BY-SA-4.0"
    note: "First and second kind, Liouville-Neumann series, difference kernels on the whole line not compact with continuous spectrum."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In many problems the value of a quantity at one point depends on its values everywhere else. The light leaving a patch of wall includes light scattered from all the other patches; the deflection of a loaded string at one place depends on the load along its whole length. Written down, such a balance is an equation in which the unknown function sits inside an integral with fixed limits: a **Fredholm equation**. The picture to keep in mind is a system of linear equations with infinitely many unknowns, one for each point. The kernel is the matrix, the integral is the sum over columns, and most of what is true for matrices survives. This page sets out that analogy, solves one equation in three ways, and shows where the analogy breaks.

## The two kinds

Let $a\le x\le b$ be a finite interval, $f(x)$ a given function and $K(x,t)$ a given continuous function of two variables, the **kernel**. The equation of the **first kind** is

$$
f(x)=\int_a^bK(x,t)\,\varphi(t)\,\dd t ,
$$

and that of the **second kind** is

$$
\varphi(x)=f(x)+\lambda\int_a^bK(x,t)\,\varphi(t)\,\dd t .
$$

The unknown is $\varphi$, and $\lambda$ is a given number, the coupling. In the second kind the combination $\lambda K\,\dd t$ must be dimensionless. If $f=0$ the equation is **homogeneous**.

It helps to write the integral as an operator, $(\mathcal K\varphi)(x)=\int_a^bK(x,t)\varphi(t)\,\dd t$, acting on the [Hilbert space](../distributions-and-function-spaces/hilbert-spaces.md) $L^2[a,b]$ of square-integrable functions. Then

| matrices | integral equations |
|---|---|
| vector $v_i$ | function $\varphi(x)$ |
| matrix $M_{ij}$ | kernel $K(x,t)\,\dd t$ |
| $M\vec v=\vec f$ | first kind, $\mathcal K\varphi=f$ |
| $(1-\lambda M)\vec v=\vec f$ | second kind, $(1-\lambda\mathcal K)\varphi=f$ |

A number $\lambda$ for which the homogeneous equation has a non-zero solution is called a **characteristic value**. It is the inverse of an [eigenvalue](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $\mathcal K$: from $\varphi=\lambda\mathcal K\varphi$ follows $\mathcal K\varphi=\lambda^{-1}\varphi$.

## Solving by iteration

In the second kind, put the whole right-hand side in place of $\varphi$ under the integral, and repeat. Each round adds one power of $\lambda$:

$$
\varphi=f+\lambda\mathcal Kf+\lambda^2\mathcal K^2f+\lambda^3\mathcal K^3f+\cdots .
$$

This is the **Neumann series**, the analogue of $1/(1-r)=1+r+r^2+\cdots$. In a scattering problem the terms have a meaning: no scattering, one scattering, two scatterings, and so on.

When does it converge? Let $\|\mathcal K\|$ be the largest factor by which $\mathcal K$ can stretch the norm of a function. The $n$-th term has norm at most $\big(|\lambda|\,\|\mathcal K\|\big)^n\|f\|$, so the series converges if $|\lambda|\,\|\mathcal K\|<1$. A usable bound follows from the Cauchy-Schwarz inequality:

$$
\|\mathcal K\|\le\left(\int_a^b\!\!\int_a^b|K(x,t)|^2\,\dd x\,\dd t\right)^{1/2}.
$$

The condition is sufficient. If it fails the series may diverge, but the equation can still have a perfectly good solution.

## Worked example: one equation, three methods

On $[0,1]$ take $f(x)=x$ and the kernel

$$
K(x,t)=\begin{cases}t\,(1-x)&t\le x\\x\,(1-t)&t\ge x\end{cases}
$$

This is the [Green's function](../../differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md) of $-\dd^2/\dd x^2$ with zero boundary values: it is the shape of a stretched string pulled at the point $t$.

**Exact solution.** Write the equation as $\varphi=x+\lambda\big[(1-x)\int_0^xt\varphi\,\dd t+x\int_x^1(1-t)\varphi\,\dd t\big]$ and differentiate. The terms from the moving limits cancel, leaving

$$
\varphi'=1+\lambda\Big[-\int_0^xt\varphi\,\dd t+\int_x^1(1-t)\varphi\,\dd t\Big],\qquad
\varphi''=\lambda\big[-x\varphi-(1-x)\varphi\big]=-\lambda\varphi .
$$

Since $K$ vanishes at $x=0$ and $x=1$, the equation itself gives $\varphi(0)=0$ and $\varphi(1)=1$. The solution, for $\lambda>0$, is

$$
\varphi(x)=\frac{\sin(\sqrt\lambda\,x)}{\sin\sqrt\lambda}.
$$

At $\lambda=4$, $\varphi(\tfrac12)=\sin1/\sin2=0.9254$.

**Neumann series.** The first correction is $\lambda\mathcal Kx=\lambda(x-x^3)/6$, because this function has second derivative $-\lambda x$ and vanishes at both ends. At $\lambda=4$, $x=\tfrac12$, the partial sums are $0.5,\ 0.75,\ 0.854,\ 0.897,\ 0.914,\dots$, reaching $0.9251$ after eight corrections. The eigenvalues of $\mathcal K$ are $1/(n^2\pi^2)$, so $\|\mathcal K\|=1/\pi^2$, and each step shrinks the error by about $4/\pi^2=0.41$.

**Matrix.** Replace the integral by the trapezoidal rule on equally spaced points. The equation becomes an ordinary linear system for the values of $\varphi$ there (the *Nyström method*). With $4$, $8$ and $16$ intervals it gives $\varphi(\tfrac12)=0.9412,\ 0.9292,\ 0.9263$. The error falls by four each time the spacing is halved.

![Left: the exact solution at λ = 4 (solid) and the first three partial sums of the Neumann series, which approach it from below. Right: the solution at x = 1/4 against λ. It has poles at the characteristic values π², 4π² and 9π² (dashed lines) and is smooth between them. The Neumann series converges only in the shaded band, up to the first pole, although the solution exists far outside it.](../../../figures/analysis/integral-equations/neumann-series-and-characteristic-values.svg)

The right-hand panel shows the limits of iteration. The series fails for $|\lambda|\ge\pi^2=9.87$, but the solution exists for every $\lambda$ except $n^2\pi^2$. The double-integral bound is $\|\mathcal K\|\le1/\sqrt{90}=0.1054$, against the true $0.1013$, so it guarantees convergence only for $|\lambda|<9.49$: slightly pessimistic, and safe.

## The Fredholm alternative

What happens *at* a characteristic value? The answer is the same as for a matrix with zero determinant. For a continuous kernel on a finite interval, exactly one of these holds:

1. the homogeneous equation has only the solution $\varphi=0$, and then the full equation has exactly one solution for every $f$;
2. the homogeneous equation has non-zero solutions, and then the full equation has solutions only if $f$ is orthogonal to every solution of the adjoint homogeneous equation, the one with $\lambda^*K^*(t,x)$ in place of $\lambda K(x,t)$. When solutions exist there are infinitely many.

The simplest case is $K=1$ on $[0,1]$. Then $\varphi=f+\lambda c$ with $c=\int_0^1\varphi\,\dd t$, and integrating gives $(1-\lambda)\,c=\int_0^1f\,\dd t$. For $\lambda\ne1$ this fixes $c$: with $f=x$ and $\lambda=\tfrac12$, $c=1$ and $\varphi=x+\tfrac12$. For $\lambda=1$ it demands $\int_0^1f\,\dd t=0$, that is, $f$ orthogonal to the constants, which solve the homogeneous equation. So $f=x$ has no solution, while $f=x-\tfrac12$ has the solutions $x-\tfrac12+C$ for any $C$. Kernels of this type, sums of products, are treated in [separable kernels](separable-kernels.md).

## Why the first kind is hard

Integration smooths, so undoing it amplifies detail. With the string kernel, the function $\sin(n\pi x)$ is multiplied by $1/(n^2\pi^2)$. Solving $f=\mathcal K\varphi$ therefore multiplies each such component of $f$ by $n^2\pi^2$. A measurement error of $0.001\sin(10\pi x)$ in $f$ becomes an error of $0.99\sin(10\pi x)$ in $\varphi$, a thousand times larger, and there is no limit as $n$ grows. The problem is **ill-posed**. Sharpening blurred images and reconstructing tomographic scans are of this kind, and they need *regularisation*, a rule that suppresses the fine detail that the data cannot determine.

## Common mistakes and limits

- **"The series diverges, so there is no solution."** Only the method has failed; see the figure.
- **Confusing $\lambda$ with an eigenvalue.** Characteristic values are the inverses of the eigenvalues of $\mathcal K$. The two conventions are both common.
- **Using the theory on infinite intervals.** If the kernel is, for example, $k(x-t)$ on the whole line, $\mathcal K$ is no longer the limit of finite matrices (it is not *compact*). Its [spectrum is continuous](../distributions-and-function-spaces/continuous-spectrum.md), and the alternative above need not hold.
- **Discretising the first kind on a finer grid.** This makes the result worse, since finer detail is amplified more.

## Connections

If the upper limit is $x$ instead of $b$, the equation becomes a [Volterra equation](volterra-equations.md), for which iteration always works. Fredholm equations arise when a boundary value problem, such as a [Sturm-Liouville problem](../../differential-equations/ordinary-differential-equations/sturm-liouville-problems.md), is rewritten with a Green's function, as in the example. The Lippmann-Schwinger equation of quantum scattering has the form of the second kind, with the interaction as coupling; its Neumann series is the Born series.
