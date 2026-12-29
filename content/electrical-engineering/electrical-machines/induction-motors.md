---
id: electrical-engineering/electrical-machines/induction-motors
title: "Induction motors"
summary: "Slip, the per-phase equivalent circuit, the torque-speed curve and its maximum, and starting and speed control of the induction motor."
prerequisites: [electrical-engineering/circuit-analysis/three-phase-circuits, electrical-engineering/electrical-machines/power-transformers]
tags: [electrical-machines, induction-motor, slip, equivalent-circuit, torque-speed-curve]
aliases: ["motore asincrono", "motore a induzione", "macchina asincrona"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Induction motor"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Induction_motor
    license: CC-BY-SA-4.0
    note: "Compared: slip, synchronous speed, equivalent circuit, air-gap power split, Thévenin values, torque formula, maximum torque and its slip, low-slip limit, wound-rotor resistance control."
---

Three stator windings fed by a three-phase supply make a magnetic field that turns. Place inside it a rotor with closed conductors and no electrical connection. The field sweeps past the conductors and induces currents in them, and the field pulls on these currents. By Lenz's law the pull acts to reduce the relative motion that causes it, so the rotor is dragged after the field. It cannot quite catch up: at equal speeds nothing would be induced and the torque would vanish. The motor therefore runs slightly slower than the field, and this small difference, the **slip**, adjusts itself to the load. In the common **cage rotor** the conductors are bars joined by two end rings, with no brushes.

## Slip

A winding with $p$ pairs of poles, fed with [three-phase](../circuit-analysis/three-phase-circuits.md) currents at frequency $f$, makes a field that turns at the synchronous speed $\omega_s = 2\pi f/p$, in $\mathrm{rad/s}$. The derivation is in [synchronous machines](synchronous-machines.md). If the rotor turns at $\omega_r$, the slip is the dimensionless ratio

$$
s = \frac{\omega_s - \omega_r}{\omega_s}, \qquad \omega_r = (1 - s)\,\omega_s .
$$

At standstill $s = 1$, and at synchronous speed $s = 0$. The rotor sees the field pass at $\omega_s - \omega_r = s\omega_s$, so its currents have frequency $sf$. They make their own field, which turns at $s\omega_s$ relative to the rotor and hence at $s\omega_s + \omega_r = \omega_s$ relative to the stator. The two fields turn together at any rotor speed, which is why the torque is steady.

## The equivalent circuit of one phase

At standstill the motor is a [transformer](power-transformers.md) with an air gap and a shorted secondary. Let $E_2$ be the rms voltage induced in one rotor phase at standstill, $R_2$ its resistance and $X_2$ its leakage reactance at frequency $f$. At slip $s$ the flux passes at a fraction $s$ of the speed. The induced voltage becomes $sE_2$, and the reactance, proportional to frequency, becomes $sX_2$. With $\mathrm j$ the imaginary unit,

$$
I_2 = \frac{sE_2}{R_2 + \mathrm jsX_2} = \frac{E_2}{R_2/s + \mathrm jX_2} .
$$

Dividing by $s$ is the key step. The second form describes a circuit at the full voltage and at the stator frequency, in which rotation appears only as a changed resistance $R_2/s$. The stator adds its resistance $R_1$, its leakage reactance $X_1$ and the magnetising reactance $X_m$, exactly as in a transformer. From here on $R_2$, $X_2$ and $I_2$ are values referred to the stator, and iron losses are neglected.

![Equivalent circuit of one phase, with the rotor referred to the stator. Shaded boxes are reactances, empty boxes resistances. The mechanical load enters only through the slip s in the last resistance.](../../../figures/electrical-engineering/electrical-machines/induction-motor-equivalent-circuit.svg)

The power crossing the air gap in the three phases is the power absorbed by $R_2/s$:

$$
P_g = 3I_2^2\,\frac{R_2}{s} .
$$

The real rotor resistance turns $3I_2^2R_2 = sP_g$ into heat. The rest, $(1 - s)P_g$, is mechanical power. Dividing it by $\omega_r = (1 - s)\omega_s$ gives the electromagnetic torque:

$$
T = \frac{(1 - s)P_g}{(1 - s)\,\omega_s} = \frac{P_g}{\omega_s} .
$$

A fraction $s$ of the air-gap power is always lost in the rotor winding. Efficient running needs a small slip.

## The torque-speed curve

Replace the supply, $R_1$, $X_1$ and $X_m$ by their [Thévenin equivalent](../../electromagnetism/circuits/network-theorems.md) seen from the rotor branch:

$$
V_\text{th} = V_1\,\frac{X_m}{|R_1 + \mathrm j(X_1 + X_m)|}, \qquad
R_\text{th} + \mathrm jX_\text{th} = \frac{\mathrm jX_m\,(R_1 + \mathrm jX_1)}{R_1 + \mathrm j(X_1 + X_m)} ,
$$

where $V_1$ is the phase voltage. The current $I_2$ then follows from a single loop, and

$$
T = \frac{3}{\omega_s}\,\frac{V_\text{th}^2\,R_2/s}{(R_\text{th} + R_2/s)^2 + (X_\text{th} + X_2)^2} .
$$

For small slip $R_2/s$ dominates the denominator, and $T \approx 3V_\text{th}^2s/(\omega_sR_2)$: the torque is proportional to the slip. For large slip the reactances limit the current and the torque falls as $s$ grows.

To find the peak, write $r = R_2/s$ and $X = X_\text{th} + X_2$. The torque is proportional to $r/[(R_\text{th} + r)^2 + X^2]$. Its derivative with respect to $r$ vanishes when

$$
(R_\text{th} + r)^2 + X^2 - 2r\,(R_\text{th} + r) = 0 \quad\Rightarrow\quad r^2 = R_\text{th}^2 + X^2 .
$$

The slip at maximum torque is therefore $s_m = R_2/\sqrt{R_\text{th}^2 + X^2}$. Insert this $r$: the denominator becomes $2r(R_\text{th} + r)$, and

$$
T_\text{max} = \frac{3V_\text{th}^2}{2\omega_s\left(R_\text{th} + \sqrt{R_\text{th}^2 + X^2}\right)} .
$$

The rotor resistance has disappeared. It moves the peak along the speed axis but does not change its height. Both the peak and the starting torque scale with the square of the voltage.

![Torque and line current against speed for the motor of the example; the dots mark the working point. Doubling the rotor resistance moves the torque peak to a lower speed at the same height and raises the starting torque. Star connection at the start divides both torque and current by three.](../../../figures/electrical-engineering/electrical-machines/induction-motor-torque-speed.svg)

A load with constant torque settles stably on the steep part between the peak and synchronous speed: if the motor slows, its torque grows. Beyond the peak a slowdown reduces the torque, and the motor stalls.

## Worked example

A four-pole motor ($p = 2$) is fed at $400\unit{V}$ line voltage, $50\unit{Hz}$. Per phase of the equivalent star, $R_1 = 0.60\unit{\Omega}$, $R_2 = 0.50\unit{\Omega}$, $X_1 = X_2 = 1.20\unit{\Omega}$ and $X_m = 40\unit{\Omega}$. It turns at $1455$ revolutions per minute.

1. Synchronous speed: $60\cdot50/2 = 1500$ revolutions per minute, or $157.1\unit{rad/s}$. The slip is $45/1500 = 0.030$, and the rotor currents have a frequency of $1.5\unit{Hz}$.
2. Rotor branch: $R_2/s + \mathrm jX_2 = 16.67 + \mathrm j1.20\unit{\Omega}$. In parallel with $\mathrm j40\unit{\Omega}$ it gives $13.50 + \mathrm j6.63\unit{\Omega}$. Adding the stator, $Z = 14.10 + \mathrm j7.83\unit{\Omega}$, with $|Z| = 16.13\unit{\Omega}$.
3. Stator current: $(400/\sqrt3)/16.13 = 14.3\unit{A}$, with power factor $14.10/16.13 = 0.874$ lagging.
4. Input power: $3\cdot230.9\cdot14.32\cdot0.874 = 8675\unit{W}$. The stator copper loss is $3\cdot0.60\cdot14.32^2 = 369\unit{W}$, so $P_g = 8305\unit{W}$.
5. Torque: $8305/157.1 = 52.9\unit{N\,m}$. The rotor loss is $0.030\cdot8305 = 249\unit{W}$ and the mechanical power is $8056\unit{W}$.
6. With $250\unit{W}$ of friction and ventilation losses, the shaft receives $7806\unit{W}$ and the efficiency is $90\%$. Iron losses would lower it somewhat.

The Thévenin values are $V_\text{th} = 224.2\unit{V}$ and $0.565 + \mathrm j1.173\unit{\Omega}$. They give $s_m = 0.205$, that is $1193$ revolutions per minute, and $T_\text{max} = 160\unit{N\,m}$, three times the working torque. At standstill the torque is $70.9\unit{N\,m}$ but the current is $88.8\unit{A}$, $6.2$ times the working value.

## Starting and speed control

**Star-delta starting.** A motor built to run in delta is connected in star at first. The impedance seen by each line triples, so line current and torque drop to a third: here $29.6\unit{A}$ and $23.6\unit{N\,m}$. This suits loads that start easily, such as fans.

**Rotor resistance.** A wound rotor with slip rings allows resistance to be added outside. Doubling $R_2$ raises the starting torque here to $119\unit{N\,m}$ and lowers the current to $81\unit{A}$. Left in circuit, it would double the slip at any given torque, and with it the rotor heat.

**Variable frequency.** An [inverter](../power-electronics/inverters-and-pulse-width-modulation.md) changes $f$ and so the synchronous speed. The flux is roughly proportional to $V/f$, so the voltage is changed in proportion to keep the iron at its normal flux. At constant air-gap flux a given torque needs the same difference between synchronous and rotor speed. At $25\unit{Hz}$ the example motor would then turn at $750 - 45 = 705$ revolutions per minute with the same torque. At low frequency the voltage is raised a little to make up for the drop on $R_1$. Above the rated frequency the voltage usually cannot follow, the flux falls, and so does the peak torque.

## Checks, mistakes and limits

- **Dimensions.** $V^2/(\omega_sX)$ is $\mathrm{W/(rad/s) = N\,m}$.
- **Limiting case.** For $s \to 0$ the resistance $R_2/s$ grows without limit, $I_2$ and the torque vanish, and only the magnetising current remains, here $5.6\unit{A}$. An unloaded motor therefore has a very low power factor.
- **"The rated speed is the synchronous speed."** A two-pole or four-pole motor runs slightly below $3000$ or $1500$ revolutions per minute at $50\unit{Hz}$.
- **"High starting current means high starting torque."** At standstill the rotor current is mostly reactive. Here $6.2$ times the current gives $1.3$ times the torque.
- **Treating all of $R_2/s$ as heat.** The part $R_2$ is heat; the part $R_2(1 - s)/s$ represents mechanical power.
- **Negative slip.** If the shaft is driven above synchronous speed, $P_g$ changes sign and the machine generates. It still draws reactive power for its magnetisation, which [capacitors](../circuit-analysis/power-factor-correction.md) can supply.

The parameters are taken as constant. In real cage rotors the currents crowd towards the top of the bars at high slip, which raises $R_2$ at starting, and leakage paths saturate at large currents. The circuit describes balanced steady states; fast changes of speed or load need a dynamic model.
