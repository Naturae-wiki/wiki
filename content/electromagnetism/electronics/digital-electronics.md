---
id: electromagnetism/electronics/digital-electronics
title: Digital electronics
summary: Logic gates, flip-flops and combinational and sequential circuits built from switching transistors.
prerequisites:
- electromagnetism/electronics/transistors
tags: [electromagnetism, electronics, logic-gates, cmos, flip-flop, boolean-algebra]
aliases: [elettronica digitale, porte logiche, circuiti logici]
references:
- title: CMOS
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/CMOS
  license: CC-BY-SA-4.0
  note: Checked the structure of the inverter and of NAND, the near absence of static power, the switching power with an activity factor, and leakage.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Copy a photocopy, then copy the copy, and after twenty rounds the page is unreadable: each copy adds its own defects. Copy a *text* by reading and retyping it, and the twentieth version can be perfect, because at every step a smudged letter is recognized and written afresh.

Digital electronics treats voltages like letters. Of all possible values, only two *ranges* have a meaning: near the supply voltage is a 1, near zero is a 0. Every circuit reads its inputs as 0 or 1 and delivers a clean, full-strength output. Disturbances that don't push a voltage out of its range leave no trace. This is why a billion [transistors](transistors.md), none of them precise, can work together without accumulating error.

## The CMOS inverter

The simplest circuit turns 1 into 0 and 0 into 1. It uses two field-effect transistors. The *n-type* one, described in [transistors](transistors.md), conducts when its gate is more than a threshold $V_\text{th}$ *above* its source. The **p-type** is its mirror image, with holes as carriers: it conducts when its gate is more than $V_\text{th}$ *below* its source. (We take equal thresholds for both.) Put the p-type between the supply $V_{DD}$ and the output, the n-type between the output and ground, and join the gates to form the input. All voltages are in volts, relative to ground.

- Input at $0$: the p-type conducts, the n-type is open. The output is connected to $V_{DD}$.
- Input at $V_{DD}$: the reverse. The output is connected to ground.

In both states one of the switches is open, so ideally no steady current flows from supply to ground. This pairing is called **CMOS**, for complementary metal-oxide-semiconductor.

![Left: a CMOS inverter, with the p-type transistor above and the n-type below. Centre: its output against its input, computed for matched transistors with a 3.3 V supply and thresholds of 0.7 V; at the two dots the slope is −1. Right: the same curve (solid) and that of a second inverter driven by the first (dashed). The filled dots are the two stable states of the ring, the open dot the unstable one](../../../figures/electromagnetism/electronics/cmos-inverter-and-memory.svg)

## Why errors do not accumulate

The curve in the figure is flat at both ends and steep in the middle. On the flat parts a disturbance at the input comes out *smaller*. On the steep part it comes out larger. The boundaries are the points of slope $-1$, called $V_{IL}$ and $V_{IH}$: an input below $V_{IL}$ counts as low, one above $V_{IH}$ as high, and between them the circuit makes no promise.

Let us find $V_{IL}$ for matched transistors, both with the constant $k$ of the square law. There the n-type is saturated and the p-type is not. Write $a = V_{DD} - V_\text{in} - V_\text{th}$, $b = V_\text{in} - V_\text{th}$ and $u = V_{DD} - V_\text{out}$. Equal currents require

$$
\tfrac12kb^2 = k\left(au - \tfrac12u^2\right)\quad\Rightarrow\quad b^2 = 2au - u^2
$$

Differentiate with respect to $V_\text{in}$, with $a' = -1$, $b' = 1$, and $u' = 1$ because the slope of $V_\text{out}$ is $-1$:

$$
2b = -2u + 2a - 2u\quad\Rightarrow\quad u = \tfrac12(a - b)
$$

Put this back: $4b^2 = 4a(a - b) - (a - b)^2$, that is $5b^2 + 2ab - 3a^2 = (5b - 3a)(b + a) = 0$. The acceptable root is $b = \tfrac35a$, so

