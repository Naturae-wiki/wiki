---
id: signals-and-systems/communications/optical-fibre-communications
title: "Optical fibre communications"
summary: "Attenuation, dispersion, amplifiers and wavelength multiplexing, and how they set the reach and capacity of a fibre link."
prerequisites: [optics/fibers-and-photonics/dielectric-waveguides, signals-and-systems/communications/digital-modulation]
tags: [communications, optical-fibre, dispersion, optical-amplifier, wdm]
aliases: ["comunicazioni in fibra ottica", "comunicazioni ottiche", "trasmissione su fibra ottica"]
references:
  - title: "Fiber-optic communication"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fiber-optic_communication
    license: CC-BY-SA-4.0
    note: "Checked: loss about 0.2 dB/km at 1.55 um, C band 1530-1565 nm, chromatic dispersion as the main limit of single-mode fibre, erbium amplifiers, WDM."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A glass fibre as thin as a hair can carry light for tens of kilometres and still deliver enough of it to read the message. Three things happen on the way. The light becomes weaker, the pulses become longer, and every amplifier that restores the power adds some noise. The first two decide how far a simple link can go. The third decides how far an amplified one can go, and with which [constellation](digital-modulation.md). Since light of different wavelengths travels in the same glass almost independently, many such links can share one fibre. This page puts numbers on each effect. How the fibre guides the light is explained in [dielectric waveguides and optical fibres](../../optics/fibers-and-photonics/dielectric-waveguides.md).

We consider single-mode fibre near the wavelength $\lambda = 1550\unit{nm}$, where silica fibre has its lowest loss. The optical frequency is $\nu = c/\lambda = 193.4\unit{THz}$, with $c$ the speed of light.

## Loss and the power budget

The power falls exponentially with length, so in decibels the loss is proportional to the length $L$: it is $\alpha L$, with $\alpha \approx 0.20\unit{dB/km}$. Powers are given in $\mathrm{dBm}$, that is $10\log_{10}$ of the power divided by $1\unit{mW}$. If the transmitter launches $P_t$, the receiver needs at least $P_r$ and we keep a margin $M$ (in $\mathrm{dB}$) for splices and ageing, the longest link is

$$
L_\alpha = \frac{P_t - P_r - M}{\alpha} .
$$

The required power $P_r$ is not a constant. As a simple model, let the receiver need a fixed energy per symbol, so that $P_r$ in watts grows in proportion to the symbol rate $R_s$. Ten times the rate costs $10\unit{dB}$, which is $50\unit{km}$ of fibre. The reach falls only slowly with the rate.

## Dispersion

A signal of symbol rate $R_s$ occupies a band of about $\Delta\nu \approx R_s$. From $\lambda = c/\nu$, a small change of frequency corresponds to a change of wavelength of size

$$
\Delta\lambda = \frac{\lambda^2}{c}\,\Delta\nu \approx \frac{\lambda^2R_s}{c} .
$$

Different wavelengths travel at different speeds. The **dispersion parameter** $D$ is the spread in arrival time per unit length and per unit of wavelength, about $17\unit{ps/(nm\,km)}$ in standard fibre at $1550\unit{nm}$. After a length $L$ the spread is $\Delta t = |D|L\,\Delta\lambda$. When it is as long as the symbol period $T_s = 1/R_s$, neighbouring symbols overlap strongly, which is [intersymbol interference](intersymbol-interference.md). Setting $\Delta t = 1/R_s$ gives

$$
\frac{|D|L\lambda^2R_s}{c} = \frac1{R_s}
\qquad\Longrightarrow\qquad
L_D = \frac{c}{|D|\,\lambda^2R_s^2} .
$$

The square is the important part. A faster signal has a wider band, so it spreads more, and it also has shorter symbols, so it tolerates less. Ten times the rate means a hundred times less reach. The criterion is an estimate: the exact limit depends on the pulse shape and on the receiver.

![Left: reach of a link without amplifiers against symbol rate, both axes logarithmic, for a launched power of 0 dBm and a receiver that needs −28 dBm at 10 GBd. The loss limit (solid) falls slowly, the dispersion limit (dashed) falls as the square of the rate. Right: signal-to-noise ratio of a 32 GBd channel against length, with an amplifier after every 80 km. The dashed lines are the ratios in dB that three constellations need for a bit error rate of 0.001.](../../../figures/signals-and-systems/communications/fibre-reach-loss-dispersion-noise.svg)

Dispersion is predictable, so it can be undone. For a linear fibre it multiplies each component of the field, at an offset $f$ from the carrier, by a phase factor $\exp(\mathrm{j}\pi DL\lambda^2f^2/c)$, where $\mathrm{j}$ is the imaginary unit. The amplitude does not change. A length of special fibre with $D$ of the opposite sign cancels this phase. A **coherent receiver**, which mixes the light with a local laser and so measures both amplitude and phase, can cancel it by a digital filter instead. A simple photodiode measures only the power, loses the phase, and cannot be corrected so easily.

## Amplifiers and noise

An **erbium-doped fibre amplifier** (EDFA) is a piece of fibre containing erbium ions, kept in an excited state by a pump laser. Passing light is amplified by [stimulated emission](../../optics/lasers/stimulated-emission.md), without conversion to electricity. The excited ions also emit spontaneously, and this light is amplified too. For a power gain $G$, the noise it adds in a band $B$, counting both polarisations, is

