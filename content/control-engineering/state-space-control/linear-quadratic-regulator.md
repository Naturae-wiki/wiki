---
id: control-engineering/state-space-control/linear-quadratic-regulator
title: "Linear-quadratic regulator"
summary: "The state feedback that minimises a quadratic cost of error and effort, from the Riccati equation."
prerequisites: [analysis/variational-and-asymptotic-methods/lagrange-multipliers, control-engineering/state-space-control/pole-placement]
tags: [optimal-control, state-feedback, riccati-equation, lqr]
aliases: [regolatore lineare quadratico, controllo ottimo LQ]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Linear–quadratic regulator"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linear%E2%80%93quadratic_regulator
    license: CC-BY-SA-4.0
    note: "Checked: cost with state and control weights, algebraic Riccati equation for infinite horizon, differential one solved backward for finite horizon, simulation tuning, links to Kalman filter and MPC."
---

A cart has stopped one metre away from where it should be. A strong push brings it back quickly but asks a lot of the motor; a gentle push is cheap but slow. [Pole placement](pole-placement.md) lets us choose how fast the return is, but it does not say which speed is worth its price. The **linear-quadratic regulator** (LQR) starts from the price. We say how much we dislike error and how much we dislike effort, and the mathematics returns the feedback that makes the total as small as possible.

## The problem and its solution

The system is a linear, time-invariant [state-space model](state-space-models.md) $\dot x = Ax + Bu$, with state $x$ measured from the desired equilibrium $x = 0$. The cost to minimise is

$$
J = \int_0^\infty \left(x^\top Qx + u^\top Ru\right)\dd t .
$$

The matrix $Q$ is symmetric with $x^\top Qx \ge 0$ for every $x$, and it weighs the error. The matrix $R$ is symmetric with $u^\top Ru > 0$ for every $u \ne 0$, and it weighs the effort. The squares make errors of either sign count, and they punish one large deviation more than several small ones with the same sum. The units of the weights are chosen so that all terms can be added. If the integrand is a pure number, $J$ is in seconds.

The minimum is reached by a constant state feedback:

$$
u = -Kx, \qquad K = R^{-1}B^\top P ,
$$

where $P$ is a symmetric matrix that solves the **algebraic Riccati equation**

$$
A^\top P + PA - PBR^{-1}B^\top P + Q = 0 .
$$

This equation is quadratic in $P$ and has several solutions. The one we need makes $A - BK$ stable, that is, puts all its eigenvalues in the left half-plane. Two conditions guarantee that it exists, is unique and has $x^\top Px \ge 0$: the input can reach every unstable mode, and every mode that does not decay shows up in $x^\top Qx$. In the language of [controllability and observability](controllability-and-observability.md), $(A, B)$ is stabilisable and $(Q^{1/2}, A)$ is detectable.

## Why this feedback is optimal

Let $P$ be the stabilising solution, and follow $x^\top Px$ along any motion:

$$
\frac{\dd}{\dd t}\left(x^\top Px\right) = \dot x^\top Px + x^\top P\dot x = x^\top\left(A^\top P + PA\right)x + 2u^\top B^\top Px .
$$

Use the Riccati equation to replace $A^\top P + PA$ by $PBR^{-1}B^\top P - Q$. Since $B^\top P = RK$, we have $PBR^{-1}B^\top P = K^\top RK$, so

$$
\frac{\dd}{\dd t}\left(x^\top Px\right) = -x^\top Qx + x^\top K^\top RKx + 2u^\top RKx .
$$

Add and subtract $u^\top Ru$. The last two terms complete a square:

$$
x^\top Qx + u^\top Ru = -\frac{\dd}{\dd t}\left(x^\top Px\right) + (u + Kx)^\top R\,(u + Kx) .
$$

Integrate from $0$ to $\infty$. Under the detectability condition, a finite cost forces $x \to 0$, so the total derivative contributes only its value at the start, $x(0) = x_0$:

$$
J = x_0^\top Px_0 + \int_0^\infty (u + Kx)^\top R\,(u + Kx)\,\dd t .
$$

The first term does not depend on $u$. The second is never negative, and it is zero when $u = -Kx$. This proves the result, and it also shows what $P$ means: $x_0^\top Px_0$ is the smallest possible cost starting from $x_0$.

**Where the equation comes from.** The proof takes the Riccati equation as given. [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md) produce it. The state equation is a constraint at every instant, so its multiplier is a function of time, the vector $\lambda(t)$. Form $H = x^\top Qx + u^\top Ru + \lambda^\top(Ax + Bu)$. The stationarity conditions are

$$
\frac{\partial H}{\partial u} = 2Ru + B^\top\lambda = 0, \qquad
\dot\lambda = -\frac{\partial H}{\partial x} = -2Qx - A^\top\lambda .
$$

Try $\lambda = 2Px$ with constant $P$. The first condition gives $u = -R^{-1}B^\top Px$. The second becomes $2P(Ax + Bu) = -2Qx - 2A^\top Px$. Insert $u$ and require equality for every $x$: the result is the Riccati equation.

## Worked example: returning a cart

A cart of mass $m = 2.0\unit{kg}$ moves without friction under a force $u$. With position $x_1$ and velocity $x_2$,

