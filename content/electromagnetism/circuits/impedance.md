---
id: electromagnetism/circuits/impedance
title: Impedance
summary: The complex ratio of voltage to current for resistors, capacitors and inductors in AC circuits.
prerequisites:
- electromagnetism/circuits/phasors
tags: [electromagnetism, circuits, impedance, reactance, admittance, alternating-current]
aliases: [impedenza, impedenza elettrica, reattanza]
references:
  - title: "RF engineering basic concepts: the Smith chart"
    author: "F. Caspers"
    url: https://arxiv.org/abs/1201.4068
    license: CC-BY-3.0
    note: "Checked impedance as resistance plus j times reactance, positive for inductive and negative for capacitive, and the use of admittance for parallel elements."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A resistor obeys a simple rule: the voltage across it is a fixed number times the current. Coils and capacitors do not. Their voltage depends on how fast the current changes, or on how much charge has already arrived. But if everything oscillates at one frequency, [phasors](phasors.md) restore the simple rule. The phasor of the voltage is a fixed number times the phasor of the current, for all three components. The number is complex, and it is called the **impedance**.

Its modulus says how strongly the component limits the current, as a resistance does. Its argument says by how much the voltage runs ahead of the current. With this one idea every method developed for circuits of batteries and resistors, from series and parallel to the voltage divider, carries over to alternating current. Only the arithmetic changes, from real numbers to complex ones.

## Definition

Consider a two-terminal component, or a whole network with two terminals and no source inside, made of linear elements with constant values. In the steady state, at angular frequency $\omega$ (in $\mathrm{rad/s}$), let

$$
V(t) = \mathrm{Re}\left[\tilde Ve^{i\omega t}\right],\qquad I(t) = \mathrm{Re}\left[\tilde Ie^{i\omega t}\right]
$$

be the voltage drop across it and the current through it, the drop being taken along the arrow of the current. The impedance is

$$
Z(\omega) = \frac{\tilde V}{\tilde I}
$$

in ohms. In polar form $Z = |Z|e^{i\theta}$, with

$$
|Z| = \frac{V_0}{I_0} = \frac{V_\text{rms}}{I_\text{rms}},\qquad \theta = \varphi_V - \varphi_I
$$

For $\theta > 0$ the voltage leads the current, for $\theta < 0$ it lags. In Cartesian form

$$
Z = R + iX
$$

$R$ is the **resistance** and $X$ the **reactance**, positive for coil-like (*inductive*) behaviour and negative for capacitor-like (*capacitive*) behaviour. The inverse $Y = 1/Z$, in siemens, is the **admittance**.

The impedance is not a signal. It does not oscillate and it isn't a phasor: no $e^{i\omega t}$ goes with it. It is a property of the component at a given frequency.

## The three elements

Use the rule that a time derivative multiplies a phasor by $i\omega$.

- **Resistor:** $V = RI$ gives $\tilde V = R\tilde I$, so $Z_R = R$.
- **Coil:** $V = L\,\dd I/\dd t$ gives $\tilde V = i\omega L\tilde I$, so $Z_L = i\omega L$.
- **Capacitor:** $I = C\,\dd V/\dd t$ gives $\tilde I = i\omega C\tilde V$, so

$$
Z_C = \frac{1}{i\omega C} = -\frac{i}{\omega C}
$$

The factors $i$ and $-i$ are the quarter-period lead and lag found for [alternating current](alternating-current.md), and the moduli are the reactances found there.

## Combining impedances

[Kirchhoff's laws](kirchhoffs-laws.md) are sums of voltages and of currents, so they hold for the phasors as they stand: $\sum\tilde I_k = 0$ at a node and $\sum\tilde V_k = 0$ round a loop. The familiar rules then follow in the same way as for resistors.

**Series.** The current is common, so $\tilde V = Z_1\tilde I + Z_2\tilde I$ and

$$
Z = Z_1 + Z_2
$$

**Parallel.** The voltage is common, so $\tilde I = \tilde V/Z_1 + \tilde V/Z_2$ and

$$
\frac1Z = \frac{1}{Z_1} + \frac{1}{Z_2},\qquad Y = Y_1 + Y_2
$$

**Voltage divider.** Two impedances in series across a source $\tilde V_\text{in}$ carry $\tilde I = \tilde V_\text{in}/(Z_1 + Z_2)$. The part of the voltage across the second is

$$
\tilde V_\text{out} = \frac{Z_2}{Z_1 + Z_2}\,\tilde V_\text{in}
$$

if nothing else is connected to the output.

## Dependence on frequency

For a resistor, coil and capacitor in series,

$$
Z = R + i\left(\omega L - \frac{1}{\omega C}\right),\qquad |Z| = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}
$$

At low frequency the capacitor dominates and the circuit behaves like a capacitor. At high frequency it behaves like a coil. In between, at $\omega_0 = 1/\sqrt{LC}$, the two reactances cancel, $Z = R$, and $|Z|$ is smallest. At that frequency the voltages of coil and capacitor are equal and opposite at every moment.

![Left: modulus of the impedance of a 20 ohm resistor, a 10 mH coil, a 1 microfarad capacitor and the three in series, on logarithmic scales. The series curve follows the capacitor at low frequency and the coil at high frequency, and dips to 20 ohm where they cancel. Right: the series impedance in the complex plane at 8000 and 12500 rad/s; as the frequency grows its tip climbs the dashed vertical line](../../../figures/electromagnetism/circuits/impedance-frequency-and-plane.svg)

