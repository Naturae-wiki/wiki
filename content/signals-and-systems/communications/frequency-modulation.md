---
id: signals-and-systems/communications/frequency-modulation
title: "Frequency modulation"
summary: "Carrying a message in the instantaneous frequency: Bessel sidebands, Carson's rule, and the exchange of bandwidth for noise immunity."
prerequisites: [signals-and-systems/communications/amplitude-modulation, differential-equations/special-functions/bessel-functions]
tags: [communications, modulation, radio, bandwidth, noise]
aliases: ["modulazione di frequenza", "modulazione FM"]
references:
  - title: "Frequency modulation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Frequency_modulation
    license: CC-BY-SA-4.0
    note: "Checked: index as deviation over modulating frequency, Bessel sideband amplitudes, carrier nulls at 2.405, 5.520, 8.654, noise threshold, capture effect, 75 kHz broadcast deviation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In [amplitude modulation](amplitude-modulation.md) the message sits in the height of the carrier, which is just where added noise does its damage. Frequency modulation (FM) puts the message somewhere else. The wave keeps a constant height, and its oscillations are crowded together or spread apart as the message rises and falls. The receiver looks at how quickly the wave crosses zero and can ignore its height. Noise still shifts the zero crossings a little, but if the transmitter swings the frequency widely, those small shifts matter less. The price of this protection is bandwidth.

## The modulated signal

Let $x(t)$ be the message, scaled to be dimensionless with zero mean and $|x(t)|\le1$. The **instantaneous frequency** is defined as the rate of change of the phase $\theta(t)$ divided by $2\pi$. FM makes it follow the message:

$$
f_i(t) = \frac{1}{2\pi}\frac{\dd\theta}{\dd t} = f_c + \Delta f\,x(t) .
$$

Here $f_c$ is the carrier frequency and $\Delta f$ the **peak frequency deviation**, both in $\mathrm{Hz}$. Integrating the frequency gives the phase, so the signal is

$$
s(t) = A_c\cos\left(2\pi f_ct + 2\pi\,\Delta f\int_0^t x(u)\,\dd u\right) ,
$$

with $A_c$ the constant peak amplitude in $\mathrm{V}$. For $f_c$ much larger than the bandwidth, the mean power in a resistance $R$ is $A_c^2/(2R)$, whatever the message.

For a tone, $x(t) = \cos(2\pi f_mt)$, the integral is elementary:

$$
s(t) = A_c\cos\left(2\pi f_ct + \beta\sin(2\pi f_mt)\right) , \qquad \beta = \frac{\Delta f}{f_m} .
$$

The **modulation index** $\beta$ is the peak phase deviation, in radians. Unlike the index of AM, it may be much larger than one.

## Sidebands

Let $\mathrm{j}$ be the imaginary unit and $\phi = 2\pi f_mt$. Then $s(t) = A_c\,\mathrm{Re}\left[e^{\mathrm{j}2\pi f_ct}\,e^{\mathrm{j}\beta\sin\phi}\right]$. The second factor is periodic in time, so it has a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). To find it, put $z = e^{\mathrm{j}\phi}$. Since $\mathrm{j}\sin\phi = \tfrac12(z - 1/z)$,

$$
e^{\mathrm{j}\beta\sin\phi} = e^{\beta z/2}\,e^{-\beta/(2z)} = \sum_{k=0}^\infty\frac{1}{k!}\left(\frac{\beta z}{2}\right)^k\sum_{i=0}^\infty\frac{(-1)^i}{i!}\left(\frac{\beta}{2z}\right)^i .
$$

Collect the terms with $z^n$, for $n\ge0$: they have $k = n+i$. Their coefficient is

$$
\sum_{i=0}^\infty\frac{(-1)^i}{i!\,(n+i)!}\left(\frac\beta2\right)^{2i+n} = J_n(\beta) ,
$$

which is the series of the [Bessel function](../../differential-equations/special-functions/bessel-functions.md) of the first kind. Negative $n$ gives $J_{-n} = (-1)^nJ_n$ in the same way. Taking the real part,

$$
s(t) = A_c\sum_{n=-\infty}^{\infty}J_n(\beta)\cos\left(2\pi(f_c + nf_m)t\right) .
$$

One tone in the message therefore produces infinitely many pairs of side lines, spaced by $f_m$. AM produces one pair. The power is constant, so the lines only share it differently as $\beta$ changes: averaging $|e^{\mathrm{j}\beta\sin\phi}|^2 = 1$ over a period gives $\sum_nJ_n^2(\beta) = 1$. At $\beta = 2.405$, the first zero of $J_0$, the line at the carrier frequency vanishes, and all the power is in the sidebands. This gives a precise way to set the deviation of a transmitter with a spectrum analyser.

