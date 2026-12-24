---
id: experimental-methods/instrumentation/signals-and-signal-processing
title: Signals and signal processing
summary: "Representation of signals in time and frequency, including filtering and sampling."
prerequisites: [experimental-methods/instrumentation/sensors-and-transducers]
tags: [instrumentation, signal-processing, filters, transfer-function, sampling, aliasing, quantization]
aliases: [segnali ed elaborazione dei segnali, filtri e campionamento]
references:
  - title: "Low-pass filter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Low-pass_filter"
    license: "CC-BY-SA-4.0"
    note: "First-order filter: 3 dB down at cut-off, roll-off tending to 20 dB per decade. Formulas not legible in the text opened."
  - title: "Aliasing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aliasing"
    license: "CC-BY-SA-4.0"
    note: "Different sinusoids can give identical samples; fs/2 must exceed the highest frequency present; the anti-aliasing filter acts before sampling."
  - title: "Quantization (signal processing)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quantization_(signal_processing)"
    license: "CC-BY-SA-4.0"
    note: "Rounding error uniform within half a step either way; 6.02 dB per bit; extra 1.76 dB for a full-scale sine."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sensor delivers a voltage that changes in time. Buried in it are the thing we want to know, a hum from the mains, perhaps the vibration of a nearby motor, and a hiss of random noise. Plotted against time they are superimposed and hard to tell apart. Plotted against *frequency* they often separate at once: the slow quantity sits near zero, the hum is a spike at $50$ or $60\unit{Hz}$, the hiss is spread over everything.

This is the central idea of signal processing. Any signal can be regarded as a sum of sinusoids. A **filter** is a device that lets some of them through and stops others. And turning a signal into numbers, by **sampling** and **quantization**, is safe only if we know which frequencies it contains.

## A signal in time and in frequency

Let $x(t)$ be a signal, for example a voltage in volts. A sinusoid of frequency $f$ (in hertz) has the form $A\cos(2\pi ft+\phi)$, with amplitude $A$ and phase $\phi$. It is convenient to write it as the real part of a complex exponential,

$$
A\cos(2\pi ft+\phi) = \mathrm{Re}\left[\underline A\,e^{i2\pi ft}\right],\qquad \underline A = Ae^{i\phi},
$$

so that one complex number carries both amplitude and phase. A periodic signal is a sum of sinusoids at multiples of its repetition frequency, its [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). A single pulse needs a continuous range of frequencies, described by its [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md). The **bandwidth** of a signal is the range of frequencies in which its components are significant. The faster the changes, the larger the bandwidth.

For a signal that never repeats, such as noise, the useful quantity is the **power spectral density** $S_x(f)$, in $\mathrm{V^2/Hz}$. It says how the mean square of the signal is distributed over frequency:

$$
\langle x^2\rangle = \int_0^\infty S_x(f)\,\dd f .
$$

"Power" is a habit of speech, since the power in a resistor is proportional to the square of the voltage.

## What a linear system does to a sinusoid

Many circuits and sensors are **linear** (the response to a sum is the sum of the responses) and **time-invariant** (the same input tomorrow gives the same output). Such a system has a special property. Feed it $e^{i2\pi ft}$ and call the steady output $y(t)$. Delay the input by $t_0$: it becomes $e^{i2\pi f(t-t_0)} = e^{-i2\pi ft_0}e^{i2\pi ft}$, which is the old input times a constant. By linearity the output is multiplied by the same constant, and by time invariance it is $y(t-t_0)$. So

$$
y(t-t_0) = e^{-i2\pi ft_0}\,y(t)\quad\text{for all } t_0 .
$$

Setting $t=0$ and then $t_0=-t$ gives $y(t) = y(0)\,e^{i2\pi ft}$. A sinusoid comes out as a sinusoid of the *same frequency*. Only its amplitude and phase can change, by a complex factor $H(f)=y(0)$ called the **transfer function**. Knowing $H(f)$ at all frequencies is knowing the system. Two such systems in series, if the second does not load the first, have transfer function $H_1H_2$.

