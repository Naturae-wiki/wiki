---
id: electrical-engineering/circuit-analysis/power-factor-correction
title: "Power factor correction"
summary: "Reactive current and the losses it causes in the supply, and how to size the capacitor that brings the power factor of a load close to one."
prerequisites: [electromagnetism/circuits/ac-power]
tags: [power-factor, reactive-power, capacitors, ac-power]
aliases: [rifasamento, correzione del fattore di potenza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Power factor"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Power_factor
    license: CC-BY-SA-4.0
    note: "Checked: definition as real over apparent power, resistive losses proportional to current squared, local capacitors for motor loads, distortion factor, resonance risk."
---

A motor needs a magnetic field to work. The energy of that field is taken from the supply and given back twice in every cycle, so on average it costs nothing. The current that carries it to and fro is real, however: it flows through every cable and transformer between the generator and the motor, and heats them. **Power factor correction** places a capacitor next to the motor. A capacitor also borrows and returns energy, but at opposite moments: it releases energy while the field is building up and absorbs it while the field collapses. The two then exchange energy locally, and the supply is left to carry little more than the current that does useful work.

## Reactive current and its cost

Consider a linear load on a sinusoidal supply of rms voltage $V$ (in $\mathrm{V}$), drawing an rms current $I$ (in $\mathrm{A}$) that lags the voltage by an angle $\varphi$. From [AC power](../../electromagnetism/circuits/ac-power.md), the active power is $P = VI\cos\varphi$ in $\mathrm{W}$, the reactive power is $Q = VI\sin\varphi$ in $\mathrm{var}$, positive for an inductive load, and the apparent power is $S = VI = \sqrt{P^2 + Q^2}$ in $\mathrm{V\,A}$. The **power factor** is

$$
\mathrm{PF} = \frac{P}{S} = \cos\varphi .
$$

The last equality holds for sinusoidal voltage and current. The current can be split into a part in phase with the voltage, $I_a = I\cos\varphi = P/V$, and a part a quarter of a cycle behind it, the **reactive current** $I_r = I\sin\varphi = Q/V$. Being at right angles as [phasors](../../electromagnetism/circuits/phasors.md), they combine as $I^2 = I_a^2 + I_r^2$.

If the supply conductors have a total resistance $R_s$ (in $\Omega$), their [Joule heating](../../electromagnetism/electric-current/joule-heating.md) is

$$
P_\text{loss} = R_sI^2 = R_s\,\frac{P^2 + Q^2}{V^2} = \frac{R_sP^2}{V^2}\,\frac{1}{\cos^2\varphi} .
$$

For a given useful power and voltage, the loss grows as $1/\cos^2\varphi$: at a power factor of $0.7$ it is $1/0.49 = 2.04$ times the loss at unity. Cables, switches and transformers must also be rated for the full current $I$, whether or not it delivers energy. This is why suppliers often charge large customers for a low power factor.

## Sizing the capacitor

The capacitor goes in **parallel** with the load. The load still sees the voltage $V$, so its current, its $P$ and its $Q$ are unchanged. What changes is the current upstream of the connection point.

An ideal capacitor of capacitance $C$ (in $\mathrm{F}$) on a supply of angular frequency $\omega = 2\pi f$ (in $\mathrm{rad/s}$) has an [impedance](../../electromagnetism/circuits/impedance.md) of modulus $1/\omega C$. It takes a current $I_C = \omega CV$, which leads the voltage by $90^\circ$. It therefore absorbs no active power, and it supplies the reactive power

$$
Q_C = VI_C = \omega CV^2 .
$$

Let the load have active power $P$ and angle $\varphi_1$, and let the target angle be $\varphi_2$. Before correction the supply provides $Q_1 = P\tan\varphi_1$. After it, the supply provides $Q_2 = P\tan\varphi_2$. The difference comes from the capacitor, $Q_C = Q_1 - Q_2$, so

$$
Q_C = P\left(\tan\varphi_1 - \tan\varphi_2\right), \qquad
C = \frac{P\left(\tan\varphi_1 - \tan\varphi_2\right)}{\omega V^2} .
$$

**Dimensions:** $\mathrm{W/(s^{-1}\,V^2)} = \mathrm{A\,s/V} = \mathrm{F}$, as required. **Limiting cases:** if $\varphi_2 = \varphi_1$ no capacitor is needed, and if $\varphi_2 = 0$ the capacitor supplies all of $Q_1$.

![Left: power triangles before and after correction. The active power stays the same while the capacitor takes over 3.18 kvar, so the apparent power falls from 6.57 to 4.84 kVA. Right: capacitor size (solid, left axis) and supply loss (dashed, right axis) against the power factor reached. The markers show the target 0.95 of the example.](../../../figures/electrical-engineering/circuit-analysis/power-triangle-correction.svg)

## Worked example

A single-phase motor takes $P = 4.60\unit{kW}$ at $V = 230\unit{V}$, $f = 50\unit{Hz}$, with a power factor of $0.70$ lagging. The supply conductors, out and back, have $R_s = 0.30\unit{\Omega}$. We want a power factor of $0.95$. The voltage at the motor is taken as fixed.

**Before.** The current is $I_1 = 4600/(230 \times 0.70) = 28.6\unit{A}$ and the loss is $0.30 \times 28.57^2 = 245\unit{W}$. Since $\tan\varphi_1 = 1.020$, the reactive power is $Q_1 = 4.69\unit{kvar}$.

**Capacitor.** For the target, $\tan\varphi_2 = 0.3287$ and $Q_2 = 1.51\unit{kvar}$. Then

$$
Q_C = 4600 \times (1.0202 - 0.3287) = 3181\unit{var}, \qquad
C = \frac{3181}{2\pi \times 50 \times 230^2} = 1.91\times10^{-4}\unit{F} = 191\unit{\mu F} .
$$

**After.** The current is $I_2 = 4600/(230 \times 0.95) = 21.1\unit{A}$ and the loss is $133\unit{W}$, a reduction of $46\%$.

**Check by currents.** The reactive current of the motor is $Q_1/V = 20.40\unit{A}$ and the capacitor takes $3181/230 = 13.83\unit{A}$ in the opposite phase. The supply carries the difference, $6.57\unit{A}$, together with the unchanged active current $4600/230 = 20.0\unit{A}$. Their combination is $\sqrt{20.0^2 + 6.57^2} = 21.1\unit{A}$, as found above.

**Why stop at 0.95?** Going on to unity needs $4.69\unit{kvar}$, that is, another $1.51\unit{kvar}$ or almost half as much capacitor again. The loss would fall only from $133$ to $120\unit{W}$. The right panel of the figure shows the reason: near unity the capacitor curve becomes steep while the loss curve does not. In current terms, a small reactive current adds at right angles to a large active one and hardly changes the total.

For a balanced [three-phase load](three-phase-circuits.md) the same formula gives the total $Q_C$, with $P$ the total power. Each of three equal capacitors supplies one third of it. Connected in delta, each has the line voltage $V_L$ across it and needs $C = Q_C/(3\omega V_L^2)$. Connected in star, each has $V_L/\sqrt3$ and needs three times that capacitance, but a lower voltage rating.

## Limits and common mistakes

- **Too much capacitance is not better.** Beyond unity the supply current starts to lead the voltage and grows again. A capacitor with $Q_C = 2Q_1$ would leave the supply current exactly as large as with no capacitor. A fixed capacitor sized for full load can overcorrect when the load is light, so installations with a variable load often switch capacitors in steps.
- **The motor itself does not change.** It draws the same current and the same active power as before, and it has the same losses. The saving is in the conductors and transformers upstream of the capacitor, so a capacitor at the main switchboard does not relieve the cable from there to the motor.
- **Series connection is a different thing.** A capacitor in series could also cancel the reactance, but it would change the voltage across the load, and with it the load's operation.
- **Distorted currents.** Rectifiers with smoothing capacitors draw current in short pulses. Their power factor is low mainly because of harmonics, which are not a reactive current at the supply frequency, and a parallel capacitor does not remove them. Such loads need filters or electronic correction, commonly built around a [boost converter](../power-electronics/boost-and-buck-boost-converters.md).
- **Resonance with the supply.** The capacitor and the inductance of the supply form a [resonant circuit](../../electromagnetism/circuits/circuit-resonance.md). Let $S_\text{sc} = V^2/X_s$ be the short-circuit power at the connection point, with $X_s$ the supply reactance, and $X_C = V^2/Q_C$ the capacitor reactance, both at the supply frequency. At $h$ times that frequency they become $hX_s$ and $X_C/h$, which are equal when $h = \sqrt{X_C/X_s} = \sqrt{S_\text{sc}/Q_C}$. With $S_\text{sc} = 10\unit{MV\,A}$ and $Q_C = 200\unit{kvar}$, $h = 7.07$: very close to the seventh harmonic, which many rectifiers produce. The usual remedy is an inductor in series with the capacitor, to move the resonance away from such harmonics.
- **Stored charge.** A disconnected capacitor can remain charged up to the peak voltage. In the example that is $325\unit{V}$ and about $10\unit{J}$, which is why power capacitors are normally fitted with discharge resistors.

Correction acts on the reactive power of one site. In a whole network the same quantity also governs the voltages, because reactive current through the reactance of a line causes most of its voltage drop when reactance dominates resistance. That role is taken up in [power flow analysis](../power-systems/power-flow-analysis.md) and [power transmission lines](../power-systems/power-transmission-lines.md).
