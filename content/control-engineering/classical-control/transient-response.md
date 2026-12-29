---
id: control-engineering/classical-control/transient-response
title: Transient response of first- and second-order systems
summary: "Rise time, overshoot and settling time of step responses, and how they follow from the time constant, damping ratio and natural frequency."
prerequisites: [signals-and-systems/linear-systems/poles-and-zeros, mechanics/oscillations/damped-oscillator]
tags: [control, step-response, damping, settling-time]
aliases: [risposta transitoria, risposta al gradino, sovraelongazione e tempo di assestamento]
references:
  - title: Overshoot (signal)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Overshoot_(signal)
    license: CC-BY-SA-4.0
    note: "Checked: definition of percentage overshoot for a step input, maximum value minus step value, divided by the step value. Formulas on this page are derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Ask a motor to turn a camera by ten degrees. It does not jump there. It may creep up slowly, or arrive fast, swing past the target and come back. What happens between the command and the final rest is the **transient response**, and most specifications of a control system are about it: how fast, how far past the target, how long until it is still. Three numbers read from the response to a sudden step answer these questions. For the two simplest systems they follow directly from the [poles](../../signals-and-systems/linear-systems/poles-and-zeros.md) of the transfer function.

## What is measured

Apply a step input to a stable system at rest, and let the output $y(t)$ settle at a final value $y_\infty$.

- **Rise time** $t_r$: the time to go from 10% to 90% of $y_\infty$. Some books use 0 to 100% for oscillating responses, so the definition must be stated.
- **Peak time** $t_p$: the time of the first maximum, if there is one.
- **Overshoot** $M_p = (y_\text{max} - y_\infty)/y_\infty$, usually given in percent.
- **Settling time** $t_s$: the time after which $y$ stays within a band around $y_\infty$, here $\pm2\%$. A $\pm5\%$ band is also common.

![Top: step response for damping ratio 0.4, with the 10% to 90% rise time, the peak time, the overshoot and the 2% settling time marked; dashed curves are the exponential envelope. Bottom: step responses for four damping ratios with the same natural frequency. Low damping rises quickly and oscillates, high damping creeps towards the final value.](../../../figures/control-engineering/classical-control/second-order-step-response.svg)

## First-order systems

One store of energy or matter gives $G(s) = K/(\tau s + 1)$, with static gain $K$ and time constant $\tau$ (in $\mathrm{s}$). For a unit step, $\tau\dot y + y = K$ with $y(0) = 0$, whose solution is

$$
y(t) = K\left(1 - e^{-t/\tau}\right).
$$

At $t = \tau$ the output has covered $1 - e^{-1} = 63.2\%$ of the way. The level $\alpha K$ is reached when $e^{-t/\tau} = 1 - \alpha$, that is at $t = -\tau\ln(1 - \alpha)$. Therefore

$$
t_r = \tau\ln\frac{1 - 0.1}{1 - 0.9} = \tau\ln 9 \approx 2.20\,\tau, \qquad
t_s = \tau\ln 50 \approx 3.91\,\tau .
$$

There is no overshoot, since the exponential never changes sign. The pole is at $s = -1/\tau$: the farther to the left, the faster the response.

## Second-order systems

The standard form, without zeros, is

$$
G(s) = \frac{K\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2} ,
$$

where $\omega_n$ (in $\mathrm{rad/s}$) is the **natural frequency** and $\zeta$ (dimensionless) the **damping ratio**. It is the [damped oscillator](../../mechanics/oscillations/damped-oscillator.md) with $\omega_0 = \omega_n$ and $\beta = \zeta\omega_n$. The poles are the roots of the denominator. For $0 < \zeta < 1$ they are complex, with $\mathrm{j}$ the imaginary unit:

$$
s = -\sigma \pm \mathrm{j}\omega_d, \qquad \sigma = \zeta\omega_n, \quad \omega_d = \omega_n\sqrt{1 - \zeta^2} .
$$

Their distance from the origin is $\sqrt{\sigma^2 + \omega_d^2} = \omega_n$, and the angle $\varphi$ they make with the negative real axis satisfies $\cos\varphi = \zeta$.

**Step response.** The output is the constant $K$ plus a free motion, $y = K + e^{-\sigma t}(a\cos\omega_d t + b\sin\omega_d t)$. The condition $y(0) = 0$ gives $a = -K$. The condition $\dot y(0) = 0$ gives $-\sigma a + \omega_d b = 0$, so $b = -K\sigma/\omega_d$. Hence

$$
y(t) = K\left[1 - e^{-\sigma t}\left(\cos\omega_d t + \frac{\sigma}{\omega_d}\sin\omega_d t\right)\right].
$$

**Peak and overshoot.** Differentiate. The cosine terms cancel and the sine terms add:

$$
\dot y = K e^{-\sigma t}\left(\frac{\sigma^2}{\omega_d} + \omega_d\right)\sin\omega_d t = K\,\frac{\omega_n^2}{\omega_d}\,e^{-\sigma t}\sin\omega_d t .
$$

The first zero after the start is at $\omega_d t = \pi$. There the cosine is $-1$ and the sine is zero, so $y = K(1 + e^{-\sigma\pi/\omega_d})$, and

$$
t_p = \frac{\pi}{\omega_d}, \qquad M_p = \exp\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right).
$$

