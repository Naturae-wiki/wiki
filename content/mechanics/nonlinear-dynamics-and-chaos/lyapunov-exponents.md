---
id: mechanics/nonlinear-dynamics-and-chaos/lyapunov-exponents
title: Lyapunov exponents
summary: Average exponential rates at which nearby trajectories separate or approach, whose largest value measures sensitivity to initial conditions and sets the horizon of predictability.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/phase-space]
tags: [chaos, dynamical-systems, stability]
aliases: [esponenti di Lyapunov]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Lyapunov exponents measure how fast two trajectories that start very close to each other separate. Linear stability at a [fixed point](fixed-points.md) is governed by the eigenvalues of a single matrix; Lyapunov exponents extend that idea to arbitrary trajectories by averaging the local stretching along the whole orbit. A positive largest exponent is the standard quantitative definition of chaos.

## Definition

For a flow $\dot{\vec x} = \vec f(\vec x)$ in an $N$-dimensional [phase space](phase-space.md), an infinitesimal displacement $\delta\vec x$ from a reference trajectory $\vec x(t)$ evolves by the linearised equation

$$
\frac{\dd}{\dd t}\delta\vec x = A\big(\vec x(t)\big)\,\delta\vec x, \qquad A_{ij} = \frac{\partial f_i}{\partial x_j},
$$

where the Jacobian $A$ is evaluated along the trajectory. The largest Lyapunov exponent is

$$
\lambda_1 = \lim_{t\to\infty}\frac1t\ln\frac{|\delta\vec x(t)|}{|\delta\vec x(0)|},
$$

for a generic initial displacement. Following the growth of $k$-dimensional volumes spanned by $k$ displacements gives the sum $\lambda_1 + \dots + \lambda_k$, and so the whole **spectrum** $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_N$. For a one-dimensional map $x_{n+1} = g(x_n)$ the definition reduces to the orbit average $\lambda = \lim_{n\to\infty}\frac1n\sum_{j=0}^{n-1}\ln|g'(x_j)|$. The Oseledets multiplicative ergodic theorem, stated here without proof, guarantees that these limits exist and take the same values for almost every initial condition with respect to an ergodic invariant measure; the limit can fail to exist on exceptional orbits.

## Properties

- **Volume.** The sum of all exponents is the long-time average of the divergence $\nabla\cdot\vec f$, the rate of change of phase-space volume. It is zero for Hamiltonian systems and negative for dissipative ones.
- **Hamiltonian pairing.** For a Hamiltonian flow the exponents come in pairs $\pm\lambda_i$, a consequence of the symplectic structure; energy conservation and the flow direction then force at least two exponents to vanish.
- **Flow direction.** For a bounded trajectory of a flow that does not end on a fixed point, one exponent is zero: a displacement along the trajectory is just a shift in time and neither grows nor decays exponentially.
- **Fixed points.** On a fixed point the exponents are the real parts of the Jacobian's eigenvalues.

A trajectory is called chaotic when it is bounded and $\lambda_1 > 0$. Exponential divergence alone is not enough: near a saddle, trajectories also separate exponentially but then leave the region.

## Predictability horizon

If the initial state is known with an error $\delta_0$ and the forecast becomes useless when the error reaches a tolerance $\Delta$, then, since errors grow as $\delta_0 e^{\lambda_1 t}$, the useful forecast time is about

$$
t_\text{p}\approx\frac1{\lambda_1}\ln\frac{\Delta}{\delta_0}.
$$

The logarithm makes the horizon depend only weakly on precision: improving the initial measurement a thousandfold adds just $\ln 1000/\lambda_1\approx 6.9/\lambda_1$ to the horizon. **Dimensional check:** $\lambda_1$ is an inverse time for flows, so $t_\text{p}$ is a time; for maps it is per iteration.

## Worked examples and computation

**Logistic map at $r = 4$.** For $x_{n+1} = 4x_n(1 - x_n)$, a conjugacy to the tent map, which stretches every interval by a factor 2, gives $\lambda = \ln 2\approx 0.693$ per iteration. Averaging $\ln|4 - 8x_n|$ over $10^6$ iterations reproduces $0.6931$.

**Lorenz system.** The equations $\dot x = \sigma(y - x)$, $\dot y = x(\rho - z) - y$, $\dot z = xy - \beta z$, with the classic parameters $\sigma = 10$, $\rho = 28$, $\beta = 8/3$, have a constant divergence $-(\sigma + 1 + \beta) = -13.667$. The numerically computed spectrum is about $(0.906,\ 0,\ -14.572)$, whose sum $-13.666$ agrees with the divergence, as the volume rule requires. With $\delta_0 = 10^{-6}$ and $\Delta = 1$, the horizon is $t_\text{p}\approx\ln(10^6)/0.906 = 13.8/0.906\approx 15$ time units. Halving $\delta_0$ adds only $\ln 2/0.906\approx 0.77$ time units.

**Numerical method.** In practice one integrates the trajectory together with $k$ tangent vectors and, every few steps, re-orthonormalises them by the Gram–Schmidt procedure, accumulating the logarithms of the stretching factors (the Benettin algorithm). Without renormalisation the vectors would overflow and collapse onto the most unstable direction. The spectrum also feeds the Kaplan–Yorke estimate of the dimension of [strange attractors](strange-attractors.md).
