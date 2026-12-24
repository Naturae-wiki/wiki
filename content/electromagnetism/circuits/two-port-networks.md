---
id: electromagnetism/circuits/two-port-networks
title: Two-port networks
summary: Describing circuits with input and output ports by matrices of parameters.
prerequisites:
- electromagnetism/circuits/network-theorems
tags: [electromagnetism, circuits, two-port-network, impedance-matrix, transmission-matrix, reciprocity]
aliases: [quadripoli, reti due porte, doppi bipoli]
references:
- title: Two-port network
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Two-port_network
  license: CC-BY-SA-4.0
  note: Checked the port condition, reciprocity and symmetry in the z, h and chain parameters, the conversion from z to chain parameters, and the warning on interconnections.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A signal enters an amplifier, a filter or a long cable at one end and leaves it at the other. To use such a box we rarely want to know what each component inside is doing. We want to know what the box does to the signal, how much current it asks of the source, and how its output reacts to a load.

[Thevenin's theorem](network-theorems.md) answered the same kind of question for a network with one pair of terminals: two numbers are enough. With two pairs there are two voltages and two currents, and linearity ties them together with two equations. If the box contains no independent sources, **four numbers** describe it completely as seen from outside. Written as a matrix, they make a chain of boxes as easy to compute as a product.

## Ports and assumptions

A **port** is a pair of terminals such that the current entering at one is equal, at every instant, to the current leaving at the other. A **two-port network** has two of them, port 1 (usually the input) and port 2 (the output). $V_1$ and $V_2$ are the voltages of the upper terminals relative to the lower ones, in volts. $I_1$ and $I_2$ are the currents that *enter* the box at the upper terminals, in amperes.

We assume that:

- the network is linear, with fixed [impedances](impedance.md), and possibly sources controlled by its own voltages or currents, as in the model of a transistor;
- it contains no *independent* sources;
- all quantities are phasors at one angular frequency $\omega$ (in $\mathrm{rad/s}$), in the steady state. The four parameters in general depend on $\omega$.

## Impedance and admittance parameters

Drive both ports with current sources $I_1$ and $I_2$, and assume that the solution is unique. By superposition each voltage is a sum of two terms, one proportional to each current:

$$
V_1 = z_{11}I_1 + z_{12}I_2,\qquad V_2 = z_{21}I_1 + z_{22}I_2
$$

The **impedance parameters** are in ohms. Each is found by leaving one port open: with $I_2 = 0$, $z_{11} = V_1/I_1$ is the impedance seen at the input, and $z_{21} = V_2/I_1$ says how much voltage appears at the output. With $I_1 = 0$ one finds $z_{12}$ and $z_{22}$ in the same way.

If the matrix can be inverted, the currents follow from the voltages, $\mathbf I = \mathbf Y\mathbf V$ with $\mathbf Y = \mathbf Z^{-1}$. These **admittance parameters**, in siemens, are measured with one port *short-circuited*: $y_{21} = I_2/V_1$ with $V_2 = 0$.

Not every box has both descriptions. A single impedance $Z$ in series between the upper terminals, with a plain wire below, forces $I_1 = -I_2$. The two currents can't be chosen freely, so $\mathbf Z$ doesn't exist, while $\mathbf Y$ does.

## Hybrid parameters: a transistor as a box

One may also take $I_1$ and $V_2$ as the independent quantities:

$$
V_1 = h_{11}I_1 + h_{12}V_2,\qquad I_2 = h_{21}I_1 + h_{22}V_2
$$

$h_{11}$ is in ohms, $h_{22}$ in siemens, the other two are pure numbers. This **hybrid** set suits a bipolar *transistor* with the emitter common to both ports, for small signals about a working point. Then $h_{21}$ is the current gain $\beta$ and $h_{11}$ is the resistance seen at the base, while $h_{12}$ and $h_{22}$ are small.

*Example.* Take $h_{11} = 1.29\unit{k\Omega}$, $h_{21} = 150$, and neglect the other two. A resistor $R_C = 2.0\unit{k\Omega}$ at the output imposes $V_2 = -R_CI_2$. So $V_2 = -R_Ch_{21}I_1$ with $I_1 = V_1/h_{11}$, and

$$
\frac{V_2}{V_1} = -\frac{h_{21}R_C}{h_{11}} = -\frac{150\times2.0}{1.29} = -233
$$

If the signal comes from a source of internal resistance $1.0\unit{k\Omega}$, only the fraction $1.29/2.29$ of its voltage reaches port 1, and the gain from source to output falls to $-131$. Nothing about the inside of the transistor was needed.

## The chain matrix

For boxes connected one after another, it pays to express the *input* pair through the *output* pair. In a chain the current leaving one box enters the next, so here we use the outgoing current $I_2' = -I_2$:

$$
\begin{pmatrix}V_1\\ I_1\end{pmatrix} = \begin{pmatrix}A & B\\ C & D\end{pmatrix}\begin{pmatrix}V_2\\ I_2'\end{pmatrix}
$$

$A$ and $D$ are pure numbers, $B$ is in ohms, $C$ in siemens. If a second box has input $(V_2, I_2')$ and output $(V_3, I_3')$, substitution gives

$$
\begin{pmatrix}V_1\\ I_1\end{pmatrix} = \mathbf M\begin{pmatrix}V_2\\ I_2'\end{pmatrix} = \mathbf M\,\mathbf N\begin{pmatrix}V_3\\ I_3'\end{pmatrix}
$$

**The matrix of a chain is the product of the matrices**, in the order in which the signal meets them.

Two bricks build many circuits. An impedance $Z$ in series leaves the current unchanged and drops the voltage by $ZI_2'$. An impedance $Z$ across the line leaves the voltage unchanged and diverts the current $V_2/Z$. Hence

$$
\mathbf M_\text{series} = \begin{pmatrix}1 & Z\\ 0 & 1\end{pmatrix},\qquad \mathbf M_\text{shunt} = \begin{pmatrix}1 & 0\\ 1/Z & 1\end{pmatrix}
$$

**With a load** $Z_L$ at the output, $V_2 = Z_LI_2'$. Insert this in the two rows:

$$
\frac{V_2}{V_1} = \frac{Z_L}{AZ_L + B},\qquad Z_\text{in} = \frac{V_1}{I_1} = \frac{AZ_L + B}{CZ_L + D}
$$

For an open output, $Z_L\to\infty$, these become $1/A$ and $A/C$.

**From $\mathbf Z$ to the chain matrix.** Let $z_{21}\ne0$. The second impedance equation, with $I_2 = -I_2'$, gives $I_1 = (V_2 + z_{22}I_2')/z_{21}$. Put this into the first:

