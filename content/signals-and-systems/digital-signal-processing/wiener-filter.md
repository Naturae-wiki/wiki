---
id: signals-and-systems/digital-signal-processing/wiener-filter
title: "Wiener filter"
summary: "The linear filter with the smallest mean square error when signal and noise spectra are known, from the orthogonality principle."
prerequisites: [signals-and-systems/linear-systems/random-signals-and-power-spectra]
tags: [wiener-filter, estimation, noise-reduction, mean-square-error]
aliases: ["filtro di Wiener", "filtro ottimo di Wiener"]
references:
  - title: "Wiener filter"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wiener_filter
    license: CC-BY-SA-4.0
    note: "Checked: minimum mean square error for stationary signal and noise with known spectra; noncausal solution as cross spectrum over observed spectrum; causal and FIR cases with Toeplitz equations."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A slowly varying voltage is buried in hiss. A low-pass filter removes much of the hiss, but it also blurs the voltage. A narrow filter blurs too much, and a wide one lets too much noise through. Where is the best compromise, and what shape should the filter have? The **Wiener filter** answers both questions when we know, on average, how signal and noise are spread over frequency. The rule is simple: at each frequency, keep the fraction of the observed power that belongs to the signal. Where the signal dominates, let everything pass. Where the noise dominates, let almost nothing pass. In between, reduce.

## The problem stated precisely

We observe $x(t) = s(t) + n(t)$. The signal $s$ and the noise $n$ are real, zero-mean, jointly [stationary random signals](../linear-systems/random-signals-and-power-spectra.md). We know their autocorrelations, or equivalently their two-sided power spectral densities $S_s(f)$ and $S_n(f)$, in $\mathrm{V^2/Hz}$ for voltages. We look for a [linear time-invariant filter](../linear-systems/linear-time-invariant-systems.md) with impulse response $h$ whose output

$$
\hat s(t) = \int_{-\infty}^{\infty} h(u)\,x(t-u)\,\dd u
$$

estimates $s(t)$ with the smallest **mean square error**

$$
J = E\left[e^2(t)\right], \qquad e(t) = s(t) - \hat s(t) .
$$

Here $E[\cdot]$ is the statistical average. For now $h(u)$ may be nonzero for negative $u$, so the filter may use later values of $x$. This suits recorded data. It is called the *noncausal* case.

## The orthogonality principle

Two random quantities are called *orthogonal* if the average of their product is zero. The principle says:

> The filter is optimal exactly when its error is orthogonal to all the data it uses: $E[e(t)\,x(t-\tau)] = 0$ for every $\tau$.

*Proof.* Let $h$ have this property and let $h + g$ be any other filter. Its error is $e - d$, where $d(t) = \int g(u)\,x(t-u)\,\dd u$. Then

$$
E[(e-d)^2] = E[e^2] - 2E[e\,d] + E[d^2] .
$$

The middle term is $\int g(u)\,E[e(t)\,x(t-u)]\,\dd u = 0$, so the error grows by $E[d^2] \ge 0$: no other filter does better. Conversely, suppose $E[e(t)x(t-\tau)] = q(\tau)$ is not zero everywhere. Choose $g = \varepsilon q$ with small $\varepsilon > 0$, cutting $q$ off at large $|\tau|$ if needed. The middle term is then $-2\varepsilon\int q^2\,\dd\tau$, taken over the range kept. It is negative, and it outweighs $E[d^2]$, which is of order $\varepsilon^2$. So $h$ was not optimal. $\square$

The picture is that of a perpendicular projection, as in [least squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md): the shortest error from a point to a plane is at right angles to the plane.

## Solving for the filter

Insert $\hat s$ into the condition and use $R_x(\tau) = E[x(t)x(t+\tau)]$ and $R_{sx}(\tau) = E[s(t)\,x(t-\tau)]$:

$$
R_{sx}(\tau) = \int_{-\infty}^{\infty} h(u)\,R_x(\tau - u)\,\dd u \qquad\text{for all } \tau .
$$

This is the **Wiener-Hopf equation**. The right side is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md), so its Fourier transform is a product, $S_{sx} = H\,S_x$. If signal and noise are uncorrelated, then $R_{sx} = R_s$ and $R_x = R_s + R_n$, and therefore

$$
H(f) = \frac{S_{sx}(f)}{S_x(f)} = \frac{S_s(f)}{S_s(f) + S_n(f)} .
$$

This gain is real and lies between $0$ and $1$, so the noncausal filter does not shift phases. For the error, note that at each frequency the signal is reduced by $1-H$ and the noise by $H$. Their contributions add:

$$
J_\text{min} = \int_{-\infty}^{\infty}\left[(1-H)^2S_s + H^2S_n\right]\dd f = \int_{-\infty}^{\infty}\frac{S_s\,S_n}{S_s + S_n}\,\dd f .
$$

The last step uses $1 - H = S_n/(S_s+S_n)$, which gives $S_sS_n(S_n + S_s)/(S_s+S_n)^2$. No linear filter can recover the signal perfectly wherever the two spectra overlap.

