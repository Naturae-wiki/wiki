---
id: control-engineering/classical-control/feedback-control-systems
title: Feedback control systems
summary: "Why comparing an output with its target makes a system accurate in spite of disturbances, and the price paid in stability."
prerequisites: [signals-and-systems/linear-systems/transfer-functions]
tags: [control, feedback, sensitivity, stability]
aliases: [sistemi di controllo in retroazione, controllo ad anello chiuso, retroazione negativa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Closed-loop controller
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Closed-loop_controller
    license: CC-BY-SA-4.0
    note: "Checked: the loop of controller, plant and sensor, and rejection of disturbances (hills in cruise control) and reduced sensitivity to parameters as advantages."
---

A driver who wants a steady speed could fix the accelerator pedal at a position found by trial on a flat road. The first hill would slow the car, and nothing would correct it. A driver who watches the speedometer does better: if the speed is too low they press harder, whatever the reason for the drop. This second strategy is **feedback control**. The output is measured, compared with its target, and the difference decides the action. The controller does not need to know that there is a hill. It only needs to see the effect of the hill. The price is that the action now depends on its own past result, and a strong correction that arrives late can make the error grow.

## The loop and its signals

The system to be controlled is the **plant**, with [transfer function](../../signals-and-systems/linear-systems/transfer-functions.md) $G(s)$, where $s = \sigma + \mathrm{j}\omega$ is the Laplace variable in $\mathrm{s^{-1}}$ and $\mathrm{j}$ is the imaginary unit. Capital letters are Laplace transforms of signals, with zero initial conditions:

- $R$ is the **reference**, the wanted value, and $Y$ is the output;
- $E$ is the difference that enters the **controller** $C(s)$, and $U$ is the resulting control action;
- $D$ is a **disturbance**, here added at the plant input;
- $H(s)$ is the sensor, and $N$ is the noise added to its reading.

![A feedback loop. The sensor reading, with its noise, is subtracted from the reference. The difference drives the controller, and the disturbance adds to the control action at the plant input.](../../../figures/control-engineering/classical-control/feedback-loop.svg)

In **open-loop** control the return path is missing and $U$ is computed from $R$ alone. In **closed-loop** control the path is present. With the minus sign at the comparison, the loop is called *negative* feedback.

The units must be consistent. In the example below $Y$ is a speed and $U$ a force, so $G$ is in $\mathrm{(m/s)/N}$ and $C$ in $\mathrm{N/(m/s)}$. The product around the loop, the **loop gain**

$$
L(s) = C(s)\,G(s)\,H(s),
$$

is always dimensionless, because it takes a signal back to the point where it started.

## Deriving the closed-loop response

Read the equations off the diagram:

$$
E = R - (HY + N), \qquad U = CE, \qquad Y = G\,(U + D) .
$$

Substitute the first two into the third:

$$
Y = GC\,(R - HY - N) + GD .
$$

The output appears on both sides. Collect it on the left:

$$
(1 + CGH)\,Y = CG\,R + G\,D - CG\,N .
$$

Dividing by $1 + L$ gives

$$
Y = \frac{CG}{1+L}\,R + \frac{G}{1+L}\,D - \frac{CG}{1+L}\,N .
$$

All three terms share the denominator $1 + L$. Define the **sensitivity function** $S = 1/(1+L)$. Without feedback the disturbance would give $GD$. With feedback it gives $S\,GD$. Where $|1+L|$ is large, the effect of the disturbance is reduced by that factor.

The reference term has a useful limit. If $|L| \gg 1$,

$$
\frac{CG}{1 + CGH} \approx \frac{1}{H} ,
$$

so the response depends on the sensor and hardly on the plant. Feedback transfers the demand for precision from the plant, which is often large and variable, to the sensor, which can be small and accurate.

The function $S$ also measures the effect of an uncertain plant. Let $T = CG/(1 + CGH)$ and differentiate with respect to $G$, with $C$ and $H$ fixed:

$$
\frac{\dd T}{\dd G} = \frac{C(1 + CGH) - CG\cdot CH}{(1 + CGH)^2} = \frac{C}{(1+L)^2} .
$$

Divide by $T/G = C/(1+L)$:

$$
\frac{\dd T/T}{\dd G/G} = \frac{1}{1+L} = S .
$$

A small relative change of the plant appears in the closed loop multiplied by $S$. In open loop, with $T = CG$, the same ratio is $1$.

## Worked example: a car on a hill

Take a car of mass $m = 1200\unit{kg}$ held near a constant speed. Let $y$ be the *change* of speed and $u$ the *change* of driving force from their steady values on a flat road. Near this speed the resistance grows by $b = 60\unit{N/(m/s)}$ (an illustrative value). Then $m\dot y + b\,y = u + d$, so

$$
G(s) = \frac{1}{ms + b} = \frac{1/b}{\tau s + 1}, \qquad \tau = \frac mb = 20\unit{s} .
$$

The road starts to climb with a slope of 3%. The component of the weight along the road is approximately $d = -1200\cdot9.81\cdot0.03 = -353\unit{N}$.

**Open loop.** The force is not changed. The final speed change is $d/b = -353/60 = -5.9\unit{m/s}$, that is $-21\unit{km/h}$, approached with time constant $20\unit{s}$.

**Closed loop.** Use a proportional controller $C = K_p = 600\unit{N/(m/s)}$ and an ideal sensor, $H = 1$. The loop gain at $s = 0$ is $L_0 = K_p/b = 10$. The disturbance term becomes

$$
\frac{Y}{D} = \frac{1/(ms+b)}{1 + K_p/(ms+b)} = \frac{1}{ms + b + K_p} .
$$

The final change is $-353/660 = -0.54\unit{m/s}$, smaller by the factor $1 + L_0 = 11$. The time constant is also divided by $11$: $m/(b+K_p) = 1.8\unit{s}$.

**A different plant.** For a constant reference the closed-loop gain is $T(0) = 10/11 = 0.909$. If the plant gain falls by 20%, $L_0$ becomes $8$ and $T(0) = 8/9 = 0.889$. The loss is 2.2% instead of 20%.

The value $0.909$ also shows a limit: a request for $1\unit{m/s}$ more produces only $0.91\unit{m/s}$. A proportional controller needs a nonzero error to hold a changed force. How to remove the remainder is the subject of [steady-state error](steady-state-error.md).

## The price: stability

The formulas suggest making $K_p$ as large as possible. In the model above nothing would go wrong, but a real engine does not produce force instantly. Represent the actuator by two lags of $0.5\unit{s}$ each, so that

$$
L(s) = \frac{L_0}{(20s + 1)(0.5s + 1)^2} ,
$$

with $s$ in $\mathrm{s^{-1}}$. The poles of the closed loop are the roots of $1 + L(s) = 0$:

$$
5s^3 + 20.25s^2 + 21s + 1 + L_0 = 0 .
$$

At the limit of stability two roots lie on the imaginary axis. Put $s = \mathrm{j}\omega$ and separate the parts. The imaginary part, $-5\omega^3 + 21\omega = 0$, gives $\omega = \sqrt{4.2} = 2.05\unit{rad/s}$. The real part, $-20.25\,\omega^2 + 1 + L_0 = 0$, gives $L_0 = 20.25\cdot4.2 - 1 = 84$. Above this gain the loop oscillates with growing amplitude.

![Speed change after the car meets the hill, with the actuator lags included. Top: no feedback and $L_0 = 10$. Bottom: $L_0 = 10$ leaves an error of 0.54 m/s; $L_0 = 40$ leaves 0.14 m/s but rings; $L_0 = 100$ is above the limit of 84 and the oscillation grows.](../../../figures/control-engineering/classical-control/cruise-control-hill.svg)

The reason is delay. At $2.05\unit{rad/s}$ the three lags together shift the phase by $180^\circ$. A correction meant to oppose the error then arrives with its sign reversed and reinforces it. If the loop gain at that frequency is $1$, the oscillation sustains itself. The plant alone is stable, and so is the controller. The instability belongs to the loop.

## Checks, mistakes and connections

- **Dimensions.** $L$ is a pure number, so $1 + L$ is a legal sum. $G/(1+L)$ has the units of $G$, as an output divided by a disturbance must.
- **No feedback.** For $H \to 0$ the denominator is $1$ and $Y = CG\,R + G\,D - CG\,N$. With no sensor path connected, the noise term is absent too.
- **"Feedback removes every error."** It cannot distinguish sensor noise from a real change. With $H = 1$ the noise is multiplied by $-T$, and $S + T = 1$. At a given frequency $S$ and $T$ cannot both be close to zero. Designers usually make $L$ large at low frequency, where references and disturbances act, and small at high frequency, where noise dominates.
- **"Feedback reduces the disturbance at every frequency."** It does so where $|1 + L| > 1$. Near the limit of stability $|1+L|$ becomes small at some frequency, and disturbances there are amplified.
- **Trusting a wrong sensor.** Since $T \approx 1/H$ for large $L$, a speedometer that reads 5% high gives a speed about 5% low, however large the gain.
- **Checking stability on the wrong function.** What matters is the roots of $1 + L = 0$, not the poles of $L$. Feedback can also make an unstable plant stable. No unstable pole of the plant may be hidden by cancelling it with the controller, because it would remain in the system.

The analysis assumes a linear, time-invariant loop. Real actuators saturate: an engine at full power gives no further correction, and the loop is then effectively open.

The algebra of such loops is treated in [block diagrams](block-diagrams.md). Stability limits can be found from the coefficients with the [Routh-Hurwitz criterion](routh-hurwitz-criterion.md) or from the frequency response with the [Nyquist criterion](nyquist-stability-criterion.md), and the distance from the limit is measured by [gain and phase margins](gain-and-phase-margins.md). A widely used controller that balances speed, accuracy and stability is the [PID controller](pid-control.md).
