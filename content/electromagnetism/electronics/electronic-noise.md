---
id: electromagnetism/electronics/electronic-noise
title: Electronic noise
summary: 'Random fluctuations in circuits: thermal, shot and flicker noise, and signal-to-noise ratio.'
prerequisites:
- electromagnetism/electric-current/joule-heating
- electromagnetism/electronics/operational-amplifiers
tags: [electromagnetism, electronics, thermal-noise, shot-noise, flicker-noise, signal-to-noise-ratio]
aliases: [rumore elettronico, rumore termico, rumore Johnson-Nyquist]
references:
- title: Johnson–Nyquist noise
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Johnson%E2%80%93Nyquist_noise
  license: CC-BY-SA-4.0
  note: Checked the roles of Johnson and Nyquist, 13 nV per root hertz for 10 kilohm, 64 microvolts r.m.s. on 1 pF at 300 K, and the quantum limit in the terahertz range.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take a resistor out of a drawer, connect it to nothing, and look at its two ends with a sufficiently sensitive amplifier. There is a voltage between them, jumping about zero at random. No battery, no signal: the resistor produces it because it is warm. Its electrons move at random, and at each instant a few more happen to be near one end than near the other.

Such fluctuations are not a defect that better manufacturing could remove. They follow from two facts of nature: matter at a temperature above zero is in agitation, and charge comes in grains. This page finds where the noise of circuits comes from, how large it is, and how it adds up in an amplifier.

## Describing something random

A noise voltage $V_n(t)$ has zero mean, so we measure it by its mean square $\langle V_n^2\rangle$, in $\mathrm{V^2}$, or by the root of this, the **r.m.s.** value. How much is seen depends on the range of frequencies that the circuit lets through. The **spectral density** $S_V(f)$, in $\mathrm{V^2/Hz}$, is the mean square per unit of frequency $f$, taken over positive frequencies only. A circuit that multiplies amplitudes by $|H(f)|$ delivers

$$
\langle V_\text{out}^2\rangle = \int_0^\infty|H(f)|^2S_V(f)\,\dd f
$$

Data sheets quote $e_n = \sqrt{S_V}$, in $\mathrm{V/\sqrt{Hz}}$. Noise with constant density is called **white**. In a bandwidth $B$ it has the r.m.s. value $e_n\sqrt B$.

Two *independent* noise voltages in series add in mean square, because $\langle(V_a + V_b)^2\rangle = \langle V_a^2\rangle + \langle V_b^2\rangle + 2\langle V_aV_b\rangle$, and the last mean is zero.

## Thermal noise

Picture a noisy resistor $R$ (in ohms) as a noiseless one in series with a source $V_n$. Connect a capacitor $C$ (in farads) across it, and let everything reach the absolute temperature $T$. Assume that the density $S_V$ is constant at the frequencies that matter. We compute the mean square voltage $V$ of the capacitor twice.

**From the circuit.** The current $(V_n - V)/R$ charges the capacitor: $RC\,\dot V + V = V_n$. For a sinusoid, $V = V_0\cos2\pi ft$ requires $V_n = V_0(\cos2\pi ft - 2\pi fRC\sin2\pi ft)$, so the ratio of the amplitudes is $|H| = 1/\sqrt{1 + (f/f_c)^2}$ with $f_c = 1/(2\pi RC)$. Then

$$
\langle V^2\rangle = S_V\int_0^\infty\frac{\dd f}{1 + (f/f_c)^2} = \frac\pi2f_cS_V = \frac{S_V}{4RC}
$$

**From thermodynamics.** The energy of the capacitor is $\tfrac12CV^2$, quadratic in $V$. By the [equipartition theorem](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) its mean in equilibrium is $\tfrac12k_BT$, where $k_B = 1.381\times10^{-23}\unit{J/K}$. So

$$
\langle V^2\rangle = \frac{k_BT}{C}
$$

Equate the two, and $C$ drops out:

$$
S_V = 4k_BTR
$$

This is **thermal noise**, also named after Johnson, who measured it, and Nyquist, who explained it. It depends on $R$ and $T$ only, not on the material.

**Is it really white?** Put a coil into the loop too, so that the circuit responds only near a resonance frequency $f_0$, with quality factor $Q = 1/(2\pi f_0RC)\gg1$. Near the peak $|H|^2 = Q^2/[1 + 4Q^2(f - f_0)^2/f_0^2]$, whose integral is $\tfrac\pi2f_0Q = 1/(4RC)$, as before. Equipartition still gives $k_BT/C$. Hence $S_V(f_0) = 4k_BTR$ at *any* $f_0$ we choose. The limit is that of classical physics. When $hf$, with $h$ Planck's constant, is no longer small compared with $k_BT$, the density falls below this value. At $300\unit K$ this happens at frequencies of a few terahertz.

