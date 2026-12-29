---
id: signals-and-systems/digital-signal-processing/matched-filter
title: "Matched filter"
summary: "The filter that gives the best signal-to-noise ratio for a known pulse in white noise, with its derivation from the Cauchy-Schwarz inequality."
prerequisites: [signals-and-systems/linear-systems/random-signals-and-power-spectra]
tags: [matched-filter, signal-to-noise-ratio, detection, correlation]
aliases: ["filtro adattato", "filtro accordato al segnale"]
references:
  - title: "Convolutional Neural Networks Demystified: A Matched Filtering Perspective Based Tutorial"
    author: "Ljubiša Stanković, Danilo Mandic"
    url: https://arxiv.org/abs/2108.11663
    license: CC-BY-4.0
    note: "Checked: a known feature is detected by convolving the signal with the time-reversed feature as impulse response, which is a cross-correlation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A radar sends a pulse and waits for its echo. The shape of the echo is known, because the radar chose it. What is unknown is whether an echo is there, and when. The received voltage is mostly noise, and the pulse may be too weak to see by eye. The receiver does not need to preserve the shape of the pulse, which it already knows. It needs one number, at one instant, that stands out from the noise as clearly as possible. The **matched filter** is the linear filter that does this best. In effect it slides a copy of the expected pulse along the record and, at each position, measures how well the two agree.

## The problem stated precisely

Let the received voltage be $x(t) = s(t) + n(t)$. Here $s(t)$ is a known real pulse of finite energy and $n(t)$ is zero-mean [white noise](../linear-systems/random-signals-and-power-spectra.md) with two-sided power spectral density $N_0/2$, in $\mathrm{V^2/Hz}$. The signal energy of the pulse is

$$
E = \int_{-\infty}^{\infty} s^2(t)\,\dd t ,
$$

in $\mathrm{V^2\,s}$. Divided by a resistance it becomes an energy in joules.

The voltage enters a [linear time-invariant filter](../linear-systems/linear-time-invariant-systems.md) with real impulse response $h(t)$. The output is read at an instant $t_0$. The pulse contributes a fixed value $y_s(t_0)$ and the noise a random value $y_n(t_0)$. We want the $h$ that maximises the **output signal-to-noise ratio**

$$
\rho = \frac{y_s^2(t_0)}{E[y_n^2(t_0)]} ,
$$

where $E[\cdot]$, with brackets, is the statistical average. This is a ratio of powers at one instant, not an average over the pulse.

## Derivation

**Signal.** The filter output is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md), so

$$
y_s(t_0) = \int_{-\infty}^{\infty} h(\tau)\,s(t_0-\tau)\,\dd\tau .
$$

**Noise.** The noise autocorrelation is $(N_0/2)\,\delta(\tau)$, so

$$
E[y_n^2] = \int\!\!\int h(a)\,h(b)\,\frac{N_0}{2}\,\delta(a-b)\,\dd a\,\dd b = \frac{N_0}{2}\int_{-\infty}^{\infty} h^2(\tau)\,\dd\tau .
$$

**Ratio.** Together,

$$
\rho = \frac{\left[\int h(\tau)\,s(t_0-\tau)\,\dd\tau\right]^2}{\frac{N_0}{2}\int h^2(\tau)\,\dd\tau} .
$$

**Cauchy-Schwarz inequality.** For real functions $u$ and $v$ of finite energy, the [inner product](../../algebra/linear-algebra/inner-product.md) $\int uv\,\dd\tau$ satisfies

$$
\left[\int u\,v\,\dd\tau\right]^2 \le \int u^2\,\dd\tau\int v^2\,\dd\tau .
$$

To see why, note that $\int(u-\lambda v)^2\,\dd\tau\ge0$ for every real $\lambda$. For $v\neq0$, choosing $\lambda = \int uv\,\dd\tau\big/\int v^2\,\dd\tau$ gives the inequality. Equality requires $u = \lambda v$: one function is a multiple of the other.

Take $u = h(\tau)$ and $v = s(t_0-\tau)$. Reversing and shifting a pulse does not change its energy, so $\int v^2\,\dd\tau = E$. The integral of $h^2$ cancels and

$$
\rho \le \frac{2E}{N_0} , \qquad \text{with equality for}\quad h(t) = k\,s(t_0-t) .
$$

The constant $k\neq0$ is arbitrary, because it scales signal and noise together. The best impulse response is therefore the pulse **reversed in time** and delayed by $t_0$.

In frequency, the transform of $s(t_0-t)$ for a real pulse is $S^*(f)\,e^{-\mathrm{j}2\pi ft_0}$, with $\mathrm{j}$ the imaginary unit. The factor $|S(f)|$ favours the frequencies where the pulse is strong. The conjugate cancels the phase of the pulse, so all its components reach their peaks together at $t_0$.

## What the filter computes

Insert the optimal $h$, with $k=1$, into the convolution for the whole record:

$$
y(t) = \int_{-\infty}^{\infty} s(u)\,x(u + t - t_0)\,\dd u .
$$

