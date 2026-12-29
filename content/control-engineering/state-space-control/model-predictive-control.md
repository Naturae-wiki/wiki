---
id: control-engineering/state-space-control/model-predictive-control
title: "Model predictive control"
summary: "Solving a constrained optimisation over a moving horizon at every step and applying only the first move."
prerequisites: [control-engineering/state-space-control/linear-quadratic-regulator, control-engineering/digital-and-nonlinear-control/digital-control]
tags: [control, mpc, optimal-control, constraints, quadratic-programming]
aliases: ["controllo predittivo", "controllo predittivo basato su modello", "controllo a orizzonte recessivo"]
references:
  - title: "Model predictive control"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Model_predictive_control
    license: CC-BY-SA-4.0
    note: "Checked: receding horizon, only the first step applied before sampling again, constraints, comparison with LQR, problems convex for linear but not always for nonlinear models."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A driver approaching a bend looks ahead, thinks of a plan (brake now, turn, then accelerate) and begins to carry it out. A moment later the view has changed a little, and the driver plans again. The old plan is never followed to the end. The driver also knows the limits: the brakes have a maximum force, and the road has edges. **Model predictive control** (MPC) works in the same way. At every sampling instant it uses a model to predict the future, finds the best sequence of control moves that respects the limits, applies the first move, and starts again.

Its main strength is the word *limits*. The [linear-quadratic regulator](linear-quadratic-regulator.md) gives the best linear feedback for a quadratic cost, but it does not know that a motor has a maximum force.

## The problem solved at every step

The model is a linear state equation sampled with period $T$, as in [digital control](../digital-and-nonlinear-control/digital-control.md):

$$
x_{k+1} = Ax_k + Bu_k .
$$

Here $x$ is the state, measured from the desired equilibrium, and $u$ the input. At the present instant the state $x_0$ is measured or estimated. We look $N$ steps ahead, the **horizon**, and choose $u_0, \dots, u_{N-1}$ to minimise

$$
J = \sum_{k=0}^{N-1}\left(x_k^\top Qx_k + u_k^\top Ru_k\right) + x_N^\top Px_N ,
$$

subject to the model and to limits such as

$$
|u_k| \le u_\text{max} , \qquad |v_k| \le v_\text{max} ,
$$

where $v$ stands for any state or output that must stay within bounds. The matrices $Q$ and $R$ weigh error and effort as in LQR. They are symmetric, with $x^\top Qx \ge 0$ for every $x$ and $u^\top Ru > 0$ for every $u \ne 0$. The last term is the **terminal cost**, with $x^\top Px \ge 0$. It stands for everything that happens after the horizon.

Only $u_0$ is applied. At the next instant the state is measured again and the whole problem is solved with the horizon moved one step forward. This is called a **receding horizon**. The new measurement is what makes MPC a feedback and not a fixed programme: a disturbance changes the measured state, and so the next plan.

## From prediction to a quadratic programme

The unknowns are the inputs, because the model gives the states. Apply it repeatedly:

$$
x_1 = Ax_0 + Bu_0, \qquad x_2 = A^2x_0 + ABu_0 + Bu_1, \qquad \dots
$$

Stack the predicted states in a column $X = (x_1, \dots, x_N)$ and the inputs in $U = (u_0, \dots, u_{N-1})$. Then

$$
X = \Phi x_0 + \Gamma U ,
$$

where row $i$ of $\Phi$ is $A^i$, and the block of $\Gamma$ in row $i$ and column $j$ is $A^{i-1-j}B$ for $j < i$ and zero otherwise, with $i = 1, \dots, N$ and $j = 0, \dots, N-1$. Collect the weights in block-diagonal matrices: $\bar Q$ with $Q$ repeated $N-1$ times and then $P$, and $\bar R$ with $R$ repeated $N$ times. Substituting,

$$
J = U^\top HU + 2x_0^\top F^\top U + \text{(terms without } U) , \qquad
H = \Gamma^\top\bar Q\,\Gamma + \bar R , \quad F = \Gamma^\top\bar Q\,\Phi .
$$

The cost is quadratic in $U$ and the limits are linear inequalities. This is a **quadratic programme**. The matrix $H$ is positive definite because $\bar R$ is, so $J$ is a bowl with one bottom. If any sequence satisfies the limits, there is exactly one best sequence, and standard algorithms find it reliably.

**Without limits** we set the gradient $2(HU + Fx_0)$ to zero and find $U = -H^{-1}Fx_0$. The first move is a constant matrix times $x_0$, so it is a linear state feedback. If $P$ is the solution of the discrete-time Riccati equation, $x_N^\top Px_N$ is exactly the best cost from step $N$ to infinity. Then $J$ is the infinite-horizon cost, and the first move is that of LQR for any $N$. MPC differs from LQR when a limit matters.

## A calculation by hand

Take one state and $x_{k+1} = x_k + u_k$, with $Q = R = 1$ and dimensionless quantities. The scalar Riccati equation is $P = 1 + P/(1+P)$, or $P^2 - P - 1 = 0$, so $P = 1.618$. The LQR gain is $P/(1+P) = 0.618$.

Let $|u| \le 1$, $x_0 = 3$ and $N = 2$. LQR asks for $u_0 = -1.854$, which is not allowed. Try $u_0 = -1$, which gives $x_1 = 2$. The best $u_1$ would be $-0.618 \times 2 = -1.236$, also not allowed, so $u_1 = -1$ and $x_2 = 1$. The cost is

$$
J = (9 + 1) + (4 + 1) + 1.618 \times 1 = 16.6 .
$$

