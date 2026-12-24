---
id: electromagnetism/circuits/circuit-resonance
title: Resonance in circuits
summary: Maximum response of series and parallel RLC circuits near the natural frequency, with quality factor and bandwidth.
prerequisites:
- electromagnetism/circuits/impedance
tags: [electromagnetism, circuits, resonance, rlc-circuit, quality-factor, bandwidth]
aliases: [risonanza nei circuiti, circuito risonante, risonanza elettrica]
references:
- title: RLC circuit
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/RLC_circuit
  license: CC-BY-SA-4.0
  note: Checked half-power bandwidth, Q as inverse fractional bandwidth, reciprocal series and parallel forms, the lossy coil with a capacitor, radio tuning, and the dates for Maxwell and Hertz.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The aerial of a radio picks up hundreds of stations at once. All of them push currents through the same wire, yet you hear one. The selection is made by a coil and a capacitor. Together they have a rhythm of their own, at which charge sloshes back and forth between them, and they respond strongly to a signal that keeps this rhythm and hardly at all to the others. Turn the knob, and the rhythm changes.

This is **resonance**, the same effect that makes a swing go high when pushed in time. In the language of [impedance](impedance.md) it has a simple cause. The reactances of a coil and a capacitor have opposite signs. One grows with frequency, the other falls, so at one frequency they cancel, and only the resistance is left to limit the current. The smaller the resistance, the higher and the sharper the response.

## The series circuit

A source of voltage amplitude $V_0$ (in volts) and angular frequency $\omega$ (in $\mathrm{rad/s}$) feeds a resistor $R$, a coil $L$ and a capacitor $C$ in series. The components are ideal and linear, the source has no internal resistance (or it is included in $R$), and transients have died away. The impedance is

$$
Z = R + i\left(\omega L - \frac{1}{\omega C}\right)
$$

and the current has amplitude $I_0 = V_0/|Z|$. The real part of $Z$ doesn't depend on $\omega$, so $|Z|$ is smallest where the imaginary part vanishes:

$$
\omega_0L = \frac{1}{\omega_0C}\quad\Rightarrow\quad \omega_0 = \frac{1}{\sqrt{LC}}
$$

There $Z = R$, the current is in phase with the source and has its greatest amplitude, $V_0/R$. The resonance frequency is $f_0 = \omega_0/2\pi$. It is exactly the natural frequency of the circuit *without* resistance, whatever the value of $R$.

## Quality factor

Define the **quality factor**

$$
\mathcal Q = \frac{\omega_0L}{R} = \frac{1}{\omega_0RC} = \frac1R\sqrt{\frac LC}
$$

a pure number, the same as for the free oscillations of the [RLC circuit](rlc-circuits.md). (The script letter keeps it apart from charge.) With $\omega L = \mathcal QR\,\omega/\omega_0$ and $1/\omega C = \mathcal QR\,\omega_0/\omega$ the current can be written

$$
\frac{I_0(\omega)}{V_0/R} = \frac{1}{\sqrt{1 + \mathcal Q^2\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)^2}}
$$

All series circuits with the same $\mathcal Q$ have the same curve.

**Meaning in terms of energy.** At resonance let $I = I_0\cos\omega_0t$. The capacitor's charge has amplitude $I_0/\omega_0$ and is a quarter period behind, so the stored energy is

$$
\tfrac12LI_0^2\cos^2\omega_0t + \frac{I_0^2}{2C\omega_0^2}\sin^2\omega_0t = \tfrac12LI_0^2
$$

because $1/C\omega_0^2 = L$. It is constant, and passes between coil and capacitor without involving the source. The resistor turns $\tfrac12RI_0^2$ per second into heat, or $\tfrac12RI_0^2\cdot2\pi/\omega_0$ in a period. Therefore

$$
2\pi\,\frac{\text{energy stored}}{\text{energy lost per period}} = \frac{\omega_0L}{R} = \mathcal Q
$$

which is the general definition of the [quality factor](../../mechanics/oscillations/quality-factor.md). The source only replaces the loss.

## Bandwidth

The power absorbed is $\tfrac12RI_0^2$. It is half of its maximum when $|Z|^2 = 2R^2$, that is, when the reactance equals the resistance in size:

$$
\omega L - \frac{1}{\omega C} = \pm R\quad\Rightarrow\quad \omega^2 \mp \frac RL\,\omega - \omega_0^2 = 0
$$

Each equation has one positive root. For the signs $\pm$ they are

$$
\omega_\pm = \pm\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2}
$$

The difference is the **bandwidth**:

$$
\Delta\omega = \omega_+ - \omega_- = \frac RL = \frac{\omega_0}{\mathcal Q}
$$

This is exact, not only for small resistance. The product is $\omega_+\omega_- = \omega_0^2$, so the curve is symmetric on a logarithmic scale of frequency, not on a linear one. At $\omega_\pm$ the current is $1/\sqrt2 = 71\%$ of its maximum, and it lags ($\omega_+$) or leads ($\omega_-$) the voltage by $45^\circ$.

Selectivity has a price. A circuit with bandwidth $\Delta\omega$ takes a time of about $1/\Delta\omega$ to build up its oscillation or to lose it. A very sharp circuit is also a slow one.

![Left: current in a series circuit, relative to its value at resonance, for quality factors 2 (dotted), 5 (dashed) and 20 (solid). The thin line at 0.71 marks half power; its length inside each curve is the bandwidth. Right: a coil of 10 mH and 20 ohm in parallel with 1 microfarad across a 10 V source. Near 1.6 kHz the branches carry 0.1 A each, while the source supplies only 0.02 A](../../../figures/electromagnetism/circuits/series-and-parallel-resonance.svg)

## Voltages larger than the source

At resonance the current $V_0/R$ flows through the coil and the capacitor as well. The voltage on each has amplitude

$$
V_{L} = \omega_0L\,\frac{V_0}{R} = \mathcal QV_0,\qquad V_{C} = \frac{1}{\omega_0C}\,\frac{V_0}{R} = \mathcal QV_0
$$

They are opposite at each instant, so together they give nothing, and the source sees only the resistor. Separately each is $\mathcal Q$ times the source. This is how a tuned circuit magnifies a weak signal, and also how a capacitor rated for the source voltage gets destroyed.

The voltage on the capacitor as a function of frequency has its maximum slightly *below* $\omega_0$. Its amplitude is $V_0/(\omega C|Z|)$, and

$$
(\omega C|Z|)^2 = (\omega RC)^2 + (1 - \omega^2LC)^2
$$

The derivative with respect to $\omega^2$ is $R^2C^2 - 2LC(1 - \omega^2LC)$. It vanishes at $\omega^2 = \omega_0^2 - R^2/2L^2$, if this is positive ($\mathcal Q > 1/\sqrt2$). That is the shift known from the [amplitude of a driven oscillator](../../mechanics/oscillations/resonance.md). The current corresponds to the *velocity* of the oscillator, whose maximum is exactly at $\omega_0$.

## The parallel circuit

Connect $R$, $L$ and $C$ in parallel to a source. The voltage is now common, and admittances add:

$$
Y = \frac1R + i\left(\omega C - \frac{1}{\omega L}\right)
$$

At the same $\omega_0 = 1/\sqrt{LC}$ the imaginary part vanishes, but this time the *admittance* is smallest and the *impedance* largest, equal to $R$. The source supplies the least current, while coil and capacitor exchange a much larger one between them. The formulas of the series circuit apply with $R\to1/R$ and $L\leftrightarrow C$, so

$$
\mathcal Q_\parallel = \omega_0RC = \frac{R}{\omega_0L},\qquad \Delta\omega = \frac{1}{RC}
$$

Here a *large* resistance makes the resonance sharp, since the resistor is an additional path that drains energy.

**A real coil.** In practice the loss is mostly in the wire of the coil, a resistance $R$ in series with $L$, and the capacitor is in parallel with both. Then

$$
Y = \frac{1}{R + i\omega L} + i\omega C = \frac{R}{R^2 + \omega^2L^2} + i\omega\left(C - \frac{L}{R^2 + \omega^2L^2}\right)
$$

The imaginary part vanishes when $R^2 + \omega^2L^2 = L/C$, that is at

$$
\omega_r = \sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}
$$

