---
id: differential-equations/ordinary-differential-equations/stability-of-ode-solutions
title: Stability of ODE solutions
summary: Classification of fixed points and the behavior of nearby solutions via linearization and Lyapunov ideas.
prerequisites: [differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [ode, stability, fixed-points, linearization]
aliases: [stabilità delle soluzioni di equazioni differenziali, stabilità di Lyapunov]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Often one does not need the full solution of an ODE, only whether a state persists or is destroyed by small disturbances. Stability analysis answers this for equilibria of autonomous systems $\dot{\vec x}=\vec f(\vec x)$, where the right-hand side does not depend explicitly on time.

## Fixed points and stability

A fixed point $\vec x_*$ satisfies $\vec f(\vec x_*)=\vec0$. It is stable (in the sense of Lyapunov) if solutions starting close enough stay close for all later times, and asymptotically stable if in addition they converge to $\vec x_*$. Otherwise it is unstable.

## Linearization

Write $\vec x=\vec x_*+\vec\eta$ with $\vec\eta$ small. Expanding $\vec f$ gives $\dot{\vec\eta}\approx J\vec\eta$, where $J_{ij}=\partial f_i/\partial x_j$ is the Jacobian matrix evaluated at $\vec x_*$. This is a [linear system](linear-systems-of-odes.md) with solutions $e^{\lambda t}$, where $\lambda$ are the eigenvalues of $J$. If all eigenvalues have negative real parts, the fixed point is asymptotically stable; if any has a positive real part it is unstable; if the largest real part is zero the linearization is inconclusive and nonlinear terms decide. For hyperbolic points, with no zero real parts, the Hartman-Grobman theorem says more: near $\vec x_*$ the nonlinear flow is a continuous deformation of the linear one.

## Classification in the plane

For $n=2$, let $\tau=\operatorname{tr}J$ and $\Delta=\det J$, so that $\lambda=\tfrac12\big(\tau\pm\sqrt{\tau^2-4\Delta}\big)$.

- $\Delta<0$: real eigenvalues of opposite sign, a saddle (unstable).
- $\Delta>0$, $\tau^2>4\Delta$: real eigenvalues of the same sign, a node, stable if $\tau<0$.
- $\Delta>0$, $\tau^2<4\Delta$: complex eigenvalues, a spiral, stable if $\tau<0$.
- $\tau=0$, $\Delta>0$: purely imaginary, a centre, which is neutrally stable in the linear approximation.

## Lyapunov functions

If a function $V(\vec x)$ has a strict minimum at $\vec x_*$ and $\dot V=\nabla V\cdot\vec f\le0$ nearby, then $\vec x_*$ is stable. If $\dot V<0$ except at $\vec x_*$, it is asymptotically stable. For a mechanical system, the energy is often a function of the first kind: friction makes $\dot E<0$ while the system moves, but $\dot E=0$ wherever the velocity vanishes, so the energy alone proves stability. Asymptotic stability then follows from LaSalle's invariance principle, because the system cannot stay at zero velocity away from equilibrium.

**Example 1.** The damped pendulum $\ddot\theta+\gamma\dot\theta+\omega_0^2\sin\theta=0$ with $\gamma=1\unit{s^{-1}}$ and $\omega_0=2\unit{s^{-1}}$. Set $x_1=\theta$, $x_2=\dot\theta$. At $\theta_*=0$: $J=\begin{pmatrix}0&1\\-4&-1\end{pmatrix}$, $\tau=-1$, $\Delta=4$, $\tau^2-4\Delta=-15<0$: a stable spiral, with $\lambda=-\tfrac12\pm\tfrac{i}{2}\sqrt{15}$. At $\theta_*=\pi$: $J=\begin{pmatrix}0&1\\4&-1\end{pmatrix}$, $\Delta=-4<0$: a saddle, so the inverted pendulum is unstable.

**Example 2.** For $\dot x=x-x^3$ the fixed points are $x_*=0,\pm1$. With $f'=1-3x^2$: $f'(0)=1>0$ (unstable) and $f'(\pm1)=-2<0$ (stable).

**Limiting case.** With $\gamma=0$ the pendulum at $\theta_*=0$ has $\tau=0$ and a centre, which the energy $E=\tfrac12\dot\theta^2+\omega_0^2(1-\cos\theta)$ confirms is stable because it is conserved.
