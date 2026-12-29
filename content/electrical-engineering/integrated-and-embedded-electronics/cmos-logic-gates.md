---
id: electrical-engineering/integrated-and-embedded-electronics/cmos-logic-gates
title: "CMOS logic gates"
summary: "Complementary transistor pairs as switches, the inverter transfer curve and noise margins, switching delay, and static and dynamic power."
prerequisites: [electromagnetism/electronics/transistors, electromagnetism/electronics/digital-electronics]
tags: [cmos, logic-gates, noise-margin, propagation-delay, dynamic-power]
aliases: [porte logiche CMOS, invertitore CMOS]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "CMOS"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/CMOS
    license: CC-BY-SA-4.0
    note: "Compared: inverter and NAND operation, series-parallel duality, dynamic power αCV²f, short-circuit current, subthreshold leakage. Not covered there: noise margins and delay formulas."
---

A logic gate must connect its output firmly to one of two voltages: the supply, meaning 1, or ground, meaning 0. Imagine two switches in series between supply and ground, with the output at the point between them. If the two switches always do the opposite of each other, the output is always connected to one side, and there is never a closed path from supply to ground while the input is steady. **CMOS** (complementary metal-oxide-semiconductor) logic builds these switches from two opposite types of [transistor](../../electromagnetism/electronics/transistors.md). An n-channel MOSFET conducts when its gate voltage is high, a p-channel one when it is low, so one input wire can drive both. A CMOS gate therefore takes energy from the supply mainly when it switches.

## Complementary switches

An n-channel transistor with its source at ground conducts when its gate voltage exceeds the threshold $V_{Tn} > 0$, in volts. A p-channel transistor with its source at the supply $V_{DD}$ conducts when its gate is below $V_{DD}$ by more than $|V_{Tp}|$. In the inverter, on the left of the figure, both gates are joined to the input:

- input at $V_{DD}$: the n transistor is on, the p transistor is off, and the output is at 0;
- input at 0: the p transistor is on, the n transistor is off, and the output is at $V_{DD}$.

