---
id: control-engineering/classical-control/lead-and-lag-compensators
title: "Lead and lag compensators"
summary: "Shaping the loop frequency response: phase lead for damping and speed, lag for low-frequency accuracy."
prerequisites: [control-engineering/classical-control/steady-state-error, control-engineering/classical-control/gain-and-phase-margins]
tags: [control, compensators, frequency-response, loop-shaping]
aliases: [reti correttrici, rete anticipatrice, rete ritardatrice]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lead–lag compensator"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lead%E2%80%93lag_compensator
    license: CC-BY-SA-4.0
    note: "Checked: each adds a pole-zero pair, sign of the phase, lead improves speed and stability, lag reduces steady-state error and sits near the origin, cascade of the two. Not the design example."
---

Raise the gain of a servo and it follows its command more accurately, but it also starts to swing around the target. Lower the gain and the swinging stops, but the accuracy is lost. A pure gain moves the whole frequency response up or down together, so it cannot satisfy both demands. A **compensator** is a small filter in the controller that treats low and high frequencies differently. A **lead compensator** adds phase near the crossover frequency, where stability is decided. A **lag compensator** lowers the gain near crossover while keeping it at low frequency, where accuracy is decided. Both have one zero and one pole; only their order differs.

## One formula, two compensators

Take the standard unity-feedback loop with plant $G(s)$, controller $C(s)$ and open loop $L = CG$. The compensator is

$$
C(s) = K_c\,\frac{1 + s/\omega_z}{1 + s/\omega_p} , \qquad K_c,\ \omega_z,\ \omega_p > 0 .
$$

The zero is at $s = -\omega_z$ and the pole at $s = -\omega_p$. Both corner frequencies are in $\mathrm{rad/s}$, and $K_c$ has the units of controller output divided by error. On the imaginary axis $s = \mathrm{j}\omega$, where $\mathrm{j}$ is the imaginary unit, the gain is $K_c$ at low frequency and $K_c\,\omega_p/\omega_z$ at high frequency. The phase is

$$
\varphi(\omega) = \arctan\frac{\omega}{\omega_z} - \arctan\frac{\omega}{\omega_p} .
$$

- **Lead:** $\omega_z < \omega_p$. The phase is positive and the gain rises with frequency.
- **Lag:** $\omega_p < \omega_z$. The phase is negative and the gain falls with frequency.

Two facts from earlier pages say what to aim for. The [phase margin](gain-and-phase-margins.md) is $180^\circ$ plus the phase of $L$ at the **crossover frequency** $\omega_c$, where $|L| = 1$. For many simple loops, a larger margin means better damping and a higher $\omega_c$ means a faster response. The [steady-state error](steady-state-error.md) depends on $L$ near $\omega = 0$ alone, so the zero and pole do not affect it: $C(0) = K_c$.

## How much phase a lead can give

Let $\alpha = \omega_p/\omega_z > 1$. Setting the derivative of the phase to zero gives

$$
\frac{\dd\varphi}{\dd\omega} = \frac{\omega_z}{\omega_z^2 + \omega^2} - \frac{\omega_p}{\omega_p^2 + \omega^2} = 0 .
$$

Cross-multiplying, $\omega_z\omega_p^2 + \omega_z\omega^2 = \omega_p\omega_z^2 + \omega_p\omega^2$, so $\omega_z\omega_p(\omega_p - \omega_z) = \omega^2(\omega_p - \omega_z)$ and

$$
\omega_m = \sqrt{\omega_z\,\omega_p} .
$$

The maximum lies halfway between the corners on a logarithmic axis. There $\omega_m/\omega_z = \sqrt\alpha$ and $\omega_m/\omega_p = 1/\sqrt\alpha$. The formula for the tangent of a difference gives

$$
\tan\varphi_m = \frac{\sqrt\alpha - 1/\sqrt\alpha}{1 + 1} = \frac{\alpha - 1}{2\sqrt\alpha} .
$$

In a right triangle with sides $\alpha - 1$ and $2\sqrt\alpha$, the hypotenuse is $\sqrt{(\alpha-1)^2 + 4\alpha} = \alpha + 1$. Therefore

$$
\sin\varphi_m = \frac{\alpha - 1}{\alpha + 1} , \qquad
\alpha = \frac{1 + \sin\varphi_m}{1 - \sin\varphi_m} .
$$

The gain at the same frequency is

$$
\frac{|C(\mathrm{j}\omega_m)|}{K_c} = \sqrt{\frac{1 + \alpha}{1 + 1/\alpha}} = \sqrt\alpha .
$$

This extra gain matters in design: it pushes the crossover to a higher frequency, where the plant usually has more lag.

## Worked example: the same accuracy in two ways

A motor positions a shaft, with $G(s) = 4/[s(s+2)]$, $s$ in $\mathrm{rad/s}$ and signals scaled to be dimensionless. The loop must follow a unit ramp with an error of $0.05\unit{s}$ (the output lags the ramp by that time) and have a phase margin of at least $45^\circ$.

**Gain.** The plant has one integrator, so the ramp error is $1/K_v$ with $K_v = \lim_{s\to0} sL = 4K_c/2$. The requirement $K_v = 20\unit{s^{-1}}$ gives $K_c = 10$. With this gain alone, $|L| = 40/(\omega\sqrt{\omega^2+4}) = 1$ at $\omega_c = 6.17\unit{rad/s}$. The phase margin is $180^\circ - 90^\circ - \arctan(6.17/2) = 18.0^\circ$, which is too small.

