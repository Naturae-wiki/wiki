---
id: differential-equations/ordinary-differential-equations/sturm-liouville-problems
title: Sturm-Liouville problems
summary: Eigenvalue boundary problems for self-adjoint second-order operators with orthogonal eigenfunctions.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes, algebra/linear-algebra/inner-product]
tags: [ode, eigenvalue-problems, orthogonality]
aliases: [problemi di Sturm-Liouville, teoria di Sturm-Liouville]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Sturm–Liouville theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sturm%E2%80%93Liouville_theory"
    license: "CC-BY-SA-4.0"
    note: "Standard form, regular problem with separated boundary conditions, real simple eigenvalues, weighted orthonormal basis; Sturm and Liouville."
---

A guitar string can vibrate only at certain frequencies; an electron in a box can have only certain energies. In both cases a second-order linear differential equation contains a free parameter $\lambda$, and boundary conditions at the two ends allow a non-zero solution only for special values of $\lambda$. A Sturm-Liouville problem is the general form of this situation, named after Charles Sturm and Joseph Liouville. The picture to keep in mind is a symmetric matrix: just as a symmetric matrix has real eigenvalues and orthogonal eigenvectors, a Sturm-Liouville operator has real eigenvalues and orthogonal eigenfunctions, and those eigenfunctions form a basis in which other functions can be expanded. The equations are those of [second-order linear ODEs](second-order-linear-odes.md), now with boundary data instead of initial data.

## The standard form

On an interval $a\le x\le b$ the equation is

$$
-\frac{\dd}{\dd x}\!\left(p(x)\frac{\dd y}{\dd x}\right)+q(x)\,y=\lambda\,w(x)\,y
$$

The problem is **regular** if $p$, $p'$, $q$ and $w$ are continuous on the closed interval, $p>0$ and $w>0$ there, and the boundary conditions are **separated**, one at each end:

$$
\alpha_1y(a)+\alpha_2y'(a)=0,\qquad \beta_1y(b)+\beta_2y'(b)=0,
$$

with $(\alpha_1,\alpha_2)$ and $(\beta_1,\beta_2)$ not both zero. Dirichlet ($y=0$), Neumann ($y'=0$) and Robin (a mixture) conditions are all of this form. The function $w$ is the **weight**. Any equation $y''+Py'+Qy=-\lambda R\,y$ with $R>0$ can be put in this form: multiplying by $p=\exp\int P\,\dd x$ turns $py''+pPy'$ into $(py')'$, so $q=-pQ$ and $w=pR$.

## Self-adjointness

