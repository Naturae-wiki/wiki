---
id: control-engineering/classical-control/steady-state-error
title: "Steady-state error and system type"
summary: "How many integrators a loop needs to follow a step, ramp or parabola without error, and what limits disturbance rejection."
prerequisites: [control-engineering/classical-control/feedback-control-systems, control-engineering/classical-control/block-diagrams]
tags: [control, steady-state, system-type, integral-action, disturbance-rejection]
aliases: [errore a regime, tipo di sistema, precisione statica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "PID controller"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/PID_controller
    license: CC-BY-SA-4.0
    note: "Checked: proportional control leaves an error that falls with gain, integral action removes it but can cause overshoot and windup. System types and error constants are not covered there."
---

An oven under proportional control settles a little below the temperature that was asked for. The reason is simple: the heater needs power to hold the oven hot, the controller gives power only in proportion to the error, so some error must remain. If the controller also *accumulates* the error over time, its output can stay at the needed value while the error is zero. An accumulator is an **integrator**, and it is the key to accuracy. The number of integrators in the loop decides which references are followed exactly, which with a constant error, and which not at all. This page makes that count precise, for references and for disturbances.

## The error and its final value

Take the standard loop of [feedback control](feedback-control-systems.md) with unity feedback. The controller $C(s)$ acts on the error $e = r - y$, where $r$ is the reference and $y$ the output, both in the same unit. The plant is $G(s)$, and a disturbance $d$ adds to the plant input. By the rules of [block diagrams](block-diagrams.md), $Y = G\,(CE + D)$ and $E = R - Y$. Eliminating $Y$ gives $E(1 + CG) = R - GD$, so with the open loop $L = CG$

$$
E(s) = \frac{1}{1+L(s)}\,R(s) - \frac{G(s)}{1+L(s)}\,D(s) .
$$

The **steady-state error** is $e_\infty = \lim_{t\to\infty} e(t)$. The final value theorem of the [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) finds it without solving for $e(t)$:

$$
e_\infty = \lim_{s\to 0} s\,E(s) .
$$

It holds when all poles of $s\,E(s)$ have negative real parts. For the inputs below this requires first of all a **stable closed loop**, which must be checked separately, for example with the [Routh-Hurwitz criterion](routh-hurwitz-criterion.md). If the loop is unstable the limit still returns a number, and the number means nothing.

## System type

Small $s$ corresponds to slow behaviour, so what matters is how $L$ behaves near $s = 0$. Separate the integrators from the rest:

$$
L(s) = \frac{L_0(s)}{s^N}, \qquad L_0(0) = K \ \text{finite and not zero.}
$$

The integer $N$ is the **type** of the loop: the number of open-loop poles at the origin, wherever they sit in controller or plant. The unit of $K$ is that of $L$ times $\mathrm{s}^{-N}$, and $L$ is dimensionless for unity feedback.

As test references take $r(t) = A\,t^m/m!$ for $t \ge 0$: a step for $m = 0$, a ramp for $m = 1$, a parabola for $m = 2$. Here $A$ is the constant position, velocity or acceleration that is demanded, and $R(s) = A/s^{m+1}$. Then

$$
e_\infty = \lim_{s\to0}\, s\cdot\frac{1}{1 + L_0(s)/s^N}\cdot\frac{A}{s^{m+1}}
= \lim_{s\to0} \frac{A\,s^{N-m}}{s^N + L_0(s)} .
$$

Three cases follow.

- **$N > m$:** the numerator goes to zero and the denominator to $K$, so $e_\infty = 0$.
- **$N = m$:** the numerator is $A$. The error is $A/(1+K)$ if $N = 0$, and $A/K$ if $N \ge 1$, because then $s^N \to 0$.
- **$N < m$:** the expression diverges, and the error grows without limit.

The finite values are usually written with three **error constants**: $K_p = \lim_{s\to 0} L$ (no unit), $K_v = \lim_{s\to 0} sL$ (in $\mathrm{s^{-1}}$) and $K_a = \lim_{s\to 0} s^2L$ (in $\mathrm{s^{-2}}$).

| Type $N$ | step $A$ | ramp $At$ | parabola $At^2/2$ |
|---|---|---|---|
| 0 | $A/(1+K_p)$ | $\infty$ | $\infty$ |
| 1 | $0$ | $A/K_v$ | $\infty$ |
| 2 | $0$ | $0$ | $A/K_a$ |

The picture behind the table: to follow a ramp, a motor must turn at constant speed. If the plant integrates speed into angle, a constant speed needs a constant drive, and proportional control gives a constant drive only from a constant error. A second integrator, in the controller, can supply that drive with no error at all.

## Disturbances: the position of the integrator matters

For the disturbance, set $C = C_0(s)/s^a$ and $G = G_0(s)/s^b$, with $C_0(0)$ and $G_0(0)$ finite and not zero. A constant disturbance has $D = d/s$, so

$$
e_\infty = -\lim_{s\to0} \frac{G}{1+CG}\,d = -\lim_{s\to0}\frac{s^a\,G_0}{s^{a+b} + C_0G_0}\,d .
$$

- **Integrator in the controller, $a \ge 1$:** $e_\infty = 0$.
- **Integrator only in the plant, $a = 0$, $b \ge 1$:** $e_\infty = -d/C_0(0)$. The error is not zero, although the loop is of type 1 or higher.
- **No integrator:** $e_\infty = -G_0(0)\,d/[1 + C_0(0)G_0(0)]$.

So the type of $L$ is enough for references, but not for disturbances. What counts is the integrators *upstream* of the point where the disturbance enters. In steady state the controller must produce $-d$ to cancel it. An integrator in the controller can hold that value with zero input, while a proportional controller needs an error of size $|d|/C_0(0)$. More plant gain does not help in the second case, since $G_0$ has dropped out.

## Worked example: a servo with a load

A motor drives a shaft. From drive voltage to angle,

$$
G(s) = \frac{2}{s\,(0.5s+1)(0.1s+1)} \quad \text{in } \mathrm{rad/V} .
$$

**Proportional control**, $C = 1.0\unit{V/rad}$. The loop is of type 1, with $K_v = 1.0 \times 2 = 2.0\unit{s^{-1}}$. It is stable, because this servo is stable for $0 < K_v < 12\unit{s^{-1}}$, as shown in [the page on the Routh criterion](routh-hurwitz-criterion.md).

- *Step reference:* no final error.
- *Ramp at $0.5\unit{rad/s}$:* $e_\infty = 0.5/2.0 = 0.25\unit{rad}$, about $14.3^\circ$. The shaft turns at the right speed, but behind.
- *Load torque equivalent to $d = 0.3\unit{V}$ at the plant input:* $e_\infty = -0.3/1.0 = -0.30\unit{rad}$. The negative sign means that the output is pushed above the reference.

Raising the gain reduces both errors, but not freely. Even at the stability limit of $12\unit{s^{-1}}$, where the loop would oscillate for ever, the formula gives $0.5/12 = 0.042\unit{rad}$. A usable gain leaves more than that.

**Proportional and integral control**, $C = 1.0\,[1 + 1/(T_i s)]$ with $T_i = 5\unit{s}$. The loop is now of type 2. Its characteristic equation, $T_is^2(0.5s+1)(0.1s+1) + 2(T_is + 1) = 0$, is

$$
0.25s^4 + 3s^3 + 5s^2 + 10s + 2 = 0 .
$$

The first column of the Routh array is $0.25,\ 3,\ 4.17,\ 8.56,\ 2$, all positive, so the loop is stable and the final value theorem applies. The ramp error and the load error both go to zero. For a parabola, $K_a = 2.0/5 = 0.40\unit{s^{-2}}$.

![Error of the servo for a ramp reference (left) and for a constant load (right). With proportional control the errors settle at 0.25 rad and at minus 0.30 rad (dotted). With integral action both decay to zero, slowly.](../../../figures/control-engineering/classical-control/steady-state-error-ramp-and-load.svg)

The figure also shows the price. The integral action brings a slow closed-loop pole at $-0.22\unit{s^{-1}}$, a time constant of about $4.5\unit{s}$, which governs the long tail. A smaller $T_i$ acts faster, but the same Routh table with $T_i$ left as a symbol requires $T_i > 0.72\unit{s}$.

## Checks, mistakes and connections

- **Dimensions.** For a ramp, $A$ in $\mathrm{rad/s}$ divided by $K_v$ in $\mathrm{s^{-1}}$ is an angle. For a disturbance, $\mathrm{V}$ divided by $\mathrm{V/rad}$ is also an angle.
- **Limiting case.** For $K_p \to 0$ the type 0 step error tends to $A$: with no loop action the output does not move.
- **Using the formulas on an unstable loop.** With $K_v = 15\unit{s^{-1}}$ the formula promises a small ramp error of $0.033\unit{rad}$, but the real error oscillates and grows.
- **Using them for a sinusoid.** The error then has no final value. Its amplitude is that of the reference times $|1/(1+L(\mathrm{j}\omega))|$, where $\mathrm{j}$ is the imaginary unit.
- **"More integrators are better."** Each one adds $90^\circ$ of phase lag and makes the loop harder to stabilise. A type 2 loop must also overshoot a step: $E(s) = \int_0^\infty e(t)\,e^{-st}\,\dd t$ tends to zero as $s \to 0$, so the total area under $e(t)$ is zero and $e$ has to change sign.
- **Forgetting the sensor.** Integral action brings the *measured* error to zero. If the sensor reads $0.01\unit{rad}$ too high, the output settles $0.01\unit{rad}$ too low, whatever the gain.

The results assume a linear loop with unity feedback. If the sensor has a gain different from one, redo the calculation from $e = r - y$ instead of using the table. Real actuators also saturate: when the drive is at its maximum the loop is open in effect, the error may remain, and the integrator keeps accumulating. How to choose integral action and prevent this windup is the subject of [PID control](pid-control.md). A [lag compensator](lead-and-lag-compensators.md) raises the error constants without adding an integrator, and [feedforward](time-delay-and-feedforward.md) can remove part of the error without touching the loop.
