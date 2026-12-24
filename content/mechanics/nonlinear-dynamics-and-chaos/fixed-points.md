---
id: mechanics/nonlinear-dynamics-and-chaos/fixed-points
title: Fixed points
summary: Equilibrium states of a dynamical system, where the vector field vanishes, classified by linearisation into nodes, foci, saddles and centres according to the eigenvalues of the Jacobian.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/phase-space]
tags: [dynamical-systems, stability, linearization]
aliases: [punti fissi, punti di equilibrio]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Balance a pencil on its tip and hang another from a thread. Both can in principle stay still for ever, yet only one of them does. A **fixed point** is a state in which a system has no tendency to change, and the interesting question is what happens to states nearby: do they return, leave, or circle around? The key idea is that a smooth system, seen through a strong enough magnifying glass, looks linear, and linear systems can be solved completely. A few numbers, the eigenvalues of one matrix, then sort fixed points into a short list of types. These types are the landmarks around which a whole [phase portrait](phase-space.md) is drawn.

## Definition and linearisation

For an autonomous system $\dot{\vec x} = \vec f(\vec x)$ with state $\vec x\in\mathbb{R}^N$, a **fixed point** (or equilibrium) is a state $\vec x^*$ with

$$
\vec f(\vec x^*) = 0 .
$$

Write $\vec x = \vec x^* + \vec y$, with $\vec y$ a small displacement. Since $\vec x^*$ is constant, $\dot{\vec y} = \vec f(\vec x^* + \vec y)$. Taylor's formula for each component reads

$$
\dot y_i = f_i(\vec x^*) + \sum_j\left.\frac{\partial f_i}{\partial x_j}\right|_{\vec x^*}y_j + O(|\vec y|^2).
$$

The first term is zero by definition. Dropping the quadratic remainder leaves the linearised system

$$
\dot{\vec y} = A\,\vec y, \qquad A_{ij} = \left.\frac{\partial f_i}{\partial x_j}\right|_{\vec x^*},
$$

where $A$ is the **Jacobian matrix** at the fixed point. If $\vec u$ is an eigenvector, $A\vec u = \lambda\vec u$, then $\vec y = \vec u\,e^{\lambda t}$ is a solution, because $\dot{\vec y} = \lambda\vec y = A\vec y$. The eigenvalues $\lambda$ are rates, in $\unit{s^{-1}}$ when $t$ is in seconds. A negative real part means decay, a positive one growth, and an imaginary part oscillation. General solutions are treated under [linear systems of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md).

## What stability means

A fixed point is **Lyapunov stable** if trajectories that start close enough stay as close as one likes for all later times. It is **asymptotically stable** if, in addition, nearby trajectories converge to it. The bottom of a frictionless pendulum is stable but not asymptotically stable; friction makes it asymptotically stable.

The eigenvalues usually decide, for the full nonlinear system and not only for its linear approximation:

- if every eigenvalue of $A$ has negative real part, $\vec x^*$ is asymptotically stable;
- if at least one has positive real part, $\vec x^*$ is unstable.

A fixed point with no eigenvalue on the imaginary axis is called **hyperbolic**. For these the Hartman–Grobman theorem, quoted here without proof, says that a continuous change of coordinates turns the nonlinear trajectories near $\vec x^*$ into the linear ones. The linear picture is then qualitatively right, though only in some neighbourhood whose size the theorem does not give.

## Classification in the plane

For $N = 2$ the eigenvalues solve $\det(A - \lambda I) = 0$. Written out for a $2\times2$ matrix, this is

$$
\lambda^2 - \tau\lambda + \Delta = 0, \qquad \lambda_\pm = \tfrac12\left(\tau\pm\sqrt{\tau^2 - 4\Delta}\right),
$$

with trace $\tau = A_{11} + A_{22}$ and determinant $\Delta = A_{11}A_{22} - A_{12}A_{21}$. Comparing with $(\lambda - \lambda_+)(\lambda - \lambda_-) = 0$ shows that $\tau = \lambda_+ + \lambda_-$ and $\Delta = \lambda_+\lambda_-$. The signs now follow:

- $\Delta < 0$: real eigenvalues of opposite sign, a **saddle**, always unstable, with one incoming and one outgoing direction;
- $\Delta > 0$ and $\tau^2 > 4\Delta$: real eigenvalues of the same sign, a **node**;
- $\Delta > 0$ and $0 < \tau^2 < 4\Delta$: complex eigenvalues with non-zero real part, a **focus** or spiral;
- $\Delta > 0$ and $\tau = 0$: imaginary eigenvalues, a linear **centre** surrounded by closed orbits.

Nodes and foci are stable for $\tau < 0$ and unstable for $\tau > 0$. On the parabola $\tau^2 = 4\Delta$ the two eigenvalues coincide, and on $\Delta = 0$ one of them vanishes; these are the borders between types.

