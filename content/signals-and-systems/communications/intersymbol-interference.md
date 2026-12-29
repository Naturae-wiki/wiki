---
id: signals-and-systems/communications/intersymbol-interference
title: "Pulse shaping and intersymbol interference"
summary: "How bandlimited pulses overlap, Nyquist's criterion for zero interference, raised-cosine pulses and the eye diagram."
prerequisites: [signals-and-systems/digital-signal-processing/aliasing-and-reconstruction]
tags: [communications, pulse-shaping, nyquist-criterion, raised-cosine, eye-diagram]
aliases: ["interferenza intersimbolica", "criterio di Nyquist", "diagramma a occhio"]
references:
  - title: "Raised-cosine filter"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Raised-cosine_filter
    license: CC-BY-SA-4.0
    note: "Checked: roll-off as excess over the Nyquist bandwidth, response zero at nonzero multiples of the symbol period, longer response for less excess bandwidth, root-raised-cosine split."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Send a sharp pulse through a cable and a rounded, longer one comes out. Send many pulses in quick succession, and the tail of each runs into the next. The receiver then reads a mixture of the present symbol and its neighbours. This is **intersymbol interference** (ISI). It is not noise: more transmitted power does not help, because the tails grow along with the pulses. A limited bandwidth forces pulses to be long, so overlap cannot be avoided. But the receiver looks at the signal only once per symbol. It is enough that, at those instants, all the other pulses happen to pass through zero. Pulse shaping is the art of arranging this.

## The problem stated precisely

A transmitter sends one number $a_k$ every **symbol period** $T$, in $\mathrm{s}$. The symbol rate is $1/T$. After the transmitter filter, the channel and the receiver filter, each symbol arrives as a pulse $p(t)$. The three filters together have the [impulse response](../linear-systems/linear-time-invariant-systems.md) $p(t)$, up to a delay that we remove. The received signal, without noise, is

$$
y(t) = \sum_k a_k\,p(t-kT) .
$$

Sample it at $t = nT$ and separate the term $k=n$:

$$
y(nT) = a_n\,p(0) + \underbrace{\sum_{k\neq n}a_k\,p\left((n-k)T\right)}_{\text{ISI}} .
$$

The second part depends on the other symbols. For binary symbols $a_k=\pm1$ its largest possible size is $\sum_{m\neq0}|p(mT)|$, reached when all the signs conspire. If this exceeds $|p(0)|$, some messages are read wrongly even with no noise at all.

## Nyquist's criterion

Scale the pulse so that $p(0)=1$. The ISI is zero for every message exactly when

$$
p(mT) = \begin{cases}1 & m=0\\ 0 & m\neq0\end{cases}
$$

What does this require of the spectrum $P(f) = \int p(t)\,e^{-\mathrm{j}2\pi ft}\,\dd t$, with $\mathrm{j}$ the imaginary unit? Write the samples with the inverse transform and cut the frequency axis into pieces of length $1/T$, centred on $i/T$:

$$
p(mT) = \int_{-\infty}^\infty P(f)\,e^{\mathrm{j}2\pi fmT}\,\dd f = \int_{-1/2T}^{1/2T}\left[\sum_{i=-\infty}^\infty P\left(f+\frac iT\right)\right]e^{\mathrm{j}2\pi fmT}\,\dd f .
$$

The exponential is the same in every piece, because a shift by $i/T$ adds $2\pi im$ to its phase. Call the bracket $P_\Sigma(f)$. It is periodic with period $1/T$, and the integral says that $p(mT)$ is $1/T$ times one of its [Fourier coefficients](../../analysis/fourier-analysis-and-transforms/fourier-series.md). The condition is that only the constant coefficient survives, and that it gives $p(0)=1$. Hence $P_\Sigma$ is constant:

$$
\sum_{i=-\infty}^{\infty}P\left(f+\frac iT\right) = T .
$$

This is **Nyquist's criterion**. The sum is the one that describes [aliasing](../digital-signal-processing/aliasing-and-reconstruction.md): sampling at the rate $1/T$ folds the spectrum. Here folding is welcome, provided that the overlapping copies fill each other's gaps.

**Minimum bandwidth.** If $P(f)=0$ for $|f|\ge B$ with $B<1/(2T)$, the copies leave gaps, and the sum cannot be constant. So a baseband channel of bandwidth $B$ carries at most

$$
\frac1T = 2B
$$

symbols per second without ISI. At this limit $P$ must be a rectangle, and $p(t) = \sin(\pi t/T)/(\pi t/T)$.

## Raised-cosine pulses

The rectangle is impractical. Its sharp edges cannot be built exactly, and its pulse decays only as $1/t$. With the sampling instant wrong by a small fraction of $T$, the worst-case sum of the tails is $\sum1/k$, which diverges. A smoother edge cures this.

Take the rectangle of width $1/T$ and height $T$, and average it over frequency with a weight in the shape of half a cosine wave of total width $\alpha/T$ and unit area:

$$
w(f) = \frac{\pi T}{2\alpha}\cos\left(\frac{\pi Tf}{\alpha}\right) , \qquad |f|\le\frac{\alpha}{2T} .
$$

This is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) in frequency. In time it becomes a product. The rectangle gives $\sin(\pi t/T)/(\pi t/T)$. For the weight, put $b = \alpha/(2T)$ and use $\cos A\cos B = \tfrac12[\cos(A-B)+\cos(A+B)]$:

