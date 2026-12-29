---
id: signals-and-systems/communications/orthogonal-frequency-division-multiplexing
title: "Orthogonal frequency-division multiplexing"
summary: "Splitting a fast stream over many slow orthogonal carriers with a Fourier transform, and the cyclic prefix that defeats echoes."
prerequisites: [signals-and-systems/digital-signal-processing/discrete-fourier-transform, signals-and-systems/communications/digital-modulation]
tags: [communications, ofdm, multipath, cyclic-prefix, equalisation]
aliases: ["multiplazione a divisione di frequenza ortogonale", "modulazione OFDM"]
references:
  - title: "Orthogonal frequency-division multiplexing"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Orthogonal_frequency-division_multiplexing
    license: CC-BY-SA-4.0
    note: "Checked in words: prefix copied from the symbol end, echoes shorter than the guard interval, one multiplication per subcarrier, high peak-to-average ratio, sensitivity to frequency offset."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A radio signal in a city reaches the receiver many times: once directly and again from walls and hills, a little later each time. If the symbols are very short, a late copy of one symbol falls on top of many later ones. The remedy is to send slowly. A slow stream alone would waste the channel, so the transmitter divides the data into hundreds of slow streams and sends them at the same time on hundreds of neighbouring carriers. This is **orthogonal frequency-division multiplexing** (OFDM). Two ideas make it work. The carriers are spaced so that they do not disturb one another although their spectra overlap, and each symbol begins with a copy of its own end, which absorbs the echoes.

## Orthogonal subcarriers

Let $T_u$ be the **useful symbol time**, in $\mathrm{s}$. During it, subcarrier number $k$ carries one complex number $X[k]$, a point of a [QPSK or QAM constellation](digital-modulation.md). With $\mathrm{j}$ the imaginary unit, the complex envelope of the symbol is

$$
x(t) = \frac1N\sum_{k=0}^{N-1}X[k]\,e^{\mathrm{j}2\pi k\,\Delta f\,t} , \qquad 0\le t<T_u ,
$$

where $N$ is the number of subcarriers and $\Delta f$ their spacing in $\mathrm{Hz}$. To read number $l$, the receiver multiplies by $e^{-\mathrm{j}2\pi l\,\Delta f\,t}$ and integrates over $T_u$. The contribution of another subcarrier $k\ne l$ contains

$$
\int_0^{T_u}e^{\mathrm{j}2\pi(k-l)\Delta f\,t}\,\dd t = \frac{e^{\mathrm{j}2\pi(k-l)\Delta f\,T_u}-1}{\mathrm{j}2\pi(k-l)\Delta f} .
$$

This is zero for every pair $k\ne l$ if $\Delta f\,T_u$ is a nonzero integer. The closest spacing is therefore

$$
\Delta f = \frac{1}{T_u} .
$$

Each subcarrier then makes a whole number of turns more than its neighbour in the time $T_u$. Seen in frequency, a carrier cut to the length $T_u$ has a spectrum of the form $\sin(\pi u)/(\pi u)$, with $u=(f-k\Delta f)T_u$. The spectra overlap strongly, but at the centre of each one all the others are zero, as the upper panel of the figure shows.

![Top: spectra of five neighbouring subcarriers, one of them drawn thick. At each centre (dot) the other four are zero. Bottom: the same symbols arriving directly and by an echo. The hatched part is the cyclic prefix. Because the delay is shorter than the prefix, the receiver window contains symbol 1 alone on both paths.](../../../figures/signals-and-systems/communications/ofdm-subcarriers-and-cyclic-prefix.svg)

## A Fourier transform as modulator

Take $N$ samples per symbol, at the instants $t_n = nT_u/N$. The sampling rate is $f_s = N/T_u = N\Delta f$, and

$$
x[n] = \frac1N\sum_{k=0}^{N-1}X[k]\,e^{\mathrm{j}2\pi kn/N} .
$$

This is exactly the inverse [discrete Fourier transform](../digital-signal-processing/discrete-fourier-transform.md). The transmitter does not need $N$ oscillators. It computes one inverse transform per symbol, and the receiver recovers the $X[k]$ with a direct one. The [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) makes both cheap.

## The cyclic prefix

Now let the channel have echoes. In samples, its impulse response is $h[0],\dots,h[L]$, so the longest delay is $L$ samples. The received signal is the convolution of the transmitted one with $h$.

Before sending the $N$ samples, the transmitter copies the last $N_g$ of them and puts the copy in front. The sent block is $x[N-N_g],\dots,x[N-1],x[0],\dots,x[N-1]$. This copy is the **cyclic prefix**. The receiver discards the first $N_g$ samples of each block and keeps the next $N$. If $N_g\ge L$, every sample it keeps depends only on the present block:

$$
y[n] = \sum_{m=0}^{L}h[m]\,x[(n-m)\bmod N] , \qquad n=0,\dots,N-1 .
$$

For $n\ge m$ the index is simply $n-m$. For $n<m$ the echo reaches back into the prefix, where the sample stored is $x[N+n-m]$, just what "modulo $N$" says. The channel has become a **circular** convolution. Take the transform of both sides:

$$
Y[k] = \sum_{m=0}^{L}h[m]\sum_{n=0}^{N-1}x[(n-m)\bmod N]\,e^{-\mathrm{j}2\pi kn/N} .
$$

