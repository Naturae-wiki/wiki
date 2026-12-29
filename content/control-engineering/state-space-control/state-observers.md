---
id: control-engineering/state-space-control/state-observers
title: "State observers"
summary: "Estimating states that are not measured from a model corrected by the output, and the separation principle."
prerequisites: [control-engineering/state-space-control/pole-placement]
tags: [state-observer, luenberger-observer, separation-principle, output-feedback]
aliases: [osservatore dello stato, osservatore di Luenberger, stimatore asintotico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "State observer"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/State_observer
    license: CC-BY-SA-4.0
    note: "Compared: observer equation with the term Du, error equation with A - LC, free choice of eigenvalues if (A, C) is observable, independent choice of K and L."
---

A walker without satellite navigation estimates their position by counting steps from the last known point. The estimate drifts, but each landmark shows how wrong it is and lets them correct it. A **state observer** works in the same way. It runs a copy of the system model in the computer, fed with the same input as the real system. It compares the output that the model predicts with the output that the sensor measures, and uses the difference to push the estimate towards the truth. In this way it can supply states that no sensor measures, such as a velocity when only a position is available.

## The observer equation

Take the model with known matrices, $n$ states, one input and one output:

$$
\dot x = Ax + Bu, \qquad y = Cx .
$$

We know $u$ and $y$ at every instant, but not $x$. The estimate $\hat x$ is computed from

$$
\dot{\hat x} = A\hat x + Bu + L\,(y - C\hat x) .
$$

The first two terms are the model copy. The term $y - C\hat x$ is the **output error**: measured minus predicted. The column $L$, with $n$ entries, is the **observer gain**. The unit of its entry $l_i$ is the unit of $x_i$ per second, divided by the unit of $y$. This form is also called a Luenberger observer. If the output has a direct term, $y = Cx + Du$, the prediction becomes $C\hat x + Du$, and what follows is unchanged.

## The error has its own dynamics

Define the estimation error $e = x - \hat x$. Subtract the observer equation from the system equation:

$$
\dot e = Ax + Bu - A\hat x - Bu - L(Cx - C\hat x) = A(x - \hat x) - LC(x - \hat x) .
$$

The input cancels, because both the system and the copy receive it, and

$$
\dot e = (A - LC)\,e .
$$

If all eigenvalues of $A - LC$ have negative real part, the error decays to zero from any initial value, whatever the input does. This holds even if the system itself is unstable. Without correction, $L = 0$, the error follows $\dot e = Ae$: with an unstable system it generally grows.

Can we choose the eigenvalues freely? A matrix and its transpose have the same eigenvalues, and

$$
(A - LC)^\top = A^\top - C^\top L^\top .
$$

This has the form $A - BK$ of [pole placement](pole-placement.md), with $A^\top$ in place of $A$, $C^\top$ in place of $B$ and $L^\top$ in place of $K$. The eigenvalues can therefore be placed at will exactly when $(A^\top, C^\top)$ is controllable, which is the same as $(A, C)$ being [observable](controllability-and-observability.md). Transposing Ackermann's formula gives

$$
L = \varphi(A)\,\mathcal O^{-1}\begin{pmatrix} 0 \\ \vdots \\ 0 \\ 1 \end{pmatrix},
$$

where $\mathcal O$ is the observability matrix and $\varphi$ the desired characteristic polynomial of the error. If the system is only detectable, the hidden modes decay at their own rate and the others can be placed.

## The separation principle

Now use the estimate in the feedback law, $u = -K\hat x$. Since $\hat x = x - e$,

$$
\dot x = Ax - BK(x - e) = (A - BK)x + BKe .
$$

Put this together with the error equation:

$$
\begin{pmatrix} \dot x \\ \dot e \end{pmatrix} =
\begin{pmatrix} A - BK & BK \\ 0 & A - LC \end{pmatrix}
\begin{pmatrix} x \\ e \end{pmatrix} .
$$

The matrix is block triangular, so its characteristic polynomial is the product

$$
\det(sI - A + BK)\,\det(sI - A + LC) .
$$

This is the **separation principle**: the $2n$ closed-loop poles are the $n$ chosen for the state feedback and the $n$ chosen for the observer. One can design $K$ as if the state were measured, design $L$ on its own, and join the two. If each part is stable, the whole is stable. The result assumes that the model in the observer is exact.

The poles separate, but the motion does not. The term $BKe$ shows that an estimation error disturbs the state until it has died out.

## Worked example: a pendulum with only an angle sensor

Take the balanced pendulum of the page on pole placement, with $x = (\theta, \dot\theta)$, the pivot acceleration as input, and a sensor for the tilt $\theta$ only. In SI units

$$
A = \begin{pmatrix} 0 & 1 \\ 19.62 & 0 \end{pmatrix}, \quad
B = \begin{pmatrix} 0 \\ -2 \end{pmatrix}, \quad
C = \begin{pmatrix} 1 & 0 \end{pmatrix}, \quad
K = \begin{pmatrix} -22.31 & -4 \end{pmatrix} .
$$

The gain $K$ puts the feedback poles at $-4 \pm 3\mathrm{j}\unit{s^{-1}}$, with $\mathrm{j}$ the imaginary unit. The rows $C$ and $CA = (0, 1)$ are independent, so the system is observable.

Choose observer poles three times faster, $-12 \pm 9\mathrm{j}$, so $\varphi(s) = s^2 + 24s + 225$. With $L = (l_1, l_2)^\top$,

$$
\det(sI - A + LC) = \begin{vmatrix} s + l_1 & -1 \\ l_2 - 19.62 & s \end{vmatrix} = s^2 + l_1s + l_2 - 19.62 .
$$

Matching coefficients gives $l_1 = 24\unit{s^{-1}}$ and $l_2 = 225 + 19.62 = 244.62\unit{s^{-2}}$.

Release the pendulum at rest from $\theta = 0.10\unit{rad}$, with the observer starting from $\hat x = 0$. The initial error in angle is $0.10\unit{rad}$. After $0.2\unit{s}$ it is $-0.014\unit{rad}$ (the estimate is now too high), and after about $0.34\unit{s}$ its size stays below $0.002\unit{rad}$. The price is visible in the figure: the tilt swings to $-0.036\unit{rad}$, while with a measured state it would reach only $-0.0015\unit{rad}$. The poles of the feedback are the same in both cases. The difference comes from the wrong initial estimate.

![Balanced pendulum stabilised with an angle sensor only. Left: the true tilt (solid) and the estimate (dashed), which starts from zero; the dotted line is the tilt if both states were measured. Right: angular velocity, which no sensor measures; the estimate first moves the wrong way, then joins the true value.](../../../figures/control-engineering/state-space-control/observer-estimate-converges.svg)

## How fast should the observer be?

A common starting point is to make the observer a few times faster than the feedback, so that the error dies out first. Going much faster has a cost, because $L$ multiplies the sensor noise too. If the sensor gives $y = Cx + \nu$ with noise $\nu$, the error obeys

$$
\dot e = (A - LC)\,e - L\nu .
$$

Suppose $\nu$ is a sine of amplitude $1\unit{mrad}$ at $100\unit{rad/s}$. With the gains above, it puts an oscillation of $2.4\unit{mrad/s}$ in the error of the velocity estimate. With observer poles twice as fast, $l_1 = 48$ and $l_2 = 919.62$, it becomes $8.9\unit{mrad/s}$. For comparison, differentiating the measured angle directly would give $100\unit{mrad/s}$. The observer replaces a derivative with a filtered estimate that uses the model, and a slower observer filters more.

## Checks, mistakes and connections

- **Limiting case.** If $\hat x(0) = x(0)$ and the model is exact, then $e = 0$ at all times. The controller behaves as with a measured state.
- **One state.** For $\dot x = ax$ and $y = cx$, the error decays as $e^{(a - lc)t}$. With $c = 0$ the gain has no effect.
- **Dimensions.** Here $l_1(y - \hat y)$ is in $\mathrm{rad/s}$ and $l_2(y - \hat y)$ in $\mathrm{rad/s^2}$, the units of $\dot{\hat\theta}$ and of the derivative of the velocity.
- **Forgetting the input.** The observer must receive the input that really acts. If the actuator saturates and the observer is given the unsaturated command, $u$ no longer cancels and the estimate is wrong.
- **Model errors.** With wrong matrices or an unknown constant disturbance, the error need not go to zero. One remedy is to add the disturbance to the state and estimate it as well.
- **Separation is not robustness.** In the example, multiply the input that reaches the pendulum by a factor $\gamma$, while the observer still assumes $\gamma = 1$. With the state measured, the loop is stable for every $\gamma > 0.44$. With the observer, it is stable only for $\gamma$ between about $0.62$ and $3.4$. The margins of the complete loop must be checked separately, as described for [gain and phase margins](../classical-control/gain-and-phase-margins.md).
- **Estimating what is measured.** The observer above also estimates $\theta$, which the sensor already gives. A reduced-order observer estimates only the missing states, but then the measurement noise reaches the feedback without filtering.

The choice of $L$ is a compromise between trusting the model and trusting the sensor. The [Kalman filter](kalman-filter.md) has the same predict-and-correct structure, and computes the gain from the statistics of the disturbances and of the noise. In a computer the observer runs in steps, as in [digital control](../digital-and-nonlinear-control/digital-control.md).
