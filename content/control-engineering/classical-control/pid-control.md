---
id: control-engineering/classical-control/pid-control
title: "PID control"
summary: "What the proportional, integral and derivative terms each do, tuning rules, integral windup and the filtering of the derivative."
prerequisites: [control-engineering/classical-control/transient-response, control-engineering/classical-control/steady-state-error]
tags: [control, pid, feedback, tuning]
aliases: ["controllore PID", "regolatore PID", "controllo proporzionale-integrale-derivativo"]
references:
  - title: "Proportional-integral-derivative controller"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Proportional%E2%80%93integral%E2%80%93derivative_controller
    license: CC-BY-SA-4.0
    note: "Checked: roles of the three terms, Ziegler-Nichols settings from Ku and Tu, integral windup and its remedies, need to filter the derivative."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine keeping a shower at the right temperature. You turn the tap further the colder the water feels: a reaction to the *present* error. If the water stays slightly cold for a while, you keep adding a little more: a reaction to the *past*, accumulated error. If it is warming fast, you ease off before it gets too hot: a reaction to where the error is *going*. A **PID controller** adds these three reactions, called proportional, integral and derivative. It needs only the error signal and three numbers, not a detailed model of the process.

## The control law

Let $r(t)$ be the setpoint, $y(t)$ the measured output and $e(t) = r(t) - y(t)$ the error. The controller output $u(t)$ is