$$
\int_{-b}^{b}\frac{\pi}{4b}\cos\frac{\pi f}{2b}\cos(2\pi ft)\,\dd f = \frac12\cos(2\pi bt)\left[\frac{1}{1-4bt}+\frac{1}{1+4bt}\right] = \frac{\cos(2\pi bt)}{1-(4bt)^2} .
$$

The **raised-cosine pulse** is therefore

$$
p(t) = \frac{\sin(\pi t/T)}{\pi t/T}\cdot\frac{\cos(\pi\alpha t/T)}{1-(2\alpha t/T)^2} .
$$

The first factor supplies the zeros at $t=mT$. The second equals 1 at $t=0$ and makes the tails fall as $1/t^3$. The spectrum is flat, equal to $T$, up to $(1-\alpha)/(2T)$. It then falls as half a period of a cosine and reaches zero at

$$
B = \frac{1+\alpha}{2T} .
$$

The number $\alpha$, between 0 and 1, is the **roll-off factor**. It is the bandwidth used beyond the minimum, as a fraction of that minimum.

![Top left: raised-cosine spectra for two roll-off factors. Both pass through half height at the marked points, where the frequency is half the symbol rate. Top right: the pulses, which take the marked values, one or zero, at all multiples of T. Bottom: eye diagrams for binary symbols, made by superposing pieces of the signal. All traces meet at plus or minus one at the sampling instant (dotted). The eye with roll-off 1 is wider.](../../../figures/signals-and-systems/communications/raised-cosine-pulses-and-eyes.svg)

## The eye diagram

Cut the received signal into pieces a few symbols long and draw them on top of each other. The result, shown in the figure, is the **eye diagram**. Its opening tells whether reliable decisions are possible.

- The **height** of the opening at the sampling instant is what noise must overcome. ISI closes it.
- The **width** shows how much timing error is tolerable.

For symbols $\pm1$, sampling late by $\varepsilon T$ leaves in the worst case the half-opening $p(\varepsilon T) - \sum_{m\neq0}|p(\varepsilon T+mT)|$. Computed numerically for $\varepsilon = 0.1$, it is $0.65$ for $\alpha=0.25$ and $0.90$ for $\alpha=1$. A larger roll-off costs bandwidth and buys tolerance.

## Worked example

**Choosing a pulse.** A binary baseband link must carry $10\unit{Mbit/s}$, one bit per symbol, so $T = 100\unit{ns}$. The minimum bandwidth is $1/(2T) = 5\unit{MHz}$. With $\alpha=0.25$ the pulse needs $1.25\times5 = 6.25\unit{MHz}$.

**A channel that does not fit.** Send instead rectangular pulses of height $\pm1$ and length $T$ through an RC low-pass filter of time constant $\tau$. Sample at the end of each symbol, where the pulse is highest. With $r = e^{-T/\tau}$, the present symbol contributes $1-r$. The symbol sent $m$ periods earlier has decayed further and contributes $(1-r)r^m$. In the worst case all earlier symbols have the opposite sign:

$$
(1-r) - (1-r)\sum_{m=1}^\infty r^m = (1-r) - r = 1-2r .
$$

For $\tau = 50\unit{ns}$, $r = e^{-2} = 0.135$ and the half-opening is $0.73$: the eye is reduced but open. For $\tau = 100\unit{ns}$, $r = 0.368$ and only $0.26$ remains, a loss of $11.6\unit{dB}$ against noise. The eye closes when $r=\tfrac12$, at $\tau = T/\ln2 = 144\unit{ns}$. Limits: as $\tau\to0$ the opening tends to 1, as it should.

## Sharing the filter

In white noise, the best signal-to-noise ratio needs a [matched filter](../digital-signal-processing/matched-filter.md) at the receiver, whose response is the reversed transmitted pulse. The product of the two filters must also be the raised cosine. Both demands are met, for an ideal channel, by giving each side the square root $\sqrt{P(f)}$: the **root-raised-cosine** filter. The pulse on the line then does have ISI. It disappears only after the receiver filter.

If the channel distorts the pulse, an adjustable filter called an *equaliser* can restore the criterion. Where the channel attenuates strongly, it also amplifies the noise, so a compromise is usually better than full correction.

## Common mistakes

- **"Zero ISI means the pulses do not overlap."** They overlap nearly everywhere. The criterion concerns the sampling instants only.
- **Confusing the two Nyquist results.** The sampling theorem says how fast to sample a given signal. This criterion says how fast symbols can be sent through a given band. The same factor of two appears in both.
- **Reading $2B$ as a limit on bits.** It limits symbols. With more levels, each symbol carries more bits.
- **Forgetting the carrier.** Around a carrier both sidebands are sent, and the occupied band doubles to $(1+\alpha)/T$.
- **Dimensions.** $P(f)$ is in seconds when $p$ is dimensionless, so the constant in the criterion is $T$ and not 1.

## Connections

[Digital modulation](digital-modulation.md) places these pulses on two carriers. The residual opening of the eye enters the [bit error rate](bit-error-rate.md). [Orthogonal frequency-division multiplexing](orthogonal-frequency-division-multiplexing.md) follows another route: it makes the symbols so long that the tails of the channel become a small fraction of them.