$$
V_{IL} = \frac{3V_{DD} + 2V_\text{th}}{8},\qquad V_{IH} = V_{DD} - V_{IL} = \frac{5V_{DD} - 2V_\text{th}}{8}
$$

The second follows from the symmetry of the circuit. For $V_{DD} = 3.3\unit V$ and $V_\text{th} = 0.7\unit V$, $V_{IL} = 1.41\unit V$ and $V_{IH} = 1.89\unit V$. An input anywhere up to $1.41\unit V$ gives an output of at least $V_{DD} - u = 3.06\unit V$. The next gate needs only $1.89\unit V$ to read a 1. The difference, about $1.2\unit V$, is the **noise margin**: a disturbance smaller than this on the wire between them is harmless.

## Gates and combinational circuits

A **gate** computes a function of one or more bits. The inverter computes NOT, written $\bar A$. Put *two* n-type transistors in series to ground, with inputs $A$ and $B$, and two p-types in parallel to the supply. The output is low only if both inputs are high. This is **NAND**, $\overline{AB}$. Series above and parallel below gives **NOR**, $\overline{A + B}$, where the product means AND and the sum means OR.

| $A$ | $B$ | AND $AB$ | OR $A+B$ | NAND $\overline{AB}$ | NOR $\overline{A+B}$ | XOR $A\oplus B$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

NAND alone is enough to build everything. Joining its inputs gives NOT, since $\overline{AA} = \bar A$. A NAND followed by NOT is AND. And $\overline{\bar A\,\bar B} = A + B$ (the output is 0 only if both $\bar A$ and $\bar B$ are 1, so if $A = B = 0$), which is OR. Any truth table can then be written as an OR with one AND for each row whose output is 1.

A circuit whose output depends only on the present inputs is **combinational**. The most useful one adds. In base two, the sum of the bits $A$, $B$ and a carry $C$ from the column to the right is

$$
S = A\oplus B\oplus C,\qquad C_\text{out} = AB + C\,(A\oplus B)
$$

$S$ is 1 if the number of ones is odd, and $C_\text{out}$ is 1 if there are at least two. A chain of these *full adders* adds whole numbers. For $6 + 7$, or $0110 + 0111$, the columns from the right give $1$; then $1+1 = 0$ carry 1; then $1+1+1 = 1$ carry 1; then $0+0+1 = 1$. The result is $1101$, that is $13$.

## Memory: closing the ring

Connect two inverters in a ring, each driving the other. Both curves must be satisfied at once, and in the right panel they cross three times. At the outer crossings the curves are flat, so a disturbance shrinks on every trip round the ring: these states are stable. At the middle one the slopes are steep, and any deviation grows.

How fast? Near the middle point each output, with capacitance $C$ (in farads) to charge, receives a current proportional to the deviation of the other: $C\dot v_1 = -g\,v_2$ and $C\dot v_2 = -g\,v_1$, where $g$, in siemens, is the sum of the transconductances of the two transistors. (We neglect other resistances.) Subtract, with $d = v_1 - v_2$:

$$
C\dot d = g\,d\quad\Rightarrow\quad d(t) = d_0\,e^{gt/C}
$$

The ring runs away from the middle exponentially and ends in one of the two stable states. It keeps **one bit**, as long as the supply is on.

To write in it, one adds switches controlled by a signal. In a **latch**, while the control is 1 the ring is opened and the input $D$ passes through. When the control goes to 0 the ring closes and holds the last value. Two latches in a row with opposite controls make a **D flip-flop**. The first follows $D$ while the second holds. At the moment the control rises, the first freezes and the second passes its value on. So the output changes only at the rising edge, and takes the value that $D$ had just before.

## Sequential circuits and the clock

Circuits with memory are **sequential**: the output depends on the past too. Nearly all are driven by a **clock**, a square wave that reaches all flip-flops together. Between two edges the combinational circuits compute, and may pass through wrong intermediate values. At the edge only the final result is stored.

