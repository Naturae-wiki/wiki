---
id: quantum-field-theory/interactions/feynman-diagrams
title: Feynman diagrams
summary: Graphical representation of terms in the perturbative expansion, with rules assigning lines and vertices to factors.
prerequisites: [quantum-field-theory/interactions/wicks-theorem]
tags: [quantum-field-theory, interactions, feynman-diagrams, symmetry-factors, perturbation-theory]
aliases: [diagrammi di Feynman, grafici di Feynman]
references:
  - title: Feynman diagram
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Feynman_diagram
    license: CC-BY-SA-4.0
    note: "Introduced by Feynman in 1948, symmetry factors, cancellation of vacuum bubbles, one free momentum integral per loop, diagrams are not pictures of trajectories."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Wick's theorem](wicks-theorem.md) turns each order of perturbation theory into a sum over ways of joining points in pairs. Most of these ways give the same integral, so listing them one by one is wasteful. **Feynman diagrams**, introduced by Richard Feynman in 1948, group them. A diagram is a set of points joined by lines, and it stands for one integral; a short list of rules says how to write that integral down from the drawing. The picture to keep in mind is that of a circuit diagram: the shape on the page does not matter, only what is connected to what, and each element stands for a definite factor.

The running example is a real scalar field with interaction $\mathcal L_\text{int} = -\frac{\lambda}{4!}\phi^4$. Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used, and $D_F(x - y)$ is the [Feynman propagator](../canonical-quantization/feynman-propagator.md).

## The rules

To compute the correlation function $\langle\Omega|T\,\phi(x_1)\cdots\phi(x_n)|\Omega\rangle$, where $|\Omega\rangle$ is the vacuum of the interacting theory, to order $\lambda^V$, draw every distinct diagram with $n$ external points and up to $V$ vertices. Four lines meet at each vertex and one line ends at each external point. Leave out diagrams containing a piece connected to no external point.

**In position space**, each diagram is the product of:

1. a factor $D_F(x - y)$ for every line joining $x$ and $y$;
2. a factor $-i\lambda\int\dd^4z$ for every vertex $z$;
3. a factor $1/S$, where the **symmetry factor** $S$ is the number of ways of exchanging lines, the two ends of a line, or vertices that leave the diagram unchanged, with the external points held fixed.

**In momentum space**, give each line a four-momentum. The factors are then:

1. $\dfrac{i}{p^2 - m^2 + i\epsilon}$ for every line of momentum $p$;
2. $-i\lambda$ for every vertex, with four-momentum conserved there;
3. $\displaystyle\int\frac{\dd^4k}{(2\pi)^4}$ for every momentum $k$ not fixed by conservation;
4. $1/S$, as before.

For a connected diagram this gives the Fourier transform of the correlation function, without the overall factor $(2\pi)^4\delta^4$ that expresses the conservation of the external momenta.

A connected diagram with $I$ internal lines and $V$ vertices has $L = I - V + 1$ undetermined momenta: there are $I$ momenta and $V$ conservation conditions, but one of these only expresses the overall conservation of the external momenta. $L$ is the number of independent **loops**. Diagrams with $L = 0$ are called **tree** diagrams.

![The first diagrams of phi-to-the-fourth theory with their symmetry factors S. Top: the connected two-point diagrams of first order (a, tadpole) and second order (b, chain; c, double loop; d, sunset). Bottom: the four-point vertex (e), a one-loop four-point diagram (f) and the first-order vacuum bubble (g). Solid lines end at external points, dashed lines are internal](../../../figures/quantum-field-theory/interactions/phi4-diagrams.svg)

## Where the rules come from

The starting point is the Gell-Mann–Low formula of the [interaction picture](interaction-picture-in-qft.md), whose numerator at order $V$ is

$$
\frac{1}{V!}\left(\frac{-i\lambda}{4!}\right)^V\int\dd^4z_1\cdots\dd^4z_V\,\langle0|T\,\phi(x_1)\cdots\phi(x_n)\,\phi^4(z_1)\cdots\phi^4(z_V)|0\rangle .
$$

**Lines and vertices.** Wick's theorem replaces the expectation value by a sum over pairings, each a product of propagators. Every pair is a line. Every $z_j$ is a point where four lines meet and which is integrated over all spacetime.

**Symmetry factor.** Relabeling the vertices ($V!$ ways) or the four fields at a vertex ($4!$ ways each) turns a pairing into another with the same integral. If all these relabelings gave different pairings, there would be $V!\,(4!)^V$ of them, which would cancel the prefactor exactly. That is the reason for the $4!$ in the Lagrangian. When some relabelings give back the same pairing, the number $N$ of distinct pairings is smaller by the factor $S$, so

$$
\frac{N}{V!\,(4!)^V} = \frac1S .
$$

**Momentum conservation.** Insert $D_F(x - y) = \int\frac{\dd^4p}{(2\pi)^4}\frac{i}{p^2 - m^2 + i\epsilon}e^{-ip\cdot(x-y)}$ for each line. A vertex at $z$ then appears only in an exponential, and $\int\dd^4z\,e^{-i(p_1+p_2+p_3+p_4)\cdot z} = (2\pi)^4\delta^4(p_1 + p_2 + p_3 + p_4)$, with all momenta counted as flowing into or all out of the vertex. The delta functions remove all momentum integrals except one for each loop.

**Vacuum bubbles cancel.** Consider pairings in which $k$ of the $V$ vertices are connected to external points and the other $V - k$ are not. The $k$ vertices can be chosen in $V!/[k!\,(V-k)!]$ ways, which turns $1/V!$ into $\frac{1}{k!}\cdot\frac{1}{(V-k)!}$. The sum over $V$ and $k$ is then a product of two independent sums: the diagrams in which every piece touches an external point, times the sum of all pure vacuum diagrams. The second factor is exactly the denominator $\langle0|T\exp(\cdots)|0\rangle$, and it divides out. This is why disconnected vacuum pieces are omitted in the rules.

