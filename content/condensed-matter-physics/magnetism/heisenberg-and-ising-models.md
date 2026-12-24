---
id: condensed-matter-physics/magnetism/heisenberg-and-ising-models
title: Heisenberg and Ising models
summary: Lattice spin models with coupled moments, the standard descriptions of magnetic ordering.
prerequisites:
- condensed-matter-physics/magnetism/exchange-interaction
tags: [magnetism, heisenberg-model, ising-model, spin-hamiltonian, magnetic-anisotropy]
aliases: [modello di Heisenberg, modello di Ising, modelli di spin]
references:
  - title: Quantum Heisenberg model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_Heisenberg_model
    license: CC-BY-SA-4.0
    note: Checked the names XXX, XXZ and XYZ, the ferromagnetic ground state for J > 0 in any dimension and Bethe's 1931 work on the chain.
  - title: Mermin–Wagner theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mermin%E2%80%93Wagner_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement, the 1966 date, why the Ising model is exempt and the argument based on the energy of a slow twist.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two coupled spins have a singlet and a triplet. A crystal has about $10^{23}$ coupled spins, and the question becomes whether they agree on a common pattern, and up to what temperature. Spin models answer it by keeping only the moments and their exchange couplings and forgetting everything else about the electrons. The Heisenberg model and the Ising model are the two extreme cases: in the first the spins may point in any direction, in the second only along one axis.

## The idea in words

In an insulating magnet each magnetic ion holds its electrons tightly. Moving one costs electronvolts, while reorienting a moment costs millielectronvolts. At ordinary temperatures only the orientations matter, so each ion can be replaced by a spin on a lattice site, and neighbours are linked by the exchange coupling.

The exchange energy depends only on the angle between two spins. If nothing else acts, no direction is special. That is the **Heisenberg model**. In real crystals, spin–orbit coupling ties the moments to the lattice. If it strongly favours one axis, the spins can only point up or down along it. That is the **Ising model**.

The difference decides how easily order is destroyed. To reverse part of an Ising magnet one must create a sharp boundary. In a Heisenberg magnet the direction can turn gradually, at a much lower cost, as in the figure.

![Top: a sharp wall between Ising spins and a gradual turn of vector spins over ten bonds. Bottom: wall energy in a chain; for Ising spins it is fixed at twice J S squared, while for classical vector spins it falls roughly as one over the number of bonds n that share the turn](../../../figures/condensed-matter-physics/magnetism/domain-wall-cost.svg)

## Precise statement

Each site $i$ of a lattice carries a spin operator $\vec S_i$, in units of $\hbar$, with spin quantum number $S = \frac12,1,\frac32,\dots$ The **Heisenberg model** in a field $B$ along $z$ is

$$
H = -J\sum_{\langle ij\rangle}\vec S_i\cdot\vec S_j - g\mu_\text{B}B\sum_iS_i^z
$$

- $\langle ij\rangle$ runs over pairs of nearest neighbours, each counted **once**.
- $J$ is the exchange constant, an energy, with the convention of the [exchange interaction](exchange-interaction.md) page: no factor $2$, and $J>0$ is ferromagnetic. For two spins $\frac12$, $J = E_\text s-E_\text t$. Texts that write $-2J'$ have $J' = J/2$.
- $g\approx2$ is the $g$-factor and $\mu_\text{B}$ the Bohr magneton. The sign of the field term means that $\vec S_i$ is taken along the moment, not along the angular momentum.

A uniaxial crystal is described by two constants:

$$
H = -\sum_{\langle ij\rangle}\big[J_zS_i^zS_j^z+J_\perp(S_i^xS_j^x+S_i^yS_j^y)\big]
$$

This is the **XXZ model**. $J_\perp = J_z$ is the Heisenberg model, $J_z = 0$ the **XY model**, and $J_\perp = 0$ the Ising model. For $S = \frac12$ in the Ising case, writing $S_i^z = \frac12s_i$ with $s_i = \pm1$ gives

