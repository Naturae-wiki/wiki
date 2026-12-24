---
id: electromagnetism/circuits/kirchhoffs-laws
title: Kirchhoff's laws
summary: Conservation of charge at nodes and of energy around loops, the basis of circuit analysis.
prerequisites:
- electromagnetism/electric-current/ohms-law
tags: [electromagnetism, circuits, kirchhoffs-laws, conservation-laws, lumped-elements]
aliases: [leggi di Kirchhoff, principi di Kirchhoff, legge dei nodi e legge delle maglie]
references:
- title: Kirchhoff's circuit laws
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Kirchhoff%27s_circuit_laws
  license: CC-BY-SA-4.0
  note: Checked the 1845 date, the statements of both laws, their origin in the low-frequency limit of Maxwell's equations, and when the lumped-element model fails.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Ohm's law tells you the current through one resistor when you know the voltage across it. In a circuit with several batteries and branches you know neither: each current depends on all the others. Kirchhoff's laws, stated by Gustav Kirchhoff in 1845, supply the missing equations. They do not describe any component. They describe how components are joined, and they follow from two conservation principles.

The first is about charge. Where several wires meet, whatever flows in must flow out, like water at a pipe junction that never overflows. The second is about energy. Think of the potential as height: if you walk round a closed path in hilly country, the climbs and descents cancel when you are back at the start. A battery lifts charge up, resistors let it down, and around a loop the sum is zero.

## The two laws

A **node** is a point where wires join. A **branch** is a path between two nodes with the same current all along it. A **loop** is any closed path along branches.

**Current law (KCL).** At every node the algebraic sum of the currents is zero:

$$
\sum_k I_k = 0
$$

with currents entering the node counted as positive and currents leaving as negative (or the reverse, if you keep to it). The $I_k$ are in amperes.

**Voltage law (KVL).** Around every loop the algebraic sum of the changes in potential is zero:

$$
\sum_k \Delta V_k = 0
$$

with each $\Delta V_k$, in volts, taken in the sense in which the loop is walked.

To use them, draw an arrow for each branch current. The direction is a guess; a wrong one gives a negative result and no other harm. Then walk round the loop:

- crossing a resistor *along* the current arrow, the potential falls: $\Delta V = -RI$; against the arrow, $\Delta V = +RI$;
- crossing an ideal battery from its negative to its positive terminal, $\Delta V = +\mathcal E$, where $\mathcal E$ is its **electromotive force** (emf) in volts; the other way, $-\mathcal E$.

A real battery behaves like an ideal one in series with an internal resistance $r$. When it delivers a current $I$, the voltage between its terminals is $\mathcal E - rI$.

## Where the current law comes from

Surround a node with a closed surface $S$ cut only by the wires. Charge conservation, in the form proved for the [current density](../electric-current/current-density.md), says that the outward flux of $\vec J$ equals the rate at which the charge $Q$ inside decreases:

$$
\oint_S \vec J\cdot\vers n\,\dd A = -\frac{\dd Q}{\dd t}
$$

The flux is zero except where a wire crosses $S$, and there it gives the current leaving through that wire. So the sum of the outgoing currents is $-\dd Q/\dd t$. In a steady state $Q$ is constant and the sum vanishes, which is KCL.

The surface need not enclose a single point. It may enclose a whole component or half the circuit, and the net current into it is still zero, as long as no charge accumulates inside.

## Where the voltage law comes from

The electrostatic [field](../electrostatics-in-vacuum/electric-field.md) does no net work around a closed path, $\oint\vec E\cdot\dd\vec\ell = 0$. This is what allows a potential $V$ to exist (circuit theory writes $V$ where field theory often writes $\phi$), with $V(b) - V(a) = -\int_a^b\vec E\cdot\dd\vec\ell$. It holds for steady currents too, since the charges that produce the field are then spread in an unchanging way. Split a loop at the points $1, 2, \dots, N$ between its elements:

$$
(V_2 - V_1) + (V_3 - V_2) + \dots + (V_1 - V_N) = 0
$$

Every potential appears once with each sign, so the sum is zero whatever the elements are. This is KVL. Now find each term.