$$
A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 \\ 1/m \end{pmatrix}, \qquad
Q = \begin{pmatrix} q & 0 \\ 0 & 0 \end{pmatrix}, \qquad R = r .
$$

Write $p_{11}$, $p_{12}$ and $p_{22}$ for the entries of $P$. The Riccati equation has three independent entries:

$$
q - \frac{p_{12}^2}{m^2r} = 0, \qquad p_{11} - \frac{p_{12}p_{22}}{m^2r} = 0, \qquad 2p_{12} - \frac{p_{22}^2}{m^2r} = 0 .
$$

The stabilising solution has the positive roots $p_{12} = m\sqrt{qr}$ and $p_{22} = m\sqrt{2rp_{12}}$. The gains are $k_1 = p_{12}/(mr)$ and $k_2 = p_{22}/(mr)$, or

$$
k_1 = \sqrt{\frac qr}, \qquad k_2 = \sqrt{2m\sqrt{\frac qr}} .
$$

A common first choice of weights is one over the square of the deviation we would accept. Accept $0.5\unit{m}$ and $8\unit{N}$: then $q = 1/0.5^2 = 4\unit{m^{-2}}$ and $r = 1/8^2 = 1/64\unit{N^{-2}}$, so $q/r = 256\unit{N^2/m^2}$. This gives $k_1 = 16\unit{N/m}$ and $k_2 = \sqrt{2 \times 2.0 \times 16} = 8.0\unit{N\,s/m}$.

The closed loop is $m\ddot x_1 + k_2\dot x_1 + k_1x_1 = 0$, a mass with an artificial spring and damper. Its natural frequency is $\omega_n = \sqrt{k_1/m} = 2.83\unit{rad/s}$, and its damping ratio is

$$
\zeta = \frac{k_2}{2\sqrt{mk_1}} = \frac{8.0}{2\sqrt{32}} = 0.707 .
$$

The eigenvalues are $-2 \pm 2\mathrm{j}\unit{s^{-1}}$, with $\mathrm{j}$ the imaginary unit. Released at rest from $1\unit{m}$, the cart overshoots by $4.3\%$. The cost is $J = p_{11} = 2.0\unit{s}$, since $p_{11} = p_{12}p_{22}/(m^2r) = 0.5 \times 0.25 \times 16$.

![Cart of 2 kg released from rest 1 m from its target. Left: position for three ratios of error weight to effort weight, in newtons squared per metre squared. A larger ratio gives a faster return with the same overshoot. Right: integral of squared position against integral of squared force. The curve collects all the LQR designs with only the position weighted; the dot is the example. The square and the triangle have the same natural frequency as the example but other damping ratios, and lie above the curve.](../../../figures/control-engineering/state-space-control/lqr-response-and-trade-off.svg)

The figure compares other designs. Keep $k_1 = 16\unit{N/m}$ but lower the damping ratio to $0.3$: the cost rises to $2.78\unit{s}$. Raise it to $1.5$: the cost is $2.59\unit{s}$. The second design does use less effort than the example, but the LQR curve passes below it: another choice of $q/r$ gives a smaller error for the same effort.

## Checks, mistakes and connections

- **Weights and speed.** Here $\omega_n = (q/r)^{1/4}/\sqrt m$. Making the return twice as fast needs a ratio $16$ times larger, and a starting force $4$ times larger.
- **The damping ratio.** For this cart with only the position weighted, $\zeta = 1/\sqrt2$ for all values of $q$, $r$ and $m$. A weight on the velocity raises it.
- **Dimensions.** $\sqrt{q/r}$ is in $\mathrm{N/m}$, as a stiffness must be. Multiplied by a mass, it is in $\mathrm{(N\,s/m)^2}$, so $k_2$ is a damping coefficient.
- **Limiting case.** For one state, $\dot x = ax + bu$, the closed-loop eigenvalue is $-\sqrt{a^2 + b^2q/r}$. If effort is very expensive, it tends to $-|a|$. A stable system is then left almost alone, while an unstable one gets the feedback that mirrors its eigenvalue about the imaginary axis.
- **Only ratios matter.** Multiplying $Q$ and $R$ by the same positive number multiplies $J$ and $P$, but leaves $K$ unchanged.
- **Optimal for what?** The gain is optimal for this model and this cost. If the weights do not express what you want, the optimum is not what you want either. In practice weights are adjusted after looking at simulations.
- **The accepted values are not limits.** In the example the force starts at $16\unit{N}$, twice the $8\unit{N}$ used to choose $r$. LQR does not enforce a maximum force.
- **Regulation, not tracking.** A constant disturbance leaves a constant error, as with a proportional and derivative controller. Adding the integral of the error as an extra state removes it, provided the enlarged system can be stabilised.

LQR needs the whole state. When only some outputs are measured, the feedback acts on the estimate from a [state observer](state-observers.md) or from a [Kalman filter](kalman-filter.md). When limits on force or position matter, [model predictive control](model-predictive-control.md) minimises a similar cost over a finite horizon with the constraints included. Over a finite horizon the gain varies with time, even for a system with constant coefficients: $P$ then follows a differential Riccati equation solved backwards from the final time.
