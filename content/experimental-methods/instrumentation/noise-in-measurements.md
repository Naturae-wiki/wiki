---
id: experimental-methods/instrumentation/noise-in-measurements
title: "Noise in measurements"
summary: "Sources of noise such as thermal, shot and 1/f noise, and the limits they impose on sensitivity."
prerequisites: [experimental-methods/instrumentation/signals-and-signal-processing]
tags: [instrumentation, noise, thermal-noise, shot-noise, flicker-noise, averaging, sensitivity]
aliases: [rumore nelle misure, rumore di misura, limiti di sensibilità]
references:
  - title: Allan variance
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Allan_variance
    license: CC-BY-SA-4.0
    note: Checked the definition from successive averages, the results for white, flicker and random-walk noise, the failure of the ordinary variance for flicker noise, and the 1966 paper by Allan.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Read a sensitive voltmeter twice and it gives two different numbers, although nothing was changed. Average a hundred readings and the result is steadier. Average for a whole day and, surprisingly, it may be no better than after a minute, or even worse.

Both facts have the same explanation. **Noise** is a random fluctuation added to the quantity we want, and it is spread over frequency. Averaging is a filter that keeps only the lowest frequencies. If the noise is the same at all frequencies, a narrower filter always lets through less of it. But most instruments are noisier at low frequency, and there averaging leads straight into the worst part of the spectrum. The practical question is therefore not only *how much* noise there is, but *where* it is.

## Describing noise by its spectrum

Let $x(t)$ be the noise at the output of a sensor, a voltage with mean zero. As in [signals and signal processing](signals-and-signal-processing.md), its **power spectral density** $S(f)$, in $\mathrm{V^2/Hz}$, tells how the mean square is shared among the positive frequencies $f$. After a linear filter with transfer function $H(f)$,

$$
\langle x^2\rangle = \int_0^\infty|H(f)|^2S(f)\,\dd f .
$$

Instruments are often specified by $\sqrt S$, in $\mathrm{V/\sqrt{Hz}}$. We assume that the noise is *stationary*, meaning that its statistical properties do not change with time, except where we speak of drift.

If $S$ has the constant value $S_0$ over the band that passes, the integral is $S_0B$, where $B = \int_0^\infty|H|^2\,\dd f$ is the **noise bandwidth** of a filter with $|H| = 1$ at its centre. For an RC low-pass filter $B = \frac\pi2f_c$. The r.m.s. noise is $\sqrt{S_0B}$: it grows as the *square root* of the bandwidth.

## The kinds of noise met in the laboratory

- **Thermal noise.** A resistor $R$ (in ohms) at absolute temperature $T_\text{abs}$ has a random voltage of density $S_V = 4k_BT_\text{abs}R$, with $k_B$ Boltzmann's constant. In terms of current, $S_I = S_V/R^2 = 4k_BT_\text{abs}/R$. It is white at the frequencies of ordinary electronics.
- **Shot noise.** A mean current $I$ made of electrons that arrive independently, as in a photodiode, fluctuates with $S_I = 2eI$, where $e$ is the elementary charge. It is white well below the inverse of the response time of the device. It reflects the $\sqrt N$ fluctuation of a [Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) count $N$.
- **Flicker or $1/f$ noise.** Many devices have an extra density close to $S = K/f$ at low frequency, with $K$ in $\mathrm{V^2}$. It has many causes, and $K$ must be measured. The frequency at which it equals the white noise is the **corner frequency** $f_k = K/S_0$.
- **Slow drift.** Temperature changes and ageing move the zero. A zero that performs a random walk has $S = D/f^2$, with $D$ in $\mathrm{V^2\,Hz}$.
- **Interference.** Mains hum, radio transmitters and vibrations give narrow lines. They have identifiable causes, so shielding, better grounding or a filter can remove them. Strictly they are not noise.

The physical origin of the first two formulas is the subject of *electronic noise*. Here we ask what they do to a measurement.

![Left: noise density of an imaginary amplifier with white noise of 10 nV per root hertz and a corner at 10 Hz; drift dominates below 0.01 Hz, and the mains adds lines at 50 and 150 Hz (heights illustrative). Right: uncertainty (Allan deviation) left after averaging for a given time, without the mains lines. It first falls with the slope of white noise (dashed), then stays near the flicker floor (dotted), and finally rises because of drift (dash-dotted).](../../../figures/experimental-methods/instrumentation/noise-spectrum-and-averaging.svg)

