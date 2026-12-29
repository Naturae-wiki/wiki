---
id: signals-and-systems/communications/digital-modulation
title: "Digital modulation"
summary: "Phase-shift keying and quadrature amplitude modulation as points in a constellation, symbol rate and spectral efficiency."
prerequisites: [signals-and-systems/communications/amplitude-modulation, signals-and-systems/communications/intersymbol-interference]
tags: [communications, modulation, constellation, qam, psk]
aliases: ["modulazione digitale", "modulazione numerica"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quadrature amplitude modulation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quadrature_amplitude_modulation
    license: CC-BY-SA-4.0
    note: "Checked: I/Q signal and coherent demodulation, square constellations, denser ones need more SNR at equal mean energy, QAM spaced wider than PSK. Distance and bandwidth formulas are not in it."
---

A radio link carries a continuous wave, but the data are bits. Digital modulation connects the two. The transmitter takes the bits in small groups and sends, for each group, one waveform chosen from a finite set. The receiver does not have to reproduce the wave accurately. It has to decide which member of the set was sent. A sinusoid of fixed frequency has two properties that can be chosen freely, its amplitude and its phase. A pair of numbers is a point in a plane, so the whole set of waveforms can be drawn as a pattern of points, called a **constellation**. Much of the design of a digital link can be read from this picture.

## Two carriers in one band

The basis is an extension of [amplitude modulation](amplitude-modulation.md). Two carriers of the same frequency $f_c$, a quarter of a period apart, are modulated independently:

$$
s(t) = \sqrt2\left[I(t)\cos(2\pi f_ct) - Q(t)\sin(2\pi f_ct)\right] .
$$

$I$ is the **in-phase** and $Q$ the **quadrature** component. With $\mathrm{j}$ the imaginary unit, the same signal is $s(t) = \sqrt2\,\mathrm{Re}\left[(I+\mathrm{j}Q)\,e^{\mathrm{j}2\pi f_ct}\right]$. The complex number $I+\mathrm{j}Q$ therefore holds the amplitude and phase of the wave: its modulus sets the amplitude and its argument the phase.

The two parts occupy the same band but can be separated. Multiply $s(t)$ by $\sqrt2\cos(2\pi f_ct)$ and use the double-angle formulas:

$$
\sqrt2\,s(t)\cos(2\pi f_ct) = I(t) + I(t)\cos(4\pi f_ct) - Q(t)\sin(4\pi f_ct) .
$$

A low-pass filter removes the terms around $2f_c$ and leaves $I(t)$ alone. Multiplying by $-\sqrt2\sin(2\pi f_ct)$ gives $Q(t)$ in the same way. This needs $f_c$ larger than the bandwidth of $I$ and $Q$, and a local oscillator in phase with the carrier.

## Symbols and constellations

Every **symbol period** $T_s$, in $\mathrm{s}$, the transmitter chooses one of $M$ points $(I_k, Q_k)$ and multiplies a pulse $p(t)$ by it:

$$
I(t) = \sum_k I_k\,p(t-kT_s) , \qquad Q(t) = \sum_k Q_k\,p(t-kT_s) .
$$

The pulse is chosen so that, after the receiving filter, the samples at the symbol instants do not disturb each other. This is the subject of [intersymbol interference](intersymbol-interference.md). We give $p$ unit energy, $\int p^2\,\dd t = 1$. Then the energy of one symbol is $I_k^2+Q_k^2$, the squared distance of the point from the origin. If all points are equally likely, the mean symbol energy is

$$
E_s = \frac1M\sum_{m=1}^{M}\left(I_m^2+Q_m^2\right) .
$$

- **Phase-shift keying (M-PSK)** places the points at equal angles on a circle of radius $\sqrt{E_s}$. Two points give BPSK, four give QPSK.
- **Quadrature amplitude modulation (M-QAM)** in its square form places them on a square grid. Both amplitude and phase vary.

With $M$ a power of two, each symbol carries $\log_2M$ bits. The labels usually follow a **Gray code**: horizontal and vertical neighbours on the grid, or adjacent points on the circle, differ in one bit. The most likely error, a confusion with a nearest neighbour, then costs a single bit.

![Constellations with the same mean symbol energy. The dashed circle has radius equal to the square root of that energy, and the thick segment is the smallest distance d, given in each title in the same unit. QPSK (left, with Gray labels) has d = 1.41. The 16 points of 16-PSK (centre) are crowded on the circle, with d = 0.39. The 16 points of 16-QAM (right, with Gray labels) fill the plane, with d = 0.63.](../../../figures/signals-and-systems/communications/constellations-at-equal-energy.svg)

## Distance against noise

At the receiver a [matched filter](../digital-signal-processing/matched-filter.md) gives one sample of $I$ and one of $Q$ per symbol. Noise moves the received point away from the transmitted one. If the noise is white and Gaussian and the points are equally likely, the best decision is the nearest point. What matters is then the smallest distance $d$ between points, compared with the noise.

**PSK.** Two neighbours on a circle of radius $\sqrt{E_s}$ are separated by an angle $2\pi/M$, so the chord is

$$
d_\text{PSK} = 2\sqrt{E_s}\,\sin\frac{\pi}{M} .
$$

**Square QAM.** Let $L=\sqrt M$ be the number of levels per axis, with values $\pm\tfrac d2, \pm\tfrac{3d}2,\dots,\pm\tfrac{(L-1)d}2$. The sum of the first $L/2$ odd squares is $L(L^2-1)/6$. The mean square on one axis is therefore

$$
\frac{2}{L}\cdot\frac{d^2}{4}\cdot\frac{L(L^2-1)}{6} = \frac{d^2(L^2-1)}{12} .
$$

The two axes contribute equally, so

$$
E_s = \frac{(M-1)\,d^2}{6} , \qquad d_\text{QAM} = \sqrt{\frac{6E_s}{M-1}} .
$$

For $M=4$ both formulas give $d=\sqrt{2E_s}$, as they must: 4-QAM and QPSK are the same constellation, apart from a rotation. For $M=16$ QAM has the larger distance, $0.632\sqrt{E_s}$ against $0.390\sqrt{E_s}$, an advantage of $4.2\unit{dB}$ at the same mean energy.

## Symbol rate and spectral efficiency

The **symbol rate** is $R_s = 1/T_s$, in symbols per second or baud ($\mathrm{Bd}$). The bit rate is

$$
R_b = R_s\log_2M .
$$

The bandwidth depends on the pulse and on $R_s$, not on $M$. With the common raised-cosine shaping and roll-off factor $\alpha$, between 0 and 1, the baseband signals reach $(1+\alpha)R_s/2$. Moving them to the carrier produces two sidebands, so the occupied band is $B = (1+\alpha)R_s$. The **spectral efficiency** is

$$
\eta = \frac{R_b}{B} = \frac{\log_2M}{1+\alpha} ,
$$

in $\mathrm{bit/s/Hz}$. More points give more bits in the same band, but the points are closer together at the same energy. This is the central compromise of digital modulation.

## Worked example

A radio channel is $B = 10\unit{MHz}$ wide and the roll-off is $\alpha = 0.25$. The symbol rate is $R_s = 10/1.25 = 8\unit{MBd}$, so a symbol lasts $125\unit{ns}$.

| Constellation | Bits per symbol | Bit rate (Mbit/s) | $\eta$ (bit/s/Hz) | $d/\sqrt{E_s}$ |
|---|---|---|---|---|
| QPSK | 2 | 16 | 1.6 | 1.414 |
| 16-QAM | 4 | 32 | 3.2 | 0.632 |
| 64-QAM | 6 | 48 | 4.8 | 0.309 |

Going from QPSK to 16-QAM doubles the bit rate. To keep the same distance $d$ in the same noise, the symbol energy must grow by a factor $(16-1)/(4-1) = 5$, or $7.0\unit{dB}$. The symbol rate has not changed, so the mean transmitted power also grows five times. From QPSK to 64-QAM the rate is three times higher and the power is $63/3 = 21$ times higher, or $13.2\unit{dB}$.

Per bit the comparison is milder. The energy per bit is $E_b = E_s/\log_2M$, so 16-QAM needs $5/2 = 2.5$ times the $E_b$ of QPSK, or $4.0\unit{dB}$. An adaptive link uses this table in reverse: it selects a dense constellation when the signal is strong and falls back to QPSK when it fades.

## Common mistakes and limits

- **Confusing baud and bits per second.** They are equal only when each symbol carries one bit, as in BPSK.
- **"A denser constellation needs more bandwidth."** At a fixed symbol rate and pulse shape it does not. It needs a better signal-to-noise ratio.
- **Comparing at the wrong energy.** State whether two modulations are compared at the same $E_s$, the same $E_b$ or the same peak power. The answer can change. In 16-QAM the corner points have $1.8$ times the mean energy, while all PSK points have the same. This matters for amplifiers that distort at high amplitude.
- **Assuming that PSK has a constant envelope.** Its points lie on a circle, but with band-limited pulses the wave passes between them and its amplitude varies.
- **Forgetting the phase reference.** A phase error in the local oscillator rotates the whole constellation. A corner point of 16-QAM crosses a decision boundary after a rotation of $16.9^\circ$, even without noise. For QPSK the limit is $45^\circ$. Receivers therefore estimate the carrier phase, often from known pilot symbols.

The same dimensional check applies to all the formulas: with unit-energy pulses, $I_k$ and $Q_k$ are square roots of an energy, and so is $d$.

## Connections

The distance $d$ and the noise density determine the [bit error rate](bit-error-rate.md). A [link budget](noise-figure-and-link-budget.md) tells how much signal is available, and so which constellation is possible. In [orthogonal frequency-division multiplexing](orthogonal-frequency-division-multiplexing.md) each of many slow carriers has its own constellation. [Optical fibre links](optical-fibre-communications.md) with coherent receivers use the same QPSK and QAM patterns on light.
