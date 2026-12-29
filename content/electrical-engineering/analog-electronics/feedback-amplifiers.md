---
id: electrical-engineering/analog-electronics/feedback-amplifiers
title: "Negative feedback in amplifiers"
summary: "How feedback trades gain for accuracy, bandwidth and better input and output resistance, and when it makes an amplifier unstable."
prerequisites: [electromagnetism/electronics/operational-amplifiers, electrical-engineering/analog-electronics/amplifier-frequency-response]
tags: [negative-feedback, loop-gain, stability, phase-margin, amplifier]
aliases: ["retroazione negativa", "controreazione", "amplificatori retroazionati"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Negative-feedback amplifier"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Negative-feedback_amplifier
    license: CC-BY-SA-4.0
    note: "Checked: closed-loop gain, desensitivity factor, single-pole bandwidth raised by the same factor, series and shunt effect on resistances, oscillation when loop gain is -1."
---

Gain is easy to obtain and hard to control. The gain of a transistor stage changes with temperature, with the load and from one specimen to the next. Resistor ratios, in contrast, can be made accurate and stable. **Negative feedback** converts one into the other: build an amplifier with far more gain than needed, return an accurate fraction of the output, and subtract it from the input. The amplifier then works on the small remaining error and keeps correcting its own output. The excess gain is not wasted. It is exchanged for accuracy, for bandwidth, and for input and output resistances closer to the ideal. The same factor governs all these improvements. The price is a risk: a correction that arrives too late can push in the wrong direction, and the amplifier may oscillate.

## The loop

An amplifier of gain $A$ receives the error $v_e$. A network, usually of resistors, returns the fraction $b$ of the output:

$$
v_\text{out} = A\,v_e, \qquad v_e = v_\text{in} - b\,v_\text{out} .
$$

Voltages are in $\mathrm{V}$, while $A$ and $b$ are pure numbers. Substitute the second equation in the first and collect $v_\text{out}$:

$$
v_\text{out}\,(1 + Ab) = A\,v_\text{in}
\quad\Rightarrow\quad
G = \frac{v_\text{out}}{v_\text{in}} = \frac{A}{1 + Ab} .
$$

$A$ is the **open-loop gain**, $G$ the **closed-loop gain** and $T = Ab$ the **loop gain**, the gain met in one trip round the loop. For $T \gg 1$, $G \approx 1/b$: the network alone fixes the gain. The error is then small, $v_e = v_\text{in}/(1 + T)$, which is the reason behind the first rule used with [operational amplifiers](../../electromagnetism/electronics/operational-amplifiers.md).

## What the factor 1 + T improves

**Accuracy.** Differentiate $G$ with respect to $A$, at constant $b$:

$$
\frac{\dd G}{\dd A} = \frac{(1 + Ab) - Ab}{(1 + Ab)^2} = \frac{1}{(1+T)^2}
\quad\Rightarrow\quad
\frac{\dd G}{G} = \frac{1}{1 + T}\,\frac{\dd A}{A} .
$$

A small relative change of $A$ reaches the output divided by $1 + T$. Slight curvature of the amplifier's characteristic is a change of $A$ along the signal, so distortion is reduced in a similar way, provided that $T$ remains large over the whole swing. Errors of $b$ are not reduced at all.

**Bandwidth.** Let the amplifier have one pole, $A(s) = A_0/(1 + s/\omega_1)$, as in the [one-pole model](amplifier-frequency-response.md), with $s$ the Laplace variable and $\omega_1 = 2\pi f_1$. Then

$$
G(s) = \frac{A_0}{1 + s/\omega_1 + A_0b} = \frac{A_0}{1 + T_0}\cdot\frac{1}{1 + \dfrac{s}{(1 + T_0)\,\omega_1}}, \qquad T_0 = A_0b .
$$

There is still one pole, but its corner has moved from $f_1$ to $(1 + T_0)f_1$. The gain has fallen by the same factor, so the product of gain and bandwidth remains $A_0f_1$.

**Input resistance.** Suppose the fed-back voltage is in *series* with the input, as in the non-inverting amplifier. The input resistance $R_i$ of the bare amplifier then carries only the error voltage, and the input current is $v_e/R_i = v_\text{in}/\left[(1 + T)R_i\right]$. The source sees

$$
R_\text{in} = (1 + T)\,R_i .
$$

**Output resistance.** Suppose the feedback senses the output *voltage*. Model the output as a source $Av_e$ behind a resistance $R_o$. Set $v_\text{in} = 0$ and apply a test voltage $v_x$ at the output. The error is $-bv_x$, so the internal source becomes $-Tv_x$, and the test current is $(v_x + Tv_x)/R_o$ (neglecting the current taken by the network). Hence

$$
R_\text{out} = \frac{R_o}{1 + T} .
$$

The other connections follow the same logic. Feedback connected in series multiplies a resistance by $1 + T$, and feedback connected in parallel (shunt) divides it. Sensing the output current, instead of the voltage, raises the output resistance and makes the circuit a better current source.

## Worked example

An operational amplifier has $A_0 = 10^5$, $f_1 = 10\unit{Hz}$, $R_i = 2.0\unit{M\Omega}$ and $R_o = 75\unit{\Omega}$. With $R_1 = 1.0\unit{k\Omega}$ and $R_2 = 99\unit{k\Omega}$ the network returns $b = R_1/(R_1 + R_2) = 0.0100$, and $T_0 = 1000$.

| quantity | open loop | closed loop |
|---|---|---|
| gain | $10^5$ | $10^5/1001 = 99.90$ |
| gain if $A_0$ falls by half | $5\times10^4$ | $99.80$ |
| bandwidth | $10\unit{Hz}$ | $10.0\unit{kHz}$ |
| input resistance | $2.0\unit{M\Omega}$ | $2.0\unit{G\Omega}$ |
| output resistance | $75\unit{\Omega}$ | $0.075\unit{\Omega}$ |

Halving the open-loop gain changes the result by $0.10\%$. These improvements belong to low frequencies. At $1\unit{kHz}$ the open-loop gain is only about $10^3$, so $|T| \approx 10$, and the output resistance is no longer milliohms but several ohms.

## When feedback makes things worse

Every pole of the amplifier adds up to $90^\circ$ of lag. If the total lag reaches $180^\circ$, the subtracted signal is in fact added. Should $|T| = 1$ at that frequency, then $T = -1$ and the denominator $1 + T$ vanishes: an output can exist with no input. If $|T|$ is larger than $1$ there, the oscillation normally grows. The distance from this condition is the [phase margin](../../control-engineering/classical-control/gain-and-phase-margins.md),

$$
\mathrm{PM} = 180^\circ + \arg T(\mathrm{j}\omega_\text{c}), \qquad |T(\mathrm{j}\omega_\text{c})| = 1,
$$

where $\mathrm{j}$ is the imaginary unit and $\omega_\text{c}$ the crossover. For a resistive network $b$ has no phase, so $|T| = 1$ means $|A| = 1/b$: on a Bode plot, the crossover is where the curve of $|A|$ meets the horizontal line $1/b$.

One pole gives at most $90^\circ$ and never causes trouble. Consider a faster amplifier with $A_0 = 10^4$ and three poles, at $10\unit{kHz}$, $1\unit{MHz}$ and $10\unit{MHz}$. Its lag reaches $180^\circ$ at $3.18\unit{MHz}$, where $|A| = 8.99$. The loop is therefore stable for $b < 1/8.99 = 0.111$.

![Top: the feedback loop. Middle: gain of the three-pole amplifier alone (solid) and with feedback b = 0.01 (dashed) and b = 0.1 (dash-dotted). Bottom: phase of the amplifier alone. The vertical lines mark the crossovers, and the marked points lie 48 and 1.8 degrees above the limit of -180 degrees. The small margin appears as a tall peak in the closed-loop gain.](../../../figures/electrical-engineering/analog-electronics/feedback-loop-gain-and-margin.svg)

- With $b = 0.01$ (gain near $100$) the crossover is at $0.78\unit{MHz}$ and the margin is $48^\circ$. The gain rises by $1.9$ dB before falling.
- With $b = 0.1$ (gain near $10$) the crossover is at $3.01\unit{MHz}$ and the margin is $1.8^\circ$. The gain peaks at about $34$ times its low-frequency value. The circuit is barely stable and useless.
- With $b = 1$ two closed-loop poles have positive real parts, and the amplifier oscillates.

*More* feedback, that is a *lower* closed-loop gain, is the harder case. The usual remedy is **dominant-pole compensation**: lower the first pole until $|T|$ has fallen below $1$ before the others act. Moving it from $10\unit{kHz}$ to $100\unit{Hz}$ gives $b = 1$ a crossover at $0.78\unit{MHz}$ and a margin of $47^\circ$. The cost is loop gain at all frequencies above $100\unit{Hz}$.

## Checks and common mistakes

- **Limiting cases.** For $b \to 0$, $G \to A$ and nothing improves. For $A \to \infty$, $G \to 1/b$.
- **Sign.** Some books define the loop gain as $-Ab$, or write $1 - Ab$ for a network that adds. Check on the diagram whether the returned signal is subtracted.
- **Expecting feedback to extend the output range.** It cannot raise the output beyond the supply. Once the amplifier saturates, $A$ falls to almost zero and the loop is lost.
- **Expecting better noise at the input.** Feedback reduces signal and input noise together, so it does not improve their ratio. The resistors even add noise.
- **Assuming a follower is the safest circuit.** With $b = 1$ it has the largest loop gain, and with a capacitive load, which adds a pole with $R_o$, it is prone to oscillate.

The general theory is that of [feedback control systems](../../control-engineering/classical-control/feedback-control-systems.md), and the complete stability test is the [Nyquist criterion](../../control-engineering/classical-control/nyquist-stability-criterion.md). Used on purpose, the instability of this page produces [electronic oscillators](electronic-oscillators.md).