The square of an amplitude is multiplied by $|H|^2$, so the spectral density at the output is $S_y(f) = |H(f)|^2S_x(f)$.

Ratios of amplitudes are often quoted in **decibels**, $20\log_{10}|H|$. A factor $10$ is $20\unit{dB}$ and a factor $1/\sqrt2$ is $-3\unit{dB}$.

## The RC low-pass filter

A resistor $R$ in series with the signal is followed by a capacitor $C$ to ground, and the output is the voltage across the capacitor. The current through the resistor, $(V_\text{in}-V_\text{out})/R$, charges the capacitor and equals $C\,\dd V_\text{out}/\dd t$ (nothing else draws current). Hence

$$
RC\,\frac{\dd V_\text{out}}{\dd t}+V_\text{out} = V_\text{in} .
$$

This is the first-order system met in [sensors and transducers](sensors-and-transducers.md), with $\tau = RC$. Insert $V_\text{in}=e^{i2\pi ft}$ and $V_\text{out}=He^{i2\pi ft}$. The derivative brings down $i2\pi f$, so $(1+i2\pi f\tau)H=1$ and

$$
H(f) = \frac{1}{1+if/f_c},\qquad f_c = \frac{1}{2\pi RC} .
$$

The amplitude is multiplied by $|H| = 1/\sqrt{1+(f/f_c)^2}$ and the phase lags by $\arctan(f/f_c)$. Slow components, $f\ll f_c$, pass unchanged. At the **cut-off frequency** $f_c$ the amplitude is reduced to $71\%$. Far above it falls as $f_c/f$, that is by $20\unit{dB}$ for each factor of ten.

Taking the output across the resistor instead gives a **high-pass** filter, $1-H = (if/f_c)/(1+if/f_c)$, which removes a constant offset or slow drift.

**What it does to noise.** If the input is **white noise**, with constant density $S_0$, the output has mean square

$$
\int_0^\infty\frac{S_0\,\dd f}{1+(f/f_c)^2} = S_0f_c\Big[\arctan\frac f{f_c}\Big]_0^\infty = \frac\pi2f_cS_0 .
$$

The filter passes as much noise as an ideal one that cuts sharply at $1.57f_c$. Lowering the bandwidth by four halves the r.m.s. noise.

**What it costs.** The same filter answers a step with $1-e^{-t/\tau}$, which takes $\tau\ln9 = 2.2\tau = 0.35/f_c$ to rise from $10\%$ to $90\%$. A narrow bandwidth means a slow response. Every filter makes this trade.

## Sampling and aliasing

A digitizer reads the signal at regular intervals $\Delta t$, at the **sampling rate** $f_s=1/\Delta t$. What happens between the readings is not recorded. Compare a tone of frequency $f_0$ with one of frequency $f_0-f_s$, both read at $t=n\Delta t = n/f_s$:

$$
\cos\frac{2\pi(f_0-f_s)n}{f_s} = \cos\left(\frac{2\pi f_0n}{f_s}-2\pi n\right) = \cos\frac{2\pi f_0n}{f_s} .
$$

All samples coincide. No later processing can distinguish the two. More generally, a tone above $f_s/2$ appears at the **alias** frequency $|f_0-mf_s|$, with the integer $m$ that brings it below $f_s/2$.

It follows that $f_s$ must exceed twice the highest frequency present. Under that condition, the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) says that the samples determine the signal completely. "Present" includes noise and interference, not only the signal of interest. So an analogue low-pass, the **anti-aliasing filter**, must act *before* the digitizer. After sampling it is too late.

![Left: amplitude response of the RC low-pass filter of the example, on logarithmic scales. The 2 Hz signal passes almost unchanged and the 995 Hz interference is reduced a hundredfold; dotted lines mark the cut-off. Right: a 9 Hz cosine (thin solid line) sampled ten times per second (dots). The same dots lie on a 1 Hz cosine (dashed), the alias](../../../figures/experimental-methods/instrumentation/low-pass-and-aliasing.svg)

## Quantization