The components are drawn as ideal. A real coil has the resistance of its wire, so its impedance is $R + i\omega L$, and the small capacitance between its turns makes it behave like a capacitor at very high frequency.

## Power and the real part

The average power delivered to the component is $\langle P\rangle = \tfrac12\mathrm{Re}[\tilde V\tilde I^*]$, as shown for phasors. With $\tilde V = Z\tilde I$ and $\tilde I\tilde I^* = I_0^2$,

$$
\langle P\rangle = \tfrac12I_0^2\,\mathrm{Re}\,Z = R\,I_\text{rms}^2
$$

Only the resistance absorbs energy on average. The reactance stores it during part of the cycle and gives it back. A network without sources can't deliver energy in the steady state, so its $R$ is never negative.

In a combination, $R$ is the real part of the *total* impedance, and in general it depends on frequency even if each resistor does not.

## Worked examples

**Series circuit.** With $R = 20\unit\Omega$, $L = 10\unit{mH}$ and $C = 1.0\unit{\mu F}$ at $\omega = 8000\unit{rad/s}$, $\omega L = 80\unit\Omega$ and $1/\omega C = 125\unit\Omega$. So $Z = (20 - 45i)\unit\Omega$, $|Z| = 49.2\unit\Omega$ and $\theta = -66^\circ$. At $12500\unit{rad/s}$ the values are exchanged, $125$ and $80\unit\Omega$, and $Z = (20 + 45i)\unit\Omega$: the modulus is the same, but now the voltage leads. The cancellation is at $\omega_0 = 10^4\unit{rad/s}$.

**A divider that prefers low frequencies.** A resistor $R = 1.0\unit{k\Omega}$ is followed by a capacitor $C = 0.10\unit{\mu F}$, and the output is taken across the capacitor. Multiplying numerator and denominator by $i\omega C$,

$$
\frac{\tilde V_\text{out}}{\tilde V_\text{in}} = \frac{1/i\omega C}{R + 1/i\omega C} = \frac{1}{1 + i\omega RC},\qquad \left|\frac{\tilde V_\text{out}}{\tilde V_\text{in}}\right| = \frac{1}{\sqrt{1 + (\omega RC)^2}}
$$

The ratio is $0.998$ at $100\unit{Hz}$, $0.85$ at $1.0\unit{kHz}$ and $0.16$ at $10\unit{kHz}$. The output lags the input, by $32^\circ$ at $1.0\unit{kHz}$. Slow signals pass and fast ones are suppressed: this is the simplest *filter*.

**Cancelling a reactance on the mains.** A coil with $20\unit\Omega$ of resistance and $0.10\unit H$ is connected to $230\unit V$ RMS at $50\unit{Hz}$. Its impedance is $(20 + 31.4i)\unit\Omega$, of modulus $37.2\unit\Omega$, and it draws $6.18\unit A$. Its admittance is

$$
Y = \frac{1}{20 + 31.4i}\unit{S} = \frac{20 - 31.4i}{20^2 + 31.4^2}\unit S = (0.0144 - 0.0227i)\unit S
$$

Connect a capacitor in parallel, with admittance $i\omega C$. If $\omega C = 0.0227\unit S$, that is $C = 72\unit{\mu F}$, the imaginary parts cancel. The total is $0.0144\unit S$, an impedance of $69\unit\Omega$ and purely resistive. The source now supplies only $3.32\unit A$, although the coil still carries $6.18\unit A$ and absorbs the same $763\unit W$. The capacitor supplies the rest: it exchanges with the coil the energy that used to travel to and from the source.

## Checks

- **Dimensions.** $\omega L$ and $1/\omega C$ are both in ohms.
- **Direct current.** For $\omega\to0$, $Z_L\to0$ (a wire) and $|Z_C|\to\infty$ (a cut).
- **Energy.** In the last example $RI_\text{rms}^2 = 20\times6.18^2 = 763\unit W$, and from the total admittance $230^2\times0.0144 = 763\unit W$ (with unrounded values).
- **Link with free oscillations.** Setting $Z = 0$ and writing $s$ for $i\omega$ gives $Ls^2 + Rs + 1/C = 0$, the equation that fixes the free oscillations of the [RLC circuit](rlc-circuits.md): a current that can flow without a source.

## Common mistakes and limits

- **Adding moduli.** $20\unit\Omega$ of resistance and $45\unit\Omega$ of reactance in series make $49\unit\Omega$, not $65\unit\Omega$.
- **Dividing instantaneous values.** $V(t)/I(t)$ varies during the cycle and becomes infinite when the current crosses zero. The impedance is a ratio of phasors.
- **Taking the reactance of a parallel combination as a sum.** In parallel it is admittances that add.
- **Quoting an impedance without a frequency.** Unless the component is a pure resistor, the number means nothing by itself.
- **Losing the sign.** With the convention $e^{-i\omega t}$ used in optics all the imaginary parts change sign. Here a coil has $X > 0$.
- **Using $Z$ outside its limits.** It describes linear components in the steady state, in circuits small compared with the wavelength. For a *diode* one can define an impedance only for small oscillations about a fixed working point. For a transient, or a signal that isn't sinusoidal, the calculation has to be repeated for each frequency present.

## Connections

The page completes the step begun with [phasors](phasors.md): AC circuits obey the same algebra as resistors. *Resonance in circuits* studies the dip of $|Z|$ near $\omega_0$. *Power in AC circuits* develops the role of the real and imaginary parts. *Network analysis and theorems* and *filters* use impedances throughout, and *transmission lines* have a characteristic impedance of their own.
