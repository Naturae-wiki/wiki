---
id: analysis/complex-analysis/cauchy-riemann-equations
title: Cauchy-Riemann equations
summary: The pair of partial differential equations that the real and imaginary parts of a holomorphic function must satisfy.
prerequisites: [analysis/complex-analysis/holomorphic-functions]
tags: [complex-analysis, pde, harmonic-functions]
aliases: [equazioni di Cauchy-Riemann]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The requirement that the derivative of a complex function does not depend on the direction of approach can be translated into two real partial differential equations linking the real and imaginary parts of the function.

## The equations

Write $z = x + iy$ and $f(z) = u(x,y) + i\,v(x,y)$ with $u$, $v$ real. If $f$ is [holomorphic](holomorphic-functions.md), compute the derivative along the real direction ($h = \Delta x$) and along the imaginary direction ($h = i\,\Delta y$):

$$
f' = u_x + i\,v_x, \qquad f' = \frac{1}{i}\left(u_y + i\,v_y\right) = v_y - i\,u_y .
$$

Equating real and imaginary parts gives the **Cauchy-Riemann equations**

$$
u_x = v_y, \qquad u_y = -v_x .
$$

Conversely, if $u$ and $v$ have continuous first partial derivatives that satisfy these equations in an open set, then $f = u + iv$ is holomorphic there. In polar coordinates $z = re^{i\theta}$ they read $u_r = v_\theta/r$ and $v_r = -u_\theta/r$.

## Harmonic conjugates

Differentiating the equations once more, $u_{xx} = v_{yx} = v_{xy} = -u_{yy}$, so

$$
u_{xx} + u_{yy} = 0, \qquad v_{xx} + v_{yy} = 0 .
$$

Both $u$ and $v$ are harmonic, i.e. solve the [Laplace equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) in two dimensions. Given a harmonic $u$, the function $v$ with which it forms a holomorphic function is called its **harmonic conjugate**, determined up to an additive constant. The gradients $\nabla u = (u_x, u_y)$ and $\nabla v = (v_x, v_y) = (-u_y, u_x)$ are perpendicular, so the level curves $u = \text{const}$ and $v = \text{const}$ cross at right angles wherever $f' \ne 0$.

**Example 1.** For $f = z^3 = (x + iy)^3$ we get $u = x^3 - 3xy^2$, $v = 3x^2y - y^3$. Then $u_x = 3x^2 - 3y^2 = v_y$ and $u_y = -6xy = -v_x$, as required. Starting only from $u$, integrate $v_y = u_x = 3x^2 - 3y^2$ to get $v = 3x^2y - y^3 + g(x)$; the second equation $v_x = 6xy + g' = -u_y = 6xy$ gives $g' = 0$.

The figure draws the level curves of these $u$ and $v$. At the point $(1, 0.25)$ the gradients are $\nabla u = (2.81, -1.50)$ and $\nabla v = (1.50, 2.81)$, of equal length $3|z|^2 \approx 3.19 = |f'(z)|$ and perpendicular, as the Cauchy-Riemann equations demand; the two families meet at right angles everywhere except at $z = 0$, where $f'(0) = 0$ and the zero levels of $u$ and $v$, six straight lines through the origin, meet at $30^\circ$ intervals.

![Level curves of u = x³ − 3xy² (solid) and v = 3x²y − y³ (dashed), the real and imaginary parts of z³, crossing at right angles except at the origin; at (1, 0.25) the gradients of u and v are perpendicular and of equal length](../../../figures/analysis/complex-analysis/cube-level-curves.svg)

**Example 2.** For $f = \bar z$, $u = x$, $v = -y$: $u_x = 1$ but $v_y = -1$, so the first equation fails and $\bar z$ is not holomorphic, in agreement with a direct check.

## Use in physics

In two-dimensional electrostatics, $\phi$ is harmonic away from charges, so $\phi$ can be the real part of a **complex potential** $\Omega(z) = \phi + i\psi$. The curves $\phi = \text{const}$ are equipotentials and $\psi = \text{const}$ are field lines, which are orthogonal. The same applies to the velocity potential and stream function of two-dimensional ideal flow, with $\Omega' = v_x - iv_y$ giving the velocity. That $\nabla u$ and $\nabla v$ are perpendicular and also of equal length is why holomorphic maps with $f'\ne 0$ preserve angles (conformal maps). Integrating holomorphic functions is the subject of the [Cauchy integral theorem](cauchy-integral-theorem-and-formula.md).
