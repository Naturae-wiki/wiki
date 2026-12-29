---
id: control-engineering/classical-control/gain-and-phase-margins
title: "Gain and phase margins"
summary: "How far a stable loop is from instability, read on Bode plots, and what the margins say about overshoot and delay."
prerequisites: [control-engineering/classical-control/nyquist-stability-criterion]
tags: [control, stability, frequency-response, robustness]
aliases: ["margine di guadagno e margine di fase", "margini di stabilità"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Phase margin"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Phase_margin
    license: CC-BY-SA-4.0
    note: "Checked: definitions of phase and gain margin, condition of a single gain crossover, typical design values of 45 and 60 degrees, longer ringing with a small margin."
  - title: "Nyquist stability criterion"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nyquist_stability_criterion
    license: CC-BY-SA-4.0
    note: "Checked: role of the point -1, encirclements needed when the open loop is unstable, validity for loops with delay."
---

A controller is designed on a model, and the real plant is never exactly the model. An amplifier is a little stronger than its data sheet says, a filter adds some lag, a computer takes time to calculate. A loop that is stable on paper but close to instability may not survive these small errors. We therefore need to know not only *whether* a loop is stable, but *by how much*. The gain margin says how much the loop gain can be multiplied before the loop reaches the limit of stability. The phase margin says how much extra lag it can tolerate at one particular frequency. Both can be read from a measured frequency response, without computing any pole.

## Definitions

Let $L(\mathrm{j}\omega)$ be the open-loop frequency response of a loop with negative feedback, where $\mathrm{j}$ is the imaginary unit and $\omega$ the angular frequency in $\mathrm{rad/s}$. By the [Nyquist criterion](nyquist-stability-criterion.md), the closed loop is at the limit of stability when the curve $L(\mathrm{j}\omega)$ passes through $-1$. That number has modulus $1$ and phase $-180^\circ$. Two frequencies are thus important:

- the **gain crossover** $\omega_{gc}$, where $|L(\mathrm{j}\omega_{gc})| = 1$, or $0\unit{dB}$;
- the **phase crossover** $\omega_{pc}$, where $\arg L(\mathrm{j}\omega_{pc}) = -180^\circ$.

At each of them one of the two conditions for $L = -1$ is met, and the margin measures what is missing in the other:

$$
\mathrm{GM} = \frac{1}{|L(\mathrm{j}\omega_{pc})|}, \qquad
\mathrm{PM} = 180^\circ + \arg L(\mathrm{j}\omega_{gc}) .
$$

The **gain margin** GM is a pure number, often given in decibels as $-20\log_{10}|L(\mathrm{j}\omega_{pc})|$. The **phase margin** PM is an angle.

These definitions have a simple meaning under three conditions: the open loop has no poles in the right half-plane, the gain falls through $1$ at a single frequency, and the phase crosses $-180^\circ$ at most once. Then the closed loop is stable when $\mathrm{GM} > 1$ and $\mathrm{PM} > 0$. Multiplying $L$ by $\mathrm{GM}$, or adding a lag equal to PM at $\omega_{gc}$, brings the curve onto $-1$. If the phase never reaches $-180^\circ$, the gain margin is infinite.

On a [Bode plot](../../signals-and-systems/linear-systems/bode-plots.md) both margins are vertical distances. PM is the height of the phase curve above $-180^\circ$ at the frequency where the gain crosses $0\unit{dB}$. GM is the depth of the gain curve below $0\unit{dB}$ at the frequency where the phase crosses $-180^\circ$. A change of gain moves the magnitude curve up or down and leaves the phase alone.

## Worked example: a servo

Take the servo of the [Routh-Hurwitz page](routh-hurwitz-criterion.md), with time constants of $0.5\unit{s}$ and $0.1\unit{s}$ and gain $K_v = 4\unit{s^{-1}}$:

$$
L(s) = \frac{K_v}{s(0.5s+1)(0.1s+1)} .
$$

**Gain margin.** The phase is $-90^\circ - \arctan(0.5\omega) - \arctan(0.1\omega)$. It equals $-180^\circ$ when the two arctangents add up to $90^\circ$, that is when the product of their arguments is $1$: $0.05\,\omega^2 = 1$, so $\omega_{pc} = \sqrt{20} = 4.47\unit{rad/s}$. There

$$
|L| = \frac{K_v}{\sqrt{20}\,\sqrt{1 + 0.25\cdot20}\,\sqrt{1 + 0.01\cdot20}} = \frac{K_v}{\sqrt{20\cdot6\cdot1.2}} = \frac{K_v}{12} = \frac13 .
$$

So $\mathrm{GM} = 3$, or $9.5\unit{dB}$. The largest gain is $3 \times 4 = 12\unit{s^{-1}}$, the value found with the Routh array.

**Phase margin.** Solving $|L| = 1$ numerically gives $\omega_{gc} = 2.454\unit{rad/s}$. The phase there is $-90^\circ - 50.8^\circ - 13.8^\circ = -154.6^\circ$, so $\mathrm{PM} = 25.4^\circ$.

![Left: Bode plot of the servo with a gain of 4 per second. The gain margin is read at the phase crossover (dashed line), the phase margin at the gain crossover (dotted line). Right: closed-loop step responses for gains of 2, 4 and 8 per second, with their phase margins. A smaller margin gives a larger and longer oscillation.](../../../figures/control-engineering/classical-control/gain-and-phase-margins-servo.svg)

## Phase margin, damping and overshoot

The phase margin also tells something about the [transient response](transient-response.md). Consider the loop

$$
L(s) = \frac{\omega_n^2}{s(s + 2\zeta\omega_n)} ,
$$

because closing it with unity feedback gives $L/(1+L) = \omega_n^2/(s^2 + 2\zeta\omega_n s + \omega_n^2)$, the standard second-order system with natural frequency $\omega_n$ and damping ratio $\zeta$.

**Step 1: find the crossover.** Let $x = \omega_{gc}/\omega_n$. The condition $|L|^2 = 1$ is $x^2(x^2 + 4\zeta^2) = 1$, a quadratic equation in $x^2$ whose positive root is

$$
x^2 = \sqrt{1 + 4\zeta^4} - 2\zeta^2 .
$$

**Step 2: compute the phase.** The integrator gives $-90^\circ$ and the other factor $-\arctan(x/2\zeta)$. Hence $\mathrm{PM} = 90^\circ - \arctan(x/2\zeta)$, or

$$
\mathrm{PM} = \arctan\frac{2\zeta}{\sqrt{\sqrt{1 + 4\zeta^4} - 2\zeta^2}} .
$$

For $\zeta = 0.2$, $0.4$, $0.6$ the result is $22.6^\circ$, $43.1^\circ$, $59.2^\circ$. For $\zeta$ up to about $0.7$ this is close to the rule $\mathrm{PM} \approx 100\,\zeta$ in degrees, with an error below $15\%$. For small $\zeta$, $x \to 1$ and $\mathrm{PM} \approx 2\zeta$ in radians, which is $115\,\zeta$ in degrees.

The servo has three poles, not two, so the formula is only an estimate for it. The table compares the overshoot it predicts with a numerical simulation.

| $K_v$ ($\mathrm{s^{-1}}$) | GM | PM | Overshoot from PM | Simulated overshoot |
|---|---|---|---|---|
| 2 | 6 | $43.2^\circ$ | $25\%$ | $25\%$ |
| 4 | 3 | $25.4^\circ$ | $48\%$ | $49\%$ |
| 8 | 1.5 | $8.9^\circ$ | $78\%$ | $76\%$ |

The agreement is good here because the third pole is fast. Textbooks often suggest a phase margin of $45^\circ$ to $60^\circ$ and a gain margin of at least $2$. These are starting points, not guarantees.

## Delay margin

A delay $\tau$ in the loop, from a computer or a transport pipe, multiplies $L$ by $e^{-\mathrm{j}\omega\tau}$. The modulus does not change, so $\omega_{gc}$ stays where it is, and the phase there drops by $\omega_{gc}\tau$ radians. The phase margin is used up when

$$
\tau_{\max} = \frac{\mathrm{PM}}{\omega_{gc}} \qquad (\mathrm{PM}\ \text{in radians}).
$$

For $K_v = 4\unit{s^{-1}}$, $\mathrm{PM} = 0.443\unit{rad}$ and $\tau_{\max} = 0.443/2.454 = 0.18\unit{s}$. For $K_v = 2\unit{s^{-1}}$, $\omega_{gc} = 1.559\unit{rad/s}$ and $\tau_{\max} = 0.48\unit{s}$. Two loops with the same phase margin do not tolerate the same delay: the one with the higher crossover is more sensitive. This is why fast loops need fast computers.

## When the two numbers are not enough

The margins look at the curve in two directions only: along the negative real axis and along the unit circle. The curve can come close to $-1$ between them. Consider

$$
L(s) = \frac{0.38\,(s^2 + 0.1s + 0.55)}{s(s+1)(s^2 + 0.06s + 0.5)} .
$$

Its phase never reaches $-180^\circ$, so the gain margin is infinite, and $\mathrm{PM} = 70^\circ$. Yet the curve passes at a distance of $0.27$ from $-1$, and two closed-loop poles are at $-0.010 \pm 0.714\,\mathrm{j}$, with a damping ratio of only $0.014$.

A safer single number is the shortest distance from the curve to $-1$, the minimum of $|1 + L(\mathrm{j}\omega)|$. Its inverse is the **peak sensitivity** $M_s$. At the phase crossover the distance is $1 - 1/\mathrm{GM}$, and at the gain crossover the chord of the unit circle is $2\sin(\mathrm{PM}/2)$. Neither can be shorter than $1/M_s$, so for $M_s > 1$

$$
\mathrm{GM} \ge \frac{M_s}{M_s - 1}, \qquad \mathrm{PM} \ge 2\arcsin\frac{1}{2M_s} .
$$

A limit on $M_s$ thus guarantees both margins, but not the reverse. With $M_s = 2$ we have $\mathrm{GM} \ge 2$ and $\mathrm{PM} \ge 29^\circ$. The servo with $K_v = 4\unit{s^{-1}}$ has $M_s = 2.72$.

## Checks and common mistakes

- **Limit of stability.** At $K_v = 12\unit{s^{-1}}$ both crossovers are at $4.47\unit{rad/s}$, $\mathrm{GM} = 1$ and $\mathrm{PM} = 0$, as they must be when the curve passes through $-1$.
- **Dimensions.** GM is a ratio and PM an angle, so $\mathrm{PM}/\omega_{gc}$ is a time once PM is in radians.
- **Reading the wrong frequency.** The phase margin is read where the *gain* crosses $0\unit{dB}$, and the gain margin where the *phase* crosses $-180^\circ$.
- **Plotting the closed loop.** The margins belong to the open-loop $L$, including the sensor and any filter.
- **Degrees in the delay formula.** Using $25.4$ in place of $0.443$ gives a delay 57 times too long.
- **Open-loop unstable plants.** For $L = K/(s-1)$ the loop is stable for $K > 1$, so the danger is too *little* gain. The criterion "GM greater than 1" fails there. Draw the Nyquist plot and count encirclements first.
- **Several crossovers.** A lightly damped resonance can make the gain cross $0\unit{dB}$ more than once. The smallest margin counts, and the delay margin may come from a higher crossover with a larger phase margin.

The margins are the working language of frequency design. [Lead and lag compensators](lead-and-lag-compensators.md) reshape $L$ to increase them, [dead time and feedforward](time-delay-and-feedforward.md) develops the effect of delay, and [robust control](../digital-and-nonlinear-control/robust-control.md) replaces the two numbers by bounds valid at every frequency.
