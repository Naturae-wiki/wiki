---
id: electromagnetism/circuits/alternating-current
title: Alternating current
summary: Sinusoidal voltages and currents, amplitude, frequency and RMS values.
prerequisites:
- electromagnetism/circuits/rlc-circuits
tags: [electromagnetism, circuits, alternating-current, rms-value, frequency, phase]
aliases: [corrente alternata, tensione alternata, valore efficace]
references:
  - title: "Alternating current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alternating_current"
    license: "CC-BY-SA-4.0"
    note: "RMS as root of the mean square over a cycle, power at twice the voltage frequency, 50 and 60 Hz supplies, transformers and high voltage for transmission."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A battery pushes current round a circuit always in the same sense. The socket in the wall does something else: it pushes one way, then the other, fifty or sixty times a second. The electrons in the wire of a lamp make no progress on average. They shake to and fro over a tiny distance, and yet the lamp shines, because the filament is heated whichever way the current runs.

This is **alternating current**, or AC. In its basic form it varies as a sine or cosine. The choice is natural for two reasons. A coil turning steadily in a magnetic field produces a sinusoidal voltage. And in a circuit made of resistors, coils and capacitors a sinusoidal source gives, once things have settled, sinusoidal currents of the same frequency. No other periodic shape survives all three components unchanged.

Two questions guide the page. How can one number describe a voltage that is never the same from one moment to the next? And what do coils and capacitors do to such a voltage?

## Describing a sinusoid

A sinusoidal voltage is written

$$
V(t) = V_0\cos(\omega t + \varphi)
$$

- $V_0 > 0$, in volts, is the **amplitude**, or peak value.
- $\omega$, in $\mathrm{rad/s}$, is the **angular frequency**. The pattern repeats after the **period** $T = 2\pi/\omega$, in seconds, and the **frequency** is $f = 1/T = \omega/2\pi$, in hertz.
- $\varphi$, in radians, is the **phase** at $t = 0$. For a single voltage it depends only on when the clock was started. The *difference* between the phases of two signals of the same frequency has a physical meaning.

If $V = V_0\cos(\omega t + \varphi_V)$ and $I = I_0\cos(\omega t + \varphi_I)$ with $\varphi_V > \varphi_I$ (and a difference below $\pi$), the voltage reaches its peak earlier. We say that the voltage **leads** the current, or that the current **lags**.

