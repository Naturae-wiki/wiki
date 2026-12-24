---
id: electromagnetism/electronics/diodes
title: Diodes
summary: Two-terminal devices that conduct in one direction, with rectifier and clipping applications.
prerequisites:
- electromagnetism/circuits/kirchhoffs-laws
tags: [electromagnetism, electronics, diode, rectifier, semiconductors, nonlinear-circuits]
aliases: [diodo, diodo a giunzione, diodo raddrizzatore]
references:
- title: Diode
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Diode
  license: CC-BY-SA-4.0
  note: Checked forward voltages by type, leakage, breakdown and Zener diodes, the -2 mV per degree of silicon, limiting and clamping, anode and cathode, and the work of Braun (1874) and Fleming (1904).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Turn a resistor round in its circuit and nothing changes. Turn a diode round and the current stops. A **diode** is a component that lets current pass in one direction and almost completely blocks it in the other, like a valve in a water pipe that is pushed open by flow one way and shut by flow the other way.

One-way conduction is useful in itself: it turns the alternating voltage of the mains into the steady one that electronics needs, it protects circuits, it cuts signals to size. It is also the simplest example of a *nonlinear* component, one in which doubling the voltage does not double the current. [Kirchhoff's laws](../circuits/kirchhoffs-laws.md) still hold, since they concern only the connections. What changes is the equation of the component.

## The two terminals

The terminals are the **anode** and the **cathode**. The symbol is a triangle that points from anode to cathode, with a bar at its tip; the triangle shows the direction in which current can flow. Let $V$ be the potential of the anode minus that of the cathode, in volts, and let $I$, in amperes, be positive when it flows from anode to cathode inside the diode.

- **Forward bias**, $V > 0$: beyond a few tenths of a volt the current grows very fast.
- **Reverse bias**, $V < 0$: only a tiny *leakage* current flows, typically microamperes or less in small silicon diodes at room temperature.
- **Breakdown**: beyond a certain reverse voltage, which depends on the type, a large reverse current sets in. It destroys an ordinary diode if nothing limits it. *Zener* diodes are made to work there safely and provide a reference voltage.

Most diodes are a junction between two regions of a semiconductor such as silicon: a *p* region, whose mobile charges behave as positive, and an *n* region, whose mobile charges are electrons. The p side is the anode.

## The characteristic curve

An ideal junction follows the **Shockley equation**

$$
I = I_S\left(e^{V/nV_T} - 1\right),\qquad V_T = \frac{k_BT}{e}
$$

$I_S$ is the **saturation current**, in amperes. It depends on the device and increases strongly with temperature. $V_T$ is the **thermal voltage**, with $k_B$ the Boltzmann constant, $T$ the absolute temperature and $e$ the elementary charge; at $300\unit K$ it is $25.9\unit{mV}$. The number $n$, the *ideality factor*, is $1$ for an ideal junction and usually between $1$ and $2$ in real ones.

**Where the form comes from.** At the junction there is a step in potential energy that the mobile charges of each side must climb to cross to the other. Two currents flow. One consists of the few carriers that find themselves on the side from which the step leads *downhill*; they cross whatever the height of the step, and give a constant current $I_S$ in the reverse direction. The other consists of carriers that have enough thermal energy to climb. With no voltage applied, the net current must be zero, so this current is also $I_S$. A forward voltage $V$ lowers the step by $eV$. In a system at temperature $T$ the fraction of carriers with energy above a threshold follows a Boltzmann factor, so lowering the threshold by $eV$ multiplies their number by $e^{eV/k_BT}$. The net current is

$$
I = I_Se^{eV/k_BT} - I_S
$$

which is the Shockley equation with $n = 1$. This is a sketch, not a full derivation. It assumes that few carriers cross compared with those present, that none are created or lost inside the junction, and that all the voltage falls across it. The factor $n$ accounts roughly for the failure of the second assumption.

**How steep it is.** For $V\gg V_T$ and $n = 1$, multiplying the current by ten requires an increase in voltage of

$$
V_T\ln10 = 59.5\unit{mV}
$$

at $300\unit K$. With $I_S = 10^{-12}\unit A$ the current is $5\unit{\mu A}$ at $0.4\unit V$, $0.25\unit{mA}$ at $0.5\unit V$ and $12\unit{mA}$ at $0.6\unit V$. On an ordinary scale the curve seems to rise from zero at a "threshold", but there is no threshold in the equation.

## Simplified models

Since the voltage hardly changes over the useful range of current, two approximations are common.

- **Ideal switch:** a wire for forward current, a cut for reverse voltage.
- **Constant drop:** in conduction $V = V_F$, otherwise $I = 0$. For silicon $V_F \approx 0.7\unit V$, for germanium about $0.3\unit V$, for Schottky diodes (a metal on a semiconductor) $0.15$ to $0.45\unit V$, for light-emitting diodes from about $1.6\unit V$ (red) to $4\unit V$ (violet). At high current the drop is larger.

To use either, *assume* a state for each diode, solve the linear circuit, and check: a conducting diode must have $I > 0$, a blocked one $V < V_F$. If the check fails, change the assumption.

For small variations about a steady current $I \gg I_S$, the diode behaves as a resistor. Differentiating, $\dd I/\dd V = (I + I_S)/nV_T \approx I/nV_T$, so its **differential resistance** is

$$
r_d = \frac{\dd V}{\dd I} \approx \frac{nV_T}{I}
$$

## Worked example: diode and resistor

![Left: characteristic of a diode with saturation current 1e-12 A at 300 K (solid) and the line imposed by a 5 V source with 1 kilohm in series (dashed); the circuit works where they cross. Top right: a bridge of four diodes; whichever AC terminal is positive, the current enters the load at the plus side. Bottom right: load voltage without a capacitor (dashed) and with one (solid)](../../../figures/electromagnetism/electronics/diode-load-line-and-bridge.svg)

A battery $\mathcal E = 5.0\unit V$, a resistor $R = 1.0\unit{k\Omega}$ and a diode with $I_S = 10^{-12}\unit A$, $n = 1$, form a loop. The voltage law gives

$$
\mathcal E - RI - V = 0\quad\Rightarrow\quad I = \frac{\mathcal E - V}{R}
$$

This is a straight line in the plane of $V$ and $I$, the **load line**. The diode must also satisfy the Shockley equation, so the working point is the intersection. The two equations can't be solved with elementary functions, but trying values of $V$ quickly gives $V = 0.574\unit V$ and $I = 4.43\unit{mA}$.

The constant-drop model gives $I = (5.0 - 0.7)/1000 = 4.3\unit{mA}$ at once, only $3\%$ off. The differential resistance at this point is $25.9\unit{mV}/4.43\unit{mA} = 5.8\unit\Omega$. Without the resistor, $5\unit V$ across the diode would drive a destructive current. The resistor, not the diode, sets the current. For the same reason a light-emitting diode with $V_F = 1.8\unit V$ that needs $15\unit{mA}$ from $5.0\unit V$ requires $R = 3.2/0.015 = 213\unit\Omega$.

## Rectifiers

**Half wave.** Put a diode in series with a load and feed them with a sinusoidal voltage of amplitude $V_0$. With an ideal diode the load receives the positive halves and nothing else. The average is

$$
\langle V\rangle = \frac1{2\pi}\int_0^\pi V_0\sin x\,\dd x = \frac{V_0}{\pi}
$$

**Bridge.** Four diodes connected as in the figure use both halves. When the left terminal is positive, current goes through the upper left diode, the load and the lower right diode. When the right terminal is positive, it uses the other two, and it crosses the load in the same sense. The average doubles, to $2V_0/\pi$. Two diodes are always in series with the load, so the output peak is $V_0 - 2V_F$.

**Smoothing.** A capacitor $C$ (in farads) across the load charges near each peak and feeds the load in between. If the load draws a nearly constant current $I$, the capacitor loses the charge $I\,\Delta t$, and its voltage falls by $\Delta V = I\,\Delta t/C$. For a bridge the peaks are half a period apart, $\Delta t \le 1/2f$, so

$$
\Delta V \lesssim \frac{I}{2fC}
$$

*Example.* With $V_0 = 17\unit V$ at $f = 50\unit{Hz}$ and $V_F = 0.7\unit V$ the output peak is $15.6\unit V$. A load of $156\unit\Omega$ draws $0.10\unit A$. With $C = 1000\unit{\mu F}$ the estimate gives a ripple of $1.0\unit V$. Following the circuit step by step on a computer gives $0.87\unit V$, because the capacitor is recharged before a full half period has passed. The price is that the diodes conduct only in short, strong pulses.

## Clipping

Connect a signal through a resistor to the output, and a diode from the output to ground, with its anode at the output. While the output is below $V_F$ the diode is blocked and, with no load, the output follows the input. When the input goes higher, the diode conducts and holds the output near $V_F$; the excess falls across the resistor. A second diode, reversed, limits the negative side at $-V_F$. A battery $V_B$ in series with the diode moves the limit to $V_B + V_F$. Such circuits protect delicate inputs. With $1.0\unit{k\Omega}$ and an accidental $20\unit V$, the diode has to carry only $19.3\unit{mA}$.

## Checks

- **Zero voltage.** $V = 0$ gives $I = 0$: a diode is not a source.
- **Large reverse voltage.** $I\to-I_S$. In a real silicon diode the leakage is usually well above $I_S$ and grows slowly with the voltage, because carriers are created inside the junction. The equation contains neither this effect nor breakdown.
- **Power.** $VI \ge 0$ for either sign of $V$: the diode always absorbs energy. At $0.7\unit V$ and $1\unit A$ it must get rid of $0.7\unit W$ of heat.
- **Dimensions.** $k_BT/e$ is in $\mathrm{J/C = V}$.

## Common mistakes and limits

- **Applying $V = RI$ to a diode.** The ratio $V/I$ varies with the current.
- **Treating $0.7\unit V$ as a constant of nature.** It depends on current, material and temperature: at fixed current a silicon diode loses about $2\unit{mV}$ per degree. The increase of $I_S$ outweighs that of $V_T$.
- **Connecting diodes in parallel to share a current.** The warmer one conducts more and heats up further.
- **Forgetting the reverse voltage.** In a half-wave rectifier with a capacitor the diode must withstand almost $2V_0$ when the source is at its negative peak.
- **Expecting instant switching.** Charge stored in the junction takes time to clear, which limits the speed.

One-way conduction between a metal and a mineral was reported by Ferdinand Braun in 1874. John Ambrose Fleming patented the vacuum-tube diode in 1904.

## Connections

The page adds a curved characteristic to the methods of [Kirchhoff's laws](../circuits/kirchhoffs-laws.md). The physics of the barrier belongs to the *p-n junction* in condensed matter. A second junction close to the first makes a *transistor*, in which a small current controls a large one. Rectifiers are fed with *alternating current*, and because diodes are nonlinear, *phasors* can't describe them.