Larger gates replace each switch by a network. In the two-input NAND gate the n transistors are in series, so the output is pulled down when A **and** B are high. The p transistors are in parallel, so it is pulled up when A **or** B is low. The two conditions are exact opposites by [De Morgan's law](../../computer-architecture/digital-logic/boolean-algebra-and-logic-gates.md). In general, series in one network becomes parallel in the other. A single static CMOS stage of this kind is always inverting: an AND gate is a NAND followed by an inverter.

![Left: a CMOS inverter; the circle on the gate marks the p-channel transistor. Centre: a two-input NAND gate, with p transistors in parallel and n transistors in series. Right: calculated output voltage (solid) and supply current (dash-dot) of a matched inverter with a supply of 1.8 V and thresholds of 0.45 V. The dots mark the points where the slope is minus one. The dotted line is output equal to input.](../../../figures/electrical-engineering/integrated-and-embedded-electronics/cmos-inverter-nand-and-transfer-curve.svg)

## The transfer curve and noise margins

To find the output for an intermediate input, use the square-law model of the MOSFET. Let $V_{ov} = V_{GS} - V_T$ be the gate voltage beyond threshold and $k$ the transconductance parameter in $\mathrm{A/V^2}$. The drain current is

$$
I_D = k\left(V_{ov}V_{DS} - \tfrac12V_{DS}^2\right) \ \text{for } V_{DS} < V_{ov}, \qquad
I_D = \tfrac12 kV_{ov}^2 \ \text{for } V_{DS} \ge V_{ov} .
$$

The first case is the triode region, the second saturation. For the p transistor the same formulas hold with magnitudes. Consider a **matched** inverter: equal $k$ and equal thresholds $V_T$. With no load current, both transistors carry the same current at every point of the curve.

**Switching threshold.** When both are saturated, $\tfrac12k(V_\text{in} - V_T)^2 = \tfrac12k(V_{DD} - V_\text{in} - V_T)^2$, so $V_\text{in} = V_{DD}/2$. The output does not appear in this equation: the ideal curve is vertical there. Real transistors have a small dependence on $V_{DS}$, which leaves the slope steep but finite.

**Limits of a valid input.** The low input limit $V_{IL}$ is where the slope $\dd V_\text{out}/\dd V_\text{in}$ first reaches $-1$. Below it the gate attenuates small disturbances; above it, it amplifies them. Here the n transistor is saturated and the p transistor is in triode. Define $x = V_\text{in} - V_T$, $a = V_{DD} - V_\text{in} - V_T$ and $u = V_{DD} - V_\text{out}$. Equal currents require

$$
\tfrac12x^2 = au - \tfrac12u^2 .
$$

Differentiate with respect to $V_\text{in}$, using $x' = 1$, $a' = -1$ and, at slope $-1$, $u' = 1$:

$$
x = -u + a - u \quad\Rightarrow\quad u = \frac{a - x}{2} .
$$

Substituting $u$ into the current equation gives $5x^2 + 2ax - 3a^2 = 0$, that is $(5x - 3a)(x + a) = 0$. The positive solution is $x = 3a/5$. Returning to the voltages,

$$
V_{IL} = \frac{3V_{DD} + 2V_T}{8}, \qquad
V_{IH} = V_{DD} - V_{IL} = \frac{5V_{DD} - 2V_T}{8} ,
$$

where the high limit $V_{IH}$ follows from the symmetry of the matched pair.

The **noise margin** is the disturbance that can be added to a good logic level before the next gate leaves its valid input range. Taking the output levels as 0 and $V_{DD}$,

$$
NM_L = V_{IL} - 0, \qquad NM_H = V_{DD} - V_{IH} .
$$

Both equal $V_{IL}$ for the matched inverter. Some books use the output voltages at the two slope points instead, which gives smaller margins.

## Switching delay

The output drives a capacitance $C$, in farads: the gates of the following stages, the wires and the transistors' own junctions. After the input steps up, the n transistor must discharge $C$ from $V_{DD}$ to $V_{DD}/2$; the time taken is the propagation delay $t_p$. Let $V_{ov} = V_{DD} - V_T$, and assume $V_T < V_{DD}/2$. The discharge has two parts:

1. From $V_{DD}$ down to $V_{ov}$ the transistor is saturated and the current is constant, so $t_1 = \dfrac{2CV_T}{kV_{ov}^2}$.
2. From $V_{ov}$ to $V_{DD}/2$ it is in triode, and

$$
t_2 = \int_{V_{DD}/2}^{V_{ov}} \frac{C\,\dd V}{k\left(V_{ov}V - \frac12V^2\right)}
= \frac{C}{kV_{ov}}\ln\frac{2V_{ov} - V_{DD}/2}{V_{DD}/2} .
$$

The integral uses the primitive $\frac{1}{V_{ov}}\ln\frac{V}{2V_{ov} - V}$, which is zero at $V = V_{ov}$. For quick estimates the transistor is replaced by a resistance $R_\text{eq}$, with $t_p = R_\text{eq}C\ln 2$. In both forms the delay is proportional to the load and falls when $k$ grows. A wider transistor has a larger $k$, but it also loads the stage before it.

**Check.** $C V/(kV^2)$ has units $\mathrm{C/A = s}$. As $V_{DD}$ falls towards $V_T$, $V_{ov}$ tends to zero and the saturation current with it, so the gate becomes very slow. This is why the supply cannot be lowered freely.

## Dynamic and static power

When the output rises, a charge $CV_{DD}$ leaves the supply at constant voltage $V_{DD}$, so the supply gives the energy $CV_{DD}^2$. Half of it, $\tfrac12CV_{DD}^2$, is stored in $C$ and the other half becomes heat in the p transistor. When the output falls, the stored half becomes heat in the n transistor. The channel resistance does not enter: it changes how fast the energy is lost, not how much.

If the output rises on average $\alpha$ times per clock period, with clock frequency $f$ in hertz, the **dynamic power** in watts is

$$
P_\text{dyn} = \alpha\,C\,V_{DD}^2\,f .
$$

There is also a short-circuit contribution. During an input edge of finite duration both transistors conduct for a moment, as the current peak in the figure shows.

**Static power** is $P_\text{stat} = I_\text{leak}V_{DD}$. A transistor below threshold is not perfectly off: its current falls by a factor of ten for each reduction of the gate voltage by the subthreshold swing $S$, which is at least about $60\unit{mV}$ at room temperature in a conventional MOSFET. Lowering $V_T$ makes gates faster but increases the leakage exponentially.

## Worked example

Take a matched inverter with $V_{DD} = 1.8\unit{V}$, $V_T = 0.45\unit{V}$, $k = 600\unit{\mu A/V^2}$ and $C = 10\unit{fF}$. These are illustrative values.

- **Noise margins:** $V_{IL} = (5.4 + 0.9)/8 = 0.788\unit{V}$ and $V_{IH} = 1.013\unit{V}$, so both margins are $0.788\unit{V}$, or 44% of the supply.
- **Delay:** $V_{ov} = 1.35\unit{V}$, $t_1 = 8.23\unit{ps}$, $t_2 = 8.56\unit{ps}$ and $t_p = 16.8\unit{ps}$. The equivalent resistance is $2.42\unit{k\Omega}$.
- **Energy:** each full cycle takes $CV_{DD}^2 = 32.4\unit{fJ}$ from the supply.
- **A whole chip:** if the total capacitance is $2\unit{nF}$, $\alpha = 0.1$ and $f = 1\unit{GHz}$, then $P_\text{dyn} = 0.648\unit{W}$.
- **Leakage:** ten million gates leaking $5\unit{nA}$ each add $0.090\unit{W}$. With $S = 90\unit{mV}$ per decade, reducing $V_T$ by $0.10\unit{V}$ would multiply this by about 13.

Now lower the supply to $1.2\unit{V}$ at the same clock frequency. The dynamic power falls to $0.288\unit{W}$, which is 44% of its former value, but the delay grows to $35.7\unit{ps}$, about 2.1 times longer.

## Common mistakes and limits

- **"CMOS uses no power at rest."** Leakage remains, and in chips with many small transistors it can be a large part of the total.
- **Counting transitions twice.** Here $\alpha$ counts rising outputs only. If both edges are counted, the formula needs a factor $\tfrac12$.
- **Leaving an input floating.** Its voltage can drift to the middle of the curve, where both transistors conduct continuously.
- **Assuming equal sizes give a matched pair.** Holes are usually less mobile than electrons in silicon, so the p transistor is commonly made wider to obtain the same $k$.
- **Trusting the square law for short channels.** There the carrier velocity saturates and the current grows more slowly than $V_{ov}^2$. The formulas keep the right trends, but numbers for a real process come from detailed simulation.

The two logic levels are those of [digital electronics](../../electromagnetism/electronics/digital-electronics.md). Gates are joined into [combinational circuits](../../computer-architecture/digital-logic/combinational-circuits.md), whose longest path of delays limits the clock. How both transistor types are made on one piece of silicon is the subject of [integrated circuit fabrication](integrated-circuit-fabrication.md).