The converter also rounds each reading to one of $2^N$ levels, where $N$ is the number of **bits**. For an input range $V_\text{range}$ the step is $q = V_\text{range}/2^N$. If the signal moves across many steps, the rounding error is nearly uniform between $-q/2$ and $q/2$, so its mean square is

$$
\frac1q\int_{-q/2}^{q/2}e^2\,\dd e = \frac{q^2}{12} .
$$

A sinusoid that just fills the range has amplitude $2^{N}q/2$ and mean square $2^{2N}q^2/8$. The ratio of the two mean squares is $\frac32\,2^{2N}$, or in decibels $6.02N+1.76$. Each further bit gains $6\unit{dB}$. This is the ideal limit; the noise of real converters usually keeps them below it.

## Worked example: a strain gauge near a motor

A strain-gauge bridge gives a signal of $2\unit{Hz}$ and amplitude $10\unit{mV}$. A motor adds $5\unit{mV}$ at $995\unit{Hz}$. We sample at $f_s=1000\unit{Hz}$ with a 12-bit converter of range $\pm5\unit{V}$.

**Without a filter** the interference appears at $|995-1000| = 5\unit{Hz}$, with its full $5\unit{mV}$. It looks like a genuine slow strain, next to the real one.

**With an RC filter** of $R=16\unit{k\Omega}$ and $C=1.0\unit{\mu F}$, $f_c = 9.9\unit{Hz}$. The interference is multiplied by $0.010$ and drops to $0.05\unit{mV}$. The signal is multiplied by $0.98$ and delayed by a phase of $11^\circ$, that is $16\unit{ms}$. Both effects can be calculated and corrected.

**Using the range.** The converter step is $10\unit{V}/4096 = 2.44\unit{mV}$. A $10\unit{mV}$ amplitude would cover about eight steps from peak to peak: a coarse staircase. An amplifier of gain $100$ after the filter raises the amplitude to about $1\unit{V}$. The rounding error, $2.44/\sqrt{12}=0.70\unit{mV}$ r.m.s. at the converter, then corresponds to $7\unit{\mu V}$ at the bridge.

**How long to record?** A spectrum computed from a record of length $T$, usually with the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md), separates frequencies about $1/T$ apart. Telling $2.0$ from $2.1\unit{Hz}$ takes some $10\unit{s}$, whatever the sampling rate.

## Checks

- **Dimensions.** $RC$ is $\mathrm{\Omega\,F} = \mathrm{(V/A)(A\,s/V)} = \mathrm s$, so $f_c$ is in hertz. $S_0f_c$ is in $\mathrm{V^2}$.
- **Limits.** $H\to1$ for $f\to0$, when the capacitor has time to charge fully. $H\to0$ for $f\to\infty$.
- **Large $f/f_c$.** There $V_\text{out}\approx\frac{1}{RC}\int V_\text{in}\,\dd t$: the filter integrates, and the phase lag tends to $90^\circ$.

## Common mistakes and limits

- **Sampling "at twice the signal frequency" and stopping there.** The rule concerns everything that reaches the converter, and exactly twice is not enough. A simple RC filter falls slowly, so in practice one samples many times faster than the signal or uses a steeper filter.
- **Expecting a sharp cut at $f_c$.** At $2f_c$ an RC filter still passes $45\%$ of the amplitude.
- **Buying bits instead of gain.** A large range wastes the resolution on empty levels. Match the signal to the range first, leaving a margin against overflow.
- **Forgetting the delay.** A filtered signal is late. Two channels compared in time need identical filters.
- **Loading the filter.** The formulas assume that nothing draws current from the output. A following stage of low resistance changes both $f_c$ and the gain.
- **Using transfer functions for nonlinear systems.** An overloaded amplifier creates new frequencies, which no linear system can do.

## Connections

The first-order response comes from [sensors and transducers](sensors-and-transducers.md); in the time domain, filtering is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) of the input with the response to a short pulse. *Noise in measurements* gives the spectral densities $S(f)$ of the common kinds of noise and uses the noise bandwidth $\frac\pi2f_c$. The *lock-in amplifier* moves a signal to zero frequency, where a very narrow low-pass filter can isolate it.
