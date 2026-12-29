---
id: signals-and-systems/linear-systems/random-signals-and-power-spectra
title: "Random signals and power spectra"
summary: "Autocorrelation and power spectral density of stationary random signals, white noise, and what a linear system does to a spectrum."
prerequisites: [signals-and-systems/linear-systems/linear-time-invariant-systems, probability-and-statistics/stochastic-processes/stochastic-processes, analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [random-signals, power-spectral-density, autocorrelation, white-noise]
aliases: [segnali aleatori, densità spettrale di potenza, rumore bianco]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Spectral density"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spectral_density
    license: CC-BY-SA-4.0
    note: "Checked: spectrum as Fourier transform of the autocorrelation (Wiener-Khinchin), total power as its integral, real, even and non-negative, one-sided and two-sided conventions."
---

The hiss of an amplifier never repeats, so no formula gives its voltage at a chosen instant. Its statistics, however, can be perfectly steady: the same mean, the same typical size, the same speed of fluctuation today as tomorrow. Two functions describe such a signal. The **autocorrelation** says how much the value now tells us about the value a little later. The **power spectral density** says how the average power is shared among frequencies. They hold the same information, because each is the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the other. A linear system acts on the second one in the simplest possible way: it multiplies it, frequency by frequency.

## Autocorrelation of a stationary signal

A random signal $x(t)$ is a [stochastic process](../../probability-and-statistics/stochastic-processes/stochastic-processes.md): a whole family of possible records, with probabilities. Write $E[\cdot]$ for the average over this family. The signal is **wide-sense stationary** if its mean $E[x(t)]$ is constant, its mean square is finite, and the average product of two values depends on their separation $\tau$ but not on the time $t$. For a real signal this product defines the autocorrelation

$$
R_x(\tau) = E[x(t)\,x(t + \tau)] .
$$

If $x$ is a voltage, $R_x$ is in $\mathrm{V^2}$. Three properties follow at once.

- $R_x(0) = E[x^2]$ is the **mean power** in the sense of signal theory: the mean square, equal to the power in watts that the voltage would deliver to a resistance of $1\ \Omega$.
- $R_x(-\tau) = R_x(\tau)$, because the two factors can be exchanged and the origin of time shifted.
- $|R_x(\tau)| \le R_x(0)$. Expand $E[(x(t) \pm x(t+\tau))^2] \ge 0$ to get $2R_x(0) \pm 2R_x(\tau) \ge 0$.

In the laboratory there is usually one record, not a family. Replacing $E$ by an average over a long time is justified when the process is ergodic, which is an extra assumption.

## Power spectral density

Take a zero-mean signal and an autocorrelation that decays fast enough to be integrable. The two-sided power spectral density is defined by

$$
S_x(f) = \int_{-\infty}^{\infty} R_x(\tau)\,e^{-\mathrm{j}2\pi f\tau}\,\dd\tau, \qquad
R_x(\tau) = \int_{-\infty}^{\infty} S_x(f)\,e^{\mathrm{j}2\pi f\tau}\,\dd f ,
$$

with $f$ in $\mathrm{Hz}$ and $\mathrm{j}$ the imaginary unit. For a voltage, $S_x$ is in $\mathrm{V^2/Hz}$. Setting $\tau = 0$ in the second formula gives

$$
E[x^2] = \int_{-\infty}^{\infty} S_x(f)\,\dd f ,
$$

so the area under the spectrum is the mean power. The name *density* is earned by a second result, the **Wiener-Khinchin theorem**: the same $S_x$ is what we get by analysing records directly. Cut out a record of length $T$ and transform it, $X_T(f) = \int_0^T x(t)\,e^{-\mathrm{j}2\pi ft}\,\dd t$. The mean of its squared modulus, per unit time, is

$$
\frac{E\left[|X_T(f)|^2\right]}{T} = \frac1T\int_0^T\!\!\int_0^T R_x(t - u)\,e^{-\mathrm{j}2\pi f(t - u)}\,\dd t\,\dd u .
$$

The integrand depends on $\tau = t - u$ alone. In the square of side $T$, the points whose difference lies between $\tau$ and $\tau + \dd\tau$ form a strip of area $(T - |\tau|)\,\dd\tau$. Hence

$$
\frac{E\left[|X_T(f)|^2\right]}{T} = \int_{-T}^{T}\left(1 - \frac{|\tau|}{T}\right)R_x(\tau)\,e^{-\mathrm{j}2\pi f\tau}\,\dd\tau \;\longrightarrow\; S_x(f) \quad (T \to \infty) .
$$

The limit may be taken inside the integral because $R_x$ is integrable and the bracket is at most $1$. The left side is never negative, so $S_x(f) \ge 0$. For a real signal $R_x$ is real and even, so $S_x$ is real and even too.

Many instruments and data sheets fold the negative frequencies onto the positive ones and give a **one-sided** density $2S_x(f)$ for $f > 0$. This page uses the two-sided one unless it says otherwise.

## White noise

**White noise** has a constant spectrum, $S_x(f) = N_0/2$, where $N_0$ is the one-sided density. Its autocorrelation is $R_x(\tau) = (N_0/2)\,\delta(\tau)$, with $\delta$ the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md): values at different instants are uncorrelated, however close they are. The area under a constant is infinite, so ideal white noise would have infinite power and is not a physical signal. It is a good model when the true spectrum is flat over all the frequencies that the following system lets through.

"White" describes the spectrum, not the distribution of values. White noise may be Gaussian or not, and Gaussian noise may have any admissible spectrum.

## What a linear system does

