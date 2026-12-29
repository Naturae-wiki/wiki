---
id: control-engineering/classical-control/time-delay-and-feedforward
title: "Dead time, feedforward and cascade control"
summary: "Why delay limits every feedback loop, the Smith predictor, and how extra measurements improve a loop."
prerequisites: [control-engineering/classical-control/pid-control, control-engineering/classical-control/gain-and-phase-margins]
tags: [control, dead-time, smith-predictor, feedforward, cascade-control]
aliases: ["tempo morto e predittore di Smith", "azione in avanti", "controllo in cascata"]
references:
  - title: "Smith predictor"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Smith_predictor
    license: CC-BY-SA-4.0
    note: "Checked in words: controller designed for the delay-free plant, inner loop with a model, cancellation of the outer feedback for a perfect model, dependence on model accuracy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
You are in the shower, and the hot water has to travel along a pipe before it reaches you. You turn the tap and nothing changes, so you turn it more. Seconds later the water is much too hot. The mistake was to react to old information. The time between an action and the first sign of its effect is called **dead time** or delay. It is found wherever material moves through a pipe or on a belt, wherever a sample must be analysed, and wherever a computer needs time to calculate. No controller can remove it. We can choose a gain that respects it, use a model to predict what is on its way, or measure something else that gives the news earlier.

## What a delay does to a loop

A pure delay $L$ (in $\mathrm{s}$) turns a signal $u(t)$ into $u(t-L)$. Its transfer function is $e^{-Ls}$, and at angular frequency $\omega$ it becomes $e^{-\mathrm{j}\omega L}$, with $\mathrm{j}$ the imaginary unit. The modulus is $1$ and the phase is $-\omega L$: the gain is untouched, while the phase lag grows without limit.

A common process model is a first-order lag with a delay,

$$
G(s) = \frac{K\,e^{-Ls}}{\tau s + 1} ,
$$

with static gain $K$ and time constant $\tau$. Control it with the PI law of [PID control](pid-control.md), $C(s) = K_p(1 + 1/(T_is))$, and choose $T_i = \tau$. Since $1 + 1/(\tau s) = (\tau s+1)/(\tau s)$, the lag cancels and the open loop is

$$
C(s)G(s) = \frac{K_pK}{\tau}\,\frac{e^{-Ls}}{s} .
$$

Its modulus is $K_pK/(\tau\omega)$, which equals $1$ at the crossover $\omega_{gc} = K_pK/\tau$. The phase there is $-90^\circ$ from the integrator and $-\omega_{gc}L$ from the delay. The [phase margin](gain-and-phase-margins.md), in radians, is therefore

$$
\mathrm{PM} = \frac{\pi}{2} - \omega_{gc}L .
$$

The loop becomes unstable when $\omega_{gc}L$ reaches $\pi/2$. For a margin of $60^\circ = \pi/3$ we need $\omega_{gc} = \pi/(6L)$. The time constant has disappeared: the speed of the loop is set by the delay.

Better tuning cannot escape this limit. Suppose a load disturbance enters at the plant input. Its effect appears at the output after $L$. Even if the controller reacts at once and perfectly, its action needs another $L$ to arrive. For a time $L$ the output moves as if there were no control. With a unit load the deviation reaches at least

$$
K\left(1 - e^{-L/\tau}\right) .
$$

## The Smith predictor

If we know the plant, we know what is still in the pipe. Write $G = G_0e^{-Ls}$, with $G_0$ the plant without the delay. The **Smith predictor** runs a model of $G_0$ and one of the delay inside the controller. It adds to the measured output $y$ the difference between the undelayed and the delayed model outputs, which is the effect of recent actions that has not yet appeared. With $C$ a controller designed for $G_0$, and capital letters for transforms,

$$
U = C\left[R - Y - G_0\left(1 - e^{-Ls}\right)U\right] .
$$

**Setpoint.** Suppose the model is exact and there is no disturbance. Then $Y = G_0e^{-Ls}U$, and the two delayed terms cancel, leaving $U = C(R - G_0U)$. Solve for $U$ and multiply by $G_0e^{-Ls}$:

$$
Y = \frac{CG_0}{1 + CG_0}\,e^{-Ls}R = T_0(s)\,e^{-Ls}R .
$$

The delay has left the characteristic equation $1 + CG_0 = 0$. The response is that of the delay-free loop, $T_0$, only shifted by $L$.

**Load.** With a load $D$ at the plant input, $Y = G_0e^{-Ls}(U + D)$. Solving the same two equations gives

$$
Y = G_0e^{-Ls}\left(1 - T_0e^{-Ls}\right)D .
$$

The factor $G_0$ remains outside. The deviation therefore contains the slow term $e^{-t/\tau}$ of the plant itself, however fast $T_0$ is. For the same reason this basic form is not usable when $G_0$ is unstable.

## Worked example

Take $K = 1$, $\tau = 10\unit{s}$ and $L = 5\unit{s}$, with dimensionless signals and $T_i = 10\unit{s}$ throughout.

**PI alone.** A margin of $60^\circ$ needs $\omega_{gc} = \pi/30 = 0.105\unit{rad/s}$, so $K_p = 1.05$. The loop is unstable above $K_p = \pi\tau/(2L) = 3.14$. A simulated setpoint step peaks at $1.06$ and stays within $2\%$ after $30\unit{s}$.

