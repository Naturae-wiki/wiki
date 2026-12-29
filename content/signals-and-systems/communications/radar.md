---
id: signals-and-systems/communications/radar
title: "Radar"
summary: "The radar equation, range from pulse delay, velocity from the Doppler shift, and pulse compression with chirps."
prerequisites: [signals-and-systems/communications/noise-figure-and-link-budget, signals-and-systems/digital-signal-processing/matched-filter, mechanics/mechanical-waves/doppler-effect]
tags: [radar, doppler, pulse-compression, chirp, range-resolution]
aliases: ["radar", "equazione del radar", "compressione dell'impulso"]
references:
  - title: "Radar"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Radar
    license: CC-BY-SA-4.0
    note: "Checked: fourth-power law, range as half the delay times c, range and Doppler ambiguities (2 kHz at 1 GHz gives 150 m/s), radial velocity only, chirp compression."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shout towards a cliff and count the seconds until the echo returns: the delay tells you how far the cliff is. Radar does the same with radio waves. It sends a short burst, listens, and reads three things from the echo. The delay gives the distance, a change of frequency gives the speed towards or away from the radar, and the direction of the antenna beam gives the angle. The difficulty is that the wave spreads out twice, once on the way to the target and once on the way back, so the echo is extremely weak. Much of radar design is the search for enough energy without losing precision in distance.

## The radar equation

A transmitter of peak power $P_t$, in $\mathrm W$, feeds an [antenna](../../electromagnetism/radiation/antennas.md) of gain $G$ pointed at a target at distance $R$, in $\mathrm m$. Follow the power step by step.

1. The flux at the target is $S_1 = P_tG/(4\pi R^2)$, in $\mathrm{W/m^2}$.
2. The target scatters part of it. Its **radar cross-section** $\sigma$, in $\mathrm{m^2}$, is defined so that the flux returning to the radar equals that of an isotropic source of power $\sigma S_1$. Hence $S_2 = \sigma S_1/(4\pi R^2)$.
3. The same antenna collects the power $S_2A$, with effective area $A = G\lambda^2/(4\pi)$, where $\lambda$ is the wavelength.

Multiplying,

$$
P_r = \frac{P_tG^2\lambda^2\sigma}{(4\pi)^3R^4} .
$$

This holds in free space, in the far zone and without losses. The received power falls as $R^{-4}$, unlike the $R^{-2}$ of a one-way link. To double the range one needs $16$ times the power.

**Against noise.** The receiver noise has the one-sided density $N_0 = k_BT_\text{sys}$, with $k_B$ the Boltzmann constant and $T_\text{sys}$ the system noise temperature of the [link budget](noise-figure-and-link-budget.md). A [matched filter](../digital-signal-processing/matched-filter.md) collects the energy $E = P_r\tau$ of an echo of duration $\tau$. Its ratio of peak signal power to mean noise power is $2E/N_0$. Radar engineers normally average the signal power over a carrier cycle at the peak, which halves the number:

$$
\mathrm{SNR} = \frac{E}{N_0} = \frac{P_t\tau\,G^2\lambda^2\sigma}{(4\pi)^3R^4\,k_BT_\text{sys}} .
$$

The transmitted **energy** $P_t\tau$ counts, not the peak power alone.

## Range from delay

The wave covers the distance $R$ twice at the speed of light $c$. An echo that arrives a time $t_d$ after transmission comes from

$$
R = \frac{c\,t_d}{2} .
$$

With $c\approx3.00\times10^8\unit{m/s}$, one microsecond of delay corresponds to $150\unit m$.

Pulses are repeated at the **pulse repetition frequency** $f_p$, in $\mathrm{Hz}$. An echo that returns after the next pulse has left is easily assigned to the wrong pulse. The largest unambiguous range is $R_u = c/(2f_p)$.

Two targets are separate only if their echoes after the filter do not merge. For a plain pulse of duration $\tau$ this requires a delay difference of about $\tau$, so the **range resolution** is $\Delta R\approx c\tau/2$. Here is the conflict: a long pulse carries more energy but blurs the distance.

## Velocity from the Doppler shift

The phase of the echo relative to the transmitted carrier is $\varphi = -2\pi\cdot2R/\lambda$, because the path is $2R$. If the target approaches with radial speed $v$, then $\dot R=-v$ and the phase grows at the rate $\dot\varphi = 4\pi v/\lambda$. The frequency shift is $\dot\varphi/2\pi$:

$$
f_D = \frac{2v}{\lambda} .
$$

It is twice the one-way [Doppler shift](../../mechanics/mechanical-waves/doppler-effect.md), and it is positive for an approaching target. This is valid for $v\ll c$. Motion at right angles to the beam gives no shift.

The shift is usually far too small to be seen within one pulse. The radar measures the phase of the echo from pulse to pulse, which means that it samples the Doppler oscillation at the rate $f_p$. By the sampling theorem the result is unambiguous only for $|f_D|<f_p/2$, or $|v|<v_u = \lambda f_p/4$. Multiplying the two limits,

$$
R_u\,v_u = \frac{c\lambda}{8} .
$$

A higher repetition rate improves one and worsens the other. Observing for a time $T_\text{obs}$ separates frequencies about $1/T_\text{obs}$ apart, so the velocity resolution is $\Delta v\approx\lambda/(2T_\text{obs})$.

## Pulse compression

A **chirp** is a long pulse whose frequency moves steadily across a band $B$, in $\mathrm{Hz}$. With $\mathrm{j}$ the imaginary unit, its complex envelope is