Define the operator $Ly=-(py')'+qy$. For any two twice-differentiable functions $u$ and $v$, the product rule gives **Lagrange's identity**

$$
u\,Lv-v\,Lu=-\frac{\dd}{\dd x}\Big[p\,(uv'-vu')\Big],
$$

because the derivative of $p(uv'-vu')$ is $(pv')'u-(pu')'v$ (the terms $pu'v'$ cancel) and the $q$ terms cancel directly. Integrating over the interval,

$$
\int_a^b(u\,Lv-v\,Lu)\,\dd x=-\Big[p\,(uv'-vu')\Big]_a^b .
$$

The bracket is $p$ times the [Wronskian](wronskian.md) of $u$ and $v$. If both functions satisfy the separated condition at $a$, the vectors $(u(a),u'(a))$ and $(v(a),v'(a))$ are both perpendicular to $(\alpha_1,\alpha_2)$, hence parallel, and their Wronskian vanishes there; the same holds at $b$. So the boundary term is zero and $\int u\,Lv\,\dd x=\int v\,Lu\,\dd x$: $L$ is **self-adjoint**. Periodic conditions $y(a)=y(b)$, $y'(a)=y'(b)$ with $p(a)=p(b)$ also make the bracket vanish.

## Consequences

For a regular problem:

- **The eigenvalues are real.** Take $u=y$ and $v=\bar y$ for an eigenfunction with eigenvalue $\lambda$ (the coefficients are real, so $\bar y$ has eigenvalue $\bar\lambda$). Self-adjointness gives $(\lambda-\bar\lambda)\int w|y|^2\,\dd x=0$, and the integral is positive, so $\lambda=\bar\lambda$.
- **Eigenfunctions are orthogonal with weight $w$.** For $Ly_m=\lambda_mwy_m$ and $Ly_n=\lambda_nwy_n$, self-adjointness gives $(\lambda_n-\lambda_m)\int_a^by_my_nw\,\dd x=0$, so $\int y_my_nw\,\dd x=0$ when $\lambda_m\neq\lambda_n$. This is the weighted [inner product](../../algebra/linear-algebra/inner-product.md).
- **Each eigenvalue is simple.** Two eigenfunctions with the same $\lambda$ solve the same ODE and, as above, have zero Wronskian at $a$; by the Wronskian dichotomy they are proportional.
- **Ordering and zeros.** The eigenvalues form an increasing sequence $\lambda_1<\lambda_2<\dots\to\infty$, and the eigenfunction $y_n$ has exactly $n-1$ zeros inside the interval (Sturm's oscillation theorem).
- **Completeness.** The eigenfunctions form an orthogonal basis: a square-integrable $f$ can be expanded as $f=\sum c_ny_n$ with $c_n=\int f\,y_n\,w\,\dd x\big/\int y_n^2\,w\,\dd x$, the series converging in the weighted mean-square sense.

With periodic conditions the first two properties survive, but eigenvalues may be double: on $[0,2\pi]$, $-y''=\lambda y$ has both $\cos nx$ and $\sin nx$ for $\lambda=n^2$, the basis of *[Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md)*.

## The Rayleigh quotient

Multiply $Ly=\lambda wy$ by $y$, integrate, and integrate the term $-(py')'y$ by parts:

$$
\lambda=\frac{\displaystyle\int_a^b\big(p\,y'^2+q\,y^2\big)\,\dd x-\Big[p\,y\,y'\Big]_a^b}{\displaystyle\int_a^bw\,y^2\,\dd x}.
$$

The right-hand side, evaluated for any trial function $u$ that meets the boundary conditions, is the **Rayleigh quotient** $R[u]$, and its minimum over all such $u$ is the lowest eigenvalue $\lambda_1$, attained at $u=y_1$. So any reasonable guess gives an upper bound on $\lambda_1$. In particular, if $q\ge0$ and the boundary term $-\big[p\,y\,y'\big]_a^b$ is non-negative, all eigenvalues are non-negative.

## Example: the string

Take $-y''=\lambda y$ on $[0,L]$ with $y(0)=y(L)=0$, so $p=w=1$ and $q=0$. For $\lambda=k^2>0$ the solution is $y=A\sin kx+B\cos kx$; $y(0)=0$ forces $B=0$ and $y(L)=0$ requires $\sin kL=0$, so

$$
k_n=\frac{n\pi}{L},\qquad \lambda_n=\frac{n^2\pi^2}{L^2},\qquad y_n=\sin\frac{n\pi x}{L},\quad n=1,2,3,\dots
$$

For $L=2\unit{m}$: $\lambda_1=\pi^2/4\approx2.47\unit{m^{-2}}$ and $\lambda_2=\pi^2\approx9.87\unit{m^{-2}}$, and $\int_0^2\sin\frac{\pi x}2\sin\pi x\,\dd x=0$. These are the *[normal modes of a string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md)*.

## Worked example: a Robin end

Now keep $y(0)=0$ on $[0,1]$ but impose $y'(1)+h\,y(1)=0$ with $h=1$, as for a string whose end is held by a spring, or a rod losing heat at one end by convection. The solution vanishing at $0$ is $y=\sin kx$, and the second condition gives

$$
k\cos k+h\sin k=0,\qquad\text{i.e.}\quad \tan k=-k/h .
$$

This has no closed-form solution, but solving numerically (one root lies in each interval $((n-\tfrac12)\pi,\,n\pi)$) gives $k_1=2.0288$, $k_2=4.9132$, $k_3=7.9787$, so $\lambda_1=4.1159$, $\lambda_2=24.139$, $\lambda_3=63.659$. A numerical integration confirms $\int_0^1\sin k_1x\,\sin k_2x\,\dd x=0$ to rounding error, even though the $k_n$ are not multiples of a common number. The figure shows the first three eigenfunctions with their $0$, $1$ and $2$ interior zeros, and the slope $y'(1)=-y(1)$ imposed at the right end.

![The first three eigenfunctions of the Robin problem on the unit interval, with 0, 1 and 2 interior zeros and the slope imposed by the boundary condition at x equal to 1](../../../figures/differential-equations/ordinary-differential-equations/sturm-liouville-robin-modes.svg)

The Rayleigh quotient gives a quick estimate. Here the boundary term is $-p\,y(1)y'(1)=h\,y(1)^2$, so $R[u]=\big(\int_0^1u'^2\,\dd x+h\,u(1)^2\big)/\int_0^1u^2\,\dd x$ for any trial $u$ with $u(0)=0$ (the Robin condition is built into the formula and need not be imposed). The trial $u=x$ gives $R=(1+1)/\tfrac13=6$. The better trial $u=x-bx^2$, minimised over $b$, gives $R=4.1545$ at $b\approx0.64$, only $0.9\%$ above the exact $\lambda_1=4.1159$.

## Checks

**Dimensional check.** $\lambda$ has dimensions of $[L]^{-2}$ in the string example, as a second derivative divided by the function. In the Robin condition $h$ has dimensions $[L]^{-1}$, so $hL$ is the pure number that matters.

**Limiting cases.** As $h\to0$ the right end becomes free ($y'(1)=0$) and $k_1\to\pi/2$, $\lambda_1\to2.467$; as $h\to\infty$ it becomes fixed and $k_1\to\pi$, $\lambda_1\to9.870$. The value $4.116$ for $h=1$ lies between, as it must, since a stiffer end-spring raises the boundary term of the Rayleigh quotient.

## Common mistakes

- **Forgetting the weight.** The Hermite and Bessel eigenfunctions are orthogonal with respect to their own $w$, not with weight $1$. *[Bessel functions](../special-functions/bessel-functions.md)* on a disc need $w=x$.
- **Assuming simple eigenvalues with periodic conditions.** The proof of simplicity uses separated conditions; periodic ones allow pairs.
- **Applying the regular theory at a singular end.** For *[Legendre polynomials](../special-functions/legendre-polynomials.md)*, $p=1-x^2$ vanishes at $x=\pm1$; the boundary condition there becomes "$y$ stays bounded", chosen with the indicial exponents of the *[Frobenius method](frobenius-method.md)*.
- **Mixing sign conventions.** Some texts write $(py')'+qy+\lambda wy=0$, which flips the sign of $q$. Check the convention before quoting a positivity result.

## Connections

Sturm-Liouville problems arise whenever a PDE is solved by *[separation of variables](../partial-differential-equations/separation-of-variables.md)*: the *[heat equation](../partial-differential-equations/heat-equation.md)* and the *[wave equation](../partial-differential-equations/wave-equation.md)* on an interval, and the time-independent *[Schrödinger equation](../partial-differential-equations/schrodinger-equation-as-a-pde.md)*. Their eigenfunctions generate the *[orthogonal polynomials](../special-functions/orthogonal-polynomials.md)* and Fourier series, and their eigenfunction expansions build the *[Green's functions for boundary value problems](../greens-functions/greens-functions-for-boundary-value-problems.md)*.