**Resistor.** By [Ohm's law](../electric-current/ohms-law.md) the field points along the current, and the potential drops by $RI$ in that direction.

**Battery.** Inside, chemical processes push charge from the negative to the positive terminal, *against* the electrostatic field. Call $\vec f$ this non-electrostatic force per unit charge, and define the emf as $\mathcal E = \int_-^+\vec f\cdot\dd\vec\ell$. In an ideal battery nothing resists the motion, so the total force on the charges must vanish: $\vec E = -\vec f$ inside. Then $V_+ - V_- = -\int_-^+\vec E\cdot\dd\vec\ell = \int_-^+\vec f\cdot\dd\vec\ell = \mathcal E$.

Multiplying KVL for a single loop by $I$ gives $\mathcal EI = RI^2 + rI^2$: the power supplied by the battery equals the heat produced. The voltage law is conservation of energy, per unit charge.

## How many equations are needed

In a connected circuit with $N$ nodes and $B$ branches there are $B$ unknown currents. If you add the current laws of all $N$ nodes, each branch current appears once entering and once leaving, so the total is identically $0 = 0$: one equation repeats the others. This leaves $N - 1$ independent node equations. The loops must supply $B - (N-1)$.

That is exactly how many independent loops exist. Choose a set of branches that joins all nodes without forming any loop (a *tree*): it has $N - 1$ branches, since each one added to a starting node reaches one new node. Each of the remaining $B - N + 1$ branches closes one new loop, containing a branch that no other of these loops has, so their equations are independent.

## Worked example: two batteries and one load

![Left: the circuit of the example, with the arrows chosen for the currents and the two loops walked up through a battery and down through R3. Right: the potential along each loop, computed from the solution. The battery raises it, the resistors change it, and both loops return to 0 V. In loop 2 the potential rises across R2, because the current there flows against the arrow](../../../figures/electromagnetism/circuits/two-loop-circuit-potential.svg)

Batteries $\mathcal E_1 = 12\unit V$ and $\mathcal E_2 = 6\unit V$, with resistances $R_1 = 2\unit\Omega$ and $R_2 = 3\unit\Omega$ in series with them, feed a common load $R_3 = 6\unit\Omega$. There are $N = 2$ nodes and $B = 3$ branches, so we need one node equation and two loop equations:

$$
\begin{aligned}
I_1 + I_2 - I_3 &= 0\\
\mathcal E_1 - R_1I_1 - R_3I_3 &= 0\\
\mathcal E_2 - R_2I_2 - R_3I_3 &= 0
\end{aligned}
$$

Let $V_A = R_3I_3$ be the potential of node A when node B is taken as zero. The loop equations give $I_1 = (\mathcal E_1 - V_A)/R_1$ and $I_2 = (\mathcal E_2 - V_A)/R_2$. Substituting into the node equation and collecting $V_A$,

$$
V_A = \frac{\mathcal E_1/R_1 + \mathcal E_2/R_2}{1/R_1 + 1/R_2 + 1/R_3} = \frac{6 + 2}{\tfrac12 + \tfrac13 + \tfrac16}\unit V = 8\unit V
$$

Therefore $I_1 = 2\unit A$, $I_2 = -\tfrac23\unit A$ and $I_3 = \tfrac43\unit A$. The minus sign means that the current in the second branch runs opposite to the arrow: the stronger battery is charging the weaker one.

**Energy check.** Battery 1 supplies $12\times2 = 24\unit W$. The resistors turn into heat $R_1I_1^2 = 8\unit W$, $R_2I_2^2 = 1.33\unit W$ and $R_3I_3^2 = 10.67\unit W$, and battery 2 absorbs $6\times\tfrac23 = 4\unit W$. The total is $24\unit W$.

**Limiting cases.** If $R_2\to\infty$ the second branch is cut, and $V_A = \mathcal E_1R_3/(R_1 + R_3) = 9\unit V$, the ordinary voltage divider. If $R_3\to0$ the load is a short circuit, $V_A\to0$, and each battery drives its own current $\mathcal E/R$.

**Series and parallel.** The familiar rules are special cases. In series the current is common and KVL gives $V = (R_1 + R_2)I$, so $R = R_1 + R_2$. In parallel the voltage is common and KCL gives $I = V/R_1 + V/R_2$, so $1/R = 1/R_1 + 1/R_2$.

## When the laws fail

Kirchhoff's laws are exact for steady currents. For changing ones they rest on the **lumped-element model**, in which every electric or magnetic effect is confined inside a component.

- **Charge that accumulates.** One plate of a charging capacitor gains charge, so KCL fails for a surface enclosing that plate alone. It holds for the whole capacitor, whose total charge stays zero.
- **Changing magnetic fields.** A changing magnetic flux makes $\oint\vec E\cdot\dd\vec\ell\neq0$. If the flux is confined to a coil, KVL survives by counting the voltage across the coil as one more term. If it crosses the area of the loop itself, the sum of the voltages is no longer zero, and the voltage between two points depends on the path along which it is measured.
- **High frequency.** Signals travel at a finite speed, at most $c = 3.0\times10^8\unit{m/s}$. The circuit must be much smaller than the wavelength $c/f$: $6000\unit{km}$ at $50\unit{Hz}$, but only $30\unit{cm}$ at $1\unit{GHz}$.

## Common mistakes

- **Changing sign convention halfway.** Fix the current arrows and the walking direction first, then write all the equations.
- **Reversing an arrow because the answer is negative.** Leave it; the sign already carries the information.
- **Assuming a battery always delivers energy.** In the example one of them absorbs it.
- **Writing the equations of every loop and node.** The extra ones are combinations of the others and add nothing.

## Connections

The laws combine [charge conservation](../electric-current/current-density.md) with the potential, and need [Ohm's law](../electric-current/ohms-law.md) to become equations for the currents, a linear system. *RC and RL circuits* add capacitors and inductors, whose voltages depend on charge and on the rate of change of current. *Network analysis and theorems* organises the calculation for large circuits, *diodes* replace the straight line $V = RI$ with a curve, and *transmission lines* apply the laws to short slices of a cable too long to be lumped.