**Where it comes from.** Let a flat coil of $N$ turns and area $S$ turn at constant $\omega$ in a uniform field $B$, about an axis perpendicular to the field. The flux through it is $NBS\cos\omega t$, and by [Faraday's law](../induction/faradays-law.md) the electromotive force is

$$
\mathcal E = -\frac{\dd}{\dd t}(NBS\cos\omega t) = NBS\,\omega\sin\omega t
$$

With $N = 100$, $B = 0.10\unit T$, $S = 0.020\unit{m^2}$ and $50$ turns per second, the amplitude is $62.8\unit V$.

## The RMS value

The average of a sinusoid over a period is zero, so it is no use as a measure of strength. Heating is a better guide. A resistor $R$ carrying $I(t)$ dissipates the power $P(t) = RI(t)^2$ (the *Joule heating* of the wire), which is never negative. Averaged over a period,

$$
\langle P\rangle = \frac1T\int_0^TRI^2\,\dd t = R\,\langle I^2\rangle
$$

A steady current $I_\text{rms}$ that produces the same heat must satisfy $RI_\text{rms}^2 = R\langle I^2\rangle$. This defines the **root-mean-square** or *effective* value:

$$
I_\text{rms} = \sqrt{\langle I^2\rangle} = \sqrt{\frac1T\int_0^TI(t)^2\,\dd t}
$$

and likewise $V_\text{rms}$. The definition holds for any periodic signal.

For a sinusoid use $\cos^2x = \tfrac12(1 + \cos2x)$:

$$
\langle I^2\rangle = \frac{I_0^2}{T}\int_0^T\frac{1 + \cos(2\omega t + 2\varphi)}{2}\,\dd t = \frac{I_0^2}{2}
$$

because the cosine completes two whole cycles in the time $T$ and integrates to zero. Therefore

$$
I_\text{rms} = \frac{I_0}{\sqrt2} \approx 0.707\,I_0,\qquad V_\text{rms} = \frac{V_0}{\sqrt2}
$$

For a resistor the average power takes the same form as with steady current, $\langle P\rangle = RI_\text{rms}^2 = V_\text{rms}^2/R = V_\text{rms}I_\text{rms}$. The instantaneous power swings between zero and twice this value, at frequency $2f$.

The factor $\sqrt2$ belongs to the sinusoid. A square wave that jumps between $+V_0$ and $-V_0$ has $V_\text{rms} = V_0$, a symmetric triangular wave $V_0/\sqrt3$. For a sinusoid added to a constant $V_\text{dc}$, the cross term averages to zero and

$$
V_\text{rms} = \sqrt{V_\text{dc}^2 + \tfrac12V_0^2}
$$

![Left: a sinusoidal voltage divided by its amplitude (solid) and its square (dashed). The square averages to one half, so the RMS level is 0.71 of the peak. Right: the same current through three components; the voltage across a resistor rises and falls with it, across a coil it peaks a quarter of a period earlier, across a capacitor a quarter of a period later](../../../figures/electromagnetism/circuits/sinusoid-rms-and-elements.svg)

## Resistor, coil and capacitor

Let the current through a component be $I(t) = I_0\cos\omega t$, and find the voltage drop along the arrow of the current. The components are ideal, and the circuit is small enough for [Kirchhoff's laws](kirchhoffs-laws.md) to hold.

**Resistor.** $V = RI = RI_0\cos\omega t$. The voltage is in phase with the current.

**Coil.** The drop is $L\,\dd I/\dd t$:

$$
V = -\omega LI_0\sin\omega t = \omega LI_0\cos\left(\omega t + \frac\pi2\right)
$$

The voltage leads by a quarter of a period. It is largest when the current changes fastest, which is when the current passes through zero.

**Capacitor.** The drop is $Q/C$, with $\dd Q/\dd t = I$. Integrating, $Q = (I_0/\omega)\sin\omega t$ plus a constant, which is a steady charge left from the past; we take it to be zero. Then

$$
V = \frac{I_0}{\omega C}\sin\omega t = \frac{I_0}{\omega C}\cos\left(\omega t - \frac\pi2\right)
$$

The voltage lags by a quarter of a period, since the capacitor must fill up before its voltage grows.

In all three cases the voltage amplitude is proportional to the current amplitude, and the ratios are

$$
\frac{V_0}{I_0} = R,\qquad X_L = \omega L,\qquad X_C = \frac{1}{\omega C}
$$

all in ohms. $X_L$ and $X_C$ are the **reactances** of the coil and of the capacitor. They depend on frequency, in opposite ways: a coil obstructs fast changes, a capacitor slow ones. As $\omega\to0$ a coil becomes a plain wire and a capacitor a cut.

## Adding sinusoids

In a series circuit the voltages of the components add at each instant, not by their amplitudes. Suppose that a resistor has the voltage $V_R = a\cos\omega t$ and a coil, with the same current, $V_L = -b\sin\omega t$. Look for a single sinusoid

$$
V_0\cos(\omega t + \varphi) = V_0\cos\varphi\cos\omega t - V_0\sin\varphi\sin\omega t
$$

Matching the two terms, $V_0\cos\varphi = a$ and $V_0\sin\varphi = b$, so

$$
V_0 = \sqrt{a^2 + b^2},\qquad \tan\varphi = \frac ba
$$

With $a = 3\unit V$ and $b = 4\unit V$ the total has amplitude $5\unit V$, not $7\unit V$. The rule is that of the hypotenuse of a right triangle. This is the hint that sinusoids add like vectors in a plane.

## When the steady state is reached

If an AC source is switched on in a circuit with resistance, the current is the sum of the sinusoidal response and a transient like those of [RLC circuits](rlc-circuits.md), which dies away exponentially. The equations are linear, so the two parts simply add. After several time constants only the sinusoid at the frequency of the *source* is left. This page, like most of AC theory, deals with that steady state.

## Worked examples

**The mains.** In Europe the nominal supply is $230\unit V$ at $50\unit{Hz}$. The value quoted is the RMS one, so the peak is $230\sqrt2 = 325\unit V$ and the voltage swings through $650\unit V$ in half a period, $10\unit{ms}$. The angular frequency is $314\unit{rad/s}$. For a $120\unit V$, $60\unit{Hz}$ supply, as in North America, the peak is $170\unit V$.

**A heater.** A heater rated $2000\unit W$ at $230\unit V$ draws $I_\text{rms} = 2000/230 = 8.70\unit A$, with peaks of $12.3\unit A$. Its resistance is $230^2/2000 = 26.5\unit\Omega$. The power rises to $4000\unit W$ and falls to zero a hundred times a second, far too fast for the temperature to follow.

**A capacitor on the mains.** For $C = 10\unit{\mu F}$ at $50\unit{Hz}$, $X_C = 318\unit\Omega$ and the current is $230/318 = 0.72\unit A$ RMS. The insulator between the plates carries no current of electrons; charge flows in and out of the plates.

**A coil on the mains.** For an ideal coil with $L = 0.10\unit H$, $X_L = 31.4\unit\Omega$ and $I_\text{rms} = 7.3\unit A$. At $500\unit{Hz}$ the same voltage would drive a tenth of that.

## Checks

- **Dimensions.** $\omega L$ is in $\mathrm{s^{-1}\,\Omega\,s} = \Omega$; $1/\omega C$ in $\mathrm{s/F = s\,\Omega/s} = \Omega$.
- **RMS of a constant.** For $I(t) = I_\text{dc}$ the definition returns $|I_\text{dc}|$.
- **Peak and RMS.** The mean of a square can't exceed its maximum, so the RMS value never exceeds the peak.

## Common mistakes and limits

- **Multiplying RMS values to get power in any circuit.** $V_\text{rms}I_\text{rms}$ is the average power only when voltage and current are in phase. An ideal coil or capacitor takes no power on average.
- **Using $\sqrt2$ for every waveform.** Many cheap meters measure the mean of $|V|$ and scale it for a sinusoid; they read other shapes wrongly.
- **Choosing components by the RMS voltage.** The insulation has to withstand the peak.
- **Confusing $f$ and $\omega$.** Reactances contain $\omega = 2\pi f$.
- **Adding amplitudes** of signals with different phases.
- **Forgetting the size of the circuit.** At $50\unit{Hz}$ the wavelength is about $6000\unit{km}$. Lines comparable to it, and any circuit at very high frequency, need the theory of *transmission lines*.

AC became the standard for power networks mainly because a *transformer*, which works only with changing currents, raises the voltage for transport and lowers it for use.

## Connections

The page takes the circuit elements of [RLC circuits](rlc-circuits.md) and drives them with a sinusoid. *Phasors* turn the addition of sinusoids into the addition of complex numbers, *impedance* joins resistance and reactance into one quantity, and *power in AC circuits* treats voltages and currents that are out of phase. Any other periodic signal can be split into sinusoids by a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md).