$$
P_\text{ASE} = 2n_\text{sp}\,h\nu\,(G-1)B \approx F\,G\,h\nu B \qquad (G \gg 1) ,
$$

where $h$ is Planck's constant and $n_\text{sp} \ge 1$ describes how completely the ions are excited. $F \approx 2n_\text{sp}$ is the noise factor, at least $2$ (or $3\unit{dB}$) at high gain, and often about $5\unit{dB}$ in decibels.

Now take $N$ equal spans, each followed by an amplifier whose gain exactly restores the span loss. The noise of each amplifier then passes through later spans and amplifiers with a net gain of $1$, so it arrives unchanged, and the $N$ contributions add. With $P$ the launched power of the channel, summed over both polarisations like the noise, and $B = R_s$, the signal-to-noise ratio is

$$
\mathrm{SNR} = \frac{P}{N\,F\,G\,h\nu R_s} .
$$

It falls as $1/N$, much more gently than the exponential loss of an unamplified fibre. For a fixed total length, short spans are better: halving the span doubles $N$ but reduces $G$ to its square root. The price is the number of amplifiers.

## Worked example

**A simple link at $10\unit{GBd}$.** Launch $0\unit{dBm}$, require $-28\unit{dBm}$ and keep $3\unit{dB}$. Then $L_\alpha = 25/0.20 = 125\unit{km}$. The signal is $\Delta\lambda = 0.080\unit{nm}$ wide and spreads by $17 \times 0.080 = 1.36\unit{ps}$ per kilometre. It fills the $100\unit{ps}$ symbol after $L_D = 73\unit{km}$, so dispersion is the limit. At $1\unit{GBd}$ the values are $175\unit{km}$ and $7300\unit{km}$, and loss is the limit. The two are equal near $7.5\unit{GBd}$.

**An amplified link of $1200\unit{km}$.** Take $15$ spans of $80\unit{km}$, a channel of $32\unit{GBd}$, $P = 1.0\unit{mW}$ and a noise figure of $5\unit{dB}$, so $F = 3.16$. The span loss is $16\unit{dB}$, so $G = 39.8$. With $h\nu = 1.28\times10^{-19}\unit{J}$, one amplifier adds

$$
3.16 \times 39.8 \times 1.28\times10^{-19} \times 32\times10^9 = 5.2\times10^{-7}\unit{W} .
$$

Fifteen of them add $7.7\unit{\mu W}$, and the ratio is $1.0\unit{mW}/7.7\unit{\mu W} = 129$, or $21.1\unit{dB}$. In ideal conditions a [bit error rate](bit-error-rate.md) of $10^{-3}$, low enough for an error-correcting code to clean up, needs $9.8\unit{dB}$ for QPSK, $16.5\unit{dB}$ for 16-QAM and $22.5\unit{dB}$ for 64-QAM. So 16-QAM works with $4.6\unit{dB}$ to spare and 64-QAM does not. With $10$ spans of $120\unit{km}$ the ratio would be only $14.9\unit{dB}$, too little for 16-QAM.

The accumulated dispersion spreads the signal over $5.2\unit{ns}$, or $167$ symbols. The digital filter of the receiver must be at least that long.

## Many wavelengths, one fibre

In **wavelength-division multiplexing** (WDM) each channel has its own laser wavelength, and passive filters combine and separate them. One amplifier serves all channels in its band. The C band, from $1530$ to $1565\unit{nm}$, is $c/\lambda_1 - c/\lambda_2 = 4.38\unit{THz}$ wide, enough for $87$ channels spaced by $50\unit{GHz}$.

A coherent receiver can also use the two polarisations of the light as separate channels. At $32\unit{GBd}$ with 16-QAM each wavelength then carries $2 \times 4 \times 32 = 256\unit{Gbit/s}$, and the fibre carries $87 \times 256\unit{Gbit/s} = 22\unit{Tbit/s}$. This is the gross rate. The error-correcting code takes a part of it.

## Checks, mistakes and limits

- **Dimensions.** $D$ is a time divided by an area, so $D\lambda^2$ is a time. Then $c/(D\lambda^2R_s^2)$ is a speed times a time, a length.
- **Limiting case.** For $D \to 0$ the dispersion limit goes to infinity. This happens near $1310\unit{nm}$ in standard fibre, but the loss there is higher.
- **Mixing decibels and watts.** Losses in $\mathrm{dB}$ add. Noise powers must be added in watts.
- **"An amplifier restores the signal."** It restores the power. Noise and dispersion remain and accumulate. Only a regenerator, which detects the symbols and sends them again, starts afresh.
- **"More power always helps."** The refractive index of glass depends slightly on the intensity. At high power this distorts the channel and couples it to its neighbours. The formula for SNR ignores this, so there is a best launch power, and real reaches are shorter than the right panel suggests.
- **Forgetting the source.** If the laser spectrum is wider than the modulation, its own width must be used for $\Delta\lambda$, and the reach is shorter.

The calculation of the SNR is a [link budget](noise-figure-and-link-budget.md) like that of a radio link, with quantum noise of the amplifier in place of thermal noise. The largest error-free rate that a given SNR allows is the [channel capacity](../../information-theory/channel-coding/channel-capacity.md). Why glass is dispersive is explained in [optical dispersion](../../optics/optics-of-media/optical-dispersion.md).
