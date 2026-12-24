---
id: analysis/fourier-analysis-and-transforms/sampling-theorem
title: Sampling theorem
summary: A band-limited signal is fully determined by samples taken above the Nyquist rate.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [sampling, nyquist, signal-processing]
aliases: [teorema del campionamento, teorema di Nyquist-Shannon]
references:
  - title: "Nyquist–Shannon sampling theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement with strict inequality, behaviour at the critical rate, aliasing, band-pass signals, names and history."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A digital recording keeps only a list of numbers: the sound pressure at equally spaced instants. Everything between them is thrown away. It is surprising that anything can be recovered, and more so that, under one condition, *everything* can. The condition is that the signal contains no frequency above some limit $B$ and that it is sampled more than $2B$ times per second. Intuitively, a signal without high frequencies cannot wiggle between samples without the samples noticing. If sampling is too slow, a fast oscillation disguises itself as a slow one, as when the wheels of a filmed car seem to turn backwards. This page states the theorem, derives it, and shows what goes wrong when its condition fails.

## Statement

Let $f(t)$ be a square-integrable function of time whose [Fourier transform](fourier-transform.md) $\hat f(\omega)=\int f(t)\,e^{-\mathrm{i}\omega t}\,\dd t$ vanishes for $|\omega|>2\pi B$. The number $B$, in hertz, is the highest frequency present, and $f$ is called *band-limited*. Take samples $f(n\,\Delta t)$ for all integers $n$, a time $\Delta t$ apart, so that the sampling rate is $f_s=1/\Delta t$ samples per second. If

$$
f_s>2B ,
$$

then the samples determine $f$ at every instant, through

$$
f(t)=\sum_{n=-\infty}^{\infty} f(n\,\Delta t)\;\mathrm{sinc}\!\left(\frac{t-n\,\Delta t}{\Delta t}\right),\qquad \mathrm{sinc}(x)=\frac{\sin \pi x}{\pi x},\quad \mathrm{sinc}(0)=1 .
$$

The rate $2B$ is the **Nyquist rate** of the signal. Half the sampling rate, $f_s/2$, is the **Nyquist frequency** of the sampler: the ceiling below which it represents frequencies faithfully. The theorem carries the names of Harry Nyquist and Claude Shannon, though Whittaker had published the interpolation formula earlier and Kotelnikov found the theorem independently.

## Sampling copies the spectrum

Represent the sampled signal as a train of [Dirac deltas](../distributions-and-function-spaces/dirac-delta.md), each weighted by a sample:

$$
f_\text{samp}(t)=f(t)\sum_{n=-\infty}^{\infty}\delta(t-n\,\Delta t).
$$

The comb of deltas is periodic with period $\Delta t$, so it has a [Fourier series](fourier-series.md). With $\omega_s=2\pi/\Delta t$, every coefficient equals $\frac{1}{\Delta t}\int_{-\Delta t/2}^{\Delta t/2}\delta(t)\,e^{-\mathrm{i}m\omega_st}\,\dd t=\frac1{\Delta t}$, and

$$
f_\text{samp}(t)=\frac{1}{\Delta t}\sum_{m=-\infty}^{\infty}f(t)\,e^{\mathrm{i}m\omega_st}.
$$

Multiplying a function by $e^{\mathrm{i}m\omega_st}$ shifts its transform by $m\omega_s$. Therefore

$$
\hat f_\text{samp}(\omega)=\frac{1}{\Delta t}\sum_{m=-\infty}^{\infty}\hat f(\omega-m\omega_s).
$$

Sampling repeats the original spectrum at every multiple of the sampling frequency. The original occupies a band of half-width $B$ and the copies are $f_s$ apart. They stay separate when $f_s-B>B$, that is, when $f_s>2B$. The lower part of the figure shows both cases.

![Top: a 5 kHz cosine (solid) and a 3 kHz cosine (dashed) over 1 ms; they agree at each of the dots, which are the samples taken at 8 kHz. Bottom: spectra of sampled signals. When the sampling rate exceeds twice the bandwidth the copies of the spectrum (dashed) stay clear of the original (solid) and a filter can isolate it; when it does not, the copies overlap the original.](../../../figures/analysis/fourier-analysis-and-transforms/sampling-aliasing-and-spectral-copies.svg)

## Recovering the signal

When the copies are separate, only the central one lies in $|\omega|<\omega_s/2$, where $\hat f(\omega)=\Delta t\,\hat f_\text{samp}(\omega)$. The transform of the train of deltas can also be computed directly, giving $\hat f_\text{samp}(\omega)=\sum_nf(n\,\Delta t)\,e^{-\mathrm{i}\omega n\Delta t}$. Insert both facts in the inverse transform:

