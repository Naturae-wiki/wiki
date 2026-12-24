---
id: electromagnetism/circuits/electric-filters
title: Filters
summary: 'Circuits passing or blocking frequency ranges: low-pass, high-pass, band-pass, with transfer functions.'
prerequisites:
- electromagnetism/circuits/impedance
tags: [electromagnetism, circuits, filters, transfer-function, cutoff-frequency, decibel]
aliases: [filtri elettrici, filtro passa-basso, filtro passa-alto, funzione di trasferimento]
references:
  - title: "Electronic filter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electronic_filter"
    license: "CC-BY-SA-4.0"
    note: "Transfer function as output over input, low-pass and high-pass behaviour, order set by the number of reactive elements. Slopes and the band-pass case not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A loudspeaker box often holds two speakers, a large one for low notes and a small one for high notes. One cable comes in, with the whole music on it. Inside, a coil and a few capacitors send each part of the sound where it belongs. Nothing in the box listens or decides. The components let some frequencies through more easily than others, and that is enough.

A circuit that does this is a **filter**. It works because the [impedance](impedance.md) of a capacitor falls with frequency and that of a coil grows. Put one of them in a voltage divider, and the fraction of the voltage that arrives at the output depends on frequency.

## Transfer function

A filter has an input, where a signal $\tilde V_\text{in}$ is applied, and an output, where $\tilde V_\text{out}$ is taken. For a linear circuit in the steady state, at angular frequency $\omega$ (in $\mathrm{rad/s}$), the ratio of the two phasors is the **transfer function**

$$
H(\omega) = \frac{\tilde V_\text{out}}{\tilde V_\text{in}}
$$

a complex number without units. Its modulus $|H|$ is the **gain**: the ratio of the amplitudes. Its argument is the phase by which the output leads the input. We suppose that the source has no internal resistance, and that nothing is connected to the output except what is stated.

Gains span many powers of ten, so they are given in **decibels**:

$$
G = 20\log_{10}|H|
$$

A factor 10 in amplitude is $20\unit{dB}$, a factor 2 is $6.0\unit{dB}$, and $1/\sqrt2$ is $-3.0\unit{dB}$. Gains in decibels of stages that don't disturb each other add, because the factors multiply.

**Why $H$ describes any signal.** The circuit is linear. Split a periodic input into sinusoids by its [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md), multiply each by the value of $H$ at its frequency, and add. The sum is the output, in the steady state. A filter can change the size and phase of what is there. It cannot create frequencies that are not.

## First order: one capacitor

**Low-pass.** A resistor $R$ (in ohms) in series is followed by a capacitor $C$ (in farads) across the output. By the divider rule,

$$
H = \frac{1/i\omega C}{R + 1/i\omega C} = \frac{1}{1 + i\omega/\omega_\text c},\qquad \omega_\text c = \frac{1}{RC}
$$

$$
|H| = \frac{1}{\sqrt{1 + (\omega/\omega_\text c)^2}},\qquad \arg H = -\arctan\frac{\omega}{\omega_\text c}
$$

Far below $\omega_\text c$ the capacitor is almost a cut and the whole voltage appears across it: $H\approx1$. Far above, it is almost a short circuit, and $|H|\approx\omega_\text c/\omega$. The gain then falls by $20\unit{dB}$ for each factor 10 in frequency. The **cutoff frequency** $f_\text c = \omega_\text c/2\pi$ separates the two regions. There $|H| = 1/\sqrt2$, the power that the output would give to a resistor is halved, and the output lags by $45^\circ$. It isn't a wall. At $2f_\text c$ almost half of the amplitude, $0.447$, still passes.

**High-pass.** Exchange the two components and take the output across the resistor:

$$
H = \frac{R}{R + 1/i\omega C} = \frac{i\omega/\omega_\text c}{1 + i\omega/\omega_\text c},\qquad |H| = \frac{\omega/\omega_\text c}{\sqrt{1 + (\omega/\omega_\text c)^2}}
$$

with the same $\omega_\text c$. Now slow signals are blocked, and a constant voltage completely. Capacitors between the stages of an amplifier do this job. The two outputs, across $C$ and across $R$, always add up to the input, so $H_\text{low} + H_\text{high} = 1$.