$$
u(t) = K_p\left[e(t) + \frac{1}{T_i}\int_0^t e(t')\,\dd t' + T_d\,\frac{\dd e}{\dd t}\right] .
$$

$K_p$ is the **proportional gain**, in units of $u$ divided by units of $y$. $T_i$ is the **integral time** and $T_d$ the **derivative time**, both in $\mathrm{s}$. With zero initial conditions, the Laplace transform replaces the integral by $1/s$ and the derivative by $s$, so the transfer function is

$$
C(s) = \frac{U(s)}{E(s)} = K_p\left(1 + \frac{1}{T_i s} + T_d s\right) .
$$

This is the **standard form**. The **parallel form** uses three separate gains, $C = K_p + K_i/s + K_d s$, with $K_i = K_p/T_i$ and $K_d = K_pT_d$. Leaving out terms gives P, PI and PD controllers.

## What each term does

**Proportional.** A larger $K_p$ gives a stronger and usually faster reaction. Alone, it generally leaves an error. Take a stable plant with steady gain $G_0$ and a constant load $d$ added to its input. At rest $y = G_0(K_pe + d)$, and with $y = r - e$

$$
e = \frac{r - G_0 d}{1 + K_pG_0} .
$$

The error falls as $K_p$ grows but does not vanish, except when the load happens to supply what is needed. Too much gain makes many plants oscillate, so it cannot be raised without limit.

**Integral.** Suppose the loop is stable and settles to constant values. Then $u$ is constant, so its derivative is zero:

$$
0 = \dot u = K_p\left[\dot e + \frac{e}{T_i} + T_d\ddot e\right] = \frac{K_p}{T_i}\,e ,
$$

because $\dot e = \ddot e = 0$. Hence $e = 0$, whatever the plant gain or the constant load. The integral holds the value of $u$ needed at zero error. This is the effect of the extra integrator described in [steady-state error and system type](steady-state-error.md). The price is phase lag: the angle of $1 + 1/(\mathrm{j}\omega T_i)$ is $-\arctan[1/(\omega T_i)]$, where $\mathrm{j}$ is the imaginary unit and $\omega$ the angular frequency in $\mathrm{rad/s}$. A short $T_i$ therefore reduces damping.

**Derivative.** For slow changes $e(t) + T_d\dot e(t) \approx e(t + T_d)$, the first-order Taylor expansion: the PD part acts on a prediction of the error $T_d$ ahead. It adds phase lead and, used moderately, damping. It gives nothing when the error is constant, so it cannot remove a steady error.

## Tuning: a worked example

Take the plant $G(s) = 1/(s+1)^3$, three lags of $1\unit{s}$ each, with $s$ in $\mathrm{rad/s}$ and dimensionless signals. The **Ziegler-Nichols ultimate-gain rule** uses two numbers. With P control only, raise the gain until the loop oscillates steadily. That gain is $K_u$ and the period is $T_u$.

Here they can be calculated. The closed-loop poles satisfy $(s+1)^3 + K = 0$, or $s^3 + 3s^2 + 3s + 1 + K = 0$. A steady oscillation is a root $s = \mathrm{j}\omega$. Separating real and imaginary parts,

$$
1 + K - 3\omega^2 = 0, \qquad 3\omega - \omega^3 = 0 .
$$

The second gives $\omega = \sqrt3\unit{rad/s}$ and the first $K_u = 3\cdot3 - 1 = 8$. The period is $T_u = 2\pi/\sqrt3 = 3.63\unit{s}$. The rule then gives:

| Controller | $K_p$ | $T_i$ | $T_d$ | Here |
|---|---|---|---|---|
| P | $0.5K_u$ | | | $K_p = 4$ |
| PI | $0.45K_u$ | $T_u/1.2$ | | $K_p = 3.6$, $T_i = 3.02\unit{s}$ |
| PID | $0.6K_u$ | $T_u/2$ | $T_u/8$ | $K_p = 4.8$, $T_i = 1.81\unit{s}$, $T_d = 0.45\unit{s}$ |

The upper panel of the figure shows a unit setpoint step at $t = 0$, then a constant load of $1$ added at the plant input at $t = 25\unit{s}$.

- **P** settles at $y = 0.80$, as the formula predicts: $e = 1/(1+4) = 0.2$. The load then shifts the output by $1/(1+4) = 0.2$. It ends at $1.0$ only by coincidence, because this particular load equals the input needed to hold $y = 1$.
- **PI** removes the error but oscillates for a long time, with a peak of $1.56$.
- **PID** peaks at $1.52$ and stays within $5\%$ of the setpoint after $7.5\unit{s}$. The load pushes it off by $0.19$, against $0.33$ for PI.

An overshoot of about $50\%$ is too much for many uses. The rule is a starting point: lowering $K_p$ and lengthening $T_i$ usually gives a calmer loop. Not every process may safely be brought to steady oscillation, so other methods use a step test or a model instead.

![Control of the plant $1/(s+1)^3$. Top: a unit setpoint step, then a load step at 25 s, with P (dotted), PI (dashed) and PID (solid) tuned by the Ziegler-Nichols rule. P leaves an error of 0.2 before the load; PI and PID remove it. Bottom: the same PID with its output limited to 1.2 in size. With the integrator always on (solid) the plant output $y$ stays near 1.2 for many seconds; stopping the integrator at the limit (dashed) avoids this.](../../../figures/control-engineering/classical-control/pid-step-and-windup.svg)

## Two practical problems

**Integral windup.** Real actuators have limits: a valve cannot open beyond fully open. When $u$ is stuck at its limit, the loop is in effect open, but the integral goes on growing. It must later be unwound by an error of the opposite sign, which means an overshoot. In the lower panel $|u|$ is limited to $1.2$, while holding $y = 1$ needs $u = 1$. With the integrator always on, the actuator stays at its limit for $13.9\unit{s}$, although $y$ passes the setpoint at $4.6\unit{s}$, and the output climbs to $1.20$. If integration is stopped while the output is saturated and the error would push it further (**conditional integration**), the actuator leaves the limit after $2.7\unit{s}$ and the overshoot is $0.4\%$. Another remedy, **back-calculation**, feeds the difference between limited and unlimited output back into the integrator.

**Derivative noise and kick.** The gain of the derivative term is $K_pT_d\omega$, which grows without limit with frequency, so rapid measurement noise is amplified. The usual cure is a low-pass filter:

$$
T_d s \;\rightarrow\; \frac{T_d s}{1 + T_d s/N_f} .
$$

For $\omega \ll N_f/T_d$ the denominator is about $1$ and the term still differentiates. For $\omega \gg N_f/T_d$ it tends to the constant $N_f$. The simulations use $N_f = 10$, so the gain of the derivative term is at most $K_pN_f = 48$ and the corner is at $N_f/T_d = 22\unit{rad/s}$. The filter adds lag, so it should not be made too slow. A sudden setpoint change makes $\dot e$ very large, the **derivative kick**. Using $-\dot y$ instead of $\dot e$ avoids it and, for a constant setpoint, changes nothing else, since then $\dot e = -\dot y$. The simulations do this too.

## Checks and common mistakes

- **Dimensions.** $\int e\,\dd t/T_i$ and $T_d\,\dot e$ both have the units of $e$, so the bracket is consistent.
- **Limits.** For $T_i \to \infty$ and $T_d \to 0$ the law reduces to P control.
- **Mixing the two forms.** In the example $K_i = 4.8/1.814 = 2.65\unit{s^{-1}}$ and $K_d = 2.18\unit{s}$. Entering $T_i$ where a device expects $K_i$ gives a different controller. In the standard form, changing $K_p$ also changes $K_i$ and $K_d$.
- **"The integral makes any loop accurate."** The argument assumed a stable loop, constant $r$ and $d$, and an actuator away from its limits.
- **Wrong sign.** If the output falls when $u$ rises, as in cooling, $K_p$ must be negative. Otherwise the feedback is positive.

Three parameters cannot suit every plant. A long dead time or a lightly damped resonance limits what a PID can do; [dead time, feedforward and cascade control](time-delay-and-feedforward.md) treats some remedies. Overshoot and settling time are defined in [transient response](transient-response.md). In the frequency domain, PI and filtered PD are close relatives of [lag and lead compensators](lead-and-lag-compensators.md), and [digital control](../digital-and-nonlinear-control/digital-control.md) shows how the law is computed at discrete times.
