---
id: electrical-engineering/analog-electronics/electronic-oscillators
title: "Electronic oscillators"
summary: "The Barkhausen condition, Wien-bridge, Colpitts and quartz crystal oscillators, and how nonlinearity sets the amplitude."
prerequisites: [electrical-engineering/analog-electronics/feedback-amplifiers, electromagnetism/circuits/circuit-resonance]
tags: [oscillator, barkhausen, wien-bridge, colpitts, quartz-crystal]
aliases: ["oscillatori elettronici", "criterio di Barkhausen", "oscillatore a ponte di Wien"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Barkhausen stability criterion"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Barkhausen_stability_criterion
    license: CC-BY-SA-4.0
    note: "Checked: unit loop gain and phase a multiple of 360 degrees, necessary but not sufficient, poles placed slightly to the right and a nonlinearity that holds the amplitude."
---

Bring a microphone close to its own loudspeaker and the system howls. A faint sound is amplified, returns to the microphone, is amplified again, and soon sustains itself. An **electronic oscillator** does this on purpose. It is an amplifier that supplies its own input: a network returns part of the output, and at one frequency the returned signal is exactly what the amplifier needs to keep going. The circuit takes power from a constant supply and delivers an alternating voltage, with no input signal. Two questions decide its behaviour. Which frequency is selected? That is a matter of phase. How large does the oscillation become? That is a matter of nonlinearity, because a perfectly linear circuit has no preferred amplitude.

## The Barkhausen condition

An amplifier of gain $K$ drives a network that returns the fraction $F(s)$ of the output, *added* to the input. Here $s$ is the Laplace variable, in $\mathrm{s^{-1}}$, and $K$ and $F$ have no unit. With no external input, the signal must reproduce itself after one trip round the loop:

$$
v = KF(s)\,v \quad\Rightarrow\quad \left[1 - KF(s)\right]v = 0 .
$$

A nonzero steady sine wave of angular frequency $\omega_0$ is possible if this holds at $s = \mathrm{j}\omega_0$, with $\mathrm{j}$ the imaginary unit:

$$
KF(\mathrm{j}\omega_0) = 1 .
$$

This is the **Barkhausen condition**. It contains two real conditions: the phase shift round the loop is a multiple of $360^\circ$, and the size of the loop gain is $1$. It is the same as the loop gain $T = -1$ of [negative feedback](feedback-amplifiers.md), where the subtraction supplies the other $180^\circ$.

The condition describes an oscillation that already exists. It says nothing about growth. To start from noise, the circuit needs a pair of poles in the right half-plane, which in simple circuits like the two below means a loop gain a little *above* $1$ at $\omega_0$. A loop gain above $1$ at zero phase is not a sufficient test for every loop. The complete one is the [Nyquist criterion](../../control-engineering/classical-control/nyquist-stability-criterion.md).

## The Wien-bridge oscillator

The network is a series $R$ and $C$ from the output to the amplifier's non-inverting input, and an equal $R$ and $C$ in parallel from there to ground. Set $x = sRC$. The series branch has impedance $R(1 + x)/x$ and the parallel branch $R/(1 + x)$. The divider gives

$$
F = \frac{R/(1 + x)}{R(1 + x)/x + R/(1 + x)} = \frac{x}{(1 + x)^2 + x} = \frac{x}{x^2 + 3x + 1} .
$$

At $x = \mathrm{j}$ the terms $x^2$ and $1$ cancel, and $F = 1/3$, a real number. So

$$
\omega_0 = \frac{1}{RC}, \qquad K = 3 .
$$

The amplifier is a non-inverting [operational amplifier](../../electromagnetism/electronics/operational-amplifiers.md) stage with $K = 1 + R_2/R_1$, so $R_2 = 2R_1$ is the limit.

For any other $K$, the equation $1 - KF = 0$ becomes $x^2 + (3 - K)x + 1 = 0$. Its roots, for $K$ close to $3$, are

$$
s = \frac{K - 3}{2}\,\omega_0 \pm \mathrm{j}\,\omega_0\sqrt{1 - \frac{(K - 3)^2}{4}} .
$$

For $K < 3$ any oscillation dies away. For $K > 3$ it grows as $e^{(K - 3)\omega_0t/2}$.

![Left: the Wien-bridge oscillator. Right: calculated start from 20 mV with R = 10 kilohm, C = 10 nF, small-signal gain 3.1 and the cubic saturation of the text. The growth first follows the exponential law of the linear circuit (dashed), then levels off at the predicted amplitude of 1 V (dotted).](../../../figures/electrical-engineering/analog-electronics/wien-bridge-start-up.svg)

## How the amplitude is set

In a linear circuit with $K > 3$ the growth would never end. In a real one the amplifier saturates, gradually or abruptly, and its *effective* gain falls as the signal grows. The amplitude settles where the effective gain is exactly $3$.

Take as a model the output $v_\text{out} = K_0v - k_3v^3$, with $k_3$ in $\mathrm{V^{-2}}$. For $v = V\cos\omega_0t$ use $\cos^3\theta = \tfrac34\cos\theta + \tfrac14\cos3\theta$. The part of the output at the frequency $\omega_0$ has the gain

$$
K(V) = K_0 - \tfrac34k_3V^2 .
$$

The network attenuates the third harmonic somewhat more than the fundamental, and that harmonic is small here, so we neglect it. Setting $K(V) = 3$,

$$
V = \sqrt{\frac{4\,(K_0 - 3)}{3k_3}} .
$$

This equilibrium is stable. If the amplitude is too large, the gain is below $3$ and it shrinks. If too small, it grows. The final state is a [limit cycle](../../mechanics/nonlinear-dynamics-and-chaos/limit-cycles.md), independent of the start. The same method, applied to general loops, is that of [describing functions](../../control-engineering/digital-and-nonlinear-control/describing-functions.md).

There is a compromise: a large excess $K_0 - 3$ starts quickly but must be removed by strong saturation, which distorts the wave. A cleaner design lets a slow element, such as a resistor whose value depends on its temperature, adjust $R_1$ or $R_2$ according to the average amplitude. The gain is then nearly constant within one cycle.

## Worked example

With $R = 10\unit{k\Omega}$ and $C = 10\unit{nF}$, $RC = 1.0\times10^{-4}\unit{s}$ and

$$
f_0 = \frac{1}{2\pi RC} = 1.59\unit{kHz} .
$$

Choose $R_1 = 10\unit{k\Omega}$ and $R_2 = 21\unit{k\Omega}$, so $K_0 = 3.1$. The growth rate is $0.05\cdot10^4 = 500\unit{s^{-1}}$: a factor $e$ every $2.0\unit{ms}$, or $37\%$ per cycle. From $1\unit{mV}$ of noise to $1\unit{V}$ the linear law needs $\ln(1000)/500 = 13.8\unit{ms}$, about $22$ cycles.

With $k_3 = 0.133\unit{V^{-2}}$ the amplitude is $V = \sqrt{0.4/0.4} = 1.0\unit{V}$ at the input and $3.0\unit{V}$ at the output. A numerical solution of the nonlinear circuit gives the same values, with a third harmonic of $1.7\%$ in the output and a frequency $0.06\%$ below $f_0$.

## The Colpitts oscillator

At radio frequencies an [LC resonance](../../electromagnetism/circuits/circuit-resonance.md) selects the frequency better. In the Colpitts circuit a transistor of transconductance $g_m$ has a capacitor $C_1$ from collector to emitter, $C_2$ from base to emitter, and an inductor $L$ from collector to base. The emitter is at signal ground, and $R$ is the total resistance at the collector. Neglect the base current and the transistor's own capacitances.

The current through $L$ into the base node flows on into $C_2$, so it equals $sC_2v_b$, and the collector voltage is $v_c = (1 + s^2LC_2)\,v_b$. The current balance at the collector is

$$
g_mv_b + \left(\frac1R + sC_1\right)(1 + s^2LC_2)\,v_b + sC_2v_b = 0 .
$$

Set $s = \mathrm{j}\omega$ and divide by $v_b$. The imaginary part, $\omega(C_1 + C_2) - \omega^3LC_1C_2 = 0$, fixes the frequency, and the real part, $g_mR = \omega^2LC_2 - 1$, the gain:

$$
\omega_0 = \sqrt{\frac{C_1 + C_2}{L\,C_1C_2}}, \qquad g_mR = \frac{C_2}{C_1} .
$$

The coil resonates with the two capacitors in series. For example, $L = 10\unit{\mu H}$, $C_1 = 220\unit{pF}$ and $C_2 = 1.0\unit{nF}$ give $3.75\unit{MHz}$. With $R = 5.0\unit{k\Omega}$ the limit is $g_m = 4.55/R = 0.91\unit{mS}$, and a practical circuit would start with more.

## Quartz crystals and frequency stability

Suppose the amplifier adds a small unwanted phase shift, for example because it warms up. The frequency must move until the network compensates it. A network whose phase changes steeply with frequency needs only a small move. For the Wien network the slope at $\omega_0$ is $\dd\varphi/\dd(\ln\omega) = -2/3$, so $1^\circ$ costs $2.6\%$ in frequency. For a resonator of quality factor $Q$ the slope is $-2Q$.

A **quartz crystal** is a piezoelectric plate whose mechanical resonance appears at its terminals as a series circuit $L_m$, $C_m$, $R_m$, in parallel with the capacitance $C_0$ of the electrodes. Take $L_m = 10\unit{mH}$, $C_m = 0.025\unit{pF}$, $R_m = 20\unit{\Omega}$ and $C_0 = 5.0\unit{pF}$ as plausible values. The series resonance is $1/(2\pi\sqrt{L_mC_m}) = 10.07\unit{MHz}$ and $Q = 3.2\times10^4$. Now $1^\circ$ of phase costs only $0.28$ parts per million.

Above the series resonance the net reactance is inductive, up to the parallel resonance at

$$
f_p = f_s\sqrt{1 + \frac{C_m}{C_0}},
$$

here only $25\unit{kHz}$ higher. A crystal can therefore replace the coil of a Colpitts circuit, and the frequency is confined to this narrow interval whatever the other parts do.

## Checks and common mistakes

- **Dimensions.** $RC$ and $\sqrt{LC}$ are times, and $g_mR$ is a pure number.
- **Limiting case.** For $K = 3$ exactly, the Wien poles are $\pm\mathrm{j}\omega_0$ and every amplitude is possible. This is an ideal boundary, not a design.
- **Designing for a loop gain of exactly 1.** Tolerances would leave it below, with no oscillation, or above, with an amplitude set by saturation anyway.
- **Forgetting the amplifier's own phase.** Its lag is part of the loop, so the frequency is lower than the formula when the amplifier is slow.
- **Looking for the input that starts it.** Noise and the switch-on transient are enough.

When the frequency must follow a control voltage or a reference, the oscillator becomes part of a [phase-locked loop](phase-locked-loops.md).
