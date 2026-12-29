---
id: signals-and-systems/communications/noise-figure-and-link-budget
title: "Noise figure and link budget"
summary: "Adding up transmitted power, antenna gains, path loss and receiver noise to see whether a radio link works."
prerequisites: [electromagnetism/radiation/antennas, electromagnetism/electronics/electronic-noise]
tags: [communications, radio, noise-figure, link-budget, path-loss]
aliases: ["cifra di rumore", "bilancio di collegamento", "bilancio di tratta"]
references:
  - title: "Link budget"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Link_budget
    license: CC-BY-SA-4.0
    note: "Checked: received power as transmitted power plus gains minus losses in dB, free-space loss with constant 32.45 for MHz and km, link margin as the reserve above the minimum required power."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Will a radio link work? The question can be answered on paper before any equipment is bought. Follow the signal from the transmitter to the receiver like money through an account: antennas add, cables and distance subtract, and what is left at the end is the received power. Then do a second account for the noise, which sets the smallest signal that is still useful. The difference between the two, compared with what the modulation needs, is the reserve of the link. Since every stage multiplies the power by a factor, logarithms turn the whole calculation into a sum.

## Decibels and power levels

A power ratio $r$ is written as $10\log_{10}r$ in $\mathrm{dB}$. An absolute power $P$ is written relative to one milliwatt:

$$
P_\mathrm{dBm} = 10\log_{10}\frac{P}{1\unit{mW}} .
$$

So $0\unit{dBm}$ is $1\unit{mW}$ and $20\unit{dBm}$ is $100\unit{mW}$. Adding dB to dBm gives dBm. Adding two values in dBm is meaningless here: it would multiply two powers.

## The signal account

The [Friis equation](../../electromagnetism/radiation/antennas.md) gives the power $P_r$ received at distance $d$, in free space and in the far zone, by antennas that point at each other with matching polarization:

$$
P_r = P_t\,G_t\,G_r\left(\frac{\lambda}{4\pi d}\right)^2 .
$$

$P_t$ is the power fed to the transmitting antenna, $G_t$ and $G_r$ are the two gains and $\lambda = c/f$ is the wavelength at frequency $f$. Define the **free-space path loss** as $L_\text{fs} = (4\pi d/\lambda)^2$ and collect all other losses (cables, pointing, rain) in $L$. Taking $10\log_{10}$ of both sides,

$$
P_r = P_t + G_t + G_r - L_\text{fs} - L \qquad\text{(powers in dBm, the rest in dB)} .
$$

Expressing $f$ in $\mathrm{MHz}$ and $d$ in $\mathrm{km}$, the constant is $20\log_{10}(4\pi\cdot10^9/c)$, with $c$ in $\mathrm{m/s}$, which equals $32.45$:

$$
L_\text{fs} = 32.45 + 20\log_{10}f_\mathrm{MHz} + 20\log_{10}d_\mathrm{km} .
$$

Doubling the distance costs $6.0\unit{dB}$. The sum of $P_t$ and $G_t$, less the losses between transmitter and antenna, is called the **EIRP** (equivalent isotropic radiated power).

## The noise account

A resistance at absolute temperature $T$ delivers to a matched load the [thermal noise](../../electromagnetism/electronics/electronic-noise.md) power $k_BTB$ in a bandwidth $B$, with $k_B = 1.381\times10^{-23}\unit{J/K}$. At the reference temperature $T_0 = 290\unit{K}$ the density $k_BT_0$ is $-174\unit{dBm}$ in each hertz.

An amplifier of power gain $G$ adds noise of its own. The **noise factor** $F$ is the input signal-to-noise ratio divided by the output one, when the source noise is that of a matched resistance at $T_0$. The output noise is then

$$
N_\text{out} = F\,G\,k_BT_0B = G\,k_BT_0B + G\,k_B\,(F-1)T_0\,B .
$$

The first term is amplified source noise. The second is the amplifier's own. It is the same as if a noiseless amplifier had a source hotter by the **noise temperature** $T_e = (F-1)T_0$. In decibels, $\mathrm{NF} = 10\log_{10}F$ is the **noise figure**. A perfect amplifier has $F=1$, $\mathrm{NF}=0\unit{dB}$ and $T_e=0$.

**A lossy cable** at temperature $T_0$, with loss factor $L_c>1$, has $F = L_c$. If its input sees a matched source at $T_0$, everything is in equilibrium and the output noise is still $k_BT_0B$, while the signal has fallen by $L_c$. The signal-to-noise ratio falls by the same factor.

**Stages in cascade.** Refer all the added noise to the input of the chain. The first stage adds $(F_1-1)k_BT_0B$ there. The second adds $(F_2-1)k_BT_0B$ at its own input, which is $1/G_1$ times that at the input of the chain, and so on:

$$
F = F_1 + \frac{F_2-1}{G_1} + \frac{F_3-1}{G_1G_2} + \cdots
$$

This is the **Friis formula for noise**. All values are plain ratios, not decibels. If the first stage has high gain, it practically decides the noise of the whole receiver.

## Margin

If the antenna delivers noise at temperature $T_0$, the noise referred to the receiver input is

$$
N = -174\unit{dBm} + 10\log_{10}B_\mathrm{Hz} + \mathrm{NF} .
$$

The modulation and the tolerated [bit error rate](bit-error-rate.md) fix the required ratio $\mathrm{SNR}_\text{req}$. The **link margin** is