## Averaging white noise

We measure a constant voltage by averaging the output for a time $T$. What is the uncertainty? Averaging over an interval centred at $t$ acts on $\cos(2\pi ft)$ as

$$
\frac1T\int_{t-T/2}^{t+T/2}\cos(2\pi ft')\,\dd t' = \frac{\sin(\pi fT)}{\pi fT}\,\cos(2\pi ft) .
$$

So the average is a low-pass filter with $H = \sin(\pi fT)/(\pi fT)$. With $x = \pi fT$ and the integral $\int_0^\infty(\sin x/x)^2\,\dd x = \pi/2$, white noise gives the variance

$$
\sigma^2 = S_0\int_0^\infty\left(\frac{\sin\pi fT}{\pi fT}\right)^2\dd f = \frac{S_0}{\pi T}\,\frac\pi2 = \frac{S_0}{2T} .
$$

The noise bandwidth is $1/(2T)$, and the uncertainty falls as $1/\sqrt T$. This is the familiar $1/\sqrt n$ rule for $n$ independent readings, and it carries the same price: ten times better takes a hundred times longer.

The smallest signal that can be detected follows. A constant signal $V_s$ has the **signal-to-noise ratio** $V_s/\sigma = V_s\sqrt{2T/S_0}$ (in amplitude). To reach a ratio $r$ takes

$$
T = \frac{r^2S_0}{2V_s^2} .
$$

## When averaging stops helping

Try the same integral with $S = K/f$. Near $f = 0$ the filter lets everything through, and $\int\dd f/f$ diverges. The spread of the average depends on how long ago we began: over a frequency range from $f_1$ to $f_2$ the mean square is $K\ln(f_2/f_1)$, which grows without limit as $f_1\to0$.

In practice we compare. We measure with the signal and then without it, and take the difference. What matters is how much two *successive* averages $\bar x_1$ and $\bar x_2$, each of duration $T$, differ. This leads to the **Allan variance**, named after David Allan, who introduced it for clocks in 1966:

$$
\sigma_A^2(T) = \tfrac12\left\langle(\bar x_2-\bar x_1)^2\right\rangle .
$$

The factor $\frac12$ makes it equal to the ordinary variance when the two averages are independent.

**Its filter.** The centres of the two intervals are $T$ apart. The difference of a sinusoid at two times $T$ apart is

$$
\cos(2\pi f(t+T))-\cos(2\pi ft) = -2\sin(\pi fT)\,\sin(2\pi ft+\pi fT) ,
$$

which has amplitude $2|\sin(\pi fT)|$. Multiplying by the filter of one average, squaring, and including the $\frac12$,

$$
\sigma_A^2(T) = \int_0^\infty S(f)\,\frac{2\sin^4(\pi fT)}{(\pi fT)^2}\,\dd f .
$$

Now the weight vanishes as $f^2$ at low frequency, and slow noise no longer causes a divergence. Substituting $x = \pi fT$ gives three integrals:

$$
\int_0^\infty\frac{\sin^4x}{x^2}\,\dd x = \frac\pi4, \qquad \int_0^\infty\frac{\sin^4x}{x^3}\,\dd x = \ln2, \qquad \int_0^\infty\frac{\sin^4x}{x^4}\,\dd x = \frac\pi3 .
$$

With $\dd f = \dd x/(\pi T)$ and $1/f = \pi T/x$, the results are

| noise | $S(f)$ | $\sigma_A^2(T)$ |
|---|---|---|
| white | $S_0$ | $S_0/(2T)$ |
| flicker | $K/f$ | $2K\ln2$ |
| random-walk drift | $D/f^2$ | $\tfrac{2\pi^2}{3}DT$ |

For independent sources the variances add. White noise is averaged away. Flicker noise leaves a **floor** that does not depend on $T$. Drift makes long averages worse. The three slopes are visible on the right of the figure, and a measured curve $\sigma_A(T)$ is a practical way of deciding how long to average.

## Worked example: how long to average

The amplifier of the figure has $\sqrt{S_0} = 10\unit{nV/\sqrt{Hz}}$, so $S_0 = 100\unit{nV^2/Hz}$, a corner $f_k = 10\unit{Hz}$, so $K = 1000\unit{nV^2}$, and drift with $D = 10\unit{nV^2\,Hz}$.

**The floor.** $\sqrt{2K\ln2} = 37\unit{nV}$. White noise falls to this value already at $T = S_0/(4K\ln2) = 0.036\unit s$. Drift exceeds it after $21\unit s$.

**The best time.** The sum of the white and drift terms is least when they are equal, at $T = \sqrt{3S_0/(4\pi^2D)} = 0.87\unit s$. There $\sigma_A = 39\unit{nV}$. Averaging for $100\unit s$ gives $89\unit{nV}$, more than twice as bad.

**The way out.** If the signal could be made to appear at $1\unit{kHz}$ instead of at zero frequency, essentially white noise would remain. A filter that averages for a time $T$ while following that frequency passes a band of width $1/T$, namely $1/(2T)$ on each side. The r.m.s. noise would be $\sqrt{S_0/T} = 1.0\unit{nV}$ for $T = 100\unit s$: almost ninety times less than the $89\unit{nV}$ above, with the same amplifier. Modulation usually costs a part of the signal, a factor of order one, but the gain is far larger. This is the reason for *modulating* a signal, for example by chopping a light beam.

## Worked example: which noise limits a photodiode?

A photodiode delivers $I = 1.0\unit{\mu A}$ into a resistor $R = 100\unit{k\Omega}$ at $300\unit K$. The shot noise is $\sqrt{2eI} = 0.57\unit{pA/\sqrt{Hz}}$ and the thermal noise of the resistor $\sqrt{4k_BT_\text{abs}/R} = 0.41\unit{pA/\sqrt{Hz}}$. Together, $\sqrt{0.57^2+0.41^2} = 0.70\unit{pA/\sqrt{Hz}}$. In one second of averaging the uncertainty is $0.70/\sqrt2 = 0.49\unit{pA}$, or $5\times10^{-7}$ of the current, if flicker noise and fluctuations of the lamp are negligible.

Shot noise exceeds thermal noise when $2eI > 4k_BT_\text{abs}/R$, that is, when the voltage across the resistor satisfies

$$
IR > \frac{2k_BT_\text{abs}}e = 52\unit{mV}\quad\text{at }300\unit K .
$$

Here $IR = 100\unit{mV}$. Well beyond this point a larger resistor or a colder one brings little. The relative noise $\sqrt{2eI}/I\propto1/\sqrt I$ then improves only with more light.

## Measuring a noise spectrum

Record the output with the input shorted or the source blocked, compute the Fourier transform of a record of length $T$, and take the square of the modulus at each frequency, suitably normalized. The result is ragged. For Gaussian noise each point scatters by $100\%$ of its mean, and a longer record does not help: it gives more points, just as scattered. The remedy is to divide the data into $M$ records and average the $M$ spectra, which reduces the scatter to $1/\sqrt M$.

A narrow line behaves differently from noise. Its *power* is fixed, so in a plot of density its height grows with the record length, while the noise level stays. That is how the two are told apart.

## Checks and limiting cases

- **Dimensions.** $S_0/T$ is $\mathrm{(V^2/Hz)/s = V^2}$; $K$ is $\mathrm{V^2}$; $DT$ is $\mathrm{V^2\,Hz\,s = V^2}$. $k_BT_\text{abs}/e$ is a voltage.
- **Short times.** For $T\to0$ the white-noise result diverges. A real instrument has a finite bandwidth, which limits it.
- **Independent averages.** For white noise $\sigma_A^2 = \sigma^2 = S_0/(2T)$, as it should.

## Common mistakes and limits

- **Quoting the uncertainty as $s/\sqrt n$ without checking.** The rule needs independent readings. With flicker noise or drift, successive readings are correlated and the rule is too optimistic.
- **Adding r.m.s. values.** For independent sources the squares add. The largest dominates, so it is the one to attack first.
- **Reading faster to gain information.** Samples taken closer than the response time of the filter repeat nearly the same noise.
- **Believing that averaging cures a wrong zero.** A constant offset has no fluctuation, and no average reveals it.
- **Trusting the $1/f$ law everywhere.** Real exponents are close to 1 but not exactly 1, and they are known only over the measured range.

## Connections

The page applies the filters and spectral densities of [signals and signal processing](signals-and-signal-processing.md) to random signals, which mathematics describes as [stochastic processes](../../probability-and-statistics/stochastic-processes/stochastic-processes.md). The *lock-in amplifier* carries out the way out of the first example: it moves the signal above the corner frequency and measures it there in a very narrow band.
