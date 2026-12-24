---
id: condensed-matter-physics/topological-phases/topological-order
title: Topological order
summary: Quantum phases characterized by ground-state degeneracy and long-range entanglement rather than local order parameters.
prerequisites:
  - condensed-matter-physics/topological-phases/fractional-quantum-hall-effect
tags: [condensed-matter, topological-order, toric-code, ground-state-degeneracy, entanglement]
aliases: [ordine topologico, codice torico]
references:
  - title: Topological order
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Topological_order
    license: CC-BY-SA-4.0
    note: Checked Wen's papers of 1989 and 1990, the role of degeneracy and long-range entanglement, the topological entropy of 2006, and why topological insulators do not have this order.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A crystal differs from a liquid, and a magnet from a paramagnet, in something that can be seen locally: a periodic density, a magnetization. The liquids of the [fractional quantum Hall effect](fractional-quantum-hall-effect.md) at $\nu = 1/3$ and $\nu = 1/5$ are different phases of matter, and yet both are uniform and break no symmetry. No local pattern, or *order parameter*, is present in one and absent in the other. What distinguishes them is the way all the electrons are entangled, and it shows up in a strange place: the number of ground states depends on the shape of the surface on which the system lives.

## The idea in words

Take a strip of paper and close it into a band, either straight or with a half twist. A small piece looks the same in both cases. Only by going all the way around does one discover the twist. Topological order stores information in the same way. The system has several ground states that agree in every local property. They differ in the result of an operation that goes all the way around the surface.

Two consequences follow. A local disturbance cannot distinguish the ground states, so it cannot separate their energies or turn one into another, except through processes that cross the whole sample. And the state cannot be assembled piece by piece from independent local parts. This is what is meant by **long-range entanglement**.

## Precise statement

Consider a system in two dimensions with an energy gap $\Delta$ between its lowest states and all the others, in the limit of large size.

- **Topological order** is present if the number of ground states on a closed surface depends on its topology, and if for any two orthonormal ground states $|a\rangle$, $|b\rangle$ and any operator $\hat O$ acting on a bounded region

$$
\langle a|\hat O|b\rangle = C_O\,\delta_{ab}
$$

up to corrections that vanish exponentially with the linear size $L$. The number $C_O$ does not depend on $a$. This condition is what separates topological degeneracy from that of a magnet, where the magnetization, a local quantity, tells the ground states apart.

- **Long-range entanglement** means that no sequence of local operations, whose duration does not grow with $L$, turns the state into a product of independent local states.

The two notions are close but not identical. A full Landau level is a phase with one ground state on any closed surface and only ordinary electrons as excitations, yet it cannot be turned into a product state either. In this page we mean the richer case, with degeneracy.

Xiao-Gang Wen introduced the concept in 1989 and 1990, starting from the degeneracy of certain spin states on closed surfaces.

## Degeneracy of a quantum Hall liquid on a torus

Put $N$ electrons at filling $1/q$ on a torus of sides $L_x$, $L_y$, crossed by $N_\phi = qN$ flux quanta. The area is $L_xL_y = 2\pi\ell_B^2N_\phi$. In a magnetic field translations are accompanied by a phase, and two of them do not commute: moving one electron by $a$ along $x$ and by $b$ along $y$ in the two possible orders gives results that differ by the Aharonov-Bohm phase $ab/\ell_B^2$. On the torus the shortest steps that respect the boundary conditions are $L_x/N_\phi$ and $L_y/N_\phi$.

Let $\hat T_x$ and $\hat T_y$ move *all* the electrons by one such step. The phases of the $N$ electrons add up:

$$
\frac{N}{\ell_B^2}\,\frac{L_xL_y}{N_\phi^2} = \frac{2\pi N}{N_\phi} = \frac{2\pi}q
\quad\Longrightarrow\quad \hat T_x\hat T_y = e^{\pm2\pi\mathrm i/q}\,\hat T_y\hat T_x .
$$

Without disorder both commute with the Hamiltonian, because the interaction depends only on distances. Choose a ground state with $\hat T_x|0\rangle = \lambda|0\rangle$. Then $\hat T_y|0\rangle$ has the same energy, and $\hat T_x$ gives it the eigenvalue $\lambda e^{\pm2\pi\mathrm i/q}$. It is a different state. Repeating, one finds $q$ distinct eigenvalues, so there are at least $q$ ground states.

This argument uses translations, and it applies also to a crystal of electrons at the same filling. The topological content is what happens next. In the liquid the degeneracy survives, up to exponentially small terms, when impurities destroy the translations. For the Laughlin states it becomes $q^g$ on a surface with $g$ handles: $1$ on a sphere, $q$ on a torus.

## A model that can be solved: the toric code

Alexei Kitaev's **toric code** shows the whole structure with elementary algebra. Place a spin one-half on every edge of an $L\times L$ square lattice with opposite sides identified. There are $2L^2$ spins. With $\hat X$ and $\hat Z$ the [Pauli operators](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md) of each spin, define for each vertex $s$ and each square $p$

$$
\hat A_s = \prod_{i\in s}\hat X_i,\qquad \hat B_p = \prod_{i\in p}\hat Z_i,\qquad
\hat H = -J\sum_s\hat A_s-J\sum_p\hat B_p ,
$$

