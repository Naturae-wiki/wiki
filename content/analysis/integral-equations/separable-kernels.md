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

A kernel is separable (or degenerate) when it is a finite sum of products of a function of $x$ and a function of $t$. For such kernels a [Fredholm equation](fredholm-equations.md) of the second kind reduces exactly to a finite system of linear algebraic equations.

## Definition and reduction

A separable kernel has the form

$$
K(x,t)=\sum_{i=1}^{N}a_i(x)\,b_i(t) .
$$

Insert it in $\varphi(x)=f(x)+\lambda\int_a^bK(x,t)\varphi(t)\,\dd t$:

$$
\varphi(x)=f(x)+\lambda\sum_{i=1}^{N}a_i(x)\,c_i,\qquad c_i=\int_a^b b_i(t)\,\varphi(t)\,\dd t .
$$

The unknown function is expressed through $N$ unknown constants $c_i$. Multiplying by $b_j(x)$ and integrating over $x$ gives

$$
c_j=f_j+\lambda\sum_{i=1}^{N}M_{ji}\,c_i,\quad f_j=\int b_jf\,\dd x,\quad M_{ji}=\int b_j(x)\,a_i(x)\,\dd x,
$$

that is, $(I-\lambda M)\,\vec c=\vec f$. If $\det(I-\lambda M)\ne0$ there is a unique solution. The values of $\lambda$ for which the determinant vanishes are the characteristic values of the kernel, and they are the inverses of the eigenvalues of $M$; there are at most $N$ of them.

## Worked example

Take $K(x,t)=x+t$ on $[0,1]$, so $a_1=x,\ b_1=1,\ a_2=1,\ b_2=t$, and $f=1$, $\lambda=1$. Define $A=\int_0^1\varphi\,\dd t$ and $B=\int_0^1t\varphi\,\dd t$, so that $\varphi(x)=1+xA+B$. Then

$$
A=1+\tfrac12A+B,\qquad B=\tfrac12+\tfrac13A+\tfrac12B .
$$

The first gives $\tfrac12A-B=1$ and the second $B-\tfrac23A=1$. Substituting $B=\tfrac12A-1$ gives $-\tfrac16A=2$, so $A=-12$, $B=-7$, and

$$
\varphi(x)=1-12x-7=-12x-6 .
$$

Check: $\int_0^1(-12t-6)\,\dd t=-6-6=-12=A$, and $\int_0^1t(-12t-6)\,\dd t=-4-3=-7=B$. The characteristic values follow from $\det(I-\lambda M)=(1-\lambda/2)^2-\lambda^2/3=0$, with $M=\begin{pmatrix}1/2&1\\1/3&1/2\end{pmatrix}$ the matrix of this example. The eigenvalues of $M$ are $\tfrac12\pm\tfrac1{\sqrt3}$, so $\lambda=0.928$ or $\lambda=-12.9$. At $\lambda=1$ the determinant is $\tfrac14-\tfrac13=-\tfrac1{12}\ne0$, consistent with a unique solution.

## Extension and use

Any continuous kernel on a finite interval can be approximated by separable ones (for instance by truncating a Taylor or Fourier expansion in $x$ or $t$), and the error in $\varphi$ is controlled by the error in the kernel. This is the basis of numerical methods that replace the integral by a quadrature, which gives the same finite linear system. Separable kernels appear when a Green's function is expanded in eigenfunctions, $G=\sum_n\phi_n(x)\phi_n^*(t)/\lambda_n$, and truncated: the approximate problem is then separable with $N$ terms. In quantum scattering, a separable potential $V=|g\rangle\lambda\langle g|$ gives an exactly solvable Lippmann-Schwinger equation with $N=1$.