The output is the cross-correlation of the record with the pulse. The two reversals, one in the convolution and one in $h$, cancel. At $t = t_0$ the pulse alone gives $y_s(t_0) = \int s^2\,\dd u = E$, its largest possible value.

If the pulse lasts from $0$ to $T$, a causal filter needs $h(t)=0$ for $t<0$, hence $t_0\ge T$. The usual choice is $t_0 = T$: the decision is ready when the pulse has ended. If the pulse arrives later by $D$, the output peak moves later by $D$ too. The same filter therefore finds the arrival time.

For sampled data with uncorrelated noise of variance $\sigma^2$ per sample, sums replace integrals:

$$
h[n] = s[n_0-n] , \qquad \rho_\text{max} = \frac{1}{\sigma^2}\sum_n s^2[n] .
$$

![Top: a 13-sample pulse of values plus and minus one, the Barker code, starting at sample 25. Middle: the same pulse in noise of rms value 1, where it is hard to recognise by eye. Bottom: output of the matched filter. The pulse alone (dashed) gives a peak of 13 at sample 37, marked by the dotted line, and at most 1 elsewhere. With noise (solid) the peak in this record is 12.1.](../../../figures/signals-and-systems/digital-signal-processing/matched-filter-barker-code.svg)

In the figure each sample of the pulse has a signal-to-noise ratio of $1$. The filter adds 13 samples with the right signs. The pulse gives $13$, while the noise variances add to $13$, an rms value of $3.6$. The ratio is $13^2/13 = 13$, or $11.1\unit{dB}$. This is still not certainty. In a simulation of 20 000 such records, searching all 70 positions, the highest output was at the wrong sample in about 13% of them.

## Worked example: a rectangular pulse

A pulse has a constant height $A = 1.0\unit{mV}$ for $T = 10\unit{\mu s}$. The noise density is $N_0/2 = 5.0\times10^{-13}\unit{V^2/Hz}$, two-sided.

- **Energy:** $E = A^2T = 10^{-6}\times10^{-5} = 1.0\times10^{-11}\unit{V^2\,s}$.
- **Best ratio:** $\rho_\text{max} = E/(N_0/2) = 20$, or $10\log_{10}20 = 13.0\unit{dB}$.
- **Filter:** the reversed rectangle is a rectangle, so the filter integrates the last $10\unit{\mu s}$ of the input.

How much is lost with a simple RC low-pass filter? Write $x = T/RC$. At the end of the pulse the output is $A(1-e^{-x})$. The noise power is $(N_0/2)/(2RC)$, so

$$
\rho_{RC} = \frac{2E}{N_0}\cdot\frac{2\,(1-e^{-x})^2}{x} .
$$

The second factor is largest at $x = 1.26$, where it equals $0.815$. With $RC = 7.96\unit{\mu s}$ the ratio is $16.3$, only $0.89\unit{dB}$ below the optimum. The matched filter sets the limit, and the comparison shows when a cheaper filter is good enough.

## Checks, mistakes and limits

- **Dimensions.** $E$ is in $\mathrm{V^2\,s}$ and $N_0$ in $\mathrm{V^2/Hz} = \mathrm{V^2\,s}$, so $\rho$ is a pure number.
- **Energy counts, not shape.** In white noise two pulses with the same energy give the same $\rho_\text{max}$, whether short and high or long and low. The shape matters for other things, such as how narrow the output peak is.
- **"The output looks like the pulse."** It does not in general. A rectangle comes out as a triangle of base $2T$. The filter is built to detect, not to reproduce.
- **Forgetting the reversal.** Convolving with $s(t)$ itself is optimal only if the pulse is symmetric in time, or antisymmetric, apart from a delay.
- **Factor of two.** The result is $2E/N_0$ when $N_0$ is the one-sided density.
- **Coloured noise.** If the spectrum $S_n(f)$ is not flat, the optimum changes to $H(f) \propto S^*(f)\,e^{-\mathrm{j}2\pi ft_0}/S_n(f)$, which gives less weight to noisy frequencies.
- **Wrong template.** If the pulse is distorted on the way, or shifted in frequency by the Doppler effect, the match is imperfect and the ratio falls below the limit.

The derivation used only the mean and autocorrelation of the noise, so the filter is the best *linear* one for any white noise of finite density. If the noise is also Gaussian, no nonlinear processing of the record can decide better whether a known pulse at a known time is present.

## Connections

In [digital modulation](../communications/digital-modulation.md) a matched filter turns each received symbol into one sample, and $2E/N_0$ then fixes the [bit error rate](../communications/bit-error-rate.md). [Radar](../communications/radar.md) uses long coded pulses, whose matched filter output is a short peak. [Satellite navigation](../communications/satellite-navigation.md) finds signal delays by correlation with known codes. The [Wiener filter](wiener-filter.md) answers a different question: it estimates an unknown random waveform with the smallest mean square error, while the matched filter detects a known one.