with $J>0$ an energy. $\hat X$ and $\hat Z$ anticommute on the same spin. A vertex and a square share either no edge or two, so the signs cancel in pairs and all the terms commute. The ground states have $A_s = B_p = +1$ everywhere. Violating a condition costs $2J$, and violations are created in pairs, so the gap is $4J$.

**Counting.** Each independent condition halves the space of dimension $2^{2L^2}$. There are $2L^2$ conditions, but two are redundant: every edge has two ends and borders two squares, hence $\prod_sA_s = \prod_pB_p = 1$. The number of ground states is

$$
2^{2L^2-(2L^2-2)} = 4 .
$$

**What distinguishes them.** Let $\hat W_x$ be the product of $\hat Z$ along a closed line of edges around the torus. It commutes with every term. So does $\hat V_y$, the product of $\hat X$ over the edges crossed by a loop in the other direction. The two loops meet on one edge, so $\hat W_x\hat V_y = -\hat V_y\hat W_x$, and $\hat V_y$ exchanges the states with $W_x = +1$ and $W_x = -1$. The other two loops give a second independent pair, and $2\times2 = 4$. An operator that acts on fewer than $L$ spins cannot complete a loop.

![Left: a square lattice on a torus with spins on the edges, one star of four X operators, one square of four Z operators, a horizontal loop of Z along the edges and a vertical dashed loop of X across them, which meet on one edge. Right: spread of the four lowest energies against a field on logarithmic axes, for L = 2 dotted, 3 dashed and 4 solid. Larger lattices have steeper lines and smaller splittings](../../../figures/condensed-matter-physics/topological-phases/toric-code-degeneracy.svg)

## Worked example: how well protected are the ground states?

Add a field that acts on every spin, $-h\sum_i\hat Z_i$. In a magnet a field that couples to the order parameter would separate the ground states at once, by an energy proportional to $h$ and to the number of spins. Here $\hat Z_i$ creates two violated vertices at the ends of an edge. To go from ground state to ground state, a violation has to travel around the torus, which takes at least $L$ actions of the field. The splitting is therefore of order

$$
\delta E\sim J\,(h/J)^L .
$$

We computed the four energies exactly. At $h = 0.05J$ they spread over $1.0\times10^{-2}J$ for $L = 2$, $5.7\times10^{-4}J$ for $L = 3$ and $3.2\times10^{-5}J$ for $L = 4$. Each additional row reduces the splitting about $18$ times. Between $h = 0.05J$ and $0.1J$ the slopes of the lines in the figure are $2.0$, $3.1$ and $4.1$, close to $L$.

The protection has a limit. If the field is strong the spins simply align with it, which is a phase with one ground state and no topological order. In between there is a phase transition.

## Entanglement that does not fit the perimeter

Take a block of $l\times l$ squares with all their edges, $2l(l+1)$ spins. The entropy of entanglement $S$ with the rest measures how far the block is from having a state of its own. For gapped systems it grows with the perimeter. In the toric code, $S = \ln2$ times the number of spins in the block minus the number of independent conditions that lie wholly inside. There are $l^2$ squares and $(l-1)^2$ interior vertices, hence

$$
\frac S{\ln2} = 2l(l+1)-l^2-(l-1)^2 = 4l-1 .
$$

The block has $4l$ vertices on its boundary. The $-1$ does not depend on the size. In general $S = \alpha\,\mathcal L-\gamma$ for a perimeter $\mathcal L$, with $\gamma = \ln2$ here. The coefficient $\alpha$ depends on details, whereas the **topological entanglement entropy** $\gamma$ belongs to the phase. The Laughlin state has $\gamma = \tfrac12\ln q$. It can be read from a single ground state on a flat piece, with no torus. The origin of the constant is a global constraint. The $4l$ stars centred on the boundary act partly inside the block. The product of their inner parts equals the product of the interior stars, because every edge appears twice, and that product is $+1$. One of the $4l$ is not independent.

**Check.** For $l = 1$ there are four spins and one condition, $B_p = 1$, so $S = 3\ln2$. The formula gives $4-1 = 3$.

## Common mistakes

- **Calling any topological phase topologically ordered.** A *topological insulator* has a single ground state on a torus and short-range entanglement. Its edge states need a symmetry. Topological order needs none.
- **Counting ground states on a sample with edges.** The degeneracy $q^g$ refers to closed surfaces. In a flat sample other states appear at the edge.
- **Thinking that the degeneracy is exact.** At finite size it is split by an amount that decreases exponentially.
- **Confusing protected with indestructible.** At temperature $T$ pairs of violations appear with a density governed by $e^{-2J/k_\text{B}T}$, and in two dimensions they can wander around the sample.

## Connections

The page builds on the [fractional quantum Hall effect](fractional-quantum-hall-effect.md), and contrasts with the [Chern number](chern-number.md), which classifies bands of independent electrons. The violated vertices and squares are particles. Carrying one around the other changes the sign of the state, by the same anticommutation used above. Such particles are the subject of *anyons*. Since a local error cannot read or alter the information stored in $W_x$, the toric code is also a method of quantum error correction. Kitaev proposed it in 1997 as a route to quantum computation that tolerates faults. Order that is visible locally is treated in *Landau theory*.
