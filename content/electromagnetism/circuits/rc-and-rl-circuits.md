---
id: electromagnetism/circuits/rc-and-rl-circuits
title: RC and RL circuits
summary: Transient charging and discharging of capacitors and inductors, with exponential time constants.
prerequisites:
- electromagnetism/circuits/kirchhoffs-laws
- electromagnetism/electrostatics-in-vacuum/capacitance
- electromagnetism/induction/self-and-mutual-inductance
tags: [electromagnetism, circuits, transients, time-constant, capacitors, inductors]
aliases: [circuiti RC e RL, carica e scarica di un condensatore, extracorrente di apertura e di chiusura]
references:
- title: RC circuit
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/RC_circuit
  license: CC-BY-SA-4.0
  note: Checked the time constant RC, the 36.8% and 63.2% levels after one time constant and the 0.7% left after five.
- title: RL circuit
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/RL_circuit
  license: CC-BY-SA-4.0
  note: Checked the time constant L/R, the fall of the inductor voltage to 37% after one time constant and 0.7% after five, and the arcing caused by abrupt changes of current.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Connect a resistor to a battery and the current takes its final value at once, for all practical purposes. Put a capacitor or a coil in the same circuit and the change takes time. A capacitor must be filled with charge, and the charge has to arrive through the resistor. A coil opposes any change of its current, so the current has to build up. In both cases the circuit moves from one steady state to another through a **transient**, and the transient always has the same shape: an exponential.

The reason is a simple feedback. Think of a tank filling through a narrow pipe from a reservoir: the fuller the tank, the smaller the difference in level that drives the flow, and the slower it fills. The rate of approach is proportional to the distance still to go. That single sentence is the differential equation of this page, and one number, the *time constant*, tells how long everything takes.

## Charging a capacitor

A battery of electromotive force $\mathcal E$ (in volts), a resistor $R$ (in ohms) and a [capacitor](../electrostatics-in-vacuum/capacitance.md) $C$ (in farads) are connected in series. At $t = 0$ the switch is put in position 1. Let $Q(t)$ be the charge on the plate that the current $I$ flows into, so that

$$
I = \frac{\dd Q}{\dd t}
$$

