---
id: electrical-engineering/power-systems/faults-and-protection
title: "Faults and protection"
summary: "Short-circuit currents, symmetrical components for unbalanced faults, and the relays, breakers and fuses that isolate a fault."
prerequisites: [electrical-engineering/power-systems/power-flow-analysis, electrical-engineering/electrical-machines/synchronous-machines]
tags: [power-systems, short-circuit, symmetrical-components, protection-relay, circuit-breaker]
aliases: ["guasti e protezioni", "corrente di cortocircuito", "componenti simmetriche"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Symmetrical components"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Symmetrical_components
    license: CC-BY-SA-4.0
    note: "Checked: definition of the positive, negative and zero sequence sets, the 120-degree operator, zero-sequence current and earth faults, a delta winding as an open circuit for zero sequence."
---

A branch falls on a line, or the insulation of a cable gives way. A path of very low impedance now joins conductors that should be separate, and the current is limited only by the impedance of the grid itself. This is a **fault**. It can be many times larger than the normal current. It heats the conductors, pushes them apart with strong magnetic forces, feeds an arc at the point of the fault and pulls down the voltage of the neighbourhood.

The grid cannot prevent every fault, so it must remove them. Two questions follow. How large is the current, so that the equipment can withstand and interrupt it? And how can a device far from the fault recognise it, and disconnect the smallest possible part of the grid?

## The balanced short circuit

The simplest case is a short circuit of all three phases together. The system stays balanced, so one phase is enough. By [Thévenin's theorem](../../electromagnetism/circuits/network-theorems.md), the grid seen from the fault is a voltage $E$, the voltage there before the fault, in series with an impedance $Z_1$. The fault current is

$$
I_f = \frac{E}{Z_1} .
$$

In [per-unit](power-flow-analysis.md) values $E \approx 1$, so the current is about $1/|Z_1|$ times the base current. The **fault level** $\sqrt3\,V_LI_f$, with $V_L$ the rated line voltage, equals $S_b/|Z_1|$ for a base power $S_b$. It is a measure of how strong the grid is at that point.

Near a [synchronous generator](../electrical-machines/synchronous-machines.md) the current changes with time. Just after the fault, currents induced in the rotor oppose the change of flux, and the machine acts as a small **subtransient reactance**. With a typical order of magnitude of $0.2\unit{p.u.}$ an unloaded machine starts at about 5 times its rated current. The induced currents then die out, and the synchronous reactance takes over. For a machine with $X_s = 1.2\unit{p.u.}$ the final value is only $0.83$ times the rated current, if the excitation stays as it was at no load.

There is also an offset. The current in an inductive circuit cannot jump, so a decaying direct component is added to the alternating one. If the fault starts at the worst moment, the first peak approaches

$$
\hat I = \sqrt2\,I_f\left(1 + e^{-\pi R/X}\right),
$$

where $R/X$ is the resistance to reactance ratio of the circuit. This follows from a direct component that starts at $\sqrt2I_f$ and decays with the time constant $L/R = X/(\omega R)$, evaluated half a period after the start. Equipment must withstand the forces at this peak.

## Symmetrical components

Most faults are not balanced: one conductor touches earth, or two touch each other. The phases then carry different currents, and the one-phase method fails. The way out is to write any three phasors as the sum of three *balanced* sets. Let $a = e^{\mathrm j120^\circ}$, with $\mathrm j$ the imaginary unit. Multiplying by $a$ turns a phasor by $120^\circ$, and $1 + a + a^2 = 0$. Write

$$
\begin{aligned}
I_a &= I_0 + I_1 + I_2, \\
I_b &= I_0 + a^2I_1 + aI_2, \\
I_c &= I_0 + aI_1 + a^2I_2 .
\end{aligned}
$$

- $I_1$ is the **positive sequence**: a balanced set in the normal order $a$, $b$, $c$.
- $I_2$ is the **negative sequence**: a balanced set in the reverse order.
- $I_0$ is the **zero sequence**: three equal phasors.

To invert, add the three equations: $I_a + I_b + I_c = 3I_0$. Multiply the second by $a$ and the third by $a^2$ before adding, and only $3I_1$ survives, since $a^3 = 1$. With the factors exchanged, only $3I_2$ survives:

$$
I_0 = \tfrac13(I_a + I_b + I_c), \quad
I_1 = \tfrac13(I_a + aI_b + a^2I_c), \quad
I_2 = \tfrac13(I_a + a^2I_b + aI_c) .
$$

In a network whose three phases are built alike, currents of one sequence cause voltage drops of that sequence only. The problem splits into three separate one-phase circuits with impedances $Z_1$, $Z_2$ and $Z_0$. Only the positive one contains a source, because generators produce a balanced voltage. For lines and transformers $Z_2 = Z_1$. The zero sequence is different: the three currents add up to $3I_0$, which needs a return path through a neutral or earth. A delta winding or an unearthed star blocks it.

## A phase-to-earth fault

Let phase $a$ touch earth through an impedance $Z_f$, and neglect the load. Then $I_b = I_c = 0$, and the inverse formulas give at once

$$
I_0 = I_1 = I_2 = \tfrac13I_a .
$$

The voltages at the fault are $V_1 = E - Z_1I_1$, $V_2 = -Z_2I_2$ and $V_0 = -Z_0I_0$. Their sum is the voltage of phase $a$, which equals $Z_fI_a = 3Z_fI_1$. Hence

$$
I_a = 3I_1 = \frac{3E}{Z_1 + Z_2 + Z_0 + 3Z_f} .
$$

Equal currents mean that the three sequence circuits are connected **in series**. For a fault between two phases, similar steps give $I_0 = 0$ and $I_2 = -I_1$, and with $Z_2 = Z_1$ and no fault impedance the current is $\sqrt3/2 = 0.87$ times the balanced one.

![Top: sequence circuits in series for a phase-to-earth fault. Bottom left: at the busbar of the example the three sequence currents (1, 2, 0) add up in phase a and cancel in phases b and c. Bottom right: operating time of two relays in series, relay A at the substation and relay B 5 km away. For a fault at B, relay A would act 0.31 s later and leaves B time to clear it.](../../../figures/electrical-engineering/power-systems/sequence-networks-and-relay-grading.svg)

## Worked example

A $40\unit{MVA}$, $110/20\unit{kV}$ transformer has a reactance of 12%. Its $20\unit{kV}$ star point is earthed directly, and its $110\unit{kV}$ side is in delta. The grid behind it has a fault level of $2000\unit{MVA}$. Neglect resistances. With $S_b = 40\unit{MVA}$ the grid contributes $40/2000 = 0.02$, so $Z_1 = Z_2 = \mathrm j0.14$. The delta keeps the zero sequence of the $20\unit{kV}$ side out of the $110\unit{kV}$ grid, so $Z_0 = \mathrm j0.12$. The base current at $20\unit{kV}$ is $1.155\unit{kA}$.

1. **Balanced fault at the busbar:** $1.155/0.14 = 8.25\unit{kA}$, a fault level of $286\unit{MVA}$. With $X/R = 15$ the first peak would reach $21\unit{kA}$.
2. **Phase to earth at the busbar:** $3/(0.14 + 0.14 + 0.12) = 7.5\unit{p.u.} = 8.66\unit{kA}$, *more* than the balanced fault, because $Z_0 < Z_1$.
3. **Five kilometres along a line** of $0.35\unit{\Omega/km}$: the base impedance is $20^2/40 = 10\unit{\Omega}$, so the line adds $0.175$. The balanced fault current is $1.155/0.315 = 3.67\unit{kA}$.
4. **Phase to earth at the same place**, with a zero-sequence line reactance three times the positive one, $0.525$: $Z_0 = \mathrm j0.645$ and the current is $3\times1.155/1.275 = 2.72\unit{kA}$, now less than the balanced one.

**Check.** For case 2, $V_1 = 1 - 0.35 = 0.65$, $V_2 = -0.35$ and $V_0 = -0.30$. The sum is zero, as it must be at a direct contact with earth.

A resistance $R_n$ between the star point and earth carries $3I_0$, so it enters $Z_0$ as $3R_n$. Here $38.5\unit{\Omega}$ would limit the earth-fault current at the busbar to $300\unit{A}$.

## Detecting and clearing the fault

A **fuse** detects and interrupts in one part: a thin conductor melts. It is cheap and fast at high currents, but it must be replaced. At higher powers the tasks are divided. Instrument transformers measure, a **relay** decides, and a **circuit breaker** interrupts. The breaker separates its contacts, an arc forms, and it is extinguished as the alternating current passes through zero.

Protection should be selective: the breaker nearest to the fault opens first. Three principles are common.

- **Overcurrent with inverse time.** The larger the current, the sooner the relay acts. A standard curve is $t = 0.14\,k/[(I/I_s)^{0.02} - 1]$ in seconds, with setting current $I_s$ and time multiplier $k$. Let relay B, $5\unit{km}$ away, have $I_s = 200\unit{A}$ and $k = 0.1$, and relay A at the substation $400\unit{A}$ and $0.175$. At $3.67\unit{kA}$ B acts after $0.23\unit{s}$ and A would act after $0.54\unit{s}$. If B fails, A is the backup.
- **Distance.** The ratio of voltage to current at the relay is the impedance of the line up to the fault. If it is below a set value, the fault lies within reach. The first zone usually covers about 80% of the line, so that measuring errors do not reach beyond its end.
- **Differential.** The currents entering and leaving a transformer or a busbar are compared. A difference means a fault inside. This is fast and selective, but it covers only its own zone.

## Common mistakes and limits

- **Expecting the balanced fault to be always the worst.** The example shows a phase-to-earth current that exceeds it.
- **Forgetting the factor 3.** The current in the neutral is $3I_0$.
- **Using only the rms current for the breaker.** The first peak decides the mechanical forces.
- **Relying on overcurrent alone.** An earth fault through a high resistance may draw less than the load current. The zero-sequence current, close to zero in normal operation, reveals it.
- **Assuming that inverters behave as generators.** Their electronics limit the current to little more than the rated value, so relays based on large currents may not respond.

The calculation neglects load currents and the resistance of the arc. Protection of people, at currents far below those discussed here, is the subject of [electrical safety and earthing](electrical-safety-and-earthing.md).
