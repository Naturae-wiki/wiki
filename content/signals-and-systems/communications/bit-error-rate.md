---
id: signals-and-systems/communications/bit-error-rate
title: "Bit error rate"
summary: "The probability of deciding a wrong bit in Gaussian noise as a function of the energy per bit, for the common modulations."
prerequisites: [signals-and-systems/digital-signal-processing/matched-filter, probability-and-statistics/probability/gaussian-distribution, signals-and-systems/communications/digital-modulation]
tags: [communications, noise, detection, error-probability]
aliases: ["tasso di errore sul bit", "probabilità di errore sul bit"]
references:
  - title: "Bit error rate"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bit_error_rate
    license: CC-BY-SA-4.0
    note: "Checked: error ratio as wrong bits over transferred bits, error probability as its expected value, accuracy with many errors, use of Eb/N0, 50% as the worst case. Formulas not visible there."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A digital receiver does not deliver a slightly noisy copy of the message. It delivers bits, and each is either right or wrong. Noise acts through rare accidents: most of the time it is too small to matter, and now and then it carries the received value across the border between two decisions. The quality of a link is therefore a probability, the chance that a bit is wrong. This probability has a striking property. It depends so steeply on the signal strength that one decibel can decide between a good link and a bad one.

## Definitions

The **bit error probability** $P_b$ is the probability that a delivered bit differs from the one sent. The measured fraction of wrong bits, wrong over total, estimates it. Both are commonly called **bit error rate** (BER), although they are pure numbers and not rates per second.

Two quantities determine it for a given modulation:

- $E_b$, the received **energy per bit**, in $\mathrm{J}$. If the mean received power is $P$ and the bit rate is $R_b$, then $E_b = P/R_b$.
- $N_0$, the one-sided power spectral density of the white noise, in $\mathrm{W/Hz} = \mathrm{J}$.

Their ratio $E_b/N_0$ is dimensionless and usually given in decibels, $10\log_{10}(E_b/N_0)$. It is the fair basis for comparing systems, because it charges each one for the energy it really spends per bit.

We also need the tail of the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md),

$$
Q(x) = \frac{1}{\sqrt{2\pi}}\int_x^\infty e^{-u^2/2}\,\dd u ,
$$

the probability that a normal variable exceeds its mean by more than $x$ standard deviations.

## Two opposite signals

In binary phase-shift keying (BPSK) the bits 1 and 0 are sent as a pulse and its negative. After a [matched filter](../digital-signal-processing/matched-filter.md) of unit energy, the receiver has one number per bit,

$$
r = \pm\sqrt{E_b} + n ,
$$

where $n$ is Gaussian with zero mean. A filter of unit energy turns white noise of two-sided density $N_0/2$ into a sample of variance $\sigma^2 = N_0/2$. The ratio $E_b/\sigma^2 = 2E_b/N_0$ is the maximum found on the matched filter page.

If both bits are equally likely, the best rule is to choose the nearer level, so the threshold is at $r=0$. Suppose that 1 was sent. An error occurs if $n<-\sqrt{E_b}$. By symmetry this has the same probability as $n>\sqrt{E_b}$, which is a deviation of $\sqrt{E_b}/\sigma$ standard deviations. The bit 0 gives the same value. Hence

$$
P_b = Q\left(\sqrt{\frac{2E_b}{N_0}}\right) .
$$

![Left: probability density of the received value for each of the two bits when the energy per bit is 4 dB above the noise density. The shaded tail is the probability of reading 0 when 1 was sent. Right: bit error probability against energy per bit over noise density, on a logarithmic scale. Lines are the formulas of this page, and the markers are simulations of 400 000 decisions each for BPSK, which shares the QPSK curve (dots), and for one axis of 16-QAM (squares).](../../../figures/signals-and-systems/communications/bit-error-rate-curves.svg)

## Other modulations

**A general rule.** For two signal points at distance $d$, the border lies at $d/2$ from each, and only the noise along the joining line matters. The probability of crossing it is

$$
Q\left(\frac{d/2}{\sigma}\right) = Q\left(\frac{d}{\sqrt{2N_0}}\right) .
$$

For BPSK $d = 2\sqrt{E_b}$, which returns the formula above.

**QPSK.** The four points send two bits at once, one on the in-phase axis and one on the quadrature axis. The noises on the two axes are independent, and each axis is a BPSK link with energy $E_b$. With Gray labels, QPSK has exactly the same $P_b$ as BPSK, while carrying twice the bits in the same band.

**Orthogonal signals.** If the two bits are sent with two orthogonal waveforms, such as two suitably spaced frequencies, received coherently, the points lie on different axes at distance $\sqrt{E_b}$ from the origin. Then $d=\sqrt{2E_b}$ and

$$
P_b = Q\left(\sqrt{\frac{E_b}{N_0}}\right) .
$$

This costs $3.0\unit{dB}$ more than BPSK for the same error probability.