$$
f(t)=\frac{1}{2\pi}\int_{-\omega_s/2}^{\omega_s/2}\hat f(\omega)\,e^{\mathrm{i}\omega t}\,\dd\omega=\sum_nf(n\,\Delta t)\;\frac{\Delta t}{2\pi}\int_{-\omega_s/2}^{\omega_s/2}e^{\mathrm{i}\omega(t-n\Delta t)}\,\dd\omega .
$$

With $T_n=t-n\,\Delta t$ and $\omega_s/2=\pi/\Delta t$, the remaining integral is elementary:

$$
\frac{\Delta t}{2\pi}\cdot\frac{2\sin(\pi T_n/\Delta t)}{T_n}=\frac{\sin(\pi T_n/\Delta t)}{\pi T_n/\Delta t}=\mathrm{sinc}\!\left(\frac{T_n}{\Delta t}\right),
$$

which is the reconstruction formula. As a check, set $t=m\,\Delta t$: $\mathrm{sinc}(m-n)$ is $1$ for $n=m$ and $0$ for every other integer, so the formula returns exactly the sample $f(m\,\Delta t)$. Between samples, all of them contribute.

## Worked example: a 5 kHz tone

Sample $\cos(2\pi f_0t)$ with $f_0=5\unit{kHz}$ at the insufficient rate $f_s=8\unit{kHz}$. The $n$-th sample is

$$
\cos\!\left(2\pi\,\tfrac{5}{8}n\right)=\cos\!\left(2\pi n-2\pi\,\tfrac{3}{8}n\right)=\cos\!\left(2\pi\,\tfrac{3}{8}n\right),
$$

because $2\pi n$ is a whole number of turns and the cosine is even. These are exactly the samples of a $3\unit{kHz}$ tone, as in the top of the figure. This disguise is **aliasing**. In general a tone $f_0$ appears at

$$
f_\text{alias}=|f_0-m f_s| ,\qquad m\text{ the integer that makes }f_\text{alias}\le f_s/2 .
$$

The reconstruction formula cannot tell the difference. Halfway between the samples $n=0$ and $n=1$, at $t=62.5\unit{\mu s}$, the true signal is $\cos(112.5^\circ)=-0.383$. The sinc sum gives $+0.383$, which is the $3\unit{kHz}$ tone at that instant.

Now sample at $12\unit{kHz}$, above the Nyquist rate of $10\unit{kHz}$. Halfway between two samples, at $t=41.7\unit{\mu s}$, the true value is $\cos 75^\circ=0.2588$. Summing the formula over $|n|\le10$ gives $0.2633$, over $|n|\le50$ gives $0.2586$, and over $|n|\le500$ gives $0.2588$. The formula works, but slowly, since the sinc function falls off only as $1/|t|$. A pure tone is not square integrable, yet the symmetric sum still converges to it as long as $f_0<f_s/2$.

## In practice

Aliasing cannot be repaired after sampling: once two frequencies give the same numbers, nothing in the numbers separates them. So an analogue *anti-aliasing filter* removes everything above $f_s/2$ before the samples are taken. Real filters do not cut off abruptly, so some margin is needed. Audio recorded at $44.1\unit{kHz}$ has a Nyquist frequency of $22.05\unit{kHz}$, a little above the limit of human hearing near $20\unit{kHz}$.

The same reasoning holds in space. A grid of spacing $a$ represents wavenumbers only up to $|k|=\pi/a$, so a simulation cannot contain waves shorter than $2a$. It also works with the roles of time and frequency exchanged: a signal confined to a time window of length $T$ is determined by samples of its spectrum spaced more finely than $1/T$.

## Common mistakes

- **Sampling at exactly $2B$.** For pure tones the inequality must be strict. The signal $\sin(2\pi Bt)$ sampled at $t=n/2B$ gives $\sin(\pi n)=0$ every time: the tone vanishes.
- **Joining the dots.** Straight lines between samples are not the reconstruction. A sampled sine can look jagged and still contain all the information.
- **Using the frequency of interest instead of the highest one present.** Unwanted noise above $f_s/2$ folds down onto the signal.
- **Forgetting that "band-limited" is an idealization.** A signal that starts and stops cannot have a strictly limited spectrum. In practice one asks that the power above $f_s/2$ be negligible.
- **Taking $2B$ as necessary for every signal.** A signal known to occupy only a narrow band far from zero can be sampled at a rate set by the width of that band.

## Connections

This page builds on the [Fourier transform](fourier-transform.md), and the product of a signal and a comb is a case of the [convolution](convolution.md) theorem. The [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) works on sampled data and inherits both the Nyquist limit and aliasing. The limit also bounds the shortest wave in [finite-difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md). In [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md) the samples are taken in the space of wavenumbers, and sampling them too coarsely makes the image fold over onto itself.