**Lead.** Aim for $50^\circ$. The missing phase is $32^\circ$; add $5^\circ$ because crossover will move up. For $\varphi_m = 37^\circ$ the formula gives $\alpha \approx 4$. Place $\omega_m$ at the new crossover, where the plant with $K_c$ must have gain $1/\sqrt\alpha = 0.5$:

$$
\frac{40}{\omega\sqrt{\omega^2+4}} = 0.5 \;\Rightarrow\; \omega^4 + 4\omega^2 - 6400 = 0 \;\Rightarrow\; \omega = 8.83\unit{rad/s} .
$$

Then $\omega_z = 8.83/2 = 4.4$ and $\omega_p = 8.83\cdot2 = 17.7$. Rounding to $4.5$ and $18\unit{rad/s}$ gives $\omega_c = 8.76\unit{rad/s}$ and a margin of $49.7^\circ$.

**Lag.** Here the idea is to lower the crossover to where the plant itself has enough phase. With $K_c$ reduced tenfold to $1$, crossover is at $1.57\unit{rad/s}$ and the margin is $51.8^\circ$. So keep $K_c = 10$ and choose $\omega_z/\omega_p = 10$, which lowers the gain near crossover to about $1$. The zero goes about a decade below crossover, so that its remaining lag there is small: $\omega_z = 0.15$, $\omega_p = 0.015\unit{rad/s}$. The lag costs $4.9^\circ$ and the margin is $46.9^\circ$.

| Controller | $\omega_c$ (rad/s) | phase margin | overshoot | step within 2% after | $C$ at high frequency |
|---|---|---|---|---|---|
| gain $10$ | $6.17$ | $18.0^\circ$ | $60\%$ | $3.7\unit{s}$ | $10$ |
| lead | $8.76$ | $49.7^\circ$ | $23\%$ | $0.62\unit{s}$ | $40$ |
| lag | $1.58$ | $46.9^\circ$ | $25\%$ | $8.3\unit{s}$ | $1$ |

![Loops for the plant $4/(s(s+2))$, all with the same ramp error: gain 10 alone (dotted), with a lead (solid) and with a lag (dashed). Top and middle: gain and phase of the open loop, with dots at the crossover frequency. The lead raises the phase around crossover; the lag moves crossover down, and its own phase loss lies at much lower frequency. Bottom: closed-loop unit step responses. Both compensators reduce the overshoot, but the lead loop is much faster.](../../../figures/control-engineering/classical-control/lead-lag-bode-and-step.svg)

## What each one costs

**Lead amplifies noise and demands effort.** Its high-frequency gain is $\alpha$ times $K_c$. In the example, rapid sensor noise reaches the motor drive multiplied by $40$, and a unit step of the reference asks for an initial output of $40$. A real drive may saturate, and then the linear response in the figure is not obtained.

**Lag is slow and leaves a tail.** The closed loop has a pole at $-0.161\unit{rad/s}$, close to the zero at $-0.15$. The two nearly cancel, so the slow term is small, but it decays with a time constant of $1/0.161 = 6.2\unit{s}$. This is why the lag step response takes $8.3\unit{s}$ to stay within $2\%$. On a ramp, the error of the lag loop needs $33\unit{s}$ to come within $5\%$ of its final value, against $0.55\unit{s}$ for the lead loop. The two loops have the same final error, not the same error at every moment.

When both needs are strong, a **lead-lag** compensator multiplies the two factors: the lag gives low-frequency gain and the lead repairs the phase at crossover.

## Checks and common mistakes

- **Limits.** For $\alpha = 1$ zero and pole cancel, $\varphi_m = 0$ and $C = K_c$. For $\alpha \to \infty$, $\varphi_m \to 90^\circ$, the phase of a pure differentiator, with unlimited high-frequency gain. If much more than about $60^\circ$ is needed ($\alpha = 13.9$), designers often use two lead stages.
- **Forgetting that crossover moves.** The lead was designed at $8.8\unit{rad/s}$, not at the old $6.2$. The plant has $5^\circ$ less phase there. If the plant phase falls steeply, as with [dead time](time-delay-and-feedforward.md), a lead may gain little or nothing.
- **Thinking that a lag helps through its phase.** Its phase is harmful. The benefit comes from the lower gain at crossover, and the zero is placed well below $\omega_c$ to keep the phase loss there small.
- **Trusting the margin alone.** Phase margin predicts overshoot only roughly: in the table, similar margins give similar overshoots but very different settling times. Check the time response, and use the [Nyquist criterion](nyquist-stability-criterion.md) if $|L| = 1$ at several frequencies or the open loop is unstable.

## Links with other pages

The straight-line construction of the gain curves is explained in [Bode plots](../../signals-and-systems/linear-systems/bode-plots.md). [PID control](pid-control.md) contains the same two tools. A PD term with its noise filter is a lead. A PI controller is the limit of a lag whose pole moves to the origin while $K_c\,\omega_p$ stays fixed, which removes the ramp error here instead of only reducing it. The [root locus](root-locus.md) shows the same designs as shifts of the closed-loop poles.
