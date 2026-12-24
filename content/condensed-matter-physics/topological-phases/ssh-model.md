---
id: condensed-matter-physics/topological-phases/ssh-model
title: SSH model
summary: One-dimensional dimerized chain showing a topological phase with protected edge states.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/tight-binding-model
  - condensed-matter-physics/topological-phases/berry-curvature-of-bloch-bands
tags: [condensed-matter, topological-phases, edge-states, zak-phase, polyacetylene]
aliases: [modello SSH, modello di Su-Schrieffer-Heeger]
references:
  - title: "Exploring ideas in topological quantum phenomena: A journey through the SSH model"
    author: A. Hegde, A. Kumar, A. Agarwala and B. Muralidharan
    url: https://arxiv.org/abs/2108.01460
    license: CC-BY-4.0
    note: Checked the zero-energy recurrence and localization of the edge states, the geometric phase 0 or π in the two regimes, and the link with polyacetylene and its junctions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take a chain of identical atoms and make the bonds alternate: weak, strong, weak, strong. The chain becomes an insulator. There are two ways to do this, according to which bond comes first, and in the bulk they look exactly the same. At the ends they do not. In one case the chain has states at its two ends with an energy in the middle of the gap. The model that describes this is named after Wu-Pei Su, John Robert Schrieffer and Alan Heeger, who studied polyacetylene, a polymer with alternating bonds. It is the simplest system in which a property of the bulk bands predicts what happens at the boundary.

## The idea in words

Consider an extreme case, in which the weak bonds are cut. The chain falls into separate pairs. In each pair the two atomic levels split into a low one and a high one, and there is nothing in between.

If the first bond of an open chain is a strong one, every atom has a partner. If the first bond is a weak one, the first atom is left alone, and so is the last. An isolated atom keeps its original level, halfway between the two others. These are the edge states. When the weak bonds are restored little by little, the edge states spread over a few atoms, but they cannot leave the middle of the gap until the gap closes. The page shows why.

## Precise statement

Each cell of length $a$ contains two atoms, $A$ and $B$, with one orbital each and the same on-site energy, taken as zero. The hopping energy is $t_1$ inside a cell and $t_2$ between the $B$ atom of a cell and the $A$ atom of the next, both positive. In the sign convention of the [tight-binding model](../electrons-in-solids/tight-binding-model.md), a state with amplitudes $\alpha_n$ and $\beta_n$ on the atoms of cell $n$ has energy $E$ if

$$
E\,\alpha_n = -t_1\beta_n-t_2\beta_{n-1},\qquad E\,\beta_n = -t_1\alpha_n-t_2\alpha_{n+1} .
$$

For an endless chain put $\alpha_n = \alpha\,e^{\mathrm ikna}$ and $\beta_n = \beta\,e^{\mathrm ikna}$. The equations become a $2\times2$ matrix:

$$
H_k = -\begin{pmatrix}0&h(k)\\ h^*(k)&0\end{pmatrix},\qquad h(k) = t_1+t_2\,e^{-\mathrm ika} ,
$$

and its eigenvalues are the two bands

$$
E_\pm(k) = \pm|h(k)| = \pm\sqrt{t_1^2+t_2^2+2t_1t_2\cos ka} .
$$

The gap is smallest at $k = \pi/a$, where it is $E_\text g = 2|t_1-t_2|$. With one electron per atom, counting two spin directions, the lower band is full. The chain is an insulator unless $t_1 = t_2$. The bands are unchanged if $t_1$ and $t_2$ are exchanged, so the energies of the bulk cannot distinguish the two chains.

## The difference between the two chains

**Winding number.** As $k$ crosses the Brillouin zone, $h(k)$ draws a circle in the complex plane, with centre $t_1$ and radius $t_2$. If $t_2>t_1$ the circle encloses the origin; if $t_2<t_1$ it does not. The number of turns around the origin, $\nu$, is $1$ in the first case and $0$ in the second, apart from the sign that gives the direction. It cannot change unless the circle passes through the origin, and there $h = 0$ and the gap closes.

**Zak phase.** Write $h = |h|e^{\mathrm i\phi(k)}$. The state of the lower band is

$$
u_- = \frac1{\sqrt2}\begin{pmatrix}1\\ e^{-\mathrm i\phi(k)}\end{pmatrix},
$$

because $H_ku_- = -|h|u_-$. Its Berry connection is $A = \mathrm i\langle u_-|\partial_ku_-\rangle = \tfrac12\,\dd\phi/\dd k$. Integrating over the zone gives half of the total change of $\phi$:

$$
\gamma = \frac12\,\Delta\phi = \begin{cases}0 & t_1>t_2\\ -\pi\equiv\pi & t_1<t_2\end{cases}
$$

where phases that differ by $2\pi$ are the same. The upper band has the same value. There is no curvature in one dimension, but there is this phase of the closed loop.

**What protects the integer.** Both results rely on the diagonal of $H_k$ being zero: electrons hop only between $A$ and $B$. This is called **sublattice symmetry** or chiral symmetry. If the sign of all $\beta_n$ is reversed, a state of energy $E$ becomes one of energy $-E$. Levels come in pairs $\pm E$, and $h(k)$ is confined to a plane, where a curve can be linked to a point. With different on-site energies on $A$ and $B$ the circle can be lifted over the origin, and the two chains can be joined without closing the gap.