![Top: a cosine message (dashed) and the carrier it modulates with index 5. The oscillations are closest together where the message is highest, and the height does not change. Bottom: heights of the spectral lines for three values of the index. The shaded band is the bandwidth of Carson's rule. At index 2.405 there is no line at the carrier frequency.](../../../figures/signals-and-systems/communications/fm-waveform-and-bessel-lines.svg)

## Carson's rule

The lines never end, but $J_n(\beta)$ becomes very small once $|n|$ exceeds $\beta$ by more than a few units. Keeping the lines up to $|n| = \beta+1$ gives **Carson's rule**:

$$
B \approx 2(\beta+1)f_m = 2(\Delta f + f_m) .
$$

For the values $\beta = 1, 2, 3, 5, 8, 10$ this band holds between $99.0\%$ and $99.9\%$ of the power. It is an estimate, not a sharp edge. For a general message of bandwidth $W$, one replaces $f_m$ by $W$ and $\beta$ by the **deviation ratio** $D = \Delta f/W$, so $B\approx2(\Delta f+W)$.

Two limits are instructive.

- **Narrowband, $\beta\ll1$.** Then $J_0\approx1$, $J_{\pm1}\approx\pm\beta/2$ and the rest is negligible. The bandwidth is $2f_m$, as in AM. The lines have the same heights as in AM of index $\beta$, but the lower one is reversed in sign, so the pair changes mainly the phase of the sum and not its height.
- **Wideband, $\beta\gg1$.** The bandwidth tends to $2\,\Delta f$, the full swing of the frequency.

## Bandwidth against noise

Let noise of one-sided density $N_0$ accompany a received carrier of mean power $C$. Here powers are normalised to $1\unit{\Omega}$, so $C = A_c^2/2$. Near the carrier, split the noise into a part in phase with it and a part $n_q(t)$ in quadrature, whose two-sided density at baseband is $N_0$. If the noise is weak, the quadrature part turns the phase by $n_q/A_c$. To this order the message does not alter the result, so we may take the carrier unmodulated.

The receiver measures the frequency, which is the phase derivative over $2\pi$. A derivative multiplies a spectrum by $\mathrm{j}2\pi f$, and a density by $(2\pi f)^2$. The frequency noise thus has density $f^2N_0/A_c^2$, in $\mathrm{Hz^2/Hz}$. A low-pass filter keeps only the message band:

$$
\sigma_f^2 = \int_{-W}^{W}\frac{N_0f^2}{A_c^2}\,\dd f = \frac{2N_0W^3}{3A_c^2} = \frac{N_0W^3}{3C} .
$$

The wanted output is $\Delta f\,x(t)$, with mean square $\Delta f^2\langle x^2\rangle$. The output signal-to-noise ratio is

$$
\left(\frac SN\right)_\text{FM} = 3D^2\langle x^2\rangle\,\frac{C}{N_0W} .
$$

It grows as the square of the deviation. Coherently detected AM gives $\eta\,C/(N_0W)$, where $\eta$ is the fraction of its power in the sidebands. For a full-scale tone $\langle x^2\rangle=\tfrac12$ and, at $100\%$ modulation, $\eta = \tfrac13$. The advantage of FM at equal received power is then $4.5D^2$.

This does not continue without end. A larger deviation needs a wider receiver filter, which admits more noise. When the noise in the band $B$ is no longer weak compared with the carrier, it sometimes turns the phase through a complete extra cycle, heard as a click. Below this **threshold**, roughly a carrier-to-noise ratio of $10\unit{dB}$ in $B$ for a simple receiver, the quality collapses.

## Worked example

A transmitter has $\Delta f = 75\unit{kHz}$, the value used in FM broadcasting, and a message limited to $W = 15\unit{kHz}$. We take one audio channel only.

- **Tone at $15\unit{kHz}$:** $\beta = 5$ and $B = 2(75+15) = 180\unit{kHz}$. The strongest lines are those with $n=\pm4$, since $J_4(5) = 0.391$. The carrier line holds only $J_0^2(5) = 3.2\%$ of the power. The band contains the lines up to $n=\pm6$ and $99.4\%$ of the power.
- **Tone at $1\unit{kHz}$, same loudness:** $\beta = 75$ and $B = 152\unit{kHz}$. The deviation is the same and the bandwidth is only a little smaller.
- **Noise:** $D=5$ and $\langle x^2\rangle=\tfrac12$ give $3D^2\langle x^2\rangle = 37.5$, or $15.7\unit{dB}$. The advantage over AM is $4.5\times25 = 112.5$, or $20.5\unit{dB}$, bought with six times the bandwidth ($180$ against $30\unit{kHz}$).
- **At threshold:** a ratio of $10$ in $180\unit{kHz}$ means $C/(N_0W) = 10\times180/15 = 120$. The output ratio is $37.5\times120 = 4500$, or $36.5\unit{dB}$.

## Common mistakes and limits

- **"The bandwidth is $2\,\Delta f$."** The frequency stays within $f_c\pm\Delta f$ at each instant, yet the spectrum extends beyond. Instantaneous frequency and Fourier frequency are different ideas.
- **"A small deviation saves bandwidth without limit."** The bandwidth never falls below about $2W$. Narrowband FM saves nothing compared with AM.
- **Adding the spectra of two tones.** FM is not linear in the message. Two tones together also create lines at $f_c + nf_1 + mf_2$.
- **Integrating wrongly.** The phase is the integral of the frequency. Writing $\cos\left(2\pi[f_c+\Delta f\,x(t)]t\right)$ gives a different, incorrect signal.
- **Assuming that FM always wins.** Below threshold it is typically worse than a good AM system. For $D^2<1/4.5$, that is $D<0.47$, the formula gives FM no advantage even above it.

**Dimensions.** $N_0W^3/C$ is $\mathrm{(W/Hz)\,Hz^3/W = Hz^2}$, the square of a frequency, as $\sigma_f^2$ must be.

The output noise density grows as $f^2$, so high audio frequencies suffer most. Transmitters therefore often amplify them before modulation (*pre-emphasis*) and receivers undo this afterwards, reducing the noise as well.

## Connections

Because the envelope is constant, the amplifier may be nonlinear without distorting the message, unlike in AM or in the dense constellations of [digital modulation](digital-modulation.md). A wave whose frequency rises steadily is the pulse used in many [radars](radar.md). The exchange of bandwidth for signal-to-noise ratio is a general theme of communications, and its ultimate limit is set by the [channel capacity](../../information-theory/channel-coding/channel-capacity.md).