## Worked example 1: counting at second order

At order $\lambda^2$ the two-point function involves $2 + 4 + 4 = 10$ fields, so there are $9!! = 945$ pairings. They fall into only a few classes, and $V!\,(4!)^V = 2\cdot576 = 1152$:

| class | pairings $N$ | $1152/N$ |
|---|---|---|
| chain (b) | 288 | $S = 4$ |
| double loop (c) | 288 | $S = 4$ |
| sunset (d) | 192 | $S = 6$ |
| tadpole (a) times bubble (g) | 72 | $16 = 2\cdot8$ |
| free line times vacuum diagrams | 105 | several |

For the sunset: $x$ picks a vertex (2) and a field there (4), $y$ picks a field at the other vertex (4), and the remaining three fields at each vertex are joined in $3! = 6$ ways, giving $2\cdot4\cdot4\cdot6 = 192$. The value $S = 6$ is the number of permutations of its three equivalent lines. The last row is all $7!! = 105$ pairings of eight fields. The total is $288 + 288 + 192 + 72 + 105 = 945$, as required.

## Worked example 2: the tadpole shifts the mass

Diagram (a) has a loop that begins and ends at the same vertex. Strip off the two external propagators and call the rest $-i\Sigma$:

$$
-i\Sigma = \frac12\,(-i\lambda)\int\frac{\dd^4k}{(2\pi)^4}\,\frac{i}{k^2 - m^2 + i\epsilon} .
$$

The $i\epsilon$ allows the $k^0$ contour to be rotated onto the imaginary axis without crossing a pole. With $k^0 = ik^4$, $k^2 = -k_E^2$, where $k_E$ is a Euclidean four-vector, and since $\int\dd^4k_E = 2\pi^2\int k_E^3\,\dd k_E$,

$$
\Sigma = \frac{\lambda}{16\pi^2}\int_0^\Lambda\frac{k_E^3\,\dd k_E}{k_E^2 + m^2} = \frac{\lambda}{32\pi^2}\left[\Lambda^2 - m^2\ln\left(1 + \frac{\Lambda^2}{m^2}\right)\right] .
$$

The integral diverges, so it has been cut off at a momentum $\Lambda$. Diagrams (a), (b) and all longer chains form a geometric series:

$$
\frac{i}{p^2 - m^2}\sum_{n=0}^\infty\left(-i\Sigma\,\frac{i}{p^2 - m^2}\right)^n = \frac{i}{p^2 - m^2 - \Sigma} .
$$

The pole has moved from $m^2$ to $m^2 + \Sigma$: the interaction changes the mass of the particle. For $m = 135.0\unit{MeV}$, $\lambda = 1$ and $\Lambda = 1000\unit{MeV}$, the formula gives $\Sigma = 2934\unit{MeV^2}$ and a mass of $145.5\unit{MeV}$. With $\Lambda = 2000\unit{MeV}$ it gives $\Sigma = 12354\unit{MeV^2}$ and $174.9\unit{MeV}$. A result that depends on an arbitrary cutoff cannot be a prediction. It shows that the parameter $m$ in the Lagrangian is not the measured mass, a point resolved by *renormalization*.

## Checks

- **Dimensions.** $\lambda$ is dimensionless, and $\Sigma$ must have the dimension of $m^2$. The integral gives $4 - 2 = 2$.
- **A solvable case.** For one oscillator with $H = \tfrac12\pi_q^2 + \tfrac12m^2q^2 + \frac{g}{4!}q^4$, the zero-mode model of the interaction-picture page, the loop is $D_F(0) = 1/(2m)$, so $\Sigma = \frac g2\cdot\frac{1}{2m} = \frac{g}{4m}$. For $g = 0.4\,m^3$ the squared frequency becomes $1.1\,m^2$ and $\langle q^2\rangle \approx 1/(2\sqrt{1.1}\,m) = 0.4767/m$. Numerical diagonalization gives $0.4780/m$, against $0.5/m$ without interaction.
- **Tree level.** Diagram (e) gives $-i\lambda$ once its four external lines are removed: $4! = 24$ pairings cancel the $1/4!$. To lowest order, two particles scatter with the same amplitude in every direction.

## Common mistakes

- **Reading a diagram as a photograph.** The lines are not trajectories, and a diagram is one term of an amplitude. The terms are added first and the modulus is squared afterwards.
- **Forgetting $1/S$, or guessing it.** When in doubt, count pairings as in the table.
- **Counting a redrawn diagram twice.** Two drawings are the same diagram if one can be deformed into the other with the external points fixed. Conversely, diagram (f) comes in three distinct versions, one for each way of splitting the four external points into two pairs.
- **Putting internal lines on shell.** Internal momenta are integrated or fixed by conservation, and in general $p^2 \ne m^2$.
- **Trusting diagrams at strong coupling.** They represent an expansion in $\lambda$. Effects that have no such expansion, for example those of [solitons](../non-perturbative-solutions/solitons.md), appear in no finite set of diagrams.

## Connections

The rules collect the results of three earlier pages: the [propagator](../canonical-quantization/feynman-propagator.md) for the lines, the [Dyson series](interaction-picture-in-qft.md) for the vertices and [Wick's theorem](wicks-theorem.md) for the combinatorics. The *LSZ reduction formula* explains why external propagators are removed to obtain scattering amplitudes, and *S-matrix and cross sections* turns those into measurable rates. Other theories have other lines and vertices: in quantum electrodynamics a vertex joins two electron lines and one photon line. The divergent loop above is the starting point for *regularization* and *renormalization*.