![Left: the plane of trace and determinant, with the parabola $\tau^2 = 4\Delta$ (dashed) separating nodes from foci. The points A to D belong to the pendulum example. Right: the linearised motion at each of them, with displacement across and velocity up. Dashed lines are eigenvector directions, solid curves are trajectories.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/trace-determinant-plane.svg)

## Worked example: the damped pendulum

A pendulum with damping rate $\gamma$ and small-swing frequency $\omega_0$ obeys $\dot\theta = \omega$, $\dot\omega = -\omega_0^2\sin\theta - \gamma\omega$. Fixed points need $\omega = 0$ and $\sin\theta = 0$, so they are the bottom $\theta^* = 0$ and the top $\theta^* = \pi$. The Jacobian is

$$
A = \begin{pmatrix} 0 & 1\\ -\omega_0^2\cos\theta^* & -\gamma\end{pmatrix}, \qquad \tau = -\gamma, \qquad \Delta = \omega_0^2\cos\theta^* .
$$

Take $\omega_0 = 2\unit{s^{-1}}$ and $\gamma = 1\unit{s^{-1}}$.

**Top** (point A in the figure). $\Delta = -4\unit{s^{-2}}$ gives a saddle, with $\lambda = (-1\pm\sqrt{17})/2 = 1.562$ and $-2.562\unit{s^{-1}}$. The first row of $A\vec u = \lambda\vec u$ says $u_2 = \lambda u_1$, so the eigenvectors are $(1,\lambda)$: the pendulum falls away along $\omega = 1.562\,(\theta - \pi)$. A tilt grows tenfold in $\ln 10/1.562 = 1.47\unit{s}$ while it remains small.

**Bottom** (point C). $\Delta = 4\unit{s^{-2}}$ and $\tau^2 - 4\Delta = -15$ give $\lambda = -0.5\pm1.936\,i\unit{s^{-1}}$, a stable focus. The period is $2\pi/1.936 = 3.245\unit{s}$, and each swing is smaller than the last by the factor $e^{-0.5\times3.245} = 0.197$. Integrating the full equation from rest at $0.2\unit{rad}$ gives a first return maximum of $0.0394\unit{rad}$, a ratio of $0.197$, so the linear prediction holds well at this amplitude.

**Limiting cases.** For $\gamma\to0$ the bottom becomes a centre (point D) with $\lambda = \pm2i\unit{s^{-1}}$, which is free oscillation at $\omega_0$. For $\gamma > 2\omega_0 = 4\unit{s^{-1}}$ the focus becomes a node: with $\gamma = 5\unit{s^{-1}}$ (point B), $\lambda = -1$ and $-4\unit{s^{-1}}$, and the pendulum creeps back without swinging.

## When linearisation is silent

A centre is not hyperbolic, so the terms that were dropped can decide its fate. Consider

$$
\dot x = -y + ax(x^2 + y^2), \qquad \dot y = x + ay(x^2 + y^2),
$$

with $a$ a constant. The Jacobian at the origin has eigenvalues $\pm i$ whatever $a$ is. Yet with $r^2 = x^2 + y^2$ one finds $r\dot r = x\dot x + y\dot y = ar^4$, so $\dot r = ar^3$. The origin attracts for $a < 0$, repels for $a > 0$, and is a true centre only for $a = 0$.

Two tools help here. A **Lyapunov function** $V$ is zero at $\vec x^*$, positive nearby, and never increases along the motion; its existence proves stability without solving anything. For the pendulum $V = \tfrac12\omega^2 + \omega_0^2(1 - \cos\theta)$ gives $\dot V = -\gamma\omega^2\le0$. The second tool is a conservation law. In a one-degree-of-freedom Hamiltonian system a linear centre is a strict minimum or maximum of $H$, and nearby trajectories are confined to the closed level curves around it, so the centre survives. No Hamiltonian fixed point can be asymptotically stable, since that would shrink phase-space volume.

## Common mistakes

- **Equating "fixed" with "stable".** Both pencils above are at fixed points.
- **Judging stability from one direction.** At a saddle some trajectories do approach; one growing eigenvalue is enough for instability.
- **Trusting a zero real part.** It means that the linear test gives no answer, not that the point is a centre.
- **Using these signs for iterated maps.** For $\vec x_{n+1} = \vec g(\vec x_n)$ a fixed point satisfies $\vec g(\vec x^*) = \vec x^*$ and is stable when the eigenvalues have modulus below $1$, as in the [logistic map](logistic-map.md).

## Connections

The general theory is continued in [stability of ODE solutions](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md), and the frictionless mechanical case in [small oscillations](../oscillations/small-oscillations.md). When a parameter pushes an eigenvalue across the imaginary axis, the type of the fixed point changes: that is a [bifurcation](bifurcations.md). An unstable focus surrounded by a stable [limit cycle](limit-cycles.md) is the simplest example of a system that never settles down.
