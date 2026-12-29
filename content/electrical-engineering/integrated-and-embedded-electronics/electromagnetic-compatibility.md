---
id: electrical-engineering/integrated-and-embedded-electronics/electromagnetic-compatibility
title: "Electromagnetic compatibility"
summary: "How circuits disturb each other by conduction, capacitive and inductive coupling and radiation, and how layout, filtering and shielding limit it."
prerequisites: [electromagnetism/induction/self-and-mutual-inductance, electromagnetism/electrostatics-in-vacuum/capacitance, electromagnetism/circuits/electric-filters]
tags: [electromagnetic-compatibility, interference, crosstalk, shielding, grounding]
aliases: [compatibilità elettromagnetica, interferenza elettromagnetica, disturbi elettromagnetici]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Electromagnetic compatibility"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electromagnetic_compatibility
    license: CC-BY-SA-4.0
    note: "Checked in words: emission, susceptibility, immunity, the source-path-victim model, the four coupling mechanisms, and grounding, filtering and shielding as controls."
---

A circuit diagram shows the connections that the designer wanted. The real circuit has others. Two wires that run side by side form a small capacitor. Two current loops form a small transformer. A ground track has resistance and inductance, and a long cable is an antenna. Through these invisible components one circuit puts voltages into another. **Electromagnetic compatibility** (EMC) is the ability of a device to work correctly among others without disturbing them. It has two sides: **emission**, what the device sends out, and **immunity**, what it can withstand. Every problem has three elements, a *source*, a *path* and a *victim*, and it is solved by acting on any one of them.

## Four paths

The figure shows a source circuit, driven by $V_1$, and a victim circuit with its own signal $V_2$. They share a return conductor.

![Left: a source circuit and a victim circuit with a shared return, coupled by the return impedance Z, the capacitance between the wires and the mutual inductance of the loops. Right: noise voltage by capacitive coupling, relative to the source, for a coupling capacitance of 1 pF, a capacitance to the return of 10 pF and two values of the victim resistance. The dotted line is the limit at high frequency.](../../../figures/electrical-engineering/integrated-and-embedded-electronics/coupling-paths-and-capacitive-noise.svg)

- **Conduction**: the source current flows through a conductor that the victim uses too.
- **Capacitive coupling**: the electric field of the source wire drives current through the capacitance $C_{12}$ between the wires.
- **Inductive coupling**: the magnetic field of the source loop induces a voltage in the victim loop through the mutual inductance $M$.
- **Radiation**: at distances larger than about $\lambda/2\pi$, where $\lambda$ is the wavelength, the coupling is by electromagnetic waves.

The first three are treated with circuit laws, which is valid when the circuits are much smaller than $\lambda$.

## How large is each disturbance?

**Conduction.** Let the shared return have resistance $R_g$ and inductance $L_g$. The source current $I_1$ produces along it the voltage

$$
V_N = R_gI_1 + L_g\frac{\dd I_1}{\dd t} ,
$$

which adds to the victim's signal. For fast edges the second term usually dominates.

**Capacitive coupling.** Take sinusoidal signals of angular frequency $\omega$, in $\mathrm{rad/s}$, with $\mathrm{j}$ the imaginary unit. The victim wire has a capacitance $C_{2g}$ to the return and a resistance $R$ to it, which is the parallel combination of its driver and its load. The current arriving through $C_{12}$ leaves through $R$ and $C_{2g}$:

$$
\mathrm{j}\omega C_{12}(V_1 - V_N) = \frac{V_N}{R} + \mathrm{j}\omega C_{2g}V_N .
$$

Collecting $V_N$,

$$
\frac{V_N}{V_1} = \frac{\mathrm{j}\omega RC_{12}}{1 + \mathrm{j}\omega R(C_{12} + C_{2g})} .
$$

This is a [high-pass filter](../../electromagnetism/circuits/electric-filters.md). At low frequency $V_N \approx \mathrm{j}\omega RC_{12}V_1$, proportional to frequency and to the resistance of the victim. At high frequency the result is $C_{12}/(C_{12} + C_{2g})$, a [capacitive](../../electromagnetism/electrostatics-in-vacuum/capacitance.md) divider in which $R$ no longer matters.

If $V_1$ rises linearly by $\Delta V$ in a time $t_r$, the current into the node is constant and $V_N$ charges exponentially with time constant $\tau = R(C_{12} + C_{2g})$. Its peak, at the end of the edge, is

$$
V_{N,\text{peak}} = RC_{12}\frac{\Delta V}{t_r}\left(1 - e^{-t_r/\tau}\right) .
$$

**Inductive coupling.** By the definition of [mutual inductance](../../electromagnetism/induction/self-and-mutual-inductance.md), the voltage induced around the victim loop has magnitude

$$
V_N = M\,\frac{\dd I_1}{\dd t} .
$$

It acts in series in the loop and does not depend on the resistance of the victim. $M$ is proportional to the area of the victim loop, if the field is nearly uniform over it.

**Radiation.** A loop of area $A$ carrying a current $I$ at frequency $f$ is a magnetic dipole of moment $IA$. In the direction of maximum radiation, at a large distance $r$ in free space, its electric field is $\mu_0\omega^2IA/(4\pi cr)$. With $\omega = 2\pi f$,