**Square QAM.** For $M$ points and mean symbol energy $E_s = E_b\log_2M$, the page on [digital modulation](digital-modulation.md) finds $d = \sqrt{6E_s/(M-1)}$. A point has neighbours to the left, right, above and below, unless it is on the edge. Each row of $\sqrt M$ points has $\sqrt M-1$ adjacent pairs, so a point has on average $2(1-1/\sqrt M)$ neighbours per axis and $4(1-1/\sqrt M)$ in all. With Gray labels a step to a neighbour costs one bit out of $\log_2M$. Neglecting larger jumps,

$$
P_b \approx \frac{4}{\log_2M}\left(1-\frac{1}{\sqrt M}\right)Q\left(\sqrt{\frac{3\log_2M}{M-1}\,\frac{E_b}{N_0}}\right) .
$$

For $M=4$ this reduces to the QPSK result: the factor in front is $2\times\tfrac12 = 1$ and the argument is $\sqrt{2E_b/N_0}$.

## Worked example

The value of $E_b/N_0$ needed for a given error probability follows by solving the formulas numerically.

| $P_b$ | BPSK, QPSK | orthogonal | 16-QAM | 64-QAM |
|---|---|---|---|---|
| $10^{-3}$ | $6.8\unit{dB}$ | $9.8\unit{dB}$ | $10.5\unit{dB}$ | $14.8\unit{dB}$ |
| $10^{-6}$ | $10.5\unit{dB}$ | $13.5\unit{dB}$ | $14.4\unit{dB}$ | $18.8\unit{dB}$ |
| $10^{-9}$ | $12.5\unit{dB}$ | $15.6\unit{dB}$ | $16.5\unit{dB}$ | $20.9\unit{dB}$ |

**A receiver.** A QPSK signal arrives with $P = 1.0\unit{pW}$ and $R_b = 16\unit{Mbit/s}$. The noise density is $N_0 = 5.5\times10^{-21}\unit{W/Hz}$.

- Energy per bit: $E_b = 10^{-12}/(16\times10^6) = 6.25\times10^{-20}\unit{J}$.
- Ratio: $E_b/N_0 = 11.4$, or $10.6\unit{dB}$.
- Error probability: $Q(\sqrt{22.7}) = Q(4.77) \approx 9\times10^{-7}$, about fifteen wrong bits per second.

**Packets.** If errors are independent and $P_b=10^{-6}$, a packet of $12\,000$ bits arrives intact with probability $(1-10^{-6})^{12\,000} = 0.988$. About $1.2\%$ of packets contain an error.

**How steep is it?** For BPSK at $10\unit{dB}$, $P_b = 3.9\times10^{-6}$. At $9\unit{dB}$ it is $3.4\times10^{-5}$, nearly nine times larger. For large $x$ the tail behaves as $Q(x)\approx e^{-x^2/2}/(x\sqrt{2\pi})$, so $P_b$ falls roughly as $e^{-E_b/N_0}$, exponentially in the energy.

## Measuring it

Send $N$ known bits and count the errors $k$. If errors are independent and rare, $k$ follows a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $NP_b$ and standard deviation $\sqrt{NP_b}$. The relative uncertainty is about $1/\sqrt k$, so $100$ errors give $10\%$. For $P_b=10^{-6}$ this takes $10^8$ bits, or $6\unit{s}$ at $16\unit{Mbit/s}$. For $10^{-9}$ it takes $1.7$ hours.

Seeing no errors is also information. The probability of zero errors is $e^{-NP_b}$, which is $5\%$ when $NP_b = 3$. So after $N$ bits without an error one can state, with $95\%$ confidence, that $P_b<3/N$.

## Checks, mistakes and limits

- **No signal.** For $E_b\to0$, $Q(0)=\tfrac12$: the receiver is guessing. A binary link that is wrong more than half of the time could be improved by inverting its output.
- **Confusing $E_b/N_0$ with the signal-to-noise ratio.** The ratio of powers in a bandwidth $B$ is $P/(N_0B) = (E_b/N_0)(R_b/B)$. The two are equal only when $R_b=B$.
- **Symbol errors and bit errors.** With Gray labels and few errors, $P_b$ is about the symbol error probability divided by $\log_2M$. The approximation for QAM is less accurate at low $E_b/N_0$. For 16-QAM at $0\unit{dB}$ it gives $0.139$, and an exact count gives $0.141$.
- **Expecting the curve in practice.** Timing and phase errors, residual [intersymbol interference](intersymbol-interference.md) and interference from other users all shift it to the right. The difference in decibels is called the *implementation loss*.
- **Assuming a constant channel.** On a fading radio channel the signal strength varies, and the errors gather in the weak moments. The average error probability then falls much more slowly with mean power than here.

## Connections

A [link budget](noise-figure-and-link-budget.md) computes the available $E_b/N_0$, and this page says what it is worth. Error-correcting codes add redundant bits and move the curve to the left. How far it can move is fixed by the [channel capacity](../../information-theory/channel-coding/channel-capacity.md), which allows arbitrarily few errors at any rate below a definite limit.