$$
H = -J_\text{I}\sum_{\langle ij\rangle}s_is_j-h\sum_is_i,\qquad J_\text{I} = \frac{J_z}4,\quad h = \tfrac12g\mu_\text{B}B
$$

The factor $\frac14$ must not be lost when results for the Ising model, usually quoted with $s = \pm1$, are applied to spins $\frac12$.

## Ising spins commute, Heisenberg spins do not

All the $S_i^z$ commute, so an Ising state is a list of ups and downs and its energy is read off by counting bonds. The model is quantum in origin but classical in its statistics. In the Heisenberg model the transverse terms move spins. With $S^\pm = S^x\pm iS^y$, which raise and lower $S^z$ by one,

$$
\vec S_i\cdot\vec S_j = S_i^zS_j^z+\tfrac12\big(S_i^+S_j^-+S_i^-S_j^+\big)
$$

The last two terms exchange one unit of spin between neighbours. The states of the crystal are then superpositions, and finding them is hard in general.

## Ground states

Let every site have $z$ nearest neighbours. $N$ sites have $\frac12zN$ bonds.

**Ferromagnet, $J>0$.** In the state with all spins up, $S_i^+$ and $S_j^+$ give zero, so both exchange terms vanish and the state is an exact eigenstate with energy

$$
E_0 = -\tfrac12zNJS^2
$$

No state is lower. For two spins with total spin $S_{12}\le2S$, $\vec S_i\cdot\vec S_j = \frac12[S_{12}(S_{12}+1)-2S(S+1)]\le S^2$, so no bond can contribute less than $-JS^2$. Rotating all spins together gives other ground states with the same energy.

**Antiferromagnet, $J<0$.** Suppose the lattice splits into two sublattices such that all neighbours of one belong to the other. The natural guess is the **Néel state**, up on one and down on the other, with mean energy $-\frac12zN|J|S^2$. It is not an eigenstate: the term $S_i^+S_j^-$ flips a neighbouring pair of opposite spins. By the variational principle the true ground state lies lower. A lower bound comes from splitting the lattice into stars, one site and its $z$ neighbours. In a star the energy is $|J|\,\vec S_0\cdot\vec S_\text{nb}$, where $\vec S_\text{nb}$ is the sum of the neighbours. Its minimum is $-|J|S(zS+1)$, reached when $S_\text{nb} = zS$ and the total spin is $zS-S$. The $N$ stars count every bond twice, so

$$
-\tfrac12zN|J|S^2\Big(1+\frac1{zS}\Big)\le E_0\le-\tfrac12zN|J|S^2
$$

The window closes for large $S$ or many neighbours, where the classical picture becomes good. It is widest for spin $\frac12$ in low dimension:

| $S = \frac12$, energy per site in units of $\lvert J\rvert$ | Néel state | ground state | lower bound |
|---|---|---|---|
| chain, $z=2$ | $-0.25$ | $\frac14-\ln2 = -0.4431$ | $-0.5$ |
| square lattice, $z=4$ | $-0.5$ | $-0.6694$ | $-0.75$ |

The chain was solved exactly with the method Hans Bethe introduced in 1931; its ground state has no long-range order at all. The square-lattice value comes from numerical simulation. There the order survives at $T=0$, but the mean spin on a site is reduced from $0.5$ to $0.307$.

## Dimension and temperature

Can thermal agitation destroy the order at any $T>0$? Take classical spins of length $S$ in a block of side $L$ lattice spacings in $d$ dimensions, and reverse the magnetization from one end to the other.

**Ising.** The boundary is a sharp plane with $L^{d-1}$ bonds, each costing $2JS^2$. In one dimension the cost does not grow with $L$, and walls appear at any temperature. In two or more it grows, and order is possible.

