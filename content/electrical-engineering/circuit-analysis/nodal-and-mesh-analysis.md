---
id: electrical-engineering/circuit-analysis/nodal-and-mesh-analysis
title: "Nodal and mesh analysis"
summary: "Two systematic ways to turn any linear circuit into a small set of equations, and the matrix form that circuit simulators solve."
prerequisites: [electromagnetism/circuits/kirchhoffs-laws, algebra/linear-algebra/linear-operators]
tags: [circuits, nodal-analysis, mesh-analysis, conductance-matrix]
aliases: [metodo dei nodi, metodo delle maglie, analisi nodale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Nodal analysis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Nodal_analysis
    license: CC-BY-SA-4.0
    note: "Checked: N-1 node equations, diagonal and off-diagonal entries of the conductance matrix, supernode with its constraint equation."
---

A circuit with six components has six currents and six voltages, and [Kirchhoff's laws](../../electromagnetism/circuits/kirchhoffs-laws.md) relate them all. Writing every law for every branch works, but it gives far more equations than needed. The way out is to choose a few unknowns from which everything else follows at once. In **nodal analysis** the unknowns are the voltages of the nodes: once they are known, Ohm's law gives the current in each resistor. In **mesh analysis** the unknowns are currents that circulate around the windows of the circuit diagram. Each choice satisfies one of Kirchhoff's laws automatically, so that only the other one has to be written down.

## The two choices of unknowns

A **node** is a set of points joined by ideal wire, hence all at the same potential. Choose one node as the **reference** and call its voltage zero. The **node voltage** $v_k$, in volts, is the voltage of node $k$ relative to the reference. The voltage across a component between nodes $j$ and $k$ is then $v_j - v_k$. Around any closed loop these differences add up to zero, whatever the values of $v_k$: Kirchhoff's voltage law (KVL) is built in. What remains is Kirchhoff's current law (KCL). For a connected circuit with $N$ nodes it is written at $N-1$ of them, since the equation at the reference is the sum of the others with the sign changed.

A **mesh** is a loop of a flat circuit diagram with no component inside it, like a window pane. The **mesh current** $i_k$, in amperes, is imagined to flow all the way round mesh $k$. A component on the border of two meshes carries the difference of their currents if both circulate clockwise. Each mesh current enters and leaves every node it meets, so KCL is built in, and KVL is written once per mesh. A connected circuit with $B$ branches has $B-N+1$ meshes.

Meshes exist when the circuit is **planar**, that is, when it can be drawn on paper without crossing wires. Nodal analysis has no such restriction.

![The same circuit prepared for the two methods. Top: the node voltages $v_1$ and $v_2$, measured from the reference node; the left node is known because an ideal source fixes it. Bottom: three clockwise mesh currents; $i_3$ is known because the current source fixes it at $-2$ mA.](../../../figures/electrical-engineering/circuit-analysis/nodal-mesh-two-node-circuit.svg)

## Nodal equations and the conductance matrix

Take a node $k$ joined to other nodes $j$ by resistors of conductance $G_{kj} = 1/R_{kj}$, in siemens ($\mathrm{S}$). Let $G_{k0}$ be the conductance from node $k$ to the reference, and $I_k$ the total current that independent current sources push *into* the node. The current leaving through each resistor is its conductance times the voltage drop away from $k$. KCL says that what leaves equals what enters:

$$
G_{k0}\,v_k + \sum_{j\ne k} G_{kj}\,(v_k - v_j) = I_k .
$$

Collect the terms in $v_k$:

$$
\Big(G_{k0} + \sum_{j\ne k}G_{kj}\Big)v_k - \sum_{j\ne k}G_{kj}\,v_j = I_k .
$$

All the nodes together form one matrix equation, $\mathbf G\,\mathbf v = \mathbf I$, which can be written by inspection:

- the diagonal entry of row $k$ is the sum of all conductances attached to node $k$;
- the entry in row $k$ and column $j$ is *minus* the conductance directly between the two nodes;
- the right-hand side is the source current entering each node.

For a circuit of resistors and independent current sources, $\mathbf G$ is symmetric. It is also invertible if all resistances are positive and finite and every node is connected to the reference through resistors. To see this, multiply on the left by $\mathbf v^\mathsf T$. Each resistor contributes its conductance times the square of the voltage across it:

$$
\mathbf v^\mathsf T\mathbf G\,\mathbf v = \sum_k G_{k0}\,v_k^2 + \sum_{j<k}G_{kj}\,(v_k-v_j)^2 .
$$

This is the total power dissipated. It vanishes only if no resistor has a voltage across it, which forces every node to the reference voltage, $\mathbf v = 0$. A square matrix that sends only the zero vector to zero is invertible, as for any [linear operator](../../algebra/linear-algebra/linear-operators.md) on a finite-dimensional space, so the solution exists and is unique.

The mesh equations have the same form, $\mathbf R\,\mathbf i = \mathbf V$. With all mesh currents clockwise, the diagonal entry is the sum of the resistances around the mesh, an off-diagonal entry is minus the shared resistance, and the right-hand side is the sum of the source voltages that drive current clockwise.

## Worked example, solved twice

In the figure $V_s = 12\unit{V}$, $R_1 = 2\unit{k\Omega}$, $R_2 = 4\unit{k\Omega}$, $R_3 = 1\unit{k\Omega}$, $R_4 = 3\unit{k\Omega}$ and $I_s = 2\unit{mA}$, flowing upwards into node 2. With voltages in volts and resistances in kilohms, currents come out in milliamperes.

**Nodes.** The left node is at $12\unit{V}$, so only two equations are needed:

$$
\frac{v_1 - 12}{2} + \frac{v_1}{4} + \frac{v_1 - v_2}{1} = 0, \qquad
\frac{v_2 - v_1}{1} + \frac{v_2}{3} = 2 .
$$

Moving the known voltage to the right gives

$$
\begin{pmatrix} 1.75 & -1 \\ -1 & \tfrac43 \end{pmatrix}
\begin{pmatrix} v_1 \\ v_2 \end{pmatrix} =
\begin{pmatrix} 6 \\ 2 \end{pmatrix} .
$$

The determinant is $1.75\cdot\tfrac43 - 1 = \tfrac43$, so $v_1 = (6\cdot\tfrac43 + 2)/\tfrac43 = 7.5\unit{V}$ and $v_2 = (1.75\cdot2 + 6)/\tfrac43 = 7.125\unit{V}$.

**Meshes.** The current source lies on the outer edge of mesh 3 and points against the clockwise direction, so $i_3 = -2\unit{mA}$. KVL around the other two meshes reads

$$
2\,i_1 + 4\,(i_1 - i_2) = 12, \qquad 4\,(i_2 - i_1) + 1\,i_2 + 3\,(i_2 - i_3) = 0 ,
$$

or $6i_1 - 4i_2 = 12$ and $-4i_1 + 8i_2 = -6$. The solution is $i_1 = 2.25\unit{mA}$, $i_2 = 0.375\unit{mA}$.

**Comparison.** The meshes give $v_1 = R_2(i_1 - i_2) = 4\cdot1.875 = 7.5\unit{V}$ and $v_2 = R_4(i_2 - i_3) = 3\cdot2.375 = 7.125\unit{V}$, as before. Power is a further check. The sources deliver $12\cdot2.25 + 7.125\cdot2 = 41.25\unit{mW}$. The resistors absorb $10.125 + 14.0625 + 0.1406 + 16.9219 = 41.25\unit{mW}$.

## Voltage sources and modified nodal analysis

An ideal voltage source has no conductance, so its current cannot be written in terms of its voltage. In the example this did not matter, because one end of the source was at the reference. If it joins two unknown nodes $a$ and $b$, enclose both in a **supernode**: write one KCL equation for everything that leaves the pair, and add the constraint $v_a - v_b = V_s$. The dual case, a current source shared by two meshes, is handled by a **supermesh**: write KVL around the outside of both and add the condition that the difference of the two currents equals the source current.

A program prefers one rule without special cases. **Modified nodal analysis**, the form used by circuit simulators of the SPICE family, keeps the current through each voltage source as an extra unknown and adds the voltage of the source as an extra equation:

$$
\begin{pmatrix} \mathbf G & \mathbf B \\ \mathbf B^\mathsf T & \mathbf 0 \end{pmatrix}
\begin{pmatrix} \mathbf v \\ \mathbf j \end{pmatrix} =
\begin{pmatrix} \mathbf I \\ \mathbf V \end{pmatrix} .
$$

Each column of $\mathbf B$ belongs to one source and holds $+1$ at its positive node, $-1$ at its negative node and zeros elsewhere. The vector $\mathbf j$ holds the currents flowing from the positive terminal to the negative one *inside* each source. For the example, with the left node restored as unknown $v_0$ and conductances in millisiemens,

$$
\begin{pmatrix} 0.5 & -0.5 & 0 & 1 \\ -0.5 & 1.75 & -1 & 0 \\ 0 & -1 & \tfrac43 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix}
\begin{pmatrix} v_0 \\ v_1 \\ v_2 \\ j \end{pmatrix} =
\begin{pmatrix} 0 \\ 0 \\ 2 \\ 12 \end{pmatrix} .
$$

The solution is $v_0 = 12\unit{V}$, the same $v_1$ and $v_2$, and $j = -2.25\unit{mA}$. The minus sign says that the source delivers power. In a large circuit each node touches few components, so most entries are zero, and [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md) has methods that exploit this.

## Checks, limits and common mistakes

- **Dimensions.** Every term of a nodal equation is a current, every term of a mesh equation is a voltage. A resistance in the numerator of a nodal equation is an error.
- **Limiting case.** Let $R_3 \to \infty$ in the example. The circuit splits in two: $v_1 = 12\cdot4/(2+4) = 8\unit{V}$, a voltage divider, and $v_2 = 2\cdot3 = 6\unit{V}$. The nodal equations give the same once the terms with $R_3$ are removed.
- **Mixed signs.** Pick "currents leaving" for the resistors and keep it at every node. A source current entering the node then goes on the right with a plus sign.
- **Forgotten source current.** The current in a voltage source is unknown. Setting it to zero in KCL is wrong.
- **Mesh current taken for branch current.** In the example $R_2$ carries $i_1 - i_2$, not $i_1$.
- **Dependent sources.** A source controlled by another voltage or current adds terms on the left, and the matrix is in general no longer symmetric. The proof of invertibility above then does not apply.
- **Contradictory circuits.** Two different ideal voltage sources in parallel have no solution, and the matrix is singular.

Which method is shorter depends on the count: $N-1$ node equations less one for each voltage source, against $B-N+1$ mesh equations less one for each current source.

Linearity is essential for the matrix form. For diodes and transistors KCL still holds, but the equations are nonlinear. They are solved by repeated linearisation, or replaced by [small-signal models](../analog-electronics/small-signal-models.md) near an operating point.

## Connections

The linearity of $\mathbf G\,\mathbf v = \mathbf I$ is the origin of superposition and of the Thévenin and Norton equivalents in [network theorems](../../electromagnetism/circuits/network-theorems.md). With alternating sources of a single frequency, the same rules hold with [phasors](../../electromagnetism/circuits/phasors.md) for voltages and complex admittances for conductances. For transients the entries become functions of $s$, as in [circuits in the Laplace domain](laplace-circuit-analysis.md). On the scale of a national grid, the nodal matrix is the starting point of [power flow analysis](../power-systems/power-flow-analysis.md).