In the inner sum put $n = n'+m$. The exponential splits into $e^{-\mathrm{j}2\pi km/N}\,e^{-\mathrm{j}2\pi kn'/N}$, and summing over one full period of $n'$ gives $X[k]$. Hence

$$
Y[k] = H[k]\,X[k] , \qquad H[k] = \sum_{m=0}^{L}h[m]\,e^{-\mathrm{j}2\pi km/N} .
$$

However complicated the echoes are, each subcarrier sees one complex number $H[k]$, a change of amplitude and phase. The receiver estimates it from known pilot symbols and divides. This is called a **one-tap equaliser**.

## Worked example

A channel has echoes up to $3\unit{\mu s}$ late, and the sampling rate is $f_s = 20\unit{MHz}$. A single carrier with $50\unit{ns}$ symbols would have each symbol disturbed by about 60 earlier ones. Choose instead $N = 1024$, a prefix of $N_g = 72$ samples, and 840 subcarriers with 16-QAM. The others stay empty at the edges of the band.

- **Useful time and spacing:** $T_u = 1024/(20\times10^6) = 51.2\unit{\mu s}$, so $\Delta f = 19.53\unit{kHz}$.
- **Prefix:** $T_g = 72\times50\unit{ns} = 3.6\unit{\mu s}$, longer than the echoes. It covers path differences up to $1.08\unit{km}$.
- **Full symbol:** $T_u+T_g = 54.8\unit{\mu s}$. The fraction of useful time is $51.2/54.8 = 93.4\%$.
- **Occupied band:** $840\times19.53\unit{kHz} = 16.4\unit{MHz}$.
- **Bit rate:** $840\times4/(54.8\unit{\mu s}) = 61.3\unit{Mbit/s}$, before subtracting pilots and error-correcting codes.

Suppose there is one echo, of half the amplitude of the direct wave and $2\unit{\mu s}$ late, which is 40 samples. Then $H[k] = 1+0.5\,e^{-\mathrm{j}2\pi\cdot40k/1024}$. For $k=10$ this is $0.613-0.317\,\mathrm{j}$: amplitude $0.691$, phase $-27.3^\circ$. Over the band $|H|$ oscillates between $0.5$ and $1.5$, that is between $-6.0$ and $+3.5\unit{dB}$, once every $1/(2\unit{\mu s}) = 500\unit{kHz}$ or $25.6$ subcarriers. Subcarrier 13 is almost at a minimum.

Dividing by $H[k]$ restores the constellation there but also amplifies the noise. At $|H|=0.5$ the signal-to-noise ratio is a quarter of what the direct wave alone would give, and no equaliser of this kind can recover it. Practical systems therefore spread coded bits over many subcarriers, or put fewer bits on the weak ones.

## Checks and limits

**Dimensions.** $\Delta f\,T_u$ is a pure number, and the rate is bits divided by seconds. **No echoes.** If $h$ has the single term $h[0]=1$, then $H[k]=1$ for all $k$ and the prefix is useless. **One subcarrier.** For $N=1$ the transform does nothing and OFDM becomes ordinary single-carrier modulation.

Why not make $T_u$ enormous, so that the prefix costs nothing? Because a long symbol means closely spaced carriers, and these are sensitive to frequency errors. If the receiver oscillator is wrong by a fraction $\varepsilon$ of $\Delta f$, the zeros of the spectra are missed. A subcarrier keeps the power fraction $[\sin(\pi\varepsilon)/(\pi\varepsilon)]^2$, and the rest leaks into the others. For $\varepsilon = 0.05$, here $977\unit{Hz}$, the leaked fraction is $0.82\%$, or $-20.9\unit{dB}$. On a $2.4\unit{GHz}$ carrier that is an error of only $0.41$ parts per million. A [Doppler shift](../../mechanics/mechanical-waves/doppler-effect.md) acts in a similar way, and with several paths the shifts differ and cannot be corrected all at once.

The second weakness is the **peak-to-average power ratio**. Many independent carriers sometimes add in phase. With 1024 carriers of equal power the extreme peak is 1024 times the mean power, $30\unit{dB}$. That is extremely rare, but if the samples are treated as Gaussian and independent, a peak more than $10\unit{dB}$ above the mean occurs in about $4.5\%$ of the symbols. The amplifier must stay linear up to such peaks, which costs efficiency.

## Common mistakes

- **"The spectra do not overlap."** They do, and by a lot. They are separable because of the exact spacing and the exact integration time.
- **"The prefix is an empty pause."** Silence of the same length would stop one symbol from running into the next, but the convolution would no longer be circular. With the receiver described here the subcarriers would mix.
- **"OFDM removes fading."** It turns one difficult channel into many simple ones. Some of these can still be weak.
- **Echoes longer than the prefix.** They do not cause sudden failure. The part that exceeds it brings interference from the previous symbol and between subcarriers, which grows with the energy of the late echoes.
- **A channel that changes within a symbol.** The derivation assumed constant $h$ during one block.

## Connections

The page combines the constellations of [digital modulation](digital-modulation.md) with the circular convolution property of the [discrete Fourier transform](../digital-signal-processing/discrete-fourier-transform.md). A single carrier fights the same echoes with pulse shaping and long equalisers, the subject of [intersymbol interference](intersymbol-interference.md). The [bit error rate](bit-error-rate.md) of each subcarrier follows from its own signal-to-noise ratio. Several antennas can be added by treating every subcarrier as a narrowband signal, as in [antenna arrays and beamforming](antenna-arrays-and-beamforming.md).
