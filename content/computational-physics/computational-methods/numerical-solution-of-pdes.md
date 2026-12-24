---
id: computational-physics/computational-methods/numerical-solution-of-pdes
title: "Numerical solution of PDEs"
summary: "Finite difference, finite element and spectral methods for partial differential equations."
prerequisites: [numerical-analysis/differential-equations/numerical-integration-of-odes]
tags: [computational-physics, numerical-methods, pdes, finite-differences, finite-elements, spectral-methods, method-of-lines]
aliases: [soluzione numerica delle equazioni alle derivate parziali, risoluzione numerica delle EDP]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Spectral method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spectral_method"
    license: "CC-BY-SA-4.0"
    note: "Global versus local basis functions; collocation and Galerkin; FFT at O(n log n) cost; convergence faster than any power of h for smooth solutions; limits on non-smooth solutions."
  - title: "Method of lines"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Method_of_lines"
    license: "CC-BY-SA-4.0"
    note: "Discretising all variables but one (usually time) to obtain a system of ODEs solved by standard integrators; not directly applicable to purely elliptic equations such as Laplace's equation."
---

A partial differential equation describes a field, a temperature $T(x, t)$ or a wave amplitude $u(x, y, t)$, that has infinitely many values. A computer can only store finitely many numbers, so every numerical method for PDEs does the same two things: it replaces the field by a finite list of numbers, and it turns the PDE into equations for those numbers. The three main families differ in *what* the numbers are. In **finite differences** they are the values of the field at grid points; in **finite elements** they are the weights of simple local functions, small tents or patches over a mesh; in **spectral methods** they are the coefficients of smooth global functions such as sines and cosines. The picture to keep in mind: finite differences sample the field, finite elements build it from tiles, and spectral methods build it from waves.

## From a PDE to equations for numbers

All three methods start from the same observation: once the field is described by $N$ numbers $u_1, \dots, u_N$, a spatial derivative becomes a linear combination of those numbers, $\partial_x^2 u \to \mathsf{D}\,\vec u$ with an $N\times N$ matrix $\mathsf{D}$. What happens next depends on the [type of equation](../../differential-equations/partial-differential-equations/classification-of-pdes.md).

- An **elliptic** equation such as Poisson's, $\nabla^2\phi = -\rho/\varepsilon_0$, has no time; it becomes one linear system $\mathsf{D}\vec\phi = \vec b$, solved once with the tools of [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md).
- A **parabolic** or **hyperbolic** equation, such as the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) or the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), is an initial value problem in time. Discretising only space gives a system of ordinary differential equations $\dd\vec u/\dd t = \mathsf{D}\vec u$, which is then marched forward with the schemes of [numerical integration of ODEs](../../numerical-analysis/differential-equations/numerical-integration-of-odes.md). This two-step strategy is the **method of lines**: each grid point carries its own ODE, a "line" in the $(x, t)$ plane. It cannot be used on a purely elliptic problem, which has no time direction to march along.

The method of lines keeps the two sources of error apart: the spatial error depends on the spatial method and $N$, the temporal error on the ODE scheme and the step $\Delta t$.

## The three families

**Finite differences** replace derivatives by differences of neighbouring grid values. On a uniform grid of spacing $h$ the centred formulas

$$
u'(x_i) \approx \frac{u_{i+1} - u_{i-1}}{2h}, \qquad u''(x_i) \approx \frac{u_{i+1} - 2u_i + u_{i-1}}{h^2}
$$

are second-order accurate: their error falls as $h^2$. Wider stencils give higher orders; for example the five-point formula $\left(-u_{i+2} + 8u_{i+1} - 8u_{i-1} + u_{i-2}\right)/(12h)$ for $u'$ is fourth order. The method is simple and fast on rectangular domains, and the [finite difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md) page derives these formulas and their stability limits.

**Finite elements** write $u \approx \sum_j u_j\varphi_j(x)$, where each basis function $\varphi_j$ is a low-degree polynomial that is non-zero only on the few mesh cells around node $j$. The coefficients come from the weak form of the equation, which leads to a sparse, symmetric matrix. Because the mesh can be made of triangles or tetrahedra of any size, the method fits complicated shapes and can be refined only where the solution changes quickly; see [finite element methods](../../numerical-analysis/differential-equations/finite-element-methods.md). On a uniform one-dimensional mesh with linear elements, the stiffness matrix of $-u''$ is $(1/h)$ times the same tridiagonal pattern $(-1, 2, -1)$ as the finite-difference second derivative with its sign reversed: the two families are close relatives.

**Spectral methods** expand the solution in functions that extend over the whole domain. For a periodic problem on $[0, 2\pi)$ the natural choice is the [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) $u(x) = \sum_k \hat u_k e^{ikx}$. Differentiation is then exact for each mode,

$$
\frac{\dd u}{\dd x} = \sum_k ik\,\hat u_k\,e^{ikx},
$$

so the spectral derivative on $N$ equally spaced points is computed in three steps: transform the samples to coefficients with the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md), multiply each $\hat u_k$ by $ik$, and transform back. The cost is $O(N\log N)$. For non-periodic problems Chebyshev polynomials play the role of the sines and cosines. Using the equation at the grid points (collocation) or projecting it onto each basis function (Galerkin) gives two variants of the same idea.

## Why spectral methods converge so fast

