---
id: electrical-engineering/circuit-analysis/three-phase-circuits
title: "Three-phase circuits"
summary: "Balanced three-phase voltages, star and delta connections, line and phase quantities, and why the total power is constant in time."
prerequisites: [electromagnetism/circuits/phasors, electromagnetism/circuits/ac-power]
tags: [three-phase, star-delta, ac-power, power-systems]
aliases: [circuiti trifase, sistemi trifase, collegamento stella-triangolo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Three-phase electric power"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Three-phase_electric_power
    license: CC-BY-SA-4.0
    note: "Checked: factor sqrt(3) and 30 degree shifts in star and delta, zero neutral current and constant total power for balanced loads, impedance ratio 3."
---

A single-phase load receives its power in pulses: twice in every cycle the voltage passes through zero, and at those instants no power arrives. Now take three equal circuits whose voltages are shifted by one third of a cycle from each other. When one is weak the others are strong, and the three pulsating powers add up to a constant. The three currents also add up to zero, so the circuits need no return wire. These two facts explain why a **three-phase system** can feed a motor smoothly and carry power with less conductor than three separate circuits. The picture to keep in mind is a triangle of voltages: three arrows from its centre to its corners, and three more along its sides.

## Balanced voltages

A set of three sinusoidal voltages is **balanced** when they have the same frequency, the same amplitude and phases $120^\circ$ apart. We use [phasors](../../electromagnetism/circuits/phasors.md) with root-mean-square (rms) magnitudes, in $\mathrm{V}$, and write $\mathrm{j}$ for the imaginary unit because $i$ is a current. With phase $a$ as the reference and $V_p$ the common rms value,

$$
V_a = V_p, \qquad V_b = V_p\,e^{-\mathrm{j}120^\circ}, \qquad V_c = V_p\,e^{+\mathrm{j}120^\circ} .
$$

The peaks occur in the order $a$, $b$, $c$; this is the **phase sequence**. Swapping any two wires reverses it, and with it the direction of rotation of an [induction motor](../electrical-machines/induction-motors.md).

The three phasors sum to zero:

$$
V_a + V_b + V_c = V_p\left[1 + 2\cos 120^\circ\right] = V_p\,(1 - 1) = 0 ,
$$

because $e^{-\mathrm{j}120^\circ} + e^{\mathrm{j}120^\circ} = 2\cos 120^\circ = -1$. The same holds for any balanced set, currents included.

## Star and delta

There are two natural ways to join three sources or three equal impedances. In the **star** (or wye) connection, one end of each element goes to a common point, the **neutral**, and the other end to a line wire. In the **delta** connection, the elements form a closed triangle and a line wire leaves each corner.

Two kinds of quantity must be kept apart. **Phase** quantities, $V_p$ and $I_p$, belong to one element of the star or delta. **Line** quantities are the voltage $V_L$ between two line wires and the current $I_L$ in one line wire.

**Star.** The current in an element continues into its line wire, so $I_L = I_p$. The voltage between lines $a$ and $b$ is a difference of two phase voltages:

$$
V_{ab} = V_a - V_b = V_p\left(1 - e^{-\mathrm{j}120^\circ}\right)
= V_p\left(\frac32 + \mathrm{j}\frac{\sqrt3}{2}\right) = \sqrt3\,V_p\,e^{\mathrm{j}30^\circ} .
$$

The modulus follows from $\sqrt{9/4 + 3/4} = \sqrt3$ and the angle from $\tan^{-1}(1/\sqrt3) = 30^\circ$. So $V_L = \sqrt3\,V_p$.

**Delta.** Each element is connected between two lines, so $V_L = V_p$. Let $I_{ab}$, $I_{bc}$ and $I_{ca}$ be the balanced currents in the elements of a load, each flowing from its first letter to its second. At corner $a$, [Kirchhoff's current law](nodal-and-mesh-analysis.md) with $I_{ca} = I_{ab}\,e^{\mathrm{j}120^\circ}$ gives

$$
I_a = I_{ab} - I_{ca} = I_{ab}\left(1 - e^{\mathrm{j}120^\circ}\right) = \sqrt3\,I_{ab}\,e^{-\mathrm{j}30^\circ} .
$$

So $I_L = \sqrt3\,I_p$. In short, the factor $\sqrt3$ appears in the voltage for a star and in the current for a delta.

A balanced delta of impedances $Z_\Delta$ can be replaced by a star that draws the same line currents. The delta draws $I_L = \sqrt3\,V_L/|Z_\Delta|$ and the star draws $I_L = V_L/(\sqrt3\,|Z_Y|)$. Setting them equal gives $Z_Y = Z_\Delta/3$; the angle must be the same, since in both connections the line current lags the phase-to-neutral voltage by the angle of the impedance.

![Left: the phase voltages (solid) point from the neutral to the corners of a triangle, and the line voltages (dashed) are its sides, longer by a factor of 1.73. Right: power in each phase of the star load of the worked example, at 50 Hz. Each phase pulsates between -0.53 kW and 4.80 kW, but the total stays at 6.40 kW.](../../../figures/electrical-engineering/circuit-analysis/three-phase-phasors-and-power.svg)

## Why the total power is constant

Let each element have an impedance of angle $\varphi$, so its current lags its voltage by $\varphi$. For an element whose voltage has phase $\theta = \omega t + \alpha$, with $\omega$ the angular frequency in $\mathrm{rad/s}$ and $\alpha$ equal to $0$, $-120^\circ$ or $+120^\circ$, the instantaneous power in $\mathrm{W}$ is

$$
p = \sqrt2\,V_p\cos\theta\;\sqrt2\,I_p\cos(\theta - \varphi)
= V_pI_p\left[\cos\varphi + \cos(2\theta - \varphi)\right] ,
$$

using $2\cos x\cos y = \cos(x-y) + \cos(x+y)$. The first term is the average, the [active power](../../electromagnetism/circuits/ac-power.md). The second oscillates at twice the supply frequency.

Now add the three phases. The oscillating terms have angles $2\omega t - \varphi + 2\alpha$, and $2\alpha$ takes the values $0$, $-240^\circ$ and $+240^\circ$. These are the same directions as $0$, $+120^\circ$ and $-120^\circ$. The three oscillating terms are therefore themselves a balanced set, and their sum is zero at every instant. What remains is

$$
p_\text{tot}(t) = 3V_pI_p\cos\varphi = P .
$$

In line quantities, a star has $V_p = V_L/\sqrt3$ and $I_p = I_L$, and a delta has $V_p = V_L$ and $I_p = I_L/\sqrt3$. Both give the same expressions for active power $P$ (in $\mathrm{W}$), reactive power $Q$ (in $\mathrm{var}$) and apparent power $S$ (in $\mathrm{V\,A}$):

$$
P = \sqrt3\,V_LI_L\cos\varphi, \qquad Q = \sqrt3\,V_LI_L\sin\varphi, \qquad S = \sqrt3\,V_LI_L .
$$

Here $\varphi$ is still the angle of the impedance, between *phase* voltage and *phase* current. It is not the angle between $V_{ab}$ and $I_a$, which differs by $30^\circ$.

The zero sum of the currents also saves conductor. Three separate single-phase circuits need six wires carrying $I$. The balanced system needs three wires with the same current, so with wires of the same resistance it loses half as much power by [Joule heating](../../electromagnetism/electric-current/joule-heating.md).

## Worked example

A supply with $V_L = 400\unit{V}$ feeds three equal impedances $Z = (16 + 12\,\mathrm{j})\unit{\Omega}$, so $|Z| = 20\unit{\Omega}$ and $\cos\varphi = 16/20 = 0.8$.

**In star**, one phase is enough. The voltage across each element is $V_p = 400/\sqrt3 = 230.9\unit{V}$, and

$$
I_L = I_p = \frac{230.9}{20} = 11.55\unit{A}, \qquad
P = \sqrt3 \times 400 \times 11.55 \times 0.8 = 6.40\unit{kW} .
$$

Check by the resistances alone: $3I_p^2R = 3 \times 11.55^2 \times 16 = 6.40\unit{kW}$. The reactive power is $4.80\unit{kvar}$ and the apparent power $8.00\unit{kV\,A}$.

**In delta**, the same impedances receive the full $400\unit{V}$. Now $I_p = 400/20 = 20\unit{A}$, $I_L = \sqrt3 \times 20 = 34.6\unit{A}$ and $P = 3 \times 20^2 \times 16 = 19.2\unit{kW}$. The line current and the power are both three times the star values, as $Z_Y = Z_\Delta/3$ predicts. This is the idea behind star-delta starting of motors: beginning in star reduces the line current, at the price of less torque.

As a limiting case, let $\varphi \to 90^\circ$ (pure inductances). The total power is then zero at every instant, although each phase still exchanges energy with the others and the line currents still flow.

## Unbalance and common mistakes

If the load is unbalanced, the currents no longer cancel and the phases must be solved one by one. Take a $230.9\unit{V}$ star source feeding resistors of $20$, $20$ and $80\unit{\Omega}$. With an ideal neutral wire, each keeps its own voltage, and the neutral carries $11.55 - 2.89 = 8.66\unit{A}$. If the neutral wire breaks, the star point of the load moves: the $20\unit{\Omega}$ resistors get $203.7\unit{V}$ each and the $80\unit{\Omega}$ resistor gets $307.9\unit{V}$. A lost neutral can therefore damage lightly loaded equipment.

- **Mixing line and phase values.** The voltage quoted for a three-phase supply is normally the line voltage. Using $3V_LI_L$ instead of $\sqrt3\,V_LI_L$ overestimates the power by a factor of $1.73$.
- **Adding rms values as plain numbers.** The magnitudes $11.55 + 11.55 + 11.55$ do not give the neutral current; the phasors do, and they give zero.
- **Trusting the neutral to be idle with nonlinear loads.** A third harmonic is shifted by $3 \times 120^\circ = 360^\circ$ between phases, so the three third harmonics are in step and add in the neutral instead of cancelling.
- **Forgetting the assumptions.** Constant total power needs balanced sinusoidal voltages and a balanced linear load in the steady state.

The per-phase method used here underlies the study of [transmission lines](../power-systems/power-transmission-lines.md), [synchronous machines](../electrical-machines/synchronous-machines.md) and [faults](../power-systems/faults-and-protection.md). The reactive power $Q$ found above can be reduced at the supply by [power factor correction](power-factor-correction.md).