$$
E_\text{loop} = \frac{\pi\mu_0}{c}\,\frac{f^2IA}{r} = 1.32\times10^{-14}\,\frac{f^2IA}{r} \quad\text{(SI units)} .
$$

A straight wire of length $\ell \ll \lambda$ with a uniform current is an [electric dipole](../../electromagnetism/radiation/oscillating-dipole-radiation.md) of moment $I\ell/\omega$. Its field is $\mu_0\omega I\ell/(4\pi r)$, that is

$$
E_\text{wire} = \frac{\mu_0}{2}\,\frac{fI\ell}{r} = 6.28\times10^{-7}\,\frac{fI\ell}{r} \quad\text{(SI units)} .
$$

The two cases have names. In a **differential-mode** current the outgoing and returning currents are equal and close together, and their fields nearly cancel; what is left is the loop formula. A **common-mode** current flows in the same direction in all the conductors of a cable and returns by another route, such as stray capacitance to the surroundings. Nothing nearby cancels its field.

## Worked example: one digital edge

A logic output switches by $3.3\unit{V}$ in $t_r = 2.0\unit{ns}$ and its current changes by $20\unit{mA}$ in the same time, so $\dd V/\dd t = 1.65\times10^9\unit{V/s}$ and $\dd I/\dd t = 1.0\times10^7\unit{A/s}$.

- **Shared return** with $L_g = 10\unit{nH}$: $V_N = 10^{-8}\cdot10^7 = 0.10\unit{V}$.
- **Capacitance** $C_{12} = 1.0\unit{pF}$, $C_{2g} = 10\unit{pF}$, $R = 1.0\unit{k\Omega}$: $\tau = 11\unit{ns}$ and $V_{N,\text{peak}} = 1.65\,(1 - e^{-0.182}) = 0.27\unit{V}$. This is close to the divider limit $3.3/11 = 0.30\unit{V}$. With $R = 50\unit{\Omega}$, $\tau = 0.55\unit{ns}$ and the peak is $0.080\unit{V}$.
- **Mutual inductance** $M = 2.0\unit{nH}$: $V_N = 0.020\unit{V}$ for either resistance.

These disturbances would be tolerated by the [CMOS inverter](cmos-logic-gates.md) with a $1.8\unit{V}$ supply, whose margin is $0.788\unit{V}$. They would be serious for a 12-bit converter whose step is about $1\unit{mV}$.

Now radiation at $f = 100\unit{MHz}$, observed at $r = 3.0\unit{m}$. A loop of $5.0\unit{cm^2}$ with $1.0\unit{mA}$ gives $E = 22\unit{\mu V/m}$. A cable $0.30\unit{m}$ long, one tenth of the wavelength, with a common-mode current of only $5.0\unit{\mu A}$ gives $31\unit{\mu V/m}$. A current 200 times smaller produces the larger field.

## Reducing the coupling

The formulas say what to change.

- **At the source:** make edges no faster than needed. A trapezoidal wave has a spectrum that falls more steeply above about $1/(\pi t_r)$, here $159\unit{MHz}$. Slower edges lower this corner.
- **Return path:** put a continuous ground plane under the signal tracks. At high frequency the return current flows mainly in the plane just below the track, so loop areas, $L_g$, $M$ and $E_\text{loop}$ all fall together. A slot in the plane forces the current around it and undoes the benefit.
- **Decoupling:** a capacitor close to each chip supplies the fast current pulses, so that they do not travel along the supply tracks.
- **Separation and impedance:** more distance lowers $C_{12}$ and $M$. A low $R$ helps against capacitive coupling. A balanced pair of wires receives nearly the same disturbance on both, and the receiver takes the difference.
- **Filtering:** series inductance and shunt capacitance where cables enter the box block conducted noise. A common-mode choke impedes the common-mode current while its two windings cancel the flux of the signal current.
- **Shielding:** a conducting screen connected to the return intercepts the electric field, even at one end alone. Against magnetic coupling a cable shield generally needs both ends connected, so that a return current can flow in it. A thick metal wall attenuates waves because of the [skin effect](../../electromagnetism/electromagnetic-waves/waves-in-conductors.md); in practice slots and cable openings are often the weak points.

## Checks, mistakes and limits

- **Dimensions.** $RC_{12}\Delta V/t_r$ is $\mathrm{\Omega\cdot F\cdot V/s = V}$, because $\mathrm{\Omega\,F = s}$. For a very slow edge, $t_r \gg \tau$, the peak tends to $RC_{12}\Delta V/t_r$. For $t_r \to 0$ it tends to the capacitive divider.
- **Electric or magnetic?** If the noise falls when the resistance of the victim is reduced, the coupling is probably capacitive. If it hardly changes, inductive coupling or a shared return is likely.
- **"Ground is zero volts."** It is a conductor with impedance. Two points of it differ by $V_N$ as soon as current flows between them.
- **"Interference depends on the clock frequency."** The rise time counts as much: a slow clock with fast edges has strong high harmonics.
- **Limits.** The radiation formulas assume small sources in free space. Reflection from a floor can nearly double the field, and a cable near a half wavelength long radiates differently. Legal limits on emission are defined by standards, with prescribed distances, receivers and bandwidths, so estimates like these guide a design but do not replace a test.

The same coupling between adjacent long lines is treated with [transmission lines](../../electromagnetism/electromagnetic-waves/transmission-lines.md), and the switching circuits of [buck converters](../power-electronics/buck-converter.md) are common sources.