**Sizes.** At $300\unit K$ a resistor of $1\unit{k\Omega}$ has $\sqrt{4k_BTR} = 4.07\unit{nV/\sqrt{Hz}}$, and one of $1\unit{M\Omega}$ has $129\unit{nV/\sqrt{Hz}}$. A capacitor of $1.0\unit{pF}$, charged through any resistor and then disconnected, keeps a random error of $\sqrt{k_BT/C} = 64\unit{\mu V}$ r.m.s. A larger $R$ makes more noise per hertz but lets through fewer hertz.

**No free energy.** Join two equal resistors at the same temperature. Each sends power into the other and turns what it receives into [Joule heat](../electric-current/joule-heating.md). Of a source $V_n$ in a loop $2R$, the other resistor gets $V_n^2R/(2R)^2$, a mean power $k_BTB$ in a bandwidth $B$. The two flows are equal and opposite, as the second law demands.

## Shot noise

Now let a current of mean value $I$ (in amperes) flow through a device in which each electron crosses independently of the others, such as a diode, where electrons pass a barrier one by one. The number $N$ that cross in a time $\tau$ then follows the [Poisson law](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md): its variance equals its mean, $\langle N\rangle = I\tau/e$, with $e$ the elementary charge. The current averaged over $\tau$ is $eN/\tau$, with variance

$$
\sigma_I^2 = \frac{e^2}{\tau^2}\,\frac{I\tau}{e} = \frac{eI}{\tau}
$$

To translate into a density, note that averaging over an interval $\tau$ that slides along in time turns $\cos2\pi ft$ into the same cosine, taken at the centre of the interval, times $\sin(\pi f\tau)/(\pi f\tau)$; this is $H(f)$. For white noise of density $S_I$ the average has variance

$$
S_I\int_0^\infty\left(\frac{\sin\pi f\tau}{\pi f\tau}\right)^2\dd f = \frac{S_I}{2\tau}
$$

because $\int_0^\infty(\sin x/x)^2\,\dd x = \pi/2$. Comparison gives

$$
S_I = 2eI
$$

A current of $1.0\unit{\mu A}$ has $0.57\unit{pA/\sqrt{Hz}}$, that is $0.57\unit{nA}$ r.m.s. in $1\unit{MHz}$. The formula holds for frequencies well below the inverse of the crossing time.

**A resistor is different.** In an ordinary metal wire the electrons don't cross independently. They scatter many times and repel each other, and the shot noise is suppressed far below $2eI$. What remains is thermal noise.

**The two meet in a diode.** The [diode](diodes.md) law $I = I_0(e^{V/V_T} - 1)$, with $V_T = k_BT/e$, is the difference of two opposite flows. At $V = 0$ each is $I_0$, their means cancel but their fluctuations add, so $S_I = 4eI_0$. The conductance there is $\dd I/\dd V = I_0/V_T = eI_0/(k_BT)$, and a resistor of this conductance has thermal current noise $S_V/R^2 = 4k_BT/R = 4eI_0$. The same.

## Flicker noise

At low frequency almost every device is noisier than this. The excess has a density close to

$$
S_V = \frac Kf
$$

with a constant $K$, in $\mathrm{V^2}$, which depends on the device and on the current. This is **flicker** or $1/f$ noise. The mean square between $f_1$ and $f_2$ is $K\ln(f_2/f_1)$, the same for each factor of ten in frequency.

There is no single cause, but one mechanism, important in field-effect transistors, is simple. A defect in the insulator captures an electron, keeps it for a random time and lets it go, shifting the current each time. A single defect with typical time $\tau$ gives a density proportional to $\tau/[1 + (2\pi f\tau)^2]$. If $\tau$ depends exponentially on a depth, as in tunnelling, and the depths are evenly spread, there are equal numbers of defects in equal intervals of $\ln\tau$, a weight $\dd\tau/\tau$. The sum over a wide range of times is

$$
\int_0^\infty\frac{\tau}{1 + (2\pi f\tau)^2}\,\frac{\dd\tau}{\tau} = \frac{1}{2\pi f}\,\frac\pi2 = \frac{1}{4f}
$$

The frequency at which flicker and white noise are equal is the **corner frequency** $f_k$, so $S_V = e_n^2(1 + f_k/f)$.

## Noise in an amplifier