**Smith predictor.** Now $K_p = 4$ is allowed. Since $CG_0 = 0.4/s$, the delay-free loop is $T_0 = 1/(2.5s + 1)$. The output starts at $5\unit{s}$, does not overshoot, and is within $2\%$ after $14.8\unit{s}$, about half the time.

**Load.** A unit load lowers the output by at least $1 - e^{-0.5} = 0.39$. The PI loop lets it fall by $0.52$ and the predictor by $0.45$. Both then return slowly, at the pace of the $10\unit{s}$ lag. For loads the predictor gives much less improvement than for setpoints.

**Wrong model.** Let the true delay be $7\unit{s}$ while the model keeps $5\unit{s}$. The predictor still works, with a peak of $1.26$. The PI loop, not retuned, peaks at $1.24$. If greed leads us to $K_p = 20$, so that $T_0$ has a time constant of $0.5\unit{s}$, a true delay of $6\unit{s}$ already makes the loop unstable. A fast predictor needs an accurate model.

![Plant with a lag of 10 s and a dead time of 5 s. Top: a setpoint step at 0 s and a unit load at 60 s, with PI control (dashed) and with a Smith predictor (solid). The predictor is faster after the setpoint step, but both fall alike until 70 s, because no correction can arrive earlier. Bottom: a measured disturbance starts at 5 s and reaches the output from 7 s on. Adding feedforward (solid) halves the peak that feedback alone allows (dashed).](../../../figures/control-engineering/classical-control/dead-time-smith-and-feedforward.svg)

## Feedforward: act on the cause

Feedback waits for an error. If the disturbance itself can be measured, we can act before the error grows. Let $D_m$ be the measured disturbance, which reaches the output through $G_d(s)e^{-L_ds}$:

$$
Y = G_0e^{-Ls}U + G_de^{-L_ds}D_m .
$$

Requiring $Y = 0$ gives the ideal feedforward

$$
U_\text{ff} = -\frac{G_d}{G_0}\,e^{-(L_d - L)s}D_m .
$$

This can be built only if $L_d \ge L$. Otherwise the exponential asks for a value from the future. The ratio $G_d/G_0$ must also be a stable transfer function that does not amplify high frequencies without limit.

In the example let $G_d = 0.5/(10s+1)$ and $L_d = 2\unit{s}$. The disturbance arrives $3\unit{s}$ before any correction can. A simple choice is the static part, $u_\text{ff} = -0.5\,d_m$. For a unit step the output drifts for $3\unit{s}$ and reaches $0.5(1 - e^{-0.3}) = 0.13$, against $0.26$ with feedback alone. The PI loop has meanwhile reacted to this deviation as well, which causes the small undershoot of $0.05$.

Feedforward does not change the stability of the loop, because it uses no measurement of $y$. But it corrects only what it measures, and only as well as the model knows it. With a gain of $0.4$ in place of $0.5$, a final deviation of $0.1$ would remain. Feedback removes that, so the two are normally used together.

## Cascade: a fast loop inside a slow one

Suppose $u$ opens a steam valve and $y$ is a temperature far downstream. A change in steam pressure alters the flow at once, but the temperature shows it much later. Measuring the flow allows a **cascade**: the outer controller does not move the valve but sets the desired flow, and a fast inner loop delivers it.

Let the flow respond to the valve as $G_2 = 1/(s+1)$, with the pressure disturbance added at its input, before the lag and delay above. An inner PI controller $C_2 = 4(1 + 1/s)$ gives $C_2G_2 = 4/s$. The flow follows its setpoint with a time constant of $0.25\unit{s}$, and the disturbance reaches the flow through

$$
\frac{G_2}{1 + C_2G_2} = \frac{s}{(s+1)(s+4)} ,
$$

which is zero at $s = 0$. In simulation, a unit pressure step with the outer PI controller of the example moves the temperature by $0.55$ without the inner loop and by $0.02$ with it.

The inner loop must be clearly faster than the outer one, and it helps against disturbances that enter inside it. It is tuned first, with the outer loop open.

## Checks and common mistakes

- **Dimensions.** $\omega_{gc}L$ is an angle in radians and $L/\tau$ a pure number.
- **Limit $L \to 0$.** The PI loop then has a margin of $90^\circ$ at any gain, and the predictor reduces to ordinary feedback with $C$.
- **Raising the gain because "nothing happens".** During the dead time nothing can happen. More gain or more integral action makes the later overshoot worse.
- **Expecting the derivative term to cure a delay.** It extrapolates the present trend, but does not know which actions are still on their way.
- **Saying that the predictor removes the delay.** It removes it from the characteristic equation. The output still starts $L$ late.
- **Treating feedforward as a replacement for feedback.** It cannot see unmeasured disturbances or its own errors.

Delay from sampling is treated in [digital control](../digital-and-nonlinear-control/digital-control.md). The numbers $K$, $\tau$ and $L$ come from a step test, described in [system identification](../digital-and-nonlinear-control/system-identification.md). [Model predictive control](../state-space-control/model-predictive-control.md) extends the same idea of prediction to several variables and to limits on them.
