---
id: electrical-engineering/power-electronics/power-semiconductor-switches
title: "Power semiconductor switches"
summary: "Diodes, MOSFETs, IGBTs and thyristors used as switches: conduction and switching losses, safe operating area and wide-bandgap devices."
prerequisites: [electromagnetism/electronics/transistors, electromagnetism/electronics/diodes]
tags: [power-electronics, mosfet, igbt, switching-losses, wide-bandgap]
aliases: [interruttori a semiconduttore di potenza, dispositivi a semiconduttore di potenza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Power semiconductor device"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Power_semiconductor_device
    license: CC-BY-SA-4.0
    note: "Compared: majority and minority carrier devices, IGBT tail current, thyristor turn-off, superjunction principle, silicon carbide. The loss formulas are not in the article."
  - title: "Power MOSFET"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Power_MOSFET
    license: CC-BY-SA-4.0
    note: "Compared: on-resistance against breakdown voltage, body diode, fast switching without stored carriers, overvoltage from stray inductance, limits of the safe operating area."
---

Converters control large powers by connecting and disconnecting parts of a circuit thousands of times a second. An ideal switch would do this without any loss: closed, it has no voltage across it; open, it carries no current. In both states the product of voltage and current is zero.

A semiconductor device comes close to this ideal, but it differs in three ways. When closed it keeps a small voltage, so it heats up while it conducts. When it changes state, it spends a short time with a large voltage *and* a large current, so every transition costs energy. And it survives only within limits of voltage, current and temperature. Choosing a power switch means balancing these three facts.

## The main devices

- **Diode.** It has no control terminal: the circuit turns it on and off. A [junction diode](../../electromagnetism/electronics/diodes.md) made for high voltage has a wide, lightly doped layer that is flooded with electrons and holes in conduction. This charge must be removed before the diode can block, so a reverse current flows briefly. This is **reverse recovery**. A Schottky diode conducts by majority carriers and has almost none.
- **MOSFET.** The gate voltage opens or closes a channel, as described in [transistors](../../electromagnetism/electronics/transistors.md). Fully on, it behaves as a resistance $R_\text{on}$. No charge is stored in its conducting layer, so it switches fast. Its structure usually contains a body diode, so an ordinary power MOSFET blocks voltage in one direction only.
- **IGBT.** It has an insulated gate like a MOSFET, but it also injects holes into the thick layer that holds the voltage. The added carriers lower the resistance of that layer, at the price of a voltage threshold and of a charge that takes time to disappear at turn-off, the **tail current**.
- **Thyristor.** A gate pulse turns it on, and it then stays on by itself. An ordinary thyristor turns off only when the external circuit brings the current below a small holding value and gives the device time to recover. It suits very large powers at mains frequency.

## Conduction loss

Let $i$ be the current through the closed switch (in $\mathrm{A}$) and $v_\text{on}$ the voltage left across it (in $\mathrm{V}$). The mean **conduction loss** over a period $T$ is the mean of $v_\text{on}i$ during the on time.

For a MOSFET, $v_\text{on} = R_\text{on}i$. For an IGBT or a diode a straight line is a useful approximation, $v_\text{on} = V_0 + r\,i$, with a threshold $V_0$ (in $\mathrm{V}$) and a slope resistance $r$ (in $\Omega$). Taking means gives

$$
P_\text{cond} = R_\text{on}I_\text{rms}^2 \quad\text{(MOSFET)}, \qquad
P_\text{cond} = V_0I_\text{avg} + r\,I_\text{rms}^2 \quad\text{(IGBT, diode)} ,
$$

where $I_\text{avg}$ and $I_\text{rms}$ are the mean and rms values of the switch current over the *whole* period. If the switch carries a constant current $I$ for a fraction $D$ of the period, then $I_\text{avg} = DI$ and $I_\text{rms}^2 = DI^2$. The MOSFET loss grows with the square of the current, while the threshold term grows only in proportion to it. This favours the IGBT at large currents.

## Switching loss

Most converters switch an inductive current that cannot change in a few nanoseconds. Let this current be $I$, and let a diode carry it while the switch is open. The switch blocks the supply voltage $V$. Treat the diode as ideal and the transitions as straight lines.

At turn-on the switch current rises from zero to $I$ in a time $t_1$. Until it reaches $I$, the diode still carries the rest of the current and stays forward biased, so the full voltage $V$ remains across the switch. Then the voltage falls to nearly zero in a time $t_2$, while the current stays at $I$. The energy lost is

$$
E_\text{on} = \int_0^{t_1} V\,I\,\frac{t}{t_1}\,\dd t + \int_0^{t_2} V\left(1 - \frac{t}{t_2}\right) I\,\dd t
= \frac12VI\,t_1 + \frac12VI\,t_2 .
$$

With $t_\text{on} = t_1 + t_2$ this is $E_\text{on} = \tfrac12VI\,t_\text{on}$. Turn-off runs in the opposite order, voltage first and current after, and gives $E_\text{off} = \tfrac12VI\,t_\text{off}$. Both energies are spent once per period, so at a switching frequency $f$ (in $\mathrm{Hz}$) the **switching loss** is

$$
P_\text{sw} = f\,(E_\text{on} + E_\text{off}) = \tfrac12VI\,(t_\text{on} + t_\text{off})\,f .
$$

**Dimensions:** $\mathrm{V\cdot A\cdot s\cdot s^{-1}} = \mathrm{W}$. **Limiting cases:** the loss vanishes for instantaneous transitions and for $f \to 0$, where only conduction loss is left. The formula leaves out the recovery charge of the diode, which adds to the turn-on loss, and the energy stored in the capacitance of the switch.

![Top: turn-on of a switch that takes over 20 A at 400 V in 40 ns; the shaded energy is 0.16 mJ. Bottom left: total loss of the MOSFET and the IGBT of the example against frequency. Bottom right: safe operating area of an illustrative 650 V, 60 A device; the turn-on path leaves the DC area for some tens of nanoseconds but stays inside the pulse area.](../../../figures/electrical-engineering/power-electronics/switch-losses-and-safe-area.svg)

## Worked example: MOSFET or IGBT?

A switch must carry $I = 20\unit{A}$ for half of each period, $D = 0.5$, and block $V = 400\unit{V}$. Two illustrative devices are available.

- The MOSFET has $R_\text{on} = 0.10\unit{\Omega}$ at its working temperature, $t_\text{on} = 40\unit{ns}$ and $t_\text{off} = 50\unit{ns}$.
- The IGBT has $V_0 = 0.90\unit{V}$, $r = 30\unit{m\Omega}$ and a total switching energy of $0.90\unit{mJ}$ per period under these conditions.

**Conduction.** The MOSFET loses $0.10\times0.5\times20^2 = 20\unit{W}$. The IGBT loses $0.90\times10 + 0.030\times200 = 15\unit{W}$.

**Switching.** The MOSFET energy per period is $\tfrac12\times400\times20\times90\times10^{-9} = 0.36\unit{mJ}$.

**Comparison.** The total losses are equal when $20 + 0.36\times10^{-3}f = 15 + 0.90\times10^{-3}f$, which gives $f = 5/(0.54\times10^{-3}) = 9.3\unit{kHz}$. Below this frequency the IGBT is better, and above it the MOSFET. At $100\unit{kHz}$ the MOSFET loses $56\unit{W}$ and the IGBT $105\unit{W}$.

**Temperature.** Suppose that the total thermal resistance from the chip to the air is $R_\theta = 1.2\unit{K/W}$ and the air is at $40\,^\circ\mathrm{C}$. In the steady state the junction temperature is $T_j = T_a + R_\theta P$, as in a [thermal resistance network](../../energy-engineering/engineering-heat-transfer/thermal-resistance-networks.md). At $100\unit{kHz}$ the MOSFET reaches $107\,^\circ\mathrm{C}$. The IGBT would reach $166\,^\circ\mathrm{C}$, above a limit of $150\,^\circ\mathrm{C}$ that is common for silicon devices.

## Safe operating area

The **safe operating area** is the region of voltage and current in which a device can work without damage. On logarithmic axes it has four main borders: the on-resistance at low voltage, the peak current, the dissipated power, and the breakdown voltage. The power border is a line $vi = \text{constant}$, set by the temperature the junction may reach. A short pulse heats the chip less than a steady current does, so the border moves outwards as the pulse gets shorter.

During the turn-on above, the operating point passes through $400\unit{V}$ and $20\unit{A}$, which is $8\unit{kW}$. The device in the figure could stand only $250\unit{W}$ continuously, yet the passage is safe because it is so short. At turn-off, the rapid fall of current in stray inductance $L_s$ adds a voltage $L_s|\dd i/\dd t|$ to the supply. With $20\unit{nH}$ and $20\unit{A}$ falling in $20\unit{ns}$ it is $20\unit{V}$. This is one reason why a device is rated well above the supply voltage.

## Wide-bandgap devices

To block a voltage $V_B$, a device needs a lightly doped **drift layer**. For a one-sided junction the field falls linearly from the critical value $E_c$ to zero across the thickness $W$, so $V_B = E_cW/2$. Gauss's law gives the doping, $qN = \varepsilon E_c/W$, where $q$ is the elementary charge and $\varepsilon$ the permittivity. With electron mobility $\mu$, the resistance of the layer times its area is

$$
R_\text{on}A = \frac{W}{q\mu N} = \frac{W^2}{\mu\varepsilon E_c} = \frac{4V_B^2}{\mu\varepsilon E_c^3} .
$$

The critical field enters as a cube. Silicon carbide and gallium nitride have a wider bandgap than silicon and critical fields roughly ten times higher. For the same voltage their drift layer can be about ten times thinner and far less resistive, so a chip of equal resistance is smaller, has less capacitance and switches faster. In silicon carbide, MOSFETs are practical at voltages where silicon would need an IGBT. Silicon superjunction MOSFETs, which balance charge in alternating columns, do better than this formula, because their field is not one-dimensional.

## Common mistakes

- **Comparing devices by on-resistance alone.** A larger chip has less resistance but more capacitance and charge, so it switches with more loss.
- **Using the data-sheet resistance at $25\,^\circ\mathrm{C}$.** The on-resistance of a silicon MOSFET rises markedly as it heats up.
- **Making transitions as fast as possible.** Fast edges cause overvoltage and [electromagnetic interference](../integrated-and-embedded-electronics/electromagnetic-compatibility.md).
- **Forgetting the diode.** Its conduction and recovery can cost as much as the switch itself.

These devices are put to work in the [buck converter](buck-converter.md) and in [inverters](inverters-and-pulse-width-modulation.md). Thyristors and diodes also serve in rectifiers connected to the mains.
