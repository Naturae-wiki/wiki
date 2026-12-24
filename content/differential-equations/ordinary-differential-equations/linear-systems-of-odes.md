---
id: differential-equations/ordinary-differential-equations/linear-systems-of-odes
title: Linear systems of ODEs
summary: Coupled first-order linear equations solved with eigenvalues and the matrix exponential.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [ode, linear-algebra, matrix-exponential]
aliases: [sistemi lineari di equazioni differenziali ordinarie, sistemi di EDO lineari]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many physical systems have several coupled variables: two masses on springs, coupled circuits, populations that feed on each other. A linear system with constant coefficients is written $\dot{\vec x}=A\vec x$, where $\vec x(t)$ is a column of $n$ unknowns and $A$ is a constant $n\times n$ matrix. Any higher-order linear ODE can be rewritten in this form.

## Reduction to first order

The second-order equation $\ddot y+b\dot y+cy=0$ becomes a system by setting $x_1=y$ and $x_2=\dot y$:

$$
\frac{\dd}{\dd t}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}0&1\\-c&-b\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}
$$

The characteristic polynomial of this matrix is $\lambda^2+b\lambda+c$, the same as the one for [second-order linear ODEs](second-order-linear-odes.md).

## Eigenvalue method

Try $\vec x=e^{\lambda t}\vec v$. Then $A\vec v=\lambda\vec v$: $\lambda$ must be an eigenvalue of $A$ and $\vec v$ a corresponding eigenvector. If $A$ has $n$ linearly independent eigenvectors $\vec v_k$ with eigenvalues $\lambda_k$ (possibly complex), the general solution is

$$
\vec x(t)=\sum_{k=1}^nc_k\,e^{\lambda_kt}\,\vec v_k
$$

with constants $c_k$ fixed by $\vec x(0)$. Complex eigenvalues $\alpha\pm i\beta$ come in conjugate pairs and yield real solutions with factors $e^{\alpha t}\cos\beta t$ and $e^{\alpha t}\sin\beta t$. Real parts control growth or decay; imaginary parts control oscillation.

## Matrix exponential

In general, the solution of $\dot{\vec x}=A\vec x$ with $\vec x(0)=\vec x_0$ is

$$
\vec x(t)=e^{At}\vec x_0,\qquad e^{At}=\sum_{k=0}^\infty\frac{(At)^k}{k!}
$$

This also covers matrices that cannot be diagonalised, for which repeated eigenvalues give terms like $t\,e^{\lambda t}$. For a diagonalisable $A=PDP^{-1}$, $e^{At}=Pe^{Dt}P^{-1}$.

**Example.** Solve $\dot x_1=x_2$, $\dot x_2=x_1$ with $x_1(0)=2$, $x_2(0)=0$. The matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ has eigenvalues $\lambda=+1$ with $\vec v=(1,1)$ and $\lambda=-1$ with $\vec v=(1,-1)$. Hence $\vec x=c_1e^{t}(1,1)+c_2e^{-t}(1,-1)$. From $x_1(0)=c_1+c_2=2$ and $x_2(0)=c_1-c_2=0$, we find $c_1=c_2=1$, so $x_1=e^t+e^{-t}=2\cosh t$ and $x_2=2\sinh t$. At $t=1$ (in units where the rate is $1\unit{s^{-1}}$): $x_1\approx3.086$, $x_2\approx2.350$. Check: $\dot x_1=2\sinh t=x_2$ and $\dot x_2=2\cosh t=x_1$.

The figure shows this solution in the phase plane $(x_1, x_2)$. One eigenvalue is positive and one negative, so the origin is a **saddle**: solutions approach along the eigenvector $(1,-1)$ and leave along $(1,1)$. Every solution keeps $x_1^2-x_2^2=4c_1c_2$ constant and therefore moves on a hyperbola; the example, with $c_1=c_2=1$, is the branch $x_1^2-x_2^2=4$ through $(2,0)$.

![Phase portrait of ẋ₁ = x₂, ẋ₂ = x₁: a saddle with eigenvector lines (1, 1) outgoing and (1, −1) incoming, hyperbolic trajectories, and the solution x₁ = 2 cosh t, x₂ = 2 sinh t marked at t = 0 and t = 1](../../../figures/differential-equations/ordinary-differential-equations/saddle-phase-portrait.svg)

**Limiting case.** For $n=1$ the system reduces to $\dot x=ax$ with solution $e^{at}x_0$, the exponential of first-order ODEs.

**Dimensional check.** The entries of $A$ have dimensions $[T]^{-1}$ (when all components of $\vec x$ share dimensions), so that $At$ in the exponent is dimensionless.
