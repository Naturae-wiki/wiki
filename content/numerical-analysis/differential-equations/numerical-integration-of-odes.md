---
id: numerical-analysis/differential-equations/numerical-integration-of-odes
title: Numerical integration of ODEs
summary: Euler and Runge-Kutta schemes for initial value problems, with accuracy and stability.
prerequisites: [numerical-analysis/core-algorithms/root-finding, differential-equations/ordinary-differential-equations/first-order-odes]
tags: [numerical-methods, odes, runge-kutta]
aliases: [integrazione numerica delle equazioni differenziali ordinarie, integrazione numerica delle EDO]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Most differential equations of physics cannot be solved in closed form, but an initial value problem $y' = f(t, y)$, $y(t_0) = y_0$ can be marched forward in small time steps $h$. A scheme is judged by its accuracy (how fast the error shrinks with $h$) and its stability (whether errors stay bounded).

## Euler's method

Replacing the derivative by a forward difference gives the explicit Euler step

$$
y_{n+1} = y_n + h\,f(t_n, y_n)
$$

The local truncation error per step is $O(h^2)$ (from the neglected term $\tfrac12 h^2 y''$) and, after $\sim 1/h$ steps, the global error is $O(h)$: the method has order $1$. Halving $h$ halves the error.

**Example.** For $y' = -y$, $y(0) = 1$ the exact solution is $e^{-t}$, so $y(1) = 0.367879$. Euler with $h = 0.1$ multiplies by $1 - h = 0.9$ each step, giving $y(1) \approx 0.9^{10} = 0.34868$, an error of $5.2\%$.

## Runge-Kutta methods

Higher order is achieved by sampling $f$ at several points inside a step. The classical fourth-order method (RK4) is

$$
\begin{aligned}
k_1 &= f(t_n, y_n), \\
k_2 &= f\!\left(t_n + \tfrac h2,\, y_n + \tfrac h2 k_1\right), \\
k_3 &= f\!\left(t_n + \tfrac h2,\, y_n + \tfrac h2 k_2\right), \\
k_4 &= f\!\left(t_n + h,\, y_n + h k_3\right), \\
y_{n+1} &= y_n + \tfrac h6\,(k_1 + 2k_2 + 2k_3 + k_4)
\end{aligned}
$$

Its global error is $O(h^4)$ at the cost of four evaluations of $f$ per step. Halving $h$ reduces the error by a factor $16$. For the same example, one RK4 step gives $1 - h + h^2/2 - h^3/6 + h^4/24 = 0.9048375$ (the Taylor series of $e^{-h}$ through fourth order), and ten steps give $0.9048375^{10} = 0.367880$, correct to $6$ digits.

Second-order equations are handled by writing them as first-order systems for $\vec y = (x, \dot x)$, with $\vec y$ a vector and $f$ vector valued; the formulas above apply unchanged. Adaptive step-size control compares two methods of neighbouring orders to estimate the error and adjusts $h$ accordingly.

## Stability

Apply a method to the test equation $y' = -\lambda y$ with $\lambda > 0$, whose exact solution decays. Explicit Euler gives $y_{n+1} = (1 - h\lambda)\,y_n$, which decays only if $|1 - h\lambda| < 1$, i.e.

$$
h < \frac{2}{\lambda}
$$

Beyond this limit the numerical solution oscillates and grows although the true one decays. For a stiff system, with widely different decay rates $\lambda_i$, the fastest rate dictates $h$ even after that component has died away. Implicit methods, such as backward Euler $y_{n+1} = y_n + h f(t_{n+1}, y_{n+1})$, are stable for all $h$ on this problem but require solving a nonlinear equation each step by [root finding](../core-algorithms/root-finding.md), typically with Newton's method.

**Dimensional check.** $h\lambda$ is dimensionless, since $\lambda$ has dimension $[T]^{-1}$.

**Limiting case.** As $h \to 0$ all these schemes reproduce $y' = f$, and rounding errors, which add up as $\sim\epsilon/h$ overall, eventually dominate.

## Use in physics

Numerical integration of Newton's equations, circuit dynamics, chemical kinetics and the time-dependent Schrödinger equation (after discretisation) all rely on these schemes. For conservative mechanical systems over long times, the [symplectic integrators](symplectic-integrators.md) are preferred.