![Left: the resistive source with its thermal noise voltage, and the amplifier drawn as a noiseless one with a noise voltage and a noise current at its input. Right: the three contributions and their total against source resistance, on logarithmic scales, for an amplifier with 5 nV and 0.5 pA per root hertz. The dot marks the resistance at which the amplifier spoils the signal least](../../../figures/electromagnetism/electronics/amplifier-noise-against-source-resistance.svg)

Whatever happens inside an amplifier can be described by two sources at its input: a noise voltage $e_n$ and a noise current $i_n$ (in $\mathrm{A/\sqrt{Hz}}$), which flows through the resistance $R_s$ of the signal source. If they are independent, the total density at the input is

$$
S = 4k_BTR_s + e_n^2 + i_n^2R_s^2
$$

The **noise factor** compares this with what the source alone would give:

$$
F = 1 + \frac{e_n^2 + i_n^2R_s^2}{4k_BTR_s}
$$

It is least where $e_n^2/R_s + i_n^2R_s$ is least, that is, setting the derivative to zero, at $R_s = e_n/i_n$. With a source much below this value the voltage noise dominates, much above it the current noise.

The **signal-to-noise ratio** is the ratio of the mean squares of signal and noise, often in decibels, $10\log_{10}(\langle V_s^2\rangle/\langle V_n^2\rangle)$. Amplifying doesn't improve it: signal and input noise grow together, and $F$ says how much is lost.

## Worked example

A source of $10\unit{k\Omega}$ at $300\unit K$ gives a signal of $20\unit{\mu V}$ r.m.s. The amplifier is a [non-inverting op-amp](operational-amplifiers.md) with $R_1 = 100\unit\Omega$ and $R_2 = 10\unit{k\Omega}$, so gain $101$, $e_n = 5.0\unit{nV/\sqrt{Hz}}$, $i_n = 0.50\unit{pA/\sqrt{Hz}}$. A first-order filter with $f_c = 10\unit{kHz}$ follows. Densities, in $\mathrm{nV/\sqrt{Hz}}$:

- source: $\sqrt{4k_BTR_s} = 12.9$;
- amplifier voltage: $5.0$; amplifier current: $i_nR_s = 5.0$;
- feedback resistors: seen from the inverting input they act in parallel, $99\unit\Omega$, giving $1.3$. (The noise current at that input, through $99\unit\Omega$, is negligible.)

The root of the sum of the squares is $14.7$. The filter is equivalent to a sharp bandwidth $\tfrac\pi2f_c = 15.7\unit{kHz}$, so the input noise is $14.7\unit{nV}\times\sqrt{15\,700} = 1.85\unit{\mu V}$ r.m.s., and $0.19\unit{mV}$ at the output. The ratio to the signal is $10.8$ in amplitude, or $20.7\unit{dB}$. A perfect amplifier would have reached $21.9\unit{dB}$: here $F = 1.31$, or $1.2\unit{dB}$. Buying a quieter op-amp would hardly help. Cooling the source or reducing the bandwidth would.

## Checks

- **Dimensions.** $k_BTR$ is in $\mathrm{J\,\Omega = V\,A\,s\,V/A = V^2/Hz}$; $eI$ is in $\mathrm{C\,A = A^2\,s = A^2/Hz}$.
- **Cold resistor.** For $T\to0$ the classical thermal noise vanishes. Shot noise doesn't depend on temperature explicitly.
- **Smooth charge.** For $e\to0$ at fixed $I$ shot noise disappears: it is due to the grains.

## Common mistakes and limits

- **Adding r.m.s. values.** Independent noises of $3$ and $4\unit{\mu V}$ make $5\unit{\mu V}$, not $7$.
- **Quoting noise without a bandwidth.** "$5\unit{nV}$" means nothing until one says per root hertz or in which band.
- **Attributing thermal noise to capacitors.** An ideal capacitor or coil doesn't dissipate and has none. The value $k_BT/C$ comes from the resistor.
- **Adding a series resistor to match $R_s = e_n/i_n$.** It only adds noise. A transformer can change the apparent resistance without this penalty.
- **Calling everything noise.** Hum from the mains is *interference*: it has a cause outside the circuit, and shielding can reduce it.

## Connections

Thermal noise joins the resistance of [Joule heating](../electric-current/joule-heating.md) to temperature: whatever dissipates also fluctuates, a statement that statistical mechanics generalizes in the *fluctuation-dissipation theorem*. How noise is measured, how long to average and when averaging stops helping is the subject of *noise in measurements*, and the *lock-in amplifier* is a way round flicker noise.
