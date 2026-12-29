---
id: signals-and-systems/communications/amplitude-modulation
title: "Amplitude modulation"
summary: "Carrying a message in the amplitude of a carrier: sidebands, modulation index, power, envelope and coherent detection."
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform, signals-and-systems/linear-systems/continuous-and-discrete-signals]
tags: [communications, modulation, radio, spectrum]
aliases: ["modulazione di ampiezza", "modulazione AM"]
references:
  - title: "Amplitude modulation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Amplitude_modulation
    license: CC-BY-SA-4.0
    note: "Checked: sidebands at fc + fm and fc - fm, bandwidth twice that of the message, carrier power twice the sideband power at 100% sine modulation, distortion above 100%."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most of the energy of a voice signal lies at frequencies of a few kilohertz or less. Sent directly as a radio wave it would need an impractically large antenna, and two voices sent at once would occupy the same frequencies. Both problems disappear if the message is moved to a high frequency, with a different one for each transmitter. Amplitude modulation (AM) does this in a simple way: it takes a fast sinusoid, the **carrier**, and makes its height follow the message. The picture to keep in mind is a rapid oscillation whose outline, the **envelope**, is a copy of the message.

## The modulated signal

Let the message be a [continuous-time signal](../linear-systems/continuous-and-discrete-signals.md) $x(t)$, scaled to be dimensionless, with zero mean and $|x(t)| \le 1$. The standard AM signal is

$$
s(t) = A_c\left[1 + \mu\,x(t)\right]\cos(2\pi f_c t) .
$$

Here $A_c$ is the peak amplitude of the unmodulated carrier, in $\mathrm{V}$, and $f_c$ is the carrier frequency, in $\mathrm{Hz}$. The number $\mu \ge 0$ is the **modulation index**, usually quoted as a percentage. Amplitudes on this page are peak values, not rms values.

The envelope is the magnitude of the slowly varying factor, $A_c\,|1+\mu x(t)|$. If $\mu \le 1$ the bracket never becomes negative, and the envelope is $A_c[1+\mu x(t)]$: a constant plus the message. If $\mu>1$ and $x(t)$ comes close enough to $-1$, the bracket changes sign, the carrier flips its phase by $180^\circ$, and the envelope is no longer a copy of the message. This is **overmodulation**.

For a sinusoidal message, or any message that reaches both $+1$ and $-1$, the index can be read on an oscilloscope. For $\mu\le1$ the largest and smallest values of the envelope are $A_\text{max} = A_c(1+\mu)$ and $A_\text{min} = A_c(1-\mu)$, so

$$
\mu = \frac{A_\text{max} - A_\text{min}}{A_\text{max} + A_\text{min}} .
$$

![Top: a carrier modulated by a sine wave with index 0.5. The dashed envelope is a copy of the message. Middle: the same with index 1.5. The dashed line is the signed factor $1+\mu x$, which goes below zero, and the thick line is the envelope, folded upwards there. Bottom: the one-sided amplitude spectrum for index 0.5, with a carrier line and two side lines of one quarter of its height.](../../../figures/signals-and-systems/communications/am-waveforms-and-spectrum.svg)

## Sidebands and bandwidth

Start with a single tone, $x(t) = \cos(2\pi f_m t)$, with $f_m \ll f_c$. Using $\cos a\cos b = \tfrac12\cos(a-b) + \tfrac12\cos(a+b)$,

$$
s(t) = A_c\cos(2\pi f_c t) + \frac{\mu A_c}{2}\cos\left(2\pi(f_c - f_m)t\right) + \frac{\mu A_c}{2}\cos\left(2\pi(f_c+f_m)t\right) .
$$

The signal consists of three steady sinusoids: the carrier and two side frequencies, one on each side. The carrier line itself does not change with the message. The varying height of the waveform is the beating of the three lines.

For a general message, use the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) $X(f) = \int x(t)\,e^{-\mathrm{j}2\pi ft}\,\dd t$, with $\mathrm{j}$ the imaginary unit. Write the cosine as $\tfrac12\left(e^{\mathrm{j}2\pi f_ct} + e^{-\mathrm{j}2\pi f_ct}\right)$. Multiplying by $e^{\mathrm{j}2\pi f_c t}$ shifts a spectrum by $f_c$, so the two-sided spectrum is

$$
S(f) = \frac{A_c}{2}\left[\delta(f-f_c)+\delta(f+f_c)\right] + \frac{\mu A_c}{2}\left[X(f-f_c)+X(f+f_c)\right] .
$$

If the message occupies $|f| \le W$, with $W<f_c$, then around $+f_c$ the signal fills the band from $f_c - W$ to $f_c + W$. The part above $f_c$ is the upper sideband and the part below is the lower one. The transmission bandwidth is

$$
B = 2W ,
$$

twice that of the message. For a real $x(t)$, $X(-f) = X^*(f)$, so the two sidebands are mirror images and carry the same information.

## Where the power goes

Let $s(t)$ be the voltage across a resistance $R$ and let $\langle\cdot\rangle$ denote a long-time average. With $\cos^2 a = \tfrac12(1+\cos 2a)$,

