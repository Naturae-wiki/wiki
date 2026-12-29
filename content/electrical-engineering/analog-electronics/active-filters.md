---
id: electrical-engineering/analog-electronics/active-filters
title: "Active filters"
summary: "Sallen-Key and state-variable sections built on operational amplifiers, and Butterworth and Chebyshev responses assembled from them."
prerequisites: [electromagnetism/electronics/operational-amplifiers, electromagnetism/circuits/electric-filters, signals-and-systems/linear-systems/poles-and-zeros]
tags: [active-filters, operational-amplifiers, sallen-key, butterworth, chebyshev]
aliases: [filtri attivi, cella di Sallen-Key, filtro a variabili di stato]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Sallen–Key topology"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sallen%E2%80%93Key_topology
    license: CC-BY-SA-4.0
    note: "Compared: node equations of the unity-gain low-pass section, its transfer function, natural frequency and Q; high Q needs a wide spread of component values."
  - title: "Active filter"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Active_filter
    license: CC-BY-SA-4.0
    note: "Compared: inductors large and costly at audio frequencies, isolation between stages, limits from amplifier bandwidth, high-frequency output impedance and saturation, Q = 0.707 for Butterworth order 2."
---

A [filter](../../electromagnetism/circuits/electric-filters.md) made of resistors and capacitors has a gentle, rounded transition from the band it passes to the band it stops. Chaining more RC sections makes the final slope steeper, but the corner stays soft. A sharp corner needs a circuit that can resonate a little, lifting the response just before it falls. An inductor can do that, but at audio frequencies inductors are large, heavy and lossy. An **active filter** obtains the same effect from resistors, capacitors and an [operational amplifier](../../electromagnetism/electronics/operational-amplifiers.md): the amplifier feeds part of the output back into the RC network, at the right phase to support the signal near the corner. Its low output resistance also lets one section drive the next without being loaded by it.

## The second-order section

Active filters are usually built from blocks of order two. With the Laplace variable $s$ (in $\mathrm{s^{-1}}$), the standard low-pass block is

$$
H(s) = \frac{V_\text{out}(s)}{V_\text{in}(s)} = \frac{K\,\omega_0^2}{s^2 + \dfrac{\omega_0}{Q}\,s + \omega_0^2} .
$$

Here $K$ is the gain at zero frequency, $\omega_0$ the natural angular frequency in $\mathrm{rad/s}$, and $Q$ the dimensionless quality factor. In terms of [poles](../../signals-and-systems/linear-systems/poles-and-zeros.md), $\omega_0$ is the distance of a complex pole pair from the origin, and $-\omega_0/(2Q)$ is its real part. For $Q \le 1/2$ the poles are real, which is all that a passive RC network can give. For $Q > 1/2$ they are complex.

For sinusoidal signals set $s = \mathrm{j}\omega$, where $\mathrm{j}$ is the imaginary unit. At $\omega = \omega_0$ the terms $s^2$ and $\omega_0^2$ cancel, so $|H| = |K|\,Q$. This gives a direct way to measure $Q$ in the laboratory.

## The Sallen-Key circuit

The left part of the figure shows the unity-gain Sallen-Key low-pass section. The amplifier is a voltage follower. Capacitor $C_1$ returns the output to the node between the two resistors, and $C_2$ goes to ground.

![Left: a unity-gain Sallen-Key low-pass section with equal resistors. Right: calculated gain of two such sections and of their cascade, a fourth-order Butterworth design for 1 kHz with the standard component values of the worked example. The peak of section 2 compensates for the early fall of section 1.](../../../figures/electrical-engineering/analog-electronics/sallen-key-butterworth-sections.svg)

Take general resistors, $R_1$ at the input and $R_2$ after it, and an ideal amplifier. The follower makes $V_+ = V_\text{out}$, and no current enters the amplifier input. The current through $R_2$ therefore all flows into $C_2$:

$$
\frac{V_x - V_\text{out}}{R_2} = sC_2V_\text{out}
\quad\Rightarrow\quad
V_x = (1 + sR_2C_2)\,V_\text{out} .
$$

At node $V_x$ the current arriving through $R_1$ equals the current leaving through $R_2$ and $C_1$:

$$
\frac{V_\text{in} - V_x}{R_1} = sC_2V_\text{out} + sC_1\,(V_x - V_\text{out}) .
$$

From the first result, $V_x - V_\text{out} = sR_2C_2V_\text{out}$. Multiply by $R_1$ and insert both expressions:

$$
V_\text{in} = \left[1 + sR_2C_2 + sR_1C_2 + s^2R_1R_2C_1C_2\right]V_\text{out} .
$$

Comparing the inverse of the bracket with the standard block gives $K = 1$ and

$$
\omega_0 = \frac{1}{\sqrt{R_1R_2C_1C_2}}, \qquad
Q = \frac{\sqrt{R_1R_2C_1C_2}}{C_2\,(R_1 + R_2)} .
$$

With $R_1 = R_2 = R$ these become

$$
\omega_0 = \frac{1}{R\sqrt{C_1C_2}}, \qquad Q = \frac12\sqrt{\frac{C_1}{C_2}} .
$$

The capacitor ratio sets $Q$, and $R$ then sets the frequency. Since $\sqrt{R_1R_2}/(R_1+R_2)$ is largest for equal resistors, a wanted $Q$ requires $C_1/C_2 \ge 4Q^2$.

**Checks.** $RC$ has the unit $\mathrm{\Omega\,F = s}$, so $\omega_0$ is in $\mathrm{s^{-1}}$ and $Q$ has no unit. If $C_1 \to 0$ the feedback path is open, and the bracket becomes $1 + s(R_1+R_2)C_2$, a first-order RC filter, as the circuit shows.

## The state-variable section

The state-variable filter uses more amplifiers and gives three outputs at once. Two inverting integrators in a chain follow a summing amplifier, whose output is $V_\text{HP}$:

$$
V_\text{BP} = -\frac{\omega_0}{s}V_\text{HP}, \qquad
V_\text{LP} = -\frac{\omega_0}{s}V_\text{BP} = \frac{\omega_0^2}{s^2}V_\text{HP} .
$$

For integrators with resistor $R$ and capacitor $C$, $\omega_0 = 1/(RC)$. The summing amplifier is wired to form

$$
V_\text{HP} = -V_\text{in} - V_\text{LP} + \frac1Q V_\text{BP} .
$$

Substituting the integrator relations and collecting $V_\text{HP}$ gives

$$
\frac{V_\text{HP}}{V_\text{in}} = \frac{-s^2}{s^2 + \dfrac{\omega_0}{Q}s + \omega_0^2} .
$$

Multiplying by $-\omega_0/s$ gives a band-pass output, and multiplying by $\omega_0^2/s^2$ a low-pass output. All three share the same poles. The circuit needs at least three amplifiers, but $\omega_0$ and $Q$ are set by separate components, so each can be tuned without moving the other. The names of the outputs mean high-pass, band-pass and low-pass. The two integrator outputs are the state variables, as in a [state-space model](../../control-engineering/state-space-control/state-space-models.md).

## Butterworth and Chebyshev responses

A filter of even order $n$ is a cascade of $n/2$ sections. The choice of all the $\omega_0$ and $Q$ values decides the shape of the response.

The **Butterworth** low-pass filter has

$$
|H(\mathrm{j}\omega)|^2 = \frac{1}{1 + (\omega/\omega_\text{c})^{2n}} .
$$

The gain falls steadily, without ripple, and equals $1/\sqrt2$ ($-3.01$ dB) at the cutoff $\omega_\text{c}$ for every order. Its poles lie on a circle of radius $\omega_\text{c}$, so all sections have $\omega_0 = \omega_\text{c}$. For even $n$ the pole pairs make angles $\theta_k = (2k-1)\,90^\circ/n$ with the negative real axis, with $k = 1, \dots, n/2$. The real part of a pole is $-\omega_\text{c}\cos\theta_k$, and setting it equal to $-\omega_0/(2Q_k)$ gives