The error of a finite-difference formula comes from the first neglected term of a Taylor series, so it behaves like a power, $h^p$ for a $p$-th-order formula. The error of the spectral derivative comes instead from the Fourier coefficients that $N$ points cannot represent, those with $|k| > N/2$. For a function that is analytic on the real line and periodic, the coefficients decay exponentially, $|\hat u_k| \lesssim C e^{-a|k|}$ for some $a > 0$, so the neglected tail and the error fall like $e^{-aN/2}$: faster than any power of $h = 2\pi/N$. This is called **spectral accuracy**. It needs smoothness: if the function or one of its derivatives jumps, the coefficients decay only as a power of $k$ and the advantage is lost.

![Maximum error of the derivative of $u = e^{\sin x}$ on a periodic grid of $N$ points. The second- and fourth-order finite differences fall as $N^{-2}$ and $N^{-4}$; the Fourier spectral derivative falls exponentially until it reaches rounding error near $10^{-14}$ at about 30 points](../../../figures/computational-physics/computational-methods/spectral-vs-finite-difference.svg)

The figure shows this for $u = e^{\sin x}$, with exact derivative $u' = \cos x\,e^{\sin x}$:

| $N$ | 2nd-order difference | 4th-order difference | Fourier spectral |
|---|---|---|---|
| 16 | $9.4\times10^{-2}$ | $1.6\times10^{-2}$ | $1.8\times10^{-7}$ |
| 32 | $2.6\times10^{-2}$ | $1.1\times10^{-3}$ | $2.9\times10^{-15}$ |

*Check of the orders:* doubling $N$ halves $h$, so a $p$-th-order method should divide its error by $2^p$. The second-order error falls by $9.4/2.6 = 3.6$, close to $4$; the fourth-order one by $16/1.1 = 14$, close to $16$. The ratios approach the ideal values as $N$ grows, because the higher Taylor terms fade. The spectral error drops by eight orders of magnitude and then stops at about $10^{-14}$, the level set by [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md).

## Worked example: stiffness in the method of lines

Apply the method of lines to $\partial_t T = D\,\partial_x^2 T$ on a rod of length $L = 1\unit{m}$ with fixed end temperatures, using second-order differences with spacing $h$. Each interior point obeys

$$
\frac{\dd T_i}{\dd t} = \frac{D}{h^2}\left(T_{i+1} - 2T_i + T_{i-1}\right).
$$

Inserting a Fourier mode $T_i = e^{ikx_i}$ shows that the matrix has eigenvalues $-\lambda_k$ with $\lambda_k = (4D/h^2)\sin^2(kh/2)$. The largest is $\lambda_\text{max} \approx 4D/h^2$, from the zigzag mode that alternates in sign from point to point. The ODE page shows that explicit Euler is stable only if $\Delta t\,\lambda < 2$ for every eigenvalue, so

$$
\Delta t < \frac{2}{\lambda_\text{max}} = \frac{h^2}{2D}.
$$

*Dimensional check:* $D$ has dimension $[L]^2[T]^{-1}$, so $h^2/D$ is a time. Take $D = 1.0\times10^{-4}\unit{m^2/s}$, a thermal diffusivity typical of a good metal conductor, and $h = 1\unit{cm}$. Then $\lambda_\text{max} = 4(10^{-4})/(10^{-2})^2 = 4\unit{s^{-1}}$ and explicit Euler needs $\Delta t < 0.5\unit{s}$. Classical fourth-order Runge-Kutta is stable on the negative real axis down to about $-2.785$, so it allows $\Delta t < 2.785/4 = 0.70\unit{s}$, hardly better. Yet the slowest mode, the one we care about, decays at the rate $\lambda_1 \approx D\pi^2/L^2 = 9.9\times10^{-4}\unit{s^{-1}}$, on a time scale of about $1000\unit{s}$. Following it takes some 2000 explicit steps, and refining the grid to $h = 1\unit{mm}$ multiplies that by 100. The ratio $\lambda_\text{max}/\lambda_1 \approx 4000$ (and $4\times10^5$ on the finer grid) is the stiffness of the system. Implicit schemes such as backward Euler or Crank-Nicolson remove the limit, at the cost of solving a tridiagonal system each step, which for this problem takes only $O(N)$ operations.

For the wave equation the eigenvalues scale as $c/h$ rather than $D/h^2$, and the limit becomes the Courant-Friedrichs-Lewy condition $c\,\Delta t/h \lesssim 1$: in one step a signal may not travel farther than one grid cell.

## Choosing a method, common mistakes and where this leads

Finite differences suit simple geometries and quick codes; finite elements suit complicated shapes, local refinement and problems derived from an energy; spectral methods give the highest accuracy per unknown for smooth solutions on simple domains such as periodic boxes, spheres or channels.

- **Judging a method by its order alone.** Order says how the error falls with $h$, not how large it is; a fourth-order formula with $N = 8$ is still worse than a spectral one with $N = 16$.
- **Using spectral methods on non-smooth data.** A jump makes the Fourier series ring near the discontinuity (the Gibbs phenomenon), and the error then decays only algebraically.
- **Ignoring stability.** A consistent scheme with too large a time step blows up; the time step must respect the largest eigenvalue, not the physical time scale.
- **Forgetting aliasing.** In a nonlinear term such as $u^2$, products of resolved modes create wavenumbers beyond $N/2$ that fold back onto resolved ones; spectral codes remove them, for instance by zeroing the top third of the modes before multiplying (the "two-thirds rule").
- **Applying the method of lines to an elliptic problem.** Laplace's equation has no time direction; it is solved as one linear system, or by adding an artificial time derivative and marching to steady state.

These methods build directly on the [numerical integration of ODEs](../../numerical-analysis/differential-equations/numerical-integration-of-odes.md) for time stepping and on the FFT for spectral transforms, and they are the workhorses behind simulations of heat flow, electromagnetic fields, quantum wave packets from the [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md) and fluid flow.