## The edge state

Let a chain begin with atom $A$ of cell $1$ and extend to the right without end. Look for a state with $E = 0$. The two sets of equations separate. The one for the $B$ amplitudes starts with $t_1\beta_1 = 0$, since there is no cell $0$, and then all $\beta_n = 0$. The other gives

$$
\alpha_{n+1} = -\frac{t_1}{t_2}\,\alpha_n\quad\Rightarrow\quad \alpha_n = \alpha_1\left(-\frac{t_1}{t_2}\right)^{n-1} .
$$

This can be normalized only if $t_1<t_2$, which is the case $\nu = 1$. Then $|\alpha_1|^2 = 1-(t_1/t_2)^2$, and the amplitude falls as $e^{-na/\xi}$ with

$$
\xi = \frac a{\ln(t_2/t_1)} .
$$

The state lives on one sublattice only. For $t_1>t_2$ the amplitudes would grow, and no such state exists. At the right end, a chain that stops with a $B$ atom has the mirror image on the $B$ atoms. This agreement between $\nu$, computed from the endless chain, and the number of zero-energy states at each end is an example of **bulk-boundary correspondence**.

![Left: energies of an open chain of 20 cells against the ratio of the hoppings; two levels stay at zero energy, inside the gap, when the ratio is below 1 and join the bands above it. Upper right: the curve h(k) encloses the origin for the first hopping smaller than the second, solid, and not in the opposite case, dashed. Lower right: probability of the edge state, 0.43, 0.25, 0.14 and so on, on the A atoms only](../../../figures/condensed-matter-physics/topological-phases/ssh-chain-edge-states.svg)

## Worked example

Take $t_1 = 2.15\unit{eV}$, $t_2 = 2.85\unit{eV}$ and $a = 0.246\unit{nm}$, round values of the size used for polyacetylene.

**Bulk.** The gap is $2\times0.70 = 1.40\unit{eV}$, and the bands extend to $\pm(t_1+t_2) = \pm5.0\unit{eV}$.

**Edge.** The ratio is $t_1/t_2 = 0.754$. The probability on the first atom is $1-0.754^2 = 0.431$, then $0.245$ on the third, $0.140$ on the fifth, and zero on the even ones. The decay length is $\xi = 0.246/\ln1.326 = 0.873\unit{nm}$, or $3.5$ cells.

**A finite chain.** With $N$ cells the two edge states overlap slightly. The end state on the left misses only the last equation, and the coupling between the two is

$$
\pm E_0\approx\pm\,t_2\left[1-\left(\frac{t_1}{t_2}\right)^2\right]\left(\frac{t_1}{t_2}\right)^N .
$$

For $N = 20$ this is $4.38\unit{meV}$, and numerical diagonalization also gives $4.38\unit{meV}$. For $N = 10$ the values are $73.3$ and $74.3\unit{meV}$. With the hoppings exchanged, the level closest to zero for $N = 20$ is at $0.77\unit{eV}$, above half of the gap.

**The invariant.** The product of overlaps over the zone gives a Zak phase of $\pi$ for these values and $0$ for the exchanged ones, already with five points in the zone.

**Disorder.** We changed every hopping at random by up to $10\%$ in 200 chains of 30 cells. The edge energies stayed at or below about $1\unit{meV}$, of the order of the $0.26\unit{meV}$ that the overlap of the two ends gives without disorder. Random on-site energies up to $\pm0.2\unit{eV}$, which break the sublattice symmetry, moved them by $0.06\unit{eV}$ (root mean square). The protection is only as good as the symmetry.

## Checks

**Dimensions.** $h$ is an energy; $\gamma$, $\nu$ and $t_1/t_2$ are pure numbers.

**Limits.** For $t_1\to0$, $\xi\to0$ and the edge state is the single isolated atom. For $t_1\to t_2$, $\xi\to\infty$: the state spreads over the chain and the gap closes at the same moment. For $t_1 = t_2 = t$ the bands become $\pm2t|\cos(ka/2)|$, the band of a uniform chain with spacing $a/2$, folded into a zone of half the width.

## Common mistakes and limits

- **Calling one chain topological without fixing the end.** Shifting the cell by one atom exchanges $t_1$ and $t_2$, and with them the values $0$ and $\pi$. What has a meaning is the difference between two chains with the same choice, or $\nu$ computed with the cell that fits the end of the chain.
- **Expecting an edge state always at exactly zero.** This needs sublattice symmetry and a long chain.
- **Thinking that edge states carry current along the chain.** They are localized. Conducting channels appear at the edge of two-dimensional systems.
- **Forgetting the origin of the alternation.** In polyacetylene the atoms move by themselves to open the gap, the *Peierls instability*. The model takes the hoppings as given, and leaves out the repulsion between electrons.

## Connections

If a region with $t_1<t_2$ meets one with $t_1>t_2$, the junction binds a zero-energy state like the one at the end of a chain. In polyacetylene such a junction can move, and it is called a soliton. The model has also been built with cold atoms in a lattice of light, where the difference between the Zak phases of the two dimerizations was measured to be $0.97(2)\,\pi$. If the hoppings and on-site energies vary slowly in a cycle around the point where the gap closes, the chain moves exactly one electron per cycle and per spin; the integer is the *Chern number* of the band in the plane of $k$ and time. The same relation between bulk and boundary governs *topological insulators*.