**Heisenberg.** Each of the $L^{d-1}$ lines of spins turns by $\pi$ in $L$ steps of angle $\pi/L$. A bond then costs $JS^2[1-\cos(\pi/L)]\approx JS^2\pi^2/2L^2$, and the total is

$$
\Delta E\approx L^{d-1}\cdot L\cdot\frac{\pi^2JS^2}{2L^2} = \frac{\pi^2}{2}JS^2L^{d-2}
$$

The cost grows with $L$ only for $d>2$. This is a heuristic argument. The exact statement is the **Mermin–Wagner theorem** of 1966: with short-range couplings, a continuous symmetry cannot be spontaneously broken at $T>0$ in one or two dimensions. For nearest-neighbour couplings, long-range order at $T>0$ exists as follows:

| | $d=1$ | $d=2$ | $d=3$ |
|---|---|---|---|
| Ising | no | yes | yes |
| XY | no | no | yes |
| Heisenberg | no | no | yes |

## Worked example: four spins on a ring

Take four spins $\frac12$ on a square, with $J = -|J|$. Sites $1$ and $3$ are both neighbours of $2$ and $4$, so the four bonds combine into

$$
H = |J|\,(\vec S_1+\vec S_3)\cdot(\vec S_2+\vec S_4) = \frac{|J|}2\big[S(S+1)-S_{13}(S_{13}+1)-S_{24}(S_{24}+1)\big]
$$

where $S_{13}$ and $S_{24}$ are $0$ or $1$ and $S$ is the total spin. For $S_{13} = S_{24} = 1$ the energies are $-2|J|$, $-|J|$ and $+|J|$ for $S = 0,1,2$. All other states have zero energy. The numbers of states are $1$, $3$, $5$ and $7$, sixteen in total, as they must be.

The ground state is a singlet at $-2|J|$, or $-0.5\,|J|$ per site, which equals the lower bound. The Néel state has $4\times(-\frac14)|J| = -|J|$, only half as deep. With $|J|/k_\text{B} = 100\unit K$ the first excited state lies $|J|$ above, so well below $100\unit K$ the ring is non-magnetic, although each site carries a spin.

The same ring with Ising coupling has two ground states, the two Néel patterns, at $-|J|$.

## Checks

**Dimensions.** Spins are pure numbers here, so $J$, $h$ and $\Delta E$ are energies.

**Larger rings.** Numerical diagonalization of rings of $8$, $12$ and $16$ spins gives $-0.4564$, $-0.4489$ and $-0.4464$ in units of $|J|$ per site, approaching the exact $-0.4431$.

**Classical limit.** For $S\to\infty$ with $JS^2$ fixed, the factor $1+1/zS$ tends to $1$ and the Néel state becomes exact.

## Common mistakes

- **Comparing values of $J$ from different conventions.** Factors of $2$ (pair counting), of $4$ (spins $\pm\frac12$ or $\pm1$) and the overall sign all vary.
- **Treating the antiferromagnet as a ferromagnet with a sign change.** Classically, on two sublattices, reversing one of them maps one onto the other. The quantum ground states are different.
- **Saying that no two-dimensional magnet can order.** The theorem needs a continuous symmetry. A small anisotropy that favours one axis, common in real crystals, is enough to allow order.
- **Taking the Ising model as an approximation to exchange.** Exchange alone is isotropic. The Ising form needs strong anisotropy.
- **Forgetting frustration.** On a triangle, three antiferromagnetic bonds cannot all be satisfied, and there is no Néel state.

## Connections

The coupling comes from the [exchange interaction](exchange-interaction.md) on a [crystal lattice](../crystal-structure/crystal-lattices.md); for $J = 0$ the model is a [paramagnet](paramagnetism.md). The exact solutions of the *Ising model* are given on its page in statistical mechanics. *Ferromagnetism and antiferromagnetism* solves these models approximately at finite temperature, and *spin waves* are their low-energy excitations. The Heisenberg antiferromagnet also describes the spins of *Mott insulators*.
