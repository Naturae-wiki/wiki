---
id: electromagnetism/circuits/network-theorems
title: Network analysis and theorems
summary: Node and mesh analysis, superposition, Thevenin and Norton equivalents.
prerequisites:
- electromagnetism/circuits/impedance
tags: [electromagnetism, circuits, thevenin-theorem, norton-theorem, superposition, nodal-analysis]
aliases: [teoremi delle reti elettriche, teorema di Thévenin, teorema di Norton]
references:
  - title: "Thévenin's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Th%C3%A9venin%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement, open-circuit voltage, sources switched off, ratio to the short-circuit current, AC impedances, test source for dependent sources, internal dissipation not reproduced."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at a wall socket. Behind it there are kilometres of cable, transformers, power stations. To predict what happens when you plug in a lamp, do you need to know all that? You need two numbers: the voltage with nothing plugged in, and how much it sags when a current is drawn. Everything else about the network is invisible from the socket.

This is the content of Thevenin's theorem, and it rests on one property, *linearity*: in a circuit made of sources, resistors, coils and capacitors, effects add and scale like their causes. The same property gives systematic methods that solve any such network, however tangled, by writing one set of linear equations.

## Assumptions and notation

The network consists of [impedances](impedance.md) with fixed values and of **independent sources**. A voltage source keeps a given voltage $\mathcal E$ between its terminals whatever the current, and a current source delivers a given current whatever the voltage. We write everything for phasors at one angular frequency $\omega$, in the steady state, with currents in amperes and impedances in ohms. Direct current is the special case in which impedances are resistances and phasors are real numbers. To lighten the notation we drop the tilde: here $V$, $I$ and $\mathcal E$ are phasors. We also assume that the equations of the network have one and only one solution. With positive resistances this is the rule. It fails for contradictory circuits, such as two different ideal batteries in parallel, and for an ideal coil and capacitor without resistance exactly at their resonance.

## Node analysis

