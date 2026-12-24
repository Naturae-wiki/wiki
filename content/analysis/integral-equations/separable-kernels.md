---
id: analysis/integral-equations/separable-kernels
title: "Separable kernels"
summary: "Kernels written as finite sums of products, reducing an integral equation to linear algebra."
prerequisites: [analysis/integral-equations/fredholm-equations]
tags: [integral-equations, degenerate-kernels, linear-algebra]
aliases: [nuclei separabili]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

An integral equation asks for a whole function, that is, for infinitely many numbers at once. For some kernels the task collapses to finding two or three. This happens when the kernel $K(x,t)$ is a finite sum of products, each a function of $x$ times a function of $t$. Such a kernel can only "see" a few averages of the unknown function, and can only answer with a few fixed shapes. The picture to keep in mind is a questionnaire with $N$ questions: whatever the function is, only its $N$ answers matter. Kernels of this type are called **separable** or **degenerate**, and they reduce a [Fredholm equation](fredholm-equations.md) to ordinary linear algebra with no approximation. They are also the usual way to approximate the kernels that are not separable.

## Definition

A kernel on $a\le x,t\le b$ is separable if

$$
K(x,t)=\sum_{i=1}^{N}a_i(x)\,b_i(t)
$$

with finitely many functions $a_i$ and $b_i$. The $a_i$ are taken linearly independent, and so are the $b_i$; otherwise terms can be merged and $N$ lowered. The smallest possible $N$ is the **rank** of the kernel, the analogue of the rank of a matrix.