$$
V_1 = \frac{z_{11}}{z_{21}}V_2 + \left(\frac{z_{11}z_{22}}{z_{21}} - z_{12}\right)I_2'
$$

Reading off the coefficients, $A = z_{11}/z_{21}$, $B = (z_{11}z_{22} - z_{12}z_{21})/z_{21}$, $C = 1/z_{21}$, $D = z_{22}/z_{21}$.

## Reciprocity

If the box contains only impedances, with no controlled sources, then $z_{12} = z_{21}$: a current injected at port 1 produces at port 2 the same voltage that it would produce at port 1 if injected at port 2.

*Proof.* Use [node analysis](network-theorems.md). The node potentials form a column $\mathbf v$ that satisfies $\mathbf Y_\text n\mathbf v = \mathbf i$, where the matrix $\mathbf Y_\text n$ of the nodes is symmetric because there are only impedances. For each port $p$ let $\mathbf a_p$ be the column with $+1$ at its upper node, $-1$ at its lower node and $0$ elsewhere (no entry for the reference node). A current $I_p$ entering above and leaving below is the source column $\mathbf a_pI_p$, and the voltage of the port is $V_p = \mathbf a_p^\mathsf T\mathbf v$. Therefore

$$
V_1 = \mathbf a_1^\mathsf T\,\mathbf Y_\text n^{-1}\mathbf a_2\,I_2\quad\text{for } I_1 = 0,\qquad z_{12} = \mathbf a_1^\mathsf T\,\mathbf Y_\text n^{-1}\mathbf a_2
$$

A number equals its own transpose, and the inverse of a symmetric matrix is symmetric, so $z_{12} = \mathbf a_2^\mathsf T\,\mathbf Y_\text n^{-1}\mathbf a_1 = z_{21}$. $\square$

In terms of the chain matrix, the coefficients above give

$$
AD - BC = \frac{z_{11}z_{22} - (z_{11}z_{22} - z_{12}z_{21})}{z_{21}^2} = \frac{z_{12}}{z_{21}}
$$

so a reciprocal box has $AD - BC = 1$, and only three of its parameters are independent. Both bricks satisfy this, and determinants multiply along a chain. If the box is also **symmetric**, the same from both ends, then $z_{11} = z_{22}$, or $A = D$, and two parameters are left. In hybrid parameters, solving for the voltages gives $z_{12} = h_{12}/h_{22}$ and $z_{21} = -h_{21}/h_{22}$, so reciprocity reads $h_{12} = -h_{21}$. The transistor above, with $h_{21} = 150$ and $h_{12}\approx0$, is far from it: it passes signals almost only one way, as an amplifier should.