A coil and a resistor do the same: the output across $R$ is low-pass, across $L$ high-pass, with $\omega_\text c = R/L$.

![Left: gain against frequency of the RC low-pass (solid) and high-pass (dashed) filters and of a second-order LC low-pass (dotted), which falls twice as fast above the cutoff. Right: a square wave (thin line) sent through an RC low-pass filter with cutoff at 1.6 kHz. At 500 Hz only the corners are rounded (solid), at 5 kHz the output is nearly triangular and less than half as high (dashed)](../../../figures/electromagnetism/circuits/filter-gain-and-square-wave.svg)

## Band-pass

Take a resistor, a coil and a capacitor in series, with the output across the resistor. The capacitor blocks low frequencies, the coil high ones. With $\omega_0 = 1/\sqrt{LC}$ and $\mathcal Q = \omega_0L/R$,

$$
H = \frac{R}{R + i\left(\omega L - \dfrac{1}{\omega C}\right)} = \frac{1}{1 + i\mathcal Q\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)}
$$

At $\omega_0$ everything passes. The gain is $1/\sqrt2$ where the imaginary part of the denominator is $\pm1$. These two frequencies differ by $\Delta\omega = \omega_0/\mathcal Q = R/L$, the **bandwidth**. With the output taken across coil and capacitor together, $H$ becomes one minus this: a **band-stop** or *notch* filter, which suppresses only the neighbourhood of $\omega_0$.

With $R = 20\unit\Omega$, $L = 10\unit{mH}$, $C = 1.0\unit{\mu F}$ the centre is at $1.59\unit{kHz}$, $\mathcal Q = 5.0$ and the bandwidth is $318\unit{Hz}$. At half or twice the central frequency the gain is $0.13$.

## Second order: steeper walls

To separate neighbouring frequencies, one capacitor is not enough. Put a coil $L$ in series and a capacitor $C$ in parallel with the load $R$. Capacitor and load together have the impedance $R/(1 + i\omega RC)$, so

$$
H = \frac{R/(1 + i\omega RC)}{i\omega L + R/(1 + i\omega RC)} = \frac{R}{R + i\omega L - \omega^2RLC} = \frac{1}{1 - x^2 + ix/\mathcal Q}
$$

with $x = \omega/\omega_0$, $\omega_0 = 1/\sqrt{LC}$ and, in this circuit, $\mathcal Q = R/\omega_0L$. For $x\gg1$, $|H|\approx1/x^2$: the gain falls by $40\unit{dB}$ for each factor 10. In general each independent energy-storing element can add $20\unit{dB}$ to this slope.

What happens near $\omega_0$ depends on $\mathcal Q$. From

$$
\frac{1}{|H|^2} = (1 - x^2)^2 + \frac{x^2}{\mathcal Q^2} = 1 + \left(\frac{1}{\mathcal Q^2} - 2\right)x^2 + x^4
$$

we see that for $\mathcal Q > 1/\sqrt2$ the denominator first *decreases*, and the gain has a peak above 1. The choice $\mathcal Q = 1/\sqrt2$ removes the term in $x^2$:

$$
|H| = \frac{1}{\sqrt{1 + x^4}}
$$

The response is as flat as possible at low frequency, and its cutoff is exactly $\omega_0$. It is the second-order member of the family of **Butterworth filters**, with $|H| = 1/\sqrt{1 + x^{2n}}$ for order $n$.

**Cascades need care.** One might connect two equal RC low-pass filters in a row and expect $H = 1/(1 + s)^2$, with $s = i\omega RC$. But the second loads the first. Let $\tilde V_1$ be the voltage at the middle point. The current that arrives through the first resistor divides between the first capacitor and the second stage, of impedance $R + 1/i\omega C$. Multiplied by $R$, this reads

$$
\tilde V_\text{in} - \tilde V_1 = s\tilde V_1 + \frac{s}{1 + s}\tilde V_1,\qquad \tilde V_\text{out} = \frac{\tilde V_1}{1 + s}
$$

and so $\tilde V_\text{in} = (1 + 3s + s^2)\,\tilde V_\text{out}$. At $\omega = 1/RC$ the gain is $1/3$ and not $1/2$. The factors multiply only if the second stage draws a negligible current, for instance with an *operational amplifier* in between.

## Worked examples