Some examples: $x+t$ has rank 2, since it is $x\cdot1+1\cdot t$. The kernel $\cos(x-t)=\cos x\cos t+\sin x\sin t$ also has rank 2. By contrast $e^{xt}$, $|x-t|$ and the usual [Green's functions](../../differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md) of differential equations are not separable: no finite sum reproduces them.

## Reduction to a linear system

Take the equation of the second kind, with a given source $f$, a given coupling $\lambda$ and unknown $\varphi$:

$$
\varphi(x)=f(x)+\lambda\int_a^bK(x,t)\,\varphi(t)\,\dd t .
$$

Insert the sum and take the functions of $x$ out of the integral:

$$
\varphi(x)=f(x)+\lambda\sum_{i=1}^{N}c_i\,a_i(x),\qquad c_i=\int_a^bb_i(t)\,\varphi(t)\,\dd t .
$$

The form of the solution is now known; only the $N$ numbers $c_i$ are missing. To find them, multiply by $b_j(x)$ and integrate over $x$. The left-hand side becomes $c_j$:

$$
c_j=f_j+\lambda\sum_{i=1}^{N}M_{ji}\,c_i,\qquad f_j=\int_a^bb_jf\,\dd x,\qquad M_{ji}=\int_a^bb_j\,a_i\,\dd x .
$$

In matrix form,

$$
(I-\lambda M)\,\vec c=\vec f .
$$

Conversely, any $\vec c$ that solves this system gives a function $\varphi$ that solves the integral equation, by reading the steps backwards. The two problems are equivalent.

**Units.** The product $\lambda K\,\dd t$ must be a pure number. The same holds for each piece $\lambda a_ib_i\,\dd t$, so the diagonal entries of $\lambda M$ are dimensionless. Off the diagonal the entries may carry units, if the $a_i$ have different ones, but these cancel in every term of the determinant.

## When is there a solution?

Everything depends on the determinant $D(\lambda)=\det(I-\lambda M)$, a polynomial in $\lambda$ of degree at most $N$.

- **If $D(\lambda)\ne0$**, there is exactly one solution for every source $f$.
- **If $D(\lambda)=0$**, the equation without source has non-zero solutions. Such a $\lambda$ is a **characteristic value**; it is the inverse of a non-zero [eigenvalue](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $M$, so there are at most $N$ of them. With a source, there are either infinitely many solutions or none.

This is the Fredholm alternative, here nothing more than a theorem on square matrices. If $N=1$ the solution can be written at once:

$$
\varphi(x)=f(x)+\frac{\lambda\,a_1(x)}{1-\lambda M_{11}}\int_a^bb_1f\,\dd t .
$$

Expanding $1/(1-\lambda M_{11})$ in powers of $\lambda$ gives the Neumann series, which converges only for $|\lambda M_{11}|<1$ (unless $\int b_1f\,\dd t=0$, when every correction vanishes). The closed formula has no such restriction: it sums the series even where the series diverges.

## Worked example: the kernel $x+t$

On $[0,1]$ take $K=x+t$, $f=1$ and $\lambda=1$. Choose $a_1=x$, $b_1=1$, $a_2=1$, $b_2=t$. Then

$$
M=\begin{pmatrix}\int_0^1x\,\dd x&\int_0^11\,\dd x\\[2pt]\int_0^1x^2\,\dd x&\int_0^1x\,\dd x\end{pmatrix}=\begin{pmatrix}\tfrac12&1\\[2pt]\tfrac13&\tfrac12\end{pmatrix},\qquad \vec f=\begin{pmatrix}1\\[2pt]\tfrac12\end{pmatrix}.
$$

The system $(I-M)\vec c=\vec f$ reads $\frac12c_1-c_2=1$ and $-\frac13c_1+\frac12c_2=\frac12$. From the first, $c_2=\frac12c_1-1$. The second becomes $-\frac1{12}c_1-\frac12=\frac12$, so $c_1=-12$ and $c_2=-7$. The left panel of the figure adds up the three pieces:

$$
\varphi(x)=1-12x-7=-6-12x .
$$

**Check.** $\int_0^1\varphi\,\dd t=-6-6=-12=c_1$ and $\int_0^1t\varphi\,\dd t=-3-4=-7=c_2$. It may look odd that a positive source and a positive kernel give a negative answer. The Neumann series, whose terms are all positive, must therefore diverge at $\lambda=1$, and the determinant shows why:

$$
D(\lambda)=\Big(1-\frac\lambda2\Big)^2-\frac{\lambda^2}3=0\quad\Rightarrow\quad\lambda=\frac1{\frac12\pm\frac1{\sqrt3}}=0.928\ \text{ or }\ -12.93 .
$$

The coupling $\lambda=1$ lies just beyond the first characteristic value. For general $\lambda$ the same algebra gives $\varphi=1+\lambda\,(x+\frac12+\frac\lambda{12})/D(\lambda)$. For small $\lambda$ this is $1+\lambda(x+\frac12)$, the first iteration, as it should be.

**At the characteristic value** $\lambda=0.928$ the equation without source is solved by $x+\frac1{\sqrt3}$. Since $K$ is symmetric, a source is acceptable only if it is orthogonal to this function. The source $f=1$ is not, and there is no solution. The source $f=x-\frac1{\sqrt3}$ is, since $\int_0^1(x-\frac1{\sqrt3})(x+\frac1{\sqrt3})\,\dd x=\frac13-\frac13=0$, and then there are infinitely many.

![Left: the solution for K = x + t with source 1 and λ = 1 is the source plus −12 times the shape x plus −7 times the constant shape. Right: the equation with kernel exp(xt), source 1 and λ = 1/2, solved with the kernel cut after N = 1, 2 and 3 terms of its series. The solutions approach the exact one quickly.](../../../figures/analysis/integral-equations/separable-reduction-and-rank.svg)

## Approximating other kernels

A continuous kernel on a finite interval can be approximated as closely as desired by separable ones. For example

$$
e^{xt}=\sum_{i=0}^\infty\frac{x^i\,t^i}{i!}\approx\sum_{i=0}^{N-1}x^i\cdot\frac{t^i}{i!} .
$$

How much does this change the solution? Let $\varphi_N$ solve the equation with kernel $K_N$, and write $\mathcal K$, $\mathcal K_N$ for the integral operators. Subtracting the two equations, $\varphi-\varphi_N=\lambda(\mathcal K\varphi-\mathcal K_N\varphi_N)$. Adding and subtracting $\lambda\mathcal K\varphi_N$ gives

$$
(1-\lambda\mathcal K)(\varphi-\varphi_N)=\lambda(\mathcal K-\mathcal K_N)\varphi_N .
$$

The error in $\varphi$ is proportional to the error in the kernel, magnified by the inverse of $1-\lambda\mathcal K$, which is large near a characteristic value. For $f=1$ and $\lambda=\frac12$ on $[0,1]$, the right panel of the figure shows the first few $\varphi_N$, and their largest errors are

| terms $N$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $\varphi_N(1)$ | 2.0000 | 3.0588 | 3.5369 | 3.6612 | 3.6850 | 3.6888 |
| largest error | 1.69 | 0.63 | 0.15 | 0.028 | 0.0044 | 0.0006 |

against the exact $\varphi(1)=3.6894$, computed with a [quadrature rule](../../numerical-analysis/core-algorithms/numerical-quadrature.md). Six numbers fix the whole function to two parts in ten thousand, because this kernel is smooth. A kernel with a kink, such as $|x-t|$, needs many more terms.

The Taylor series is only one choice. An expansion in [orthogonal polynomials](../../differential-equations/special-functions/orthogonal-polynomials.md) spreads the error more evenly over the interval, and a Fourier series suits kernels that are periodic. Replacing the integral by a weighted sum over $N$ points, as is done on a computer, leads to the same kind of algebra: the unknowns are then the values of $\varphi$ at the points instead of the averages $c_i$, and the system is again $N\times N$.

## Common mistakes and limits

- **Confusing the order of indices.** $M_{ji}$ pairs $b_j$ with $a_i$. Swapping them gives the transpose, with the same determinant but the wrong $\vec c$.
- **Calling $K(x,t)=k(x-t)$ separable.** It is so only for special $k$, such as sines, cosines, exponentials and polynomials.
- **Overlooking the triangle.** In a [Volterra equation](volterra-equations.md) the upper limit is $x$, so the integrals $c_i$ depend on $x$ and the reduction leads to differential equations, not algebra.
- **Solving a first-kind equation this way.** $\int K\varphi\,\dd t=f$ with a separable kernel has a solution only if $f$ is a combination of the $a_i$, and then the solution is not unique.

## Connections

The page builds on [Fredholm equations](fredholm-equations.md). A symmetric kernel written in its orthonormal eigenfunctions, $\sum_n\mu_n\phi_n(x)\phi_n(t)$, becomes separable when the sum is cut; this is the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) at work. In quantum scattering a separable potential makes the Lippmann–Schwinger equation solvable with $N=1$, by the formula above, and serves as a simple model of short-range forces.