The overshoot depends on $\zeta$ alone. Taking logarithms and solving for $\zeta$ gives the inverse, useful for reading the damping from a recorded response:

$$
\zeta = \frac{\ln(1/M_p)}{\sqrt{\pi^2 + \ln^2(1/M_p)}} .
$$

**Settling and rise.** The oscillation is contained between the curves $K(1 \pm e^{-\sigma t}/\sqrt{1 - \zeta^2})$. Ignoring the square root, the deviation falls to 2% when $e^{-\sigma t} = 0.02$, so

$$
t_s \approx \frac{\ln 50}{\sigma} \approx \frac{4}{\zeta\omega_n} .
$$

This is an estimate, because the true time depends on where the oscillation crosses the band. For the rise time there is no equally simple exact formula. Computing it numerically gives $\omega_n t_r = 1.46$ at $\zeta = 0.4$, $1.64$ at $0.5$, $1.85$ at $0.6$ and $2.13$ at $0.7$, so $t_r \approx 1.8/\omega_n$ is a rough rule for moderate damping.

In the plane of the poles, each specification draws a boundary. A limit on overshoot is a limit on the angle $\varphi$, a limit on settling time is a vertical line that the poles must lie to the left of, and a limit on rise time is roughly a minimum distance from the origin.

## Worked example: a position servo

A motor turns a load of inertia $J = 0.020\unit{kg\,m^2}$ with viscous friction $b = 0.12\unit{N\,m\,s/rad}$. The controller applies a torque proportional to the angle error, $k_p(\theta_\text{ref} - \theta)$, with $k_p = 0.50\unit{N\,m/rad}$. Then $J\ddot\theta + b\dot\theta + k_p\theta = k_p\theta_\text{ref}$. Dividing by $J$ and comparing with the standard form, $K = 1$ and

$$
\omega_n = \sqrt{\frac{k_p}{J}} = \sqrt{25} = 5.0\unit{rad/s}, \qquad
\zeta = \frac{b}{2\sqrt{k_pJ}} = \frac{0.12}{2\cdot0.10} = 0.60 .
$$

So $\sigma = 3.0\unit{s^{-1}}$ and $\omega_d = 5.0\cdot0.80 = 4.0\unit{rad/s}$, which gives $t_p = \pi/4.0 = 0.79\unit{s}$ and $M_p = e^{-3\pi/4} = 9.5\%$. For a step of $10^\circ$ the load reaches $10.95^\circ$ before returning. The estimate $\ln50/\sigma$ gives $1.30\unit{s}$, and the exact response enters the 2% band for good at $1.19\unit{s}$. The rise time is $1.85/5.0 = 0.37\unit{s}$.

Now double the gain to $1.0\unit{N\,m/rad}$ to make it faster. The natural frequency becomes $7.1\unit{rad/s}$ and the rise time falls to $0.21\unit{s}$, but $\zeta$ drops to $0.42$ and the overshoot grows to $23\%$. The estimate of the settling time does not change, because $\sigma = b/2J$ does not contain the gain, and the exact value is again close to $1.19\unit{s}$. To settle sooner, this servo needs more damping, for example from the derivative term of a [PID controller](pid-control.md).

## Checks and limiting cases

- **Units.** $\sigma$, $\omega_n$ and $\omega_d$ are inverse times (the radian counts as 1), so $t_p$ and $t_s$ are in seconds and $M_p$ is a pure number.
- **No damping.** As $\zeta \to 0$, $M_p \to 100\%$ and $t_s \to \infty$: the output swings between $0$ and $2K$ for ever.
- **Critical damping.** As $\zeta \to 1$, $M_p \to 0$ and $t_p \to \infty$: the overshoot disappears.
- **Strong damping.** For $\zeta > 1$ the poles are real, at $-\omega_n(\zeta \pm \sqrt{\zeta^2 - 1})$. For $\zeta = 2$ they are at $-0.268\,\omega_n$ and $-3.73\,\omega_n$. The slow one dominates, and the system behaves almost as a first-order one with $\tau = 1/(0.268\,\omega_n)$.

## Common mistakes and limits

- **Using $4/(\zeta\omega_n)$ for $\zeta \ge 1$.** It fails there, since the slow pole moves *towards* the origin as $\zeta$ grows. At $\zeta = 2$ the rule gives $2/\omega_n$, while the settling time is $14.9/\omega_n$.
- **Confusing $\omega_n$ and $\omega_d$.** The oscillation seen in the record has frequency $\omega_d$, which is lower.
- **Forgetting zeros.** The formulas assume a constant numerator. Multiplying the servo's transfer function by $(1 + s/5)$, a zero at $-5\unit{s^{-1}}$, leaves the poles alone but raises the overshoot from $9.5\%$ to $19\%$, because it adds $\dot y/5$ to the output.
- **Applying them to every system.** With more poles, the formulas are a fair guide when one pair, or one real pole, is much closer to the imaginary axis than the others and no zero lies near it. Otherwise simulate.
- **Ignoring saturation.** A real actuator has a maximum effort. For large steps the response is slower than the linear model says, and its shape depends on the size of the step.

## Where it leads

The parameters $\tau$, $\zeta$ and $\omega_n$ come from a [model](modelling-dynamic-systems.md) of the plant. The [root locus](root-locus.md) shows how the poles, and so the transient, move with the gain. What remains after the transient has died is the subject of [steady-state error](steady-state-error.md).
