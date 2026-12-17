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

A fixed point of a dynamical system is a state that does not change in time. Fixed points are the simplest features of a [phase portrait](phase-space.md), and the behaviour of trajectories near them, found by linearisation, organises much of the portrait around them.

## Definition and linearisation

For an autonomous system $\dot{\vec x} = \vec f(\vec x)$ with state $\vec x\in\mathbb{R}^N$, a fixed point (equilibrium) is a state $\vec x^*$ with $\vec f(\vec x^*) = 0$. Writing $\vec x = \vec x^* + \vec y$ and expanding to first order in the displacement $\vec y$ gives the linearised system

$$
\dot{\vec y} = A\,\vec y, \qquad A_{ij} = \left.\frac{\partial f_i}{\partial x_j}\right|_{\vec x^*},
$$

where $A$ is the Jacobian matrix at the fixed point. Its solutions are combinations of $e^{\lambda t}$ for the eigenvalues $\lambda$ of $A$ (see [linear systems of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md)). A fixed point is **hyperbolic** if no eigenvalue has zero real part. The Hartman–Grobman theorem, stated here without proof, says that near a hyperbolic fixed point the nonlinear flow is related to the linear one by a continuous change of coordinates (a homeomorphism) that maps trajectories to trajectories. The linear analysis is then qualitatively exact; for non-hyperbolic points it can be misleading, and nonlinear terms decide.

## Stability

A fixed point is **Lyapunov stable** if every trajectory that starts close enough stays within any prescribed distance for all later times, and **asymptotically stable** if, in addition, nearby trajectories converge to it. If all eigenvalues of $A$ have negative real part the fixed point is asymptotically stable; if at least one has positive real part it is unstable. Both statements hold for the nonlinear system (the linearisation theorem of Lyapunov; compare [stability of ODE solutions](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md)). A complementary tool is a Lyapunov function $V(\vec x)$, positive near $\vec x^*$ and vanishing at it, with $\dot V = \nabla V\cdot\vec f\le 0$: its existence proves stability without solving anything.

## Classification in the plane

For $N = 2$ the eigenvalues are fixed by the trace $\tau = \operatorname{tr}A$ and the determinant $\Delta = \det A$, as $\lambda_\pm = \tfrac12\left(\tau\pm\sqrt{\tau^2 - 4\Delta}\right)$:

- $\Delta < 0$: real eigenvalues of opposite sign, a **saddle** (always unstable), with a stable and an unstable direction;
- $\Delta > 0$, $\tau^2 > 4\Delta$: real eigenvalues of the same sign, a **node**, stable if $\tau < 0$ and unstable if $\tau > 0$;
- $\Delta > 0$, $\tau^2 < 4\Delta$: complex eigenvalues, a **focus** (spiral), stable if $\tau < 0$, unstable if $\tau > 0$;
- $\Delta > 0$, $\tau = 0$: purely imaginary eigenvalues, a linear **centre**, surrounded by closed orbits.

A centre is not hyperbolic: small nonlinear terms can turn it into a slow stable or unstable spiral. In a Hamiltonian system, however, the eigenvalues come in pairs $\lambda$, $-\lambda$ (and, when complex, in quadruplets $\pm\lambda$, $\pm\bar\lambda$), because the linearised flow is symplectic. Hamiltonian fixed points are therefore never asymptotically stable. For one degree of freedom a non-degenerate equilibrium is either a saddle or a centre, and the centre survives the nonlinear terms: a linear centre is a strict maximum or minimum of $H$, so nearby trajectories are confined to the closed level curves around it.

## Worked example: the damped pendulum

The pendulum with damping, $\ddot\theta + \gamma\dot\theta + \omega_0^2\sin\theta = 0$, becomes with $\omega = \dot\theta$ the system $\dot\theta = \omega$, $\dot\omega = -\omega_0^2\sin\theta - \gamma\omega$. Its fixed points are $(\theta,\omega) = (0,0)$ and $(\pi,0)$ (modulo $2\pi$). The Jacobian is

$$
A = \begin{pmatrix} 0 & 1\\ -\omega_0^2\cos\theta^* & -\gamma\end{pmatrix}.
$$

At the bottom, $\tau = -\gamma$ and $\Delta = \omega_0^2$; at the top, $\Delta = -\omega_0^2 < 0$, a saddle. With $\omega_0 = 2\unit{s^{-1}}$ and $\gamma = 1\unit{s^{-1}}$ the bottom eigenvalues are $\lambda = -0.5\pm 1.936\,i\unit{s^{-1}}$, a stable focus: the pendulum swings with angular frequency $1.936\unit{s^{-1}}$ while the amplitude decays as $e^{-t/(2\unit{s})}$. At the top they are $\lambda = (-1\pm\sqrt{17})/2\unit{s^{-1}}$, that is $+1.562$ and $-2.562\unit{s^{-1}}$. **Limiting case:** for $\gamma\to 0$ the bottom becomes a centre with $\lambda = \pm 2i\unit{s^{-1}}$, the small-oscillation frequency $\omega_0$, and the top a saddle with $\lambda = \pm 2\unit{s^{-1}}$. When the damping exceeds $\gamma = 2\omega_0 = 4\unit{s^{-1}}$ the focus turns into a stable node and the pendulum creeps back without oscillating.