$$
\langle s^2\rangle = \frac{A_c^2}{2}\left\langle (1+\mu x)^2\right\rangle + \frac{A_c^2}{2}\left\langle(1+\mu x)^2\cos(4\pi f_ct)\right\rangle .
$$

The last average is zero: $(1+\mu x)^2$ contains frequencies up to $2W$ only, less than $2f_c$. In the first, $\langle x\rangle = 0$ removes the cross term. The mean power is then

$$
P = \frac{\langle s^2\rangle}{R} = P_c\left(1 + \mu^2\langle x^2\rangle\right), \qquad P_c = \frac{A_c^2}{2R} .
$$

The term $P_c$ is the carrier, which carries no message. The fraction of the power in the sidebands is

$$
\eta = \frac{\mu^2\langle x^2\rangle}{1+\mu^2\langle x^2\rangle}, \qquad \text{and for a tone, } \langle x^2\rangle = \tfrac12: \quad \eta = \frac{\mu^2}{2+\mu^2} .
$$

At $\mu=1$ a tone gives $\eta = 1/3$: the carrier takes two thirds of the power. As $\mu\to0$, $\eta\to0$, as it must when there is no modulation.

## Worked example

A $1\unit{MHz}$ carrier of peak amplitude $A_c = 10\unit{V}$ feeds a $50\unit{\Omega}$ resistive load. It is modulated by a $5\unit{kHz}$ tone with $\mu=0.5$.

- **Envelope:** it varies between $10(1-0.5) = 5\unit{V}$ and $10(1+0.5) = 15\unit{V}$. The index formula returns $(15-5)/(15+5) = 0.5$.
- **Lines:** the carrier is at $1000\unit{kHz}$ with $10\unit{V}$. The side lines are at $995$ and $1005\unit{kHz}$, each with $0.5\times10/2 = 2.5\unit{V}$. The bandwidth is $10\unit{kHz}$.
- **Power:** the carrier gives $10^2/(2\times50) = 1\unit{W}$. Each side line gives $2.5^2/(2\times50) = 0.0625\unit{W}$. The total is $1.125\unit{W}$.
- **Efficiency:** $0.125/1.125 = 11.1\%$, equal to $0.5^2/(2+0.5^2)$.

**Peak demand:** at the top of the envelope the power averaged over one carrier cycle is $15^2/(2\times50) = 2.25\unit{W}$, twice the mean. The transmitter must be sized for this.

## Recovering the message

**Envelope detection.** A [diode](../../electromagnetism/electronics/diodes.md) charges a capacitor to each positive peak of $s(t)$, and a resistor discharges it slowly between peaks. The output follows the envelope, and a series capacitor then removes the constant. The receiver needs no knowledge of the carrier phase. The price is the carrier power, and the condition $1+\mu x(t)\ge0$ at all times.

The time constant $\tau = RC$ of the detector must be much longer than the carrier period, or the output shows carrier ripple. It must also be short enough to follow a falling envelope. A discharging voltage $v$ falls at the rate $v/\tau$. For a tone with $\theta = 2\pi f_m t$ this requires

$$
\frac{1+\mu\cos\theta}{\tau} \ge 2\pi f_m\,\mu\sin\theta \quad\text{for all }\theta .
$$

The strictest case is $\cos\theta = -\mu$, which gives $\tau \le \sqrt{1-\mu^2}/(2\pi f_m\mu)$. In the example the limit is $55\unit{\mu s}$ and the carrier period is $1\unit{\mu s}$, so $\tau = 10\unit{\mu s}$ is suitable.

**Coherent detection.** The receiver multiplies $s(t)$ by a local oscillator $2\cos(2\pi f_ct+\varphi)$, where $\varphi$ is its phase error:

$$
2s(t)\cos(2\pi f_ct+\varphi) = A_c[1+\mu x(t)]\left[\cos\varphi + \cos(4\pi f_ct+\varphi)\right] .
$$

A low-pass filter removes the second term and leaves $A_c[1+\mu x(t)]\cos\varphi$. This works for any $\mu$, even with overmodulation, and also if the carrier is not sent at all. The cost is synchronisation: at $\varphi = 90^\circ$ the output vanishes, and a frequency error makes it rise and fall.

## Common mistakes and variants

- **"The carrier frequency changes."** Its amplitude is what varies. New frequencies appear because a sinusoid of varying amplitude is not a single sinusoid.
- **"The sidebands add up to the carrier power."** For a tone with $\mu\le1$ they hold at most half of the carrier power together.
- **Confusing $\mu$ with a power ratio.** It is a ratio of amplitudes, and the sideband power grows as $\mu^2$.
- **Expecting noise immunity.** Noise added within the band changes the amplitude, which is where the message is.

Two variants remove the waste. Double-sideband suppressed-carrier modulation sends $x(t)\cos(2\pi f_ct)$ alone, so all its power is in the sidebands. Single-sideband modulation also drops one of the mirror images and needs a bandwidth of only $W$. Both are normally received coherently.

[Frequency modulation](frequency-modulation.md) puts the message in the frequency instead and exchanges bandwidth for resistance to noise. In [digital modulation](digital-modulation.md), quadrature amplitude modulation varies the amplitudes of two carriers in quadrature, $\cos(2\pi f_ct)$ and $\sin(2\pi f_ct)$, which a coherent receiver can separate.