[Kirchhoff's laws](kirchhoffs-laws.md) applied branch by branch give many equations. Choose better unknowns, and the voltage law takes care of itself.

Take one node as reference, with potential zero, and use as unknowns the potentials $V_1, V_2, \dots$ of the others. Any voltage is a difference of two of them, so the sum round a loop is zero automatically. Only the current law is left. For node $k$ the currents that leave through the admittances $Y = 1/Z$ equal those that sources send in:

$$
\sum_jY_{kj}(V_k - V_j) = I_k^\text{source}
$$

The sum runs over the branches at node $k$, with $V_j = 0$ if the branch goes to the reference. A voltage source $\mathcal E$ in series with $Z$ counts as a branch with current $(V_k - \mathcal E)/Z$. In matrix form this is $\mathbf Y\mathbf V = \mathbf I$. Each diagonal element is the sum of the admittances that meet at the node, and each off-diagonal one is minus the admittance between two nodes. The matrix is symmetric.

## Mesh analysis

The other choice makes the *current* law automatic. In a circuit that can be drawn on paper without crossings, assign to each window, or **mesh**, a current that runs round it, all in the same sense. A branch between two meshes carries the difference of the two. Each mesh current that enters a node also leaves it, so the current law holds. The voltage law for each mesh gives $\mathbf Z\mathbf I = \mathbf E$, where $\mathbf E$ collects the voltage sources met round each mesh. (A current source with an impedance in parallel is first turned into a voltage source in series, as shown below under Norton's form.) On the diagonal stands the sum of the impedances round the mesh, off it minus the shared impedance.

With $N$ nodes and $B$ branches the first method has $N - 1$ equations, the second $B - N + 1$. Use the shorter one.

## Superposition

The equations $\mathbf Y\mathbf V = \mathbf I$ are linear, and the sources stand only on the right, in $\mathbf I$. Split $\mathbf I$ into the contributions of the single sources, $\mathbf I = \mathbf I_1 + \mathbf I_2 + \dots$. If $\mathbf V_s$ solves the equations with $\mathbf I_s$ alone, then

$$
\mathbf Y(\mathbf V_1 + \mathbf V_2 + \dots) = \mathbf I_1 + \mathbf I_2 + \dots = \mathbf I
$$

So **every voltage and every current is the sum of those produced by each source acting alone**, with the others switched off. To switch off a voltage source means to set $\mathcal E = 0$: replace it with a *wire*. To switch off a current source means zero current: replace it with a *cut*. (Ideal voltage sources without series impedance fix some potentials directly. They bring known terms to the right-hand side, and the argument is unchanged.)

*Example.* Batteries of $12\unit V$ and $6\unit V$, with $2\unit\Omega$ and $3\unit\Omega$ in series, feed the same $6\unit\Omega$ load. With the second battery replaced by a wire, the load has in parallel $3\unit\Omega$, together $2\unit\Omega$, and gets $12\times2/(2 + 2) = 6\unit V$. With the first replaced, $2$ and $6\unit\Omega$ in parallel make $1.5\unit\Omega$, and the load gets $6\times1.5/(3 + 1.5) = 2\unit V$. The total is $8\unit V$, as Kirchhoff's laws give directly.

## Thevenin's theorem

**Statement.** Take a linear network with two terminals A and B, linked to the outside only through them (no magnetic coupling, no source inside controlled from outside). For anything connected to them, it behaves as a single voltage source $V_\text{th}$ in series with a single impedance $Z_\text{th}$:

$$
V = V_\text{th} - Z_\text{th}I
$$

where $V$ is the voltage of A relative to B and $I$ the current that leaves the network at A and returns at B. $V_\text{th}$ is the voltage with the terminals open. $Z_\text{th}$ is the impedance measured between the terminals with all internal independent sources switched off.

**Proof.** Whatever is connected outside, the network feels only the current $I$ that it draws. So replace the outside with a current source that draws the same $I$. If the solution with this source is still unique, nothing inside changes. (This excludes an ideal current source alone, which has only a Norton form.) Now apply superposition with two groups of sources.

1. *Internal sources on, external one off.* A current source that is off is a cut. The terminals are open, and the voltage is $V_\text{th}$ by definition.
2. *Internal sources off, external one on.* The network has only impedances, so its voltage is proportional to the current. A current $I$ that *enters* at A would give $+Z_\text{th}I$. Here it leaves, and the voltage is $-Z_\text{th}I$.

The sum is the statement. $\square$

**Norton's form.** Solve for the current:

$$
I = I_\text N - \frac{V}{Z_\text{th}},\qquad I_\text N = \frac{V_\text{th}}{Z_\text{th}}
$$

This describes a current source $I_\text N$ in *parallel* with the same impedance. For $V = 0$ we have $I = I_\text N$, so it is the current through a short circuit between the terminals. This gives a third way to find the impedance: $Z_\text{th} = V_\text{open}/I_\text{short}$, if they are not both zero.

## Worked example: an unbalanced bridge

A source of $10\unit V$ feeds two dividers, $R_1 = 100\unit\Omega$ over $R_3 = 200\unit\Omega$, and $R_2 = 300\unit\Omega$ over $R_4 = 150\unit\Omega$. An instrument of $50\unit\Omega$ joins their midpoints A and B. No two resistors are in series or in parallel, so step-by-step reduction fails. Remove the instrument, and the circuit is easy.

**Open voltage.** $V_A = 10\times200/300 = 6.67\unit V$ and $V_B = 10\times150/450 = 3.33\unit V$, so $V_\text{th} = 3.33\unit V$.

**Impedance.** Replace the source with a wire. Then $R_1$ and $R_3$ both join A to the same point, and $R_2$ and $R_4$ join B to it:

$$
R_\text{th} = \frac{100\times200}{300}\unit\Omega + \frac{300\times150}{450}\unit\Omega = 66.7\unit\Omega + 100\unit\Omega = 166.7\unit\Omega
$$

**Load.** $I = 3.33/(166.7 + 50) = 15.4\unit{mA}$, with $0.77\unit V$ across the instrument. For another instrument, one division is enough.

![Left: an unbalanced bridge with a load between A and B. Right: voltage against current at the terminals. The network can only be on the solid line, from the open-circuit voltage of 3.33 V down to the short-circuit current of 20 mA. The load imposes the dashed line, and the working point is where they cross](../../../figures/electromagnetism/circuits/bridge-and-load-line.svg)

**Check by nodes.** With the load in place, taking conductances in siemens,

$$
\begin{pmatrix}0.035 & -0.020\\ -0.020 & 0.030\end{pmatrix}\begin{pmatrix}V_A\\ V_B\end{pmatrix} = \begin{pmatrix}0.100\\ 0.0333\end{pmatrix}\unit A
$$

where $0.035 = \frac{1}{100} + \frac{1}{200} + \frac{1}{50}$ and $0.100 = 10/100$. The solution is $V_A = 5.64\unit V$, $V_B = 4.87\unit V$, and $(V_A - V_B)/50\unit\Omega = 15.4\unit{mA}$.

The graph shows something more. For direct current the *load* need not be linear. The network still imposes its straight line, and the working point is where it meets the curve of the load. This is how circuits with a *diode* are solved.

## Worked example: alternating current

A source of amplitude $10\unit V$ at $\omega = 10^4\unit{rad/s}$ feeds $R = 100\unit\Omega$ and then a capacitor $C = 1.0\unit{\mu F}$, with $Z_C = -100i\unit\Omega$. The output is taken across the capacitor. The divider rule and the parallel of $R$ and $Z_C$ give

$$
V_\text{th} = 10\,\frac{-100i}{100 - 100i}\unit V = (5 - 5i)\unit V,\qquad Z_\text{th} = \frac{100(-100i)}{100 - 100i}\unit\Omega = (50 - 50i)\unit\Omega
$$

Connect a coil of $20\unit\Omega$ and $10\unit{mH}$, with impedance $(20 + 100i)\unit\Omega$. Then

$$
I = \frac{5 - 5i}{70 + 50i}\unit A = (0.0135 - 0.0811i)\unit A
$$

with amplitude $82\unit{mA}$, late by $81^\circ$ with respect to the source. The two mesh equations give the same value.

## Checks and limiting cases

- **No load.** For $I = 0$, $V = V_\text{th}$. A voltmeter reads this only if its resistance is much greater than $|Z_\text{th}|$.
- **Stiff source.** For $Z_\text{th}\to0$ the voltage doesn't depend on the load. For $|Z_\text{th}|$ much greater than the load, the network acts as a source of current.
- **Balanced bridge.** If $R_1/R_3 = R_2/R_4$, $V_\text{th} = 0$ and no current flows in any passive load.
- **Dimensions.** Each entry of $\mathbf Y$ is in siemens, and siemens times volt is ampere.

## Common mistakes and limits

- **Superposing powers.** Power is quadratic in the currents. For sources of the same frequency the powers due to each alone do not add up to the true one.
- **Switching off the wrong way.** A voltage source becomes a wire, a current source a cut.
- **Reading the equivalent as a picture of the inside.** It is exact at the terminals only. The bridge with open terminals consumes $0.56\unit W$; its Thevenin equivalent consumes nothing.
- **Forgetting dependent sources.** If a source is controlled by a voltage or current of the network, as in models of *transistors*, it must stay on when $Z_\text{th}$ is found. Apply a test current from outside and compute the voltage.
- **Mixing frequencies.** $Z_\text{th}$ depends on $\omega$. For sources of different frequencies, solve once for each and add the signals in time.
- **Using it with nonlinear parts inside.** The network must be linear. For small variations about a working point one can linearize first.

## Connections

The page organizes [Kirchhoff's laws](kirchhoffs-laws.md) and the algebra of [impedances](impedance.md) into general methods. Which load draws the greatest power from $V_\text{th}$ and $Z_\text{th}$ is answered in *power in AC circuits*. *Two-port networks* extend the idea to boxes with an input and an output, where two voltages and two currents are linked by a matrix. The symmetry of $\mathbf Y$, valid without dependent sources, becomes there the property called *reciprocity*: exchanging the place of a current source and of a voltmeter doesn't change the reading.