$$
M = P_r - N - \mathrm{SNR}_\text{req} .
$$

A margin of zero means that the link just works on a perfect day. A real design keeps a reserve for fading, rain and ageing.

## Worked example

A point-to-point link at $5.8\unit{GHz}$ covers $d = 10\unit{km}$ with a clear path. The transmitter gives $20\unit{dBm}$, its cable loses $1\unit{dB}$ and each antenna has a gain of $16\unit{dBi}$. The symbol rate is $8\unit{MBd}$. With a [matched filter](../digital-signal-processing/matched-filter.md) the noise bandwidth equals the symbol rate, $B = 8\unit{MHz}$, and the signal-to-noise ratio is the energy per symbol over the noise density.

**Signal.** $L_\text{fs} = 32.45 + 20\log_{10}5800 + 20\log_{10}10 = 127.7\unit{dB}$. Then

$$
P_r = 20 - 1 + 16 - 127.7 + 16 = -76.7\unit{dBm} ,
$$

or $21\unit{pW}$.

**Receiver.** At the antenna sits a low-noise amplifier ($G = 20\unit{dB}$, $\mathrm{NF} = 1\unit{dB}$), then a cable that loses $1\unit{dB}$, then the rest of the receiver ($\mathrm{NF} = 10\unit{dB}$). As ratios, $F_1 = 1.259$, $G_1 = 100$, $F_2 = 1.259$, $G_2 = 0.794$ and $F_3 = 10$:

$$
F = 1.259 + \frac{0.259}{100} + \frac{9}{79.4} = 1.375 , \qquad \mathrm{NF} = 1.4\unit{dB} .
$$

**Noise.** $N = -174.0 + 69.0 + 1.4 = -103.6\unit{dBm}$. The ratio is $-76.7+103.6 = 26.8\unit{dB}$, computed from unrounded values.

**Margin.** For a bit error probability of $10^{-6}$, the required $E_b/N_0$ is on the bit error rate page. Per symbol it is larger by $10\log_{10}$ of the bits per symbol.

| Constellation | Bit rate (Mbit/s) | required SNR | margin |
|---|---|---|---|
| QPSK | 16 | $13.5\unit{dB}$ | $13.3\unit{dB}$ |
| 16-QAM | 32 | $20.4\unit{dB}$ | $6.4\unit{dB}$ |
| 64-QAM | 48 | $26.6\unit{dB}$ | $0.3\unit{dB}$ |

QPSK leaves a comfortable reserve. 64-QAM works on paper, but almost any disturbance would break it.

![Left: power level after each stage of the worked example, with the noise referred to the receiver input as a dashed line. The path takes away far more than the antennas give. Right: the levels at the receiver on a larger scale. Each bar rises from the noise by the ratio that the constellation requires, and the arrows are the margins. For 64-QAM only 0.3 dB is left.](../../../figures/signals-and-systems/communications/link-budget-levels.svg)

**Where to put the amplifier.** Exchange the first two stages, so that the cable comes before the amplifier. Then $F = 1.259 + 0.259/0.794 + 9/79.4 = 1.698$, or $2.3\unit{dB}$. The same parts now give $0.9\unit{dB}$ less margin, and 64-QAM falls below its requirement. This is why low-noise amplifiers are often mounted at the antenna.

## Antennas that look at a cold sky

The reference $290\unit{K}$ suits a link along the ground, where the antenna sees warm earth. A dish pointed at the sky may collect much less noise. In that case the figure in decibels is misleading, and one adds temperatures: the system noise is $k_B(T_a+T_e)B$, where $T_a$ is the antenna noise temperature.

The two receivers above have $T_e = 109\unit{K}$ and $202\unit{K}$. With $T_a = 290\unit{K}$ they differ by $0.9\unit{dB}$. With $T_a = 30\unit{K}$ the totals are $139$ and $232\unit{K}$, and the difference grows to $2.2\unit{dB}$. A quiet receiver is worth more when the sky is quiet.

## Common mistakes and limits

- **"Free space absorbs the wave."** The loss is only spreading over a larger sphere. The dependence on $\lambda$ comes from the effective area $G_r\lambda^2/4\pi$ of a receiving antenna of fixed gain.
- **"Higher frequencies always travel worse."** For antennas of fixed *gain* the loss grows with $f^2$. For two dishes of fixed *size*, each gain also grows with $f^2$, and the received power increases with frequency.
- **Putting decibels in the cascade formula.** Convert to ratios first.
- **Counting a loss twice.** Referred to the antenna terminals, a receiver cable is either in $F$ or in $L$, not in both.
- **Trusting free space near obstacles.** Buildings, ground reflections and rain add losses, and the reflected waves cause fading. The Friis equation also fails close to the antennas.
- **Ignoring interference.** Other transmitters can exceed the thermal noise. More power then helps only if they do not raise theirs.

**Check.** All arguments of the logarithms are ratios: $d/\lambda$, $B/1\unit{Hz}$, $P/1\unit{mW}$. **Limit:** for $G_1\to\infty$ the cascade gives $F\to F_1$.

## Connections

The result feeds the choice of constellation in [digital modulation](digital-modulation.md). An [antenna array](antenna-arrays-and-beamforming.md) improves the account by raising the gain. In [radar](radar.md) the wave spreads twice, on the way out and on the way back, so the received power falls as $1/d^4$. [Satellite navigation](satellite-navigation.md) works with a signal below the noise in its own bandwidth and recovers it by correlation.