Is $u_0 = -1$ really best? Keep $u_1 = -1$ and differentiate $J = 9 + u_0^2 + x_1^2 + 1 + P(x_1 - 1)^2$ with $x_1 = 3 + u_0$. The slope at $u_0 = -1$ is $-2 + 4 + 2P = 5.24$. It is positive, so $J$ would fall if $u_0$ could decrease further. The limit prevents this, and the optimum lies on it.

Apply $u_0 = -1$, measure $x = 2$ and plan again: again $-1$. At $x = 1$ the unlimited move $-0.618$ is allowed, and from then on MPC and LQR coincide.

## Example: the cart with limits

The LQR page returns a cart of $2.0\unit{kg}$ to its target with weights $q = 4\unit{m^{-2}}$ on position and $r = 1/64\unit{N^{-2}}$ on force. Sample it with $T = 0.10\unit{s}$ and multiply both weights by $T$, so that the sum approximates the integral. With a force constant between samples, position and velocity obey

$$
A = \begin{pmatrix} 1 & T \\ 0 & 1 \end{pmatrix}, \qquad
B = \begin{pmatrix} T^2/2m \\ T/m \end{pmatrix} = \begin{pmatrix} 0.0025 \\ 0.05 \end{pmatrix} .
$$

The discrete gain is $13.1\unit{N/m}$ on position and $7.24\unit{N\,s/m}$ on velocity, so from $1\unit{m}$ LQR starts with $13.1\unit{N}$. Now let the motor give at most $8\unit{N}$, and use $N = 20$, a horizon of $2\unit{s}$, with $P$ from the Riccati equation. We compare MPC with the simple remedy of cutting the LQR force at $8\unit{N}$.

- **From $1\unit{m}$, force limit only.** The two are practically identical, with $J = 2.28\unit{s}$. LQR without a limit would have $2.21\unit{s}$. Clipping is not always bad.
- **From $5\unit{m}$, force limit only.** Clipped LQR brakes too late and overshoots by $0.58\unit{m}$. MPC foresees that braking will be limited too, reaches full braking force $0.1\unit{s}$ earlier, and overshoots by $0.20\unit{m}$. It is within $2\unit{cm}$ after $3.3\unit{s}$ instead of $4.2\unit{s}$.
- **From $1\unit{m}$, with a speed limit of $0.8\unit{m/s}$.** Clipped LQR reaches $1.26\unit{m/s}$, since nothing tells it about speed. MPC accelerates to $0.8\unit{m/s}$, coasts, and brakes. The cost rises to $2.51\unit{s}$.

![Cart of 2 kg with a force limit of 8 N (dotted), under LQR with its output clipped (dashed) and under MPC (solid). Left: from 5 m, position x and force u. MPC begins to brake earlier and overshoots less. Right: from 1 m, with an added speed limit of 0.8 m/s for MPC, velocity v and force u. MPC coasts at the limit, which clipped LQR exceeds.](../../../figures/control-engineering/state-space-control/mpc-cart-with-limits.svg)

## Stability and feasibility

An optimal plan over a short horizon can be a poor policy, because the plan ignores what comes after. Remove the terminal cost from the cart, putting $P = Q$. With $N = 20$ the unlimited loop is almost the same as LQR. With $N = 2$ the largest eigenvalue is $0.992$, a decay time of about $13\unit{s}$: pushing costs effort now, and the benefit lies beyond the horizon. For other plants a short horizon can even make the loop unstable.

A terminal cost cures this. Take $P$ from the Riccati equation. Suppose that in some region around the target the LQR feedback respects all limits and never leads out of the region, and require the plan to end there. After one step, the rest of the old plan followed by one LQR move is an allowed new plan. Its cost is lower than the old one by the stage cost $x_0^\top Qx_0 + u_0^\top Ru_0$ just paid. The new optimum is at least as good, so the optimal cost falls at every step where the stage cost is not zero, and acts as a [Lyapunov function](../digital-and-nonlinear-control/lyapunov-stability.md). The argument assumes an exact model and no disturbance.

The second danger is **infeasibility**: no sequence satisfies the limits. In the cart, $8\unit{N}$ changes the velocity by at most $0.4\unit{m/s}$ per step. If a knock brings it to $1.3\unit{m/s}$, the limit of $0.8\unit{m/s}$ cannot be met at the next step, and the programme has no solution. The usual remedy is to make limits on states *soft*, allowing a violation at a high cost. Limits on actuators stay hard, because they are physical.

## Checks, mistakes and connections

- **Limits far away.** If no limit is active in any plan and $P$ solves the Riccati equation, MPC must reproduce the LQR gain. This is a good test of a program.
- **Dimensions.** $\Gamma$ converts force into states and $H$ has the units of $R$ here, $\mathrm{N^{-2}}$ times seconds.
- **Applying the whole plan.** That is open-loop control, and disturbances then accumulate for $N$ steps.
- **Expecting zero steady error.** As with LQR, a constant disturbance leaves an error unless it is estimated and included in the model.
- **Forgetting the computing time.** The programme must be solved well within $T$. The delay may have to be included in the prediction.
- **Constraints hold at the samples.** Between them, and when the model is wrong, a limit on a state can be exceeded a little.

MPC needs a model, often from [system identification](../digital-and-nonlinear-control/system-identification.md), and the full state, often from a [Kalman filter](kalman-filter.md). With a nonlinear model the optimisation may have several local minima, and the simple guarantees above are lost. The prediction of effects still on their way is shared with the Smith predictor of [dead time and feedforward](../classical-control/time-delay-and-feedforward.md).