## Worked example

A signal has mean square $\sigma^2 = 1\unit{V^2}$ and autocorrelation $R_s = \sigma^2e^{-a|\tau|}$ with $a = 100\unit{s^{-1}}$: it keeps a memory of about $10\unit{ms}$. The noise is white with $S_n = \eta = 1/1200\unit{V^2/Hz}$, two-sided. With $\omega = 2\pi f$,

$$
S_s = \frac{2a\sigma^2}{a^2 + \omega^2} , \qquad
H = \frac{2a\sigma^2/\eta}{\omega^2 + b^2}, \qquad b^2 = a^2 + \frac{2a\sigma^2}{\eta} .
$$

The ratio of the densities at zero frequency is $\lambda = 2\sigma^2/(a\eta) = 24$, so $b = a\sqrt{1+\lambda} = 500\unit{s^{-1}}$. The gain is $24/25 = 0.96$ at low frequency and $0.5$ where the two spectra cross, at $76\unit{Hz}$. The inverse transform is

$$
h(t) = \frac{a\sigma^2}{\eta b}\,e^{-b|t|} = 240\unit{s^{-1}}\;e^{-|t|/2\,\mathrm{ms}} :
$$

a weighted average over a few milliseconds on both sides. Since $S_sS_n/(S_s+S_n) = \eta H$, the error is

$$
J_\text{min} = \eta\int H\,\dd f = \eta\,h(0) = \frac ab\,\sigma^2 = 0.20\unit{V^2} ,
$$

an rms error of $0.45\unit{V}$ on a signal of $1\unit{V}$ rms. A simulation of $40\unit{s}$ of signal gave $0.199\unit{V^2}$.

![Top: two-sided spectra of signal and noise in the example (left scale) and the gain of the noncausal Wiener filter (dash-dotted, right scale), which is one half where the spectra cross. Bottom: 80 ms of a simulation. The marks are the observation averaged over 1 ms, the thin line is the true signal and the dashed line the filter output.](../../../figures/signals-and-systems/digital-signal-processing/wiener-filter-gain-and-estimate.svg)

## Real time and finite filters

**Causal filter.** In real time, $h(u) = 0$ for $u < 0$, and orthogonality is required for $\tau \ge 0$ only. The equation then no longer turns into a simple division. Cutting off the negative-time half of the noncausal $h$ is *not* the answer. For the example, the correct result is $h(t) = (b-a)\,e^{-bt}$ for $t \ge 0$, a first-order low-pass filter with gain $(b-a)/b = 0.8$ at zero frequency. Its error is $\eta(b-a) = 0.33\unit{V^2}$: not knowing the future costs a factor of $1.7$. The steady-state [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md) gives the same filter from a state-space model.

It is instructive to compare this with an ordinary RC low-pass filter of unit gain at zero frequency and cut-off $c$, in $\mathrm{s^{-1}}$. The same calculation gives an error of $\sigma^2a/(a+c)$ from the blurred signal and $\eta c/2$ from the noise. The sum is smallest at $c = 390\unit{s^{-1}}$, where it is $0.37\unit{V^2}$, about $10\%$ more than the causal optimum. A well-chosen simple filter can come close. The theory tells us how close, and that a gain below 1 helps even at zero frequency.

**FIR filter.** With $N$ coefficients acting on sampled data, orthogonality gives $N$ linear equations

$$
\sum_{l=0}^{N-1} R_x[k-l]\,h[l] = R_{sx}[k], \qquad k = 0, \dots, N-1 .
$$

The matrix has equal entries along each diagonal, and fast algorithms use this. The correlations can be estimated from data, which makes this the usual practical form with [FIR filters](fir-filters.md).

## Checks, mistakes and limits

- **Dimensions.** $H$ is a ratio of densities, a pure number, and $\eta b$ is $\mathrm{V^2/Hz\cdot s^{-1} = V^2}$.
- **Limiting cases.** As $\eta \to 0$, $H \to 1$ and $J_\text{min} \to 0$. As $\eta \to \infty$, $H \to 0$ and $J_\text{min} \to \sigma^2$: the best guess is the mean, zero.
- **"The estimate should have the power of the signal."** It has less. Since $s = \hat s + e$ with $\hat s$ orthogonal to $e$, $E[\hat s^2] = \sigma^2 - J_\text{min} = 0.80\unit{V^2}$. The output looks smoother than the truth.
- **Using amplitudes instead of powers.** The gain is a ratio of power spectra. If signal and noise have equal power at a frequency, $H$ is $\tfrac12$, not $1/\sqrt2$.
- **"Optimal" without conditions.** The filter is the best *linear* one for mean square error, with stationary signals and correct spectra. For jointly Gaussian signals no nonlinear estimator does better; otherwise one may.
- **Confusing it with the matched filter.** The [matched filter](matched-filter.md) detects a *known* pulse and may distort it. The Wiener filter estimates an *unknown* waveform.

For signals whose spectrum changes, such as speech, the gain can be recomputed in each frame of a [short-time Fourier transform](short-time-fourier-transform.md).