provided that $R < \sqrt{L/C}$. There $Y = RC/L$, a pure resistance

$$
Z = \frac{L}{RC} = \mathcal Q^2R
$$

with $\mathcal Q = \omega_0L/R$, that of the coil and capacitor in series. The less the coil resists, the more the combination does.

## Worked examples

**A series circuit.** With $R = 20\unit\Omega$, $L = 10\unit{mH}$, $C = 1.0\unit{\mu F}$, $\omega_0 = 1.0\times10^4\unit{rad/s}$, $f_0 = 1.59\unit{kHz}$ and $\mathcal Q = 100/20 = 5.0$. The bandwidth is $\Delta\omega = 2.0\times10^3\unit{rad/s}$, or $318\unit{Hz}$, between $1440$ and $1759\unit{Hz}$. A source of amplitude $10\unit V$ drives $0.50\unit A$ at resonance, and coil and capacitor have $50\unit V$ each. The capacitor voltage is greatest at $0.990\,\omega_0$, where it is $50.3\unit V$.

**The same coil and capacitor in parallel.** Now $\omega_r = 9.80\times10^3\unit{rad/s}$ and $Z = 500\unit\Omega$. The $10\unit V$ source supplies $20\unit{mA}$. The coil carries $100\unit{mA}$ and the capacitor $98\unit{mA}$, almost opposite in phase. Instead of the largest current the source gives nearly the smallest.

**Tuning a radio.** A coil of $200\unit{\mu H}$ is to select a station at $1.0\unit{MHz}$. The capacitor must be

$$
C = \frac{1}{\omega_0^2L} = \frac{1}{(6.28\times10^6)^2\times2.0\times10^{-4}}\unit F = 127\unit{pF}
$$

With $\mathcal Q = 100$, which means a total series resistance of $12.6\unit\Omega$, the bandwidth is $10\unit{kHz}$. A station $18\unit{kHz}$ higher, equally strong, produces only $27\%$ of the current amplitude; one $9\unit{kHz}$ higher still produces $49\%$. One tuned circuit is not enough to separate neighbours, so receivers use several stages. To go from $0.55$ to $1.6\unit{MHz}$ the capacitance must vary from $419$ to $49\unit{pF}$, because $C\propto1/f_0^2$.

## Checks

- **Dimensions.** $\sqrt{LC}$ is in $\mathrm{\sqrt{H\,F} = s}$. $R/L$ and $1/RC$ are in $\mathrm{s^{-1}}$.
- **Far from resonance.** For $\omega\ll\omega_0$ the current tends to $\omega CV_0$, that of the capacitor alone; for $\omega\gg\omega_0$ to $V_0/\omega L$, that of the coil.
- **No resistance.** $\mathcal Q\to\infty$: the series current at $\omega_0$ has no finite steady value. It would grow with time without end.
- **Small coil resistance.** For $R\ll\sqrt{L/C}$, $\omega_r\to\omega_0$.

## Common mistakes and limits

- **Applying $\mathcal Q = \omega_0L/R$ to a resistor in parallel.** There it is the inverse, $R/\omega_0L$.
- **Thinking that $\mathcal QV_0$ violates conservation of energy.** The large voltages belong to stored energy, accumulated little by little during the transient.
- **Assuming one resonance frequency for everything.** Largest current, largest capacitor voltage, zero phase and natural ringing coincide only for large $\mathcal Q$. In the series circuit the first and third agree exactly.
- **Forgetting the source and the load.** Their resistance enters $\mathcal Q$, and connecting an instrument may broaden the peak.
- **Treating the components as constant.** The resistance of a coil grows with frequency, and coils with iron cores are not linear.

Maxwell showed in 1868 that the response of such a circuit to alternating current has a peak, and Heinrich Hertz published the first electrical resonance curve in 1887.

## Connections

The page examines the dip of $|Z|$ found in [impedance](impedance.md), and joins it to the damped oscillations of the [RLC circuit](rlc-circuits.md): the width of the peak and the rate at which the stored energy decays are the same quantity, $R/L$. Resonant circuits are the basis of band-pass *filters* and of oscillators. The power absorbed at and away from resonance is treated in *power in AC circuits*.
