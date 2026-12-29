---
id: electrical-engineering/power-systems/power-flow-analysis
title: "Power flow analysis"
summary: "The nonlinear equations that link voltages and powers at the nodes of a grid, per-unit quantities, and their solution by Newton's method."
prerequisites: [electrical-engineering/circuit-analysis/nodal-and-mesh-analysis, numerical-analysis/core-algorithms/root-finding, electrical-engineering/power-systems/power-transmission-lines]
tags: [power-systems, power-flow, newton-method, per-unit]
aliases: ["calcolo dei flussi di potenza", "load flow", "ripartizione dei flussi di potenza"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Power-flow study"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Power-flow_study
    license: CC-BY-SA-4.0
    note: "Checked: known quantities at slack, generator and load buses, flat start, steps of the Newton-Raphson method, slow convergence of Gauss-Seidel, linear DC power flow."
---

A grid operator knows how much power each town takes and how much each power station has been told to supply. What are then the voltages at all the nodes, and how heavily is each line loaded? This is the question of **power flow analysis**. It is asked before a line is taken out for repair, before a new generator is connected, and many times a day to check that the grid would survive the loss of any single element.

If the loads were impedances and the sources ideal, the answer would follow from linear circuit equations. But the data are *powers*. Power is a product of voltage and current, and the current itself depends on the unknown voltages. The equations are therefore nonlinear and are solved by iteration.

## Per-unit quantities

A grid contains several voltage levels joined by transformers. To avoid carrying the turns ratios along, each quantity is divided by a base value. Choose one three-phase base power $S_b$ (in $\mathrm{VA}$) for the whole grid, and a base line voltage $V_b$ (in $\mathrm{V}$) for each level, normally its rated voltage. The other bases follow:

$$
Z_b = \frac{V_b^2}{S_b}, \qquad I_b = \frac{S_b}{\sqrt3\,V_b} .
$$

The results are pure numbers, marked p.u. With these bases the factors $3$ and $\sqrt3$ disappear, so $S = VI^*$ holds for the three-phase power. If the base voltages have the ratio of the transformer, an ideal transformer disappears as well: its referred impedance has the same per-unit value on both sides, because $Z_b$ changes with the square of the voltage, as the impedance does.

Take the $400\unit{kV}$, $200\unit{km}$ line of the page on [overhead lines](power-transmission-lines.md): $R = 6\unit{\Omega}$, $X = 65.5\unit{\Omega}$, and a susceptance of $343\unit{\mu S}$ at each end. With $S_b = 500\unit{MVA}$ the base impedance is $400^2/500 = 320\unit{\Omega}$. The series impedance is $0.01875 + \mathrm j0.2047$ and each end susceptance is $343\times10^{-6}\times320 = 0.1098$. Here $\mathrm j$ is the imaginary unit.

## The equations

A node of the grid is called a **bus**. As in [nodal analysis](../circuit-analysis/nodal-and-mesh-analysis.md), the injected currents are $I_i = \sum_kY_{ik}V_k$. In the admittance matrix, $Y_{ii}$ is the sum of all admittances connected to bus $i$, and $Y_{ik}$ is minus the admittance between buses $i$ and $k$. Write $Y_{ik} = G_{ik} + \mathrm jB_{ik}$ and $V_i = |V_i|\,e^{\mathrm j\theta_i}$. The [complex power](../../electromagnetism/circuits/ac-power.md) injected at bus $i$, positive for generation and negative for load, is

$$
P_i + \mathrm jQ_i = V_iI_i^* = \sum_k |V_i||V_k|\,e^{\mathrm j(\theta_i-\theta_k)}\,(G_{ik} - \mathrm jB_{ik}) .
$$

Let $\theta_{ik} = \theta_i - \theta_k$. Expand the exponential and separate the real and imaginary parts:

$$
\begin{aligned}
P_i &= \sum_k |V_i||V_k|\,(G_{ik}\cos\theta_{ik} + B_{ik}\sin\theta_{ik}), \\
Q_i &= \sum_k |V_i||V_k|\,(G_{ik}\sin\theta_{ik} - B_{ik}\cos\theta_{ik}) .
\end{aligned}
$$

Each bus has four quantities, $P$, $Q$, $|V|$ and $\theta$, and two equations. Two quantities must be given.

| Bus type | Given | Found |
|---|---|---|
| Load (PQ) | $P$, $Q$ | $\lvert V\rvert$, $\theta$ |
| Generator (PV) | $P$, $\lvert V\rvert$ | $Q$, $\theta$ |
| Slack | $\lvert V\rvert$, $\theta$ | $P$, $Q$ |

One **slack bus** is needed for two reasons. Only angle differences appear in the equations, so one angle must be chosen as the reference. And the line losses are unknown before the solution, so one generator must be left free to supply them. With $N$ buses, of which one is the slack and $g$ are PV buses, there are $N-1$ unknown angles and $N-1-g$ unknown magnitudes, in total $2(N-1) - g$, matched by as many equations.

## Newton's method

Collect the unknown angles and magnitudes in a vector $x$. For a trial $x$, the **mismatch** is the difference between the specified powers and the calculated ones. [Newton's method](../../numerical-analysis/core-algorithms/root-finding.md) replaces the equations by their tangent at $x$ and solves the linear system

$$
\begin{pmatrix} \partial P/\partial\theta & \partial P/\partial|V| \\ \partial Q/\partial\theta & \partial Q/\partial|V| \end{pmatrix}
\begin{pmatrix} \Delta\theta \\ \Delta|V| \end{pmatrix}
=
\begin{pmatrix} \Delta P \\ \Delta Q \end{pmatrix} .
$$

The matrix is the **Jacobian**. Add the corrections to $x$, compute the new mismatch and repeat until it is below a tolerance. The usual first guess is the **flat start**: all unknown magnitudes equal to 1 and all angles zero. Since a bus is joined directly to only a few others, most entries of the Jacobian are zero, and solvers for sparse matrices handle very large grids quickly.

## Worked example

Bus 1 is the slack, held at $433\unit{kV}$, or $1.0825\angle0^\circ$. The line above connects it to bus 2, a PQ bus with a load of $500\unit{MW}$ at power factor $0.95$ lagging. The injections at bus 2 are therefore $P_2 = -1$ and $Q_2 = -0.3287$.

The series admittance is $1/(0.01875 + \mathrm j0.2047) = 0.4438 - \mathrm j4.8448$. Adding the end susceptance, $Y_{22} = 0.4438 - \mathrm j4.7351$, while $Y_{21} = -0.4438 + \mathrm j4.8448$.

**First iteration.** At the flat start $|V_2| = 1$ and $\theta_2 = 0$, the formulas give $P_2 = 0.4438 - 0.4438\times1.0825 = -0.0366$ and $Q_2 = 4.7351 - 4.8448\times1.0825 = -0.5095$. The mismatches are $\Delta P = -0.9634$ and $\Delta Q = 0.1808$. The system is

$$
\begin{pmatrix} 5.2445 & 0.4072 \\ -0.4804 & 4.2256 \end{pmatrix}
\begin{pmatrix} \Delta\theta \\ \Delta|V| \end{pmatrix}
= \begin{pmatrix} -0.9634 \\ 0.1808 \end{pmatrix},
$$

with solution $\Delta\theta = -0.1854\unit{rad}$ and $\Delta|V| = 0.0217$.

| Iteration | $\lvert V_2\rvert$ | $\theta_2$ | Largest mismatch |
|---|---|---|---|
| 0 | $1.0000$ | $0$ | $0.96$ |
| 1 | $1.0217$ | $-10.621^\circ$ | $0.095$ |
| 2 | $1.0007$ | $-10.670^\circ$ | $0.0021$ |
| 3 | $1.0002$ | $-10.676^\circ$ | $1.1\times10^{-6}$ |

The voltage is $400.1\unit{kV}$, which agrees with the page on overhead lines: there $433\unit{kV}$ was found to be needed for $400\unit{kV}$ at the load. The slack bus injects $509.8\unit{MW}$ and $152\unit{Mvar}$, so the loss is $9.8\unit{MW}$.

![Top: the two-bus system in per unit; the capacitors stand for the susceptance at each end. Bottom left: voltage at bus 2 against load at power factor 0.95, with the two solutions at a load of 1 marked by dots. They meet at a load of 1.98, beyond which no solution exists. Bottom right: the largest mismatch falls much faster with Newton's method than with Gauss-Seidel iteration.](../../../figures/electrical-engineering/power-systems/two-bus-power-flow.svg)

Close to the solution the error is roughly squared at each step. The older **Gauss-Seidel** method solves for one voltage at a time and needs no matrix, but here each iteration reduces the mismatch only by a factor of about 5.

## Two solutions, or none

The equations are quadratic in the voltages, so they can have several solutions. The figure shows two for our line: at the same load, $|V_2| = 1.000$ and $|V_2| = 0.221$. The second needs a very large current and is not a normal operating point. From an unsuitable first guess, Newton's method can converge to it.

As the load grows the two solutions approach each other. They meet at $1.98\unit{p.u.}$, or $990\unit{MW}$, with a voltage of only $0.66$. Beyond this point there is no solution: the line cannot deliver such a power at this power factor and sending voltage. Approaching the limit in a real grid leads to **voltage collapse**. At the limit the Jacobian is singular, so an iteration that fails to converge may be a warning about the grid and not a fault in the program.

## The linear approximation

On high-voltage lines $R \ll X$, magnitudes are near 1 and angle differences are small. Setting $G_{ik} = 0$, $|V| = 1$ and $\sin\theta_{ik} \approx \theta_{ik}$ leaves

$$
P_i = \sum_{k\ne i}\frac{\theta_i - \theta_k}{X_{ik}} ,
$$

a linear system with the form of a resistive network, hence the name **DC power flow**. In the example $\theta_2 \approx -0.2047\unit{rad} = -11.7^\circ$, against the exact $-10.7^\circ$. The approximation is fast and always solvable for a connected grid, but it says nothing about voltages, reactive power or losses.

## Common mistakes and limits

- **Sign of the injections.** A load is a negative injection. With the wrong sign the voltage at bus 2 would lead.
- **Mixing bases.** Transformer impedances are quoted on the transformer's own rating. To change the base power, multiply by $S_{b,\text{new}}/S_{b,\text{old}}$.
- **Ignoring generator limits.** A generator holds its voltage only while its reactive power is within limits. When it reaches one, the bus must be changed from PV to PQ and the calculation repeated.
- **Reading more into the result than it holds.** The analysis gives a balanced steady state. It does not say whether the machines stay in step after a disturbance, nor what [frequency](grid-frequency-control.md) results when generation and load differ.

**Limiting case.** With no load the solution is $|V_2| = 1.107$, or 2.3% above the sending end: the Ferranti effect. The solved voltages are also the starting point for calculating [faults](faults-and-protection.md).