**Hum and speech.** A signal contains speech around $1\unit{kHz}$ and a disturbance from the mains at $50\unit{Hz}$, of equal amplitude. A high-pass filter with $R = 10\unit{k\Omega}$ and $C = 32\unit{nF}$ has $f_\text c = 500\unit{Hz}$. It lets through $0.10$ of the disturbance ($-20\unit{dB}$) and $0.89$ of the speech ($-1.0\unit{dB}$). The amplitude of the speech is now nine times that of the hum.

**A loudspeaker crossover.** For the large speaker, treated as a resistor of $8.0\unit\Omega$, we want a second-order Butterworth low-pass filter at $3.0\unit{kHz}$. From $\mathcal Q = R/\omega_0L = 1/\sqrt2$,

$$
L = \frac{\sqrt2\,R}{\omega_0} = 0.60\unit{mH},\qquad C = \frac{1}{\omega_0^2L} = 4.7\unit{\mu F}
$$

At $300\unit{Hz}$ the gain is $1.00$, and at $30\unit{kHz}$ it is $0.010$.

**A square wave.** Send a square wave that jumps between $+1$ and $-1\unit V$ through an RC low-pass filter with $R = 1.0\unit{k\Omega}$, $C = 0.10\unit{\mu F}$, so $f_\text c = 1.59\unit{kHz}$. The input is the sum of sinusoids of frequencies $f, 3f, 5f, \dots$ with amplitudes $4/\pi, 4/3\pi, 4/5\pi, \dots$ in volts. At $f = 500\unit{Hz}$ the first three have gains $0.95$, $0.73$ and $0.54$: the shape survives, with rounded corners. At $5\unit{kHz}$ even the first has only $0.30$, and the higher ones fall as $1/f$ on top of their own $1/n$. Amplitudes that go as $1/n^2$ are those of a triangular wave.

We can check this in time. In each half period $T/2$ the capacitor charges exponentially towards $\pm1\unit V$ with [time constant](rc-and-rl-circuits.md) $RC$. In the steady state it swings between $-V_\text m$ and $V_\text m$, with $V_\text m = 1 - (1 + V_\text m)e^{-T/2RC}$ in volts, so

$$
V_\text m = \frac{1 - e^{-T/2RC}}{1 + e^{-T/2RC}}\unit V = \tanh\frac{T}{4RC}\unit V
$$

At $5\unit{kHz}$, $T/4RC = 0.50$ and $V_\text m = 0.46\unit V$, the value reached by the curve summed from sinusoids in the figure.

## Checks

- **Dimensions.** $\omega RC$, $\omega L/R$ and $\omega^2LC$ are pure numbers.
- **Limits.** For $\omega\to0$ replace capacitors with cuts and coils with wires, for $\omega\to\infty$ the reverse. This tells at a glance which kind of filter a circuit is.
- **Energy.** Without internal sources the power given to a load cannot exceed that taken from the source. The *voltage* gain can exceed 1, as in the second-order circuit with large $\mathcal Q$.

## Common mistakes and limits

- **Taking the cutoff as a sharp edge.** It is the point at $-3\unit{dB}$ by convention.
- **Forgetting source and load.** A load $R_\text L$ across the output of the RC low-pass filter lowers the gain at zero frequency to $R_\text L/(R + R_\text L)$ and raises the cutoff.
- **Ignoring the phase.** In general different frequencies are delayed by different times, and a pulse changes shape even if all gains are 1.
- **Using $10\log$ for amplitudes.** The factor 20 is for voltages, 10 for powers.
- **Hoping for an ideal filter.** A gain of 1 up to a frequency and 0 beyond cannot be built. Its response to a sudden pulse would begin before the pulse arrives. One can only come close to it, with more components and a longer delay.
- **Trusting ideal components.** At high frequency a coil behaves like a capacitor and a capacitor like a coil, and a filter may start to let signals through again.

## Connections

The page is the voltage divider of [impedance](impedance.md) read as a function of frequency. The band-pass filter is *resonance in circuits* seen from the output, and the second-order filter follows the [driven oscillator](../../mechanics/oscillations/resonance.md). *Operational amplifiers* make filters without coils that do not suffer from loading, and a low-pass filter must precede an *analog-to-digital converter*, for the reason given by the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md).