*A counter.* Feed $\bar Q$, the inverted output of a flip-flop, back to its input $D$. At each edge the output changes: it has half the frequency of the clock. A chain of $n$ such stages, each clocked by the previous one, runs through $2^n$ states before repeating.

The clock period must satisfy

$$
T_\text{clock} \ge t_\text{flip-flop} + t_\text{logic} + t_\text{setup}
$$

the delay of a flip-flop, the longest path through the logic, and the time for which $D$ must be steady before the edge.

## Worked example: delay and energy

**Delay.** The output of our inverter must charge the wires and gates connected to it, say $C = 50\unit{fF}$. When the input goes high, the n-type transistor of [the earlier example](transistors.md), $k = 1.73\unit{mA/V^2}$, starts to discharge $C$ with its saturation current, $\tfrac12k(3.3 - 0.7)^2 = 5.8\unit{mA}$. The output reaches half of the supply after about

$$
t \approx \frac{C\,V_{DD}/2}{I} = \frac{50\unit{fF}\times1.65\unit V}{5.8\unit{mA}} = 14\unit{ps}
$$

(Below $2.6\unit V$ the transistor is no longer saturated and its current falls. Integrating with the full law gives $14.5\unit{ps}$, hardly different.)

If a full adder passes on its carry in $30\unit{ps}$, a chain of 32 needs about $1\unit{ns}$, and the clock can't go much beyond $1\unit{GHz}$. Faster adders compute carries in parallel.

**Energy.** To charge $C$ from $0$ to $V_{DD}$ the supply delivers the charge $CV_{DD}$ at constant voltage, so the energy $CV_{DD}^2$. The capacitor stores half of it, $\tfrac12CV_{DD}^2$. The other half has become heat in the p-type transistor, whatever its resistance. On the way down the stored half becomes heat in the n-type. With $N$ gates, of which a fraction $\alpha$ makes a full cycle in each clock period, at frequency $f$:

$$
P = \alpha NCV_{DD}^2f
$$

Take, as an illustration, $10^9$ gates with $1\unit{fF}$ each, $\alpha = 0.02$, $V_{DD} = 0.8\unit V$ and $f = 3\unit{GHz}$. Then $P = 38\unit W$. At $1.6\unit V$ it would be four times as much, $154\unit W$. This square is a main reason why supply voltages were lowered as chips grew.

## Checks

- **Dimensions.** $CV^2f$ is in $\mathrm{J/s = W}$; $C/g$ is in $\mathrm{F\,\Omega = s}$.
- **Ideal switch.** For $V_\text{th}\to V_{DD}/2$ both $V_{IL}$ and $V_{IH}$ tend to $V_{DD}/2$, and the uncertain range closes.
- **No clock.** For $f = 0$ the formula gives no power. In real chips a small *leakage* current remains, and with very many transistors it matters.

## Common mistakes and limits

- **Leaving an input unconnected.** It isn't a 0. Its voltage drifts, and both transistors may conduct together.
- **Joining two outputs.** If one drives high and the other low, a large current flows from supply to ground.
- **Changing $D$ at the clock edge.** The ring may be caught near its middle point and take an unpredictable time to decide. This is **metastability**. The exponential law makes long delays very improbable, not impossible.
- **Taking noise margins as absolute.** A disturbance beyond the margin does produce a wrong bit, and no later stage can tell. Error-detecting codes add spare bits for this purpose.
- **Trusting the square law for small transistors.** It gives the right picture, but not the numbers of modern chips.

## Connections

The page uses the [transistor](transistors.md) as a switch, where the pages on amplifiers use its steep region. Numbers made of bits meet the continuous voltages of sensors in *analog-to-digital and digital-to-analog converters*. The heat $CV^2$ per cycle is a case of *Joule heating*, and the memory cell is a simple example of a system with two *stable equilibria* separated by an unstable one.