Let $x$ enter a stable [linear time-invariant system](linear-time-invariant-systems.md) with real impulse response $h(t)$, so that $y(t) = \int h(a)\,x(t - a)\,\dd a$. The output autocorrelation is

$$
R_y(\tau) = \int\!\!\int h(a)\,h(b)\,E[x(t - a)\,x(t + \tau - b)]\,\dd a\,\dd b = \int\!\!\int h(a)\,h(b)\,R_x(\tau + a - b)\,\dd a\,\dd b .
$$

It does not depend on $t$, so the output is stationary as well. Now transform in $\tau$. Put $\theta = \tau + a - b$, so $e^{-\mathrm{j}2\pi f\tau} = e^{-\mathrm{j}2\pi f\theta}\,e^{\mathrm{j}2\pi fa}\,e^{-\mathrm{j}2\pi fb}$, and the triple integral separates:

$$
S_y(f) = \underbrace{\int h(a)\,e^{\mathrm{j}2\pi fa}\,\dd a}_{H^*(f)}\;\underbrace{\int h(b)\,e^{-\mathrm{j}2\pi fb}\,\dd b}_{H(f)}\;S_x(f) = |H(f)|^2\,S_x(f) .
$$

Here $H(f)$ is the frequency response, the Fourier transform of $h$. Its phase has dropped out: a power spectrum carries no phase. The gain appears squared because the spectrum is a power.

## Worked example: noise of a resistor on a capacitor

A resistor $R = 10\unit{k\Omega}$ at $T = 300\unit{K}$ produces a thermal noise voltage that is white over the range of ordinary circuits, with two-sided density $S_x = 2k_BTR$, where $k_B = 1.3806\times10^{-23}\unit{J/K}$ (see [electronic noise](../../electromagnetism/electronics/electronic-noise.md)). It is connected to a capacitor $C = 1.0\unit{nF}$. How large is the noise across the capacitor?

The input density is $S_x = 8.28\times10^{-17}\unit{V^2/Hz}$. The circuit is a low-pass filter with $H(f) = 1/(1 + \mathrm{j}2\pi fRC)$ and time constant $RC = 10\unit{\mu s}$, so

$$
S_y(f) = \frac{2k_BTR}{1 + (2\pi fRC)^2} .
$$

The density falls to half at $f_c = 1/(2\pi RC) = 15.9\unit{kHz}$. For the total power, substitute $u = 2\pi fRC$ and use $\int_{-\infty}^{\infty}\dd u/(1 + u^2) = \pi$:

$$
E[y^2] = \frac{2k_BTR}{2\pi RC}\,\pi = \frac{k_BT}{C} = 4.14\times10^{-12}\unit{V^2} ,
$$

an rms voltage of $2.04\unit{\mu V}$. The inverse transform gives the autocorrelation

$$
R_y(\tau) = \frac{k_BT}{C}\,e^{-|\tau|/RC} .
$$

The input had no memory; the filter has given the output a memory of about $RC$. Two samples taken $20\unit{\mu s}$ apart have a correlation coefficient of $e^{-2} = 0.14$.

![Noise across the capacitor of the worked example. Top: a simulated record, with dashed lines at plus and minus the rms value of 2.04 microvolts. Bottom left: autocorrelation, falling by a factor e at a lag of RC = 10 microseconds. Bottom right: two-sided spectrum of the noise before the filter (dashed) and after it (solid), which is halved at 15.9 kHz.](../../../figures/signals-and-systems/linear-systems/white-noise-through-rc-filter.svg)

## Checks, mistakes and connections

- **Resistance cancels.** A resistor ten times larger has a density ten times larger, but the bandwidth is ten times smaller. The area stays $k_BT/C$. This agrees with equipartition: the mean energy $\tfrac12C\,E[y^2]$ is $\tfrac12k_BT$.
- **Units.** $k_BT/C$ is $\mathrm{J/F} = \mathrm{V^2}$, and $k_BTR$ is $\mathrm{J\,\Omega} = \mathrm{V^2\,s} = \mathrm{V^2/Hz}$.
- **Noise bandwidth is not the half-power frequency.** With the one-sided density $4k_BTR$, the result is the same as for an ideal filter that cuts sharply at $1/(4RC) = 25\unit{kHz}$. This is $\pi/2 = 1.57$ times $f_c$.
- **Factor of two.** Integrate a one-sided density over positive frequencies, a two-sided one over all of them. Mixing the two gives a power wrong by a factor of $2$.
- **Adding noise.** For uncorrelated zero-mean signals, spectra and mean squares add. Rms values do not: $3\unit{\mu V}$ and $4\unit{\mu V}$ combine to $5\unit{\mu V}$.
- **One record is not enough.** The theorem contains an average. The squared transform of a single record stays erratic however long the record is; estimates become smooth by averaging over several records or neighbouring frequencies.
- **A nonzero mean or a pure tone** makes $R_x$ not integrable. The spectrum then contains Dirac deltas, at $f = 0$ for a mean and at $\pm f_0$ for a sinusoid of frequency $f_0$.

The spectrum does not describe a signal completely: processes with quite different records can share it. For a zero-mean stationary Gaussian process it does fix all the statistics. If the statistics change with time, as in speech, a [short-time Fourier transform](../digital-signal-processing/short-time-fourier-transform.md) is more suitable.

The rule $S_y = |H|^2S_x$ is the starting point for the [matched filter](../digital-signal-processing/matched-filter.md), which finds a known pulse in white noise, for the [Wiener filter](../digital-signal-processing/wiener-filter.md), which separates a random signal from noise, and for the study of [quantisation noise](../digital-signal-processing/quantisation-noise.md). The exponential autocorrelation found here also describes the velocity of a Brownian particle in the [Langevin equation](../../statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation.md).