## Worked example: an attenuator

Between two resistors of $26\unit\Omega$ in series, put one of $35\unit\Omega$ across the line. Multiply the three bricks:

$$
\begin{pmatrix}1 & 26\\ 0 & 1\end{pmatrix}\begin{pmatrix}1 & 0\\ \frac1{35} & 1\end{pmatrix}\begin{pmatrix}1 & 26\\ 0 & 1\end{pmatrix} = \begin{pmatrix}1.743 & 71.31\unit\Omega\\ 0.02857\unit S & 1.743\end{pmatrix}
$$

The determinant is $1.743^2 - 71.31\times0.02857 = 1.00$, as it must be. With a load of $50\unit\Omega$,

$$
Z_\text{in} = \frac{1.743\times50 + 71.31}{0.02857\times50 + 1.743}\unit\Omega = 49.96\unit\Omega,\qquad \frac{V_2}{V_1} = \frac{50}{1.743\times50 + 71.31} = 0.316
$$

The box divides the voltage by about $\sqrt{10}$, so the power by $10$, and the source hardly notices it: it still sees $50\unit\Omega$. For a symmetric reciprocal box, the load that reproduces itself follows from $Z_0 = (AZ_0 + B)/(CZ_0 + A)$, that is $Z_0 = \sqrt{B/C} = 49.96\unit\Omega$. Two such boxes in a chain therefore divide the power by $100$, and the ratio of the voltages, from the squared matrix, is $0.0995\approx0.316^2$. Here the ratios do multiply, because each box sees the load for which it was designed.

## Worked example: two filter sections

One resistor $R$ in series and a capacitor $C_1$ across the line have, with $u = \omega RC_1$, the open-output ratio $1/A$ with $A = 1 + iu$. For two sections, multiply:

$$
\begin{pmatrix}1 + iu & R\\ iu/R & 1\end{pmatrix}^2:\qquad A = (1 + iu)^2 + iu = 1 + 3iu - u^2
$$

![Left: two boxes in a chain, where the output voltage and current of the first are the input of the second. Right: amplitude ratio of two equal RC sections against frequency. The solid line is the true one, from the product of matrices; the dashed line squares the ratio of a single section, as if the second section drew no current from the first. At ωRC = 1 they give 1/3 and 1/2](../../../figures/electromagnetism/circuits/two-port-cascade-and-loading.svg)

Squaring the ratio of one section would give $(1 + iu)^2$. The extra $iu$ is the *loading*: the second section draws current from the first. At $u = 1$ the output is $1/|3i| = 1/3$ of the input, not $1/|1 + i|^2 = 1/2$. With $R = 1.0\unit{k\Omega}$ and $C_1 = 0.10\unit{\mu F}$ this happens at $\omega = 10^4\unit{rad/s}$, or $1.6\unit{kHz}$.

## Checks and limiting cases

- **Nothing in the box.** For $Z\to0$ in series, or $Z\to\infty$ across, the brick becomes the unit matrix.
- **Slow signals.** For $u\to0$ the capacitors carry no current and $V_2 = V_1$. For $u\to\infty$, $|A|\to u^2$ and the loading term is negligible, so the two curves meet at both ends.
- **Dimensions.** $BC$ is in $\mathrm{\Omega\,S}$, a pure number, like $AD$.

## Common mistakes and limits

- **Forgetting the direction of $I_2$.** It enters the box for $\mathbf Z$, $\mathbf Y$ and $\mathbf h$, and leaves it in the chain matrix as used here. Other texts may choose differently.
- **Multiplying voltage gains.** This is right only if the second box draws negligible current, or if each gain was computed with the next box connected.
- **Inverting single elements.** In general $y_{11}$ is not $1/z_{11}$. One is measured with the other port shorted, the other with it open.
- **Assuming that ports stay ports.** Interconnecting boxes in other ways, for example with inputs in series, can make the currents at the two terminals of a port differ. Then adding the matrices gives a wrong result.
- **Using small-signal parameters for large signals.** Those of a transistor hold near one working point.
- **Applying reciprocity to everything.** Besides controlled sources, some devices with magnetized materials violate it.

## Connections

The page extends the [network theorems](network-theorems.md) from one pair of terminals to two. The chain matrix is a natural tool for *electric filters* with several sections and for *transmission lines*, treated as many short boxes in sequence. The same algebra, with ray height and angle in place of voltage and current, describes lenses in *ray transfer matrices*.