$$
Q_k = \frac{1}{2\cos\theta_k} .
$$

The **Chebyshev** (type I) filter accepts a ripple in the passband in exchange for a faster fall just outside it:

$$
|H(\mathrm{j}\omega)|^2 = \frac{1}{1 + \varepsilon^2\,T_n^2(\omega/\omega_\text{p})} ,
$$

where $T_n$ is the Chebyshev polynomial of degree $n$, $\omega_\text{p}$ the edge of the passband, and $\varepsilon$ sets the ripple. Inside the passband $T_n^2$ oscillates between 0 and 1, so the gain oscillates between 1 and $1/\sqrt{1+\varepsilon^2}$. Its poles lie on an ellipse, so the sections have different values of $\omega_0$.

For $n = 4$ and a ripple of 1 dB, $\varepsilon = 0.509$. At twice the edge frequency, $T_4(2) = 8\cdot 2^4 - 8\cdot 2^2 + 1 = 97$, and the attenuation is $33.9$ dB. The fourth-order Butterworth filter gives $24.1$ dB at twice its cutoff. The price is a sharper section, with $Q = 3.56$ instead of $1.31$, and more ringing after a step.

## Worked example

Design a fourth-order Butterworth low-pass filter with cutoff $f_\text{c} = 1\unit{kHz}$, using equal-resistor Sallen-Key sections.

1. The angles are $22.5^\circ$ and $67.5^\circ$, so $Q_1 = 0.541$ and $Q_2 = 1.307$.
2. The ideal ratios $C_1/C_2 = 4Q^2$ are $1.17$ and $6.83$. Standard capacitors come close: $12\unit{nF}$ with $10\unit{nF}$ (ratio $1.20$, $Q = 0.548$), and $33\unit{nF}$ with $4.7\unit{nF}$ (ratio $7.02$, $Q = 1.325$).
3. The resistors follow from $R = 1/(2\pi f_\text{c}\sqrt{C_1C_2})$: $14.53\unit{k\Omega}$ and $12.78\unit{k\Omega}$. Choose $14.5\unit{k\Omega}$ and $12.7\unit{k\Omega}$ from a fine series or by combining resistors.

With these values section 1 has a gain of $-5.21$ dB at 1 kHz and section 2 has $+2.50$ dB. The total is $-2.71$ dB, against the ideal $-3.01$ dB. At 2 kHz the total is $-23.9$ dB. Neither section is a good filter alone; the flat response belongs to the pair.

## Common mistakes and limits

- **Cascading identical sections.** Two sections with $Q = 0.707$ and the same $\omega_0$ give $-6$ dB at the cutoff, not a fourth-order Butterworth filter.
- **Ignoring the amplifier's speed.** The derivation assumes unlimited gain. A real amplifier needs a gain-bandwidth product far above $Qf_0$, or both $\omega_0$ and $Q$ shift.
- **Trusting the stopband at any frequency.** In the Sallen-Key low-pass circuit $C_1$ connects the input network directly to the output. At high frequency the real amplifier no longer holds its output resistance low, signal leaks through $C_1$, and the attenuation stops growing.
- **High $Q$ in one amplifier.** The unity-gain circuit needs $C_1/C_2 = 400$ for $Q = 10$. A state-variable section suits high $Q$ better.
- **Clipping inside the chain.** A section with large $Q$ amplifies near $\omega_0$ and can saturate even when the final output is small. Placing low-$Q$ sections first reduces this risk.

A common use is the filter placed before a converter to prevent [aliasing](../../signals-and-systems/digital-signal-processing/aliasing-and-reconstruction.md). The shape of the gain curves is read with [Bode plots](../../signals-and-systems/linear-systems/bode-plots.md). If the feedback is strong enough to bring the poles onto the imaginary axis, the filter becomes an [oscillator](electronic-oscillators.md).