Walk round the loop along the current. The potential rises by $\mathcal E$ in the battery and falls by $RI$ in the resistor and by $Q/C$ in the capacitor. [Kirchhoff's voltage law](kirchhoffs-laws.md) gives

$$
\mathcal E - R\,\frac{\dd Q}{\dd t} - \frac QC = 0
$$

Multiply by $C$ and rearrange:

$$
\frac{\dd Q}{\dd t} = \frac{Q_\infty - Q}{\tau},\qquad Q_\infty = C\mathcal E,\qquad \tau = RC
$$

The rate is indeed proportional to the charge still missing. To solve the equation, let $y = Q_\infty - Q$. Then $\dd y/\dd t = -\dd Q/\dd t = -y/\tau$. Dividing by $y$ and integrating from $0$ to $t$,

$$
\int_{y(0)}^{y(t)}\frac{\dd y'}{y'} = -\frac1\tau\int_0^t\dd t'\quad\Rightarrow\quad \ln\frac{y(t)}{y(0)} = -\frac t\tau\quad\Rightarrow\quad y(t) = y(0)\,e^{-t/\tau}
$$

If the capacitor is empty at the start, $y(0) = Q_\infty$ and

$$
Q(t) = C\mathcal E\left(1 - e^{-t/\tau}\right),\qquad I(t) = \frac{\dd Q}{\dd t} = \frac{\mathcal E}{R}\,e^{-t/\tau}
$$

At the first instant the empty capacitor has no voltage and behaves like a plain wire: the current is $\mathcal E/R$. At the end the current is zero and the capacitor holds the whole $\mathcal E$, like a cut in the circuit.

**Discharging.** Now move the switch to position 2. The battery is out of the loop, so $\mathcal E = 0$ and $\dd Q/\dd t = -Q/\tau$. Starting from $Q_0$,

$$
Q(t) = Q_0\,e^{-t/\tau},\qquad I(t) = -\frac{Q_0}{RC}\,e^{-t/\tau}
$$

The minus sign says that the current now flows out of the positive plate, against the arrow.

## A current growing in a coil

Replace the capacitor with a coil of [inductance](../induction/self-and-mutual-inductance.md) $L$ (in henries). The voltage drop across it along the current is $L\,\dd I/\dd t$, so with the switch in position 1

$$
\mathcal E - RI - L\,\frac{\dd I}{\dd t} = 0
$$

Divide by $L$:

$$
\frac{\dd I}{\dd t} = \frac{I_\infty - I}{\tau},\qquad I_\infty = \frac{\mathcal E}{R},\qquad \tau = \frac LR
$$

This is the equation just solved, with $I$ in the place of $Q$. If no current flows at the start,

$$
I(t) = \frac{\mathcal E}{R}\left(1 - e^{-t/\tau}\right),\qquad V_L(t) = L\,\frac{\dd I}{\dd t} = \mathcal E\,e^{-t/\tau}
$$

The roles are exchanged. At the start the coil takes the whole voltage and lets no current through; at the end it is a plain wire and only $R$ limits the current. With the battery replaced by a wire (position 2, reached without ever opening the circuit), a current $I_0$ dies away as $I = I_0\,e^{-t/\tau}$.

![Left: an RC and an RL circuit with a two-way switch. In position 1 the battery drives the circuit, in position 2 the capacitor or the coil is closed on the resistor alone. Right: the two curves that both circuits follow. The thin lines are the tangents at the start: at the initial rate the change would be complete after one time constant, while in fact it is 63.2% complete](../../../figures/electromagnetism/circuits/rc-and-rl-transients.svg)

## One formula for every case

All these results are contained in one. Let $x$ be $Q$ (or the capacitor voltage) in an RC circuit, or $I$ in an RL circuit. With a constant source,

$$
x(t) = x_\infty + (x_0 - x_\infty)\,e^{-t/\tau}
$$

You need three things: the value just after switching $x_0$, the final steady value $x_\infty$, and $\tau$. The first comes from a **continuity rule**:

- the *charge and voltage of a capacitor* cannot jump, because a jump of $Q$ would need an infinite current;
- the *current in a coil* cannot jump, because a jump of $I$ would need an infinite voltage.

Everything else, such as the current into a capacitor or the voltage across a coil, may jump.

After one time constant the remaining distance is $e^{-1} = 36.8\%$ of the initial one, after two $13.5\%$, after five $0.7\%$. The transient never strictly ends, but five time constants is a common practical criterion. To halve the distance takes $\tau\ln2 = 0.693\,\tau$.

## Where the energy goes

While the capacitor charges, the battery moves the charge $C\mathcal E$ through a voltage $\mathcal E$ and supplies $C\mathcal E^2$. The resistor turns into heat

$$
\int_0^\infty RI^2\,\dd t = \frac{\mathcal E^2}{R}\int_0^\infty e^{-2t/\tau}\,\dd t = \frac{\mathcal E^2}{R}\,\frac{RC}{2} = \tfrac12C\mathcal E^2
$$

The other half is stored in the capacitor, in agreement with $\int VI\,\dd t = \int_0^{Q_\infty}(Q/C)\,\dd Q = \tfrac12C\mathcal E^2$. The striking point is that $R$ has disappeared. A small resistor charges the capacitor quickly with a large current, a large one slowly with a small current, and the heat is the same.

For a coil, multiply the loop equation by $I$: $\mathcal EI = RI^2 + LI\,\dd I/\dd t$. The last term is the rate of change of $\tfrac12LI^2$, the energy stored by the coil. When the current dies away through $R$, all of it becomes heat.

## Worked examples

**Charging.** Take $\mathcal E = 12\unit V$, $R = 10\unit{k\Omega}$, $C = 100\unit{\mu F}$. Then $\tau = 10^4\times10^{-4}\unit s = 1.0\unit s$. The initial current is $1.2\unit{mA}$. After $1.0\unit s$ the capacitor is at $12\times0.632 = 7.6\unit V$ and the current is $0.44\unit{mA}$; after $5.0\unit s$ it is at $11.9\unit V$. When does it reach $9.0\unit V$? The distance to go must fall from $12$ to $3.0\unit V$, so $e^{-t/\tau} = 1/4$ and $t = \tau\ln4 = 1.39\unit s$. The final charge is $1.2\unit{mC}$. The battery supplies $14.4\unit{mJ}$: half is stored, half is heat.

**A relay coil.** A coil with $L = 0.20\unit H$ in a circuit of total resistance $R = 8.0\unit\Omega$ is connected to $12\unit V$. The current starts to rise at $\mathcal E/L = 60\unit{A/s}$, with $\tau = 0.20/8.0 = 25\unit{ms}$, towards $1.5\unit A$. After $25\unit{ms}$ it is $0.95\unit A$, and it reaches $99\%$ of its final value after $\tau\ln100 = 115\unit{ms}$.

**Opening the switch.** The current is now $1.5\unit A$, and the circuit is broken so that the only path left is a $1.0\unit{k\Omega}$ resistor across the coil. The current can't jump, so in the first instant $1.5\unit A$ flows through that resistor, whose voltage is $1500\unit V$, from a $12\unit V$ battery. With no resistor there, the voltage rises until a spark carries the current across the gap of the switch. This is why a coil driven by a transistor is given a diode in parallel: it offers the current an easy path when the drive stops.

## Checks

- **Dimensions.** $\Omega\cdot\mathrm F = (\mathrm{V/A})(\mathrm{C/V}) = \mathrm{C/A} = \mathrm s$, and $\mathrm H/\Omega = (\mathrm{V\,s/A})/(\mathrm{V/A}) = \mathrm s$.
- **Short times.** For $t \ll \tau$, $1 - e^{-t/\tau} \approx t/\tau$. Then $Q \approx \mathcal Et/R$, a constant current filling an empty capacitor, and $I \approx \mathcal Et/L$, a coil alone across the battery.
- **Limits of $R$.** As $R \to 0$ the capacitor charges instantly, but the current in the coil takes forever to settle: with no resistance it grows without bound as $\mathcal Et/L$.

## Common mistakes and limits

- **Using $\tau = RL$.** In an RL circuit a larger resistance makes the transient *shorter*.
- **Taking $R$ from the wrong circuit.** It is the resistance through which the capacitor or coil actually charges or discharges, and it may differ in the two positions of the switch.
- **Letting the wrong quantity be continuous.** The current of a capacitor jumps freely; its charge doesn't.
- **Thinking that after $\tau$ the process is over.** Only $63\%$ of the change has taken place.
- **Forgetting stray elements.** Every ordinary coil has resistance, every wire a little inductance and capacitance. With $R \to 0$ in an RC circuit the inductance of the wires can no longer be ignored, and the circuit may oscillate.

The model also assumes constant $R$, $L$ and $C$. A coil with an iron core or a filament lamp that heats up gives curves that are not pure exponentials.

## Connections

The circuits combine [Kirchhoff's laws](kirchhoffs-laws.md) with the behaviour of the [capacitor](../electrostatics-in-vacuum/capacitance.md) and of the [coil](../induction/self-and-mutual-inductance.md), and lead to a [first-order differential equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md). The energy $\tfrac12LI^2$ is studied on the page on *magnetic energy*. With a capacitor and a coil together the equation becomes second order and the charge can overshoot: these are *RLC circuits*. Driven by a sinusoidal source, RC and RL circuits respond differently to different frequencies, which makes them the simplest *filters*.