$$
s(t) = e^{\mathrm{j}\pi\alpha t^2} , \qquad |t|\le\frac{\tau}{2} , \qquad \alpha = \frac{B}{\tau} .
$$

The instantaneous frequency is $\alpha t$, from $-B/2$ to $B/2$. The matched filter computes the correlation of the echo with the pulse. For a shift $0\le t\le\tau$ the two overlap for $t-\tau/2\le x\le\tau/2$:

$$
y(t) = \int s(x)\,s^*(x-t)\,\dd x = e^{-\mathrm{j}\pi\alpha t^2}\int_{t-\tau/2}^{\tau/2}e^{\mathrm{j}2\pi\alpha tx}\,\dd x ,
$$

because $x^2-(x-t)^2 = 2xt-t^2$. The interval has centre $t/2$ and length $\tau-t$. The integral is therefore $e^{\mathrm{j}\pi\alpha t^2}\sin[\pi\alpha t(\tau-t)]/(\pi\alpha t)$, and the phase factors cancel. Including negative $t$ by symmetry,

$$
y(t) = \frac{\sin[\pi\alpha t\,(\tau-|t|)]}{\pi\alpha t} .
$$

At $t=0$ the output is $\tau$. For $B\tau\gg1$ the first zeros are near $t=\pm1/B$. The long pulse has become a peak of width about $1/B$, narrower by the factor $B\tau$, called the **compression ratio**. The range resolution is now

$$
\Delta R \approx \frac{c}{2B} ,
$$

independent of the length of the pulse. Energy and resolution have been separated.

![Top: real part of a chirp lasting 20 microseconds with a band of 2 MHz. Middle: echoes from two equal targets 300 m apart overlap for most of their length. Bottom: matched filter output, with the two echoes assumed in phase. The chirp (solid) shows two narrow peaks. A plain pulse of the same length (dashed, half scale) gives one broad hump.](../../../figures/signals-and-systems/communications/radar-chirp-compression.svg)

## Worked example

A radar works at $3.0\unit{GHz}$ ($\lambda = 0.10\unit m$) with $P_t = 20\unit{kW}$, $G = 35\unit{dBi} = 3162$, $\tau = 20\unit{\mu s}$, $B = 2.0\unit{MHz}$, $f_p = 1.0\unit{kHz}$ and $T_\text{sys} = 728\unit K$. The target has $\sigma = 1.0\unit{m^2}$ and is at $50\unit{km}$.

- **Delay:** $2R/c = 333\unit{\mu s}$.
- **Echo:** $S_1 = 2.0\unit{mW/m^2}$ and $S_2 = 6.4\times10^{-14}\unit{W/m^2}$. With $A = 2.52\unit{m^2}$, $P_r = 1.6\times10^{-13}\unit W$, or $-97.9\unit{dBm}$.
- **Noise:** $N_0 = 1.01\times10^{-20}\unit{W/Hz}$. In a band of $2\unit{MHz}$ this is $2.0\times10^{-14}\unit W$, so before compression the ratio is $8.0$, or $9.0\unit{dB}$.
- **After the matched filter:** $E = 3.2\times10^{-18}\unit J$ and $\mathrm{SNR} = 321$, or $25.1\unit{dB}$. The gain of $16.0\unit{dB}$ is the compression ratio $B\tau = 40$.
- **Range for 13 dB:** $50\unit{km}\times(321/20)^{1/4} = 100\unit{km}$ with a single pulse.
- **Resolution:** $75\unit m$ with the chirp. A plain $20\unit{\mu s}$ pulse would give $3.0\unit{km}$.
- **Ambiguities:** $R_u = 150\unit{km}$ and $v_u = 25\unit{m/s}$.

If the target approaches at $60\unit{m/s}$, $f_D = 1200\unit{Hz}$. Sampled at $1\unit{kHz}$ this looks like $200\unit{Hz}$, or $10\unit{m/s}$. Changing $f_p$ between bursts resolves the doubt, since the true speed must agree with both readings.

## Common mistakes and limits

- **Forgetting the factor of two** in the delay or in the Doppler shift. Both come from the double path.
- **Taking $\sigma$ as the area of the object.** It depends on shape, material, wavelength and angle, and can be much larger or smaller than the visible area.
- **"Compression increases the energy."** It gathers the same energy into a shorter peak. The SNR is that of any pulse with equal energy in the same noise.
- **Ignoring side lobes.** The first ones of the compressed chirp are about $13\unit{dB}$ below the peak and can hide a weak target beside a strong one. Weighting the filter lowers them, at the price of a wider peak and a small loss.
- **Range and Doppler are coupled.** A shift $f_D$ moves the peak of a rising chirp earlier by $f_D\tau/B$. For the target above that is $12\unit{ns}$, or $1.8\unit m$.
- **Clutter.** Echoes from ground, sea and rain may exceed the noise. More power then does not help, because the clutter grows too.

**Dimensions.** $P_t\lambda^2\sigma/R^4$ is a power, and $c/B$ is a length.

## Connections

The equation is a [link budget](noise-figure-and-link-budget.md) travelled twice, and detection rests on the [matched filter](../digital-signal-processing/matched-filter.md). [Antenna arrays](antenna-arrays-and-beamforming.md) steer the beam without motors. [Satellite navigation](satellite-navigation.md) also measures delays with coded signals, but on a one-way path, so it needs clocks. [Ultrasound imaging](../../medical-physics/medical-physics/ultrasound-imaging.md) uses the same delay and Doppler relations with sound.
