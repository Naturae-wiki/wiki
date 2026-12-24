---
id: condensed-matter-physics/many-body-physics/hubbard-model
title: Hubbard model
summary: Lattice model of electrons with hopping and on-site repulsion, a minimal model of strongly correlated materials.
prerequisites:
  - quantum-mechanics/identical-particles/second-quantization
  - condensed-matter-physics/electrons-in-solids/tight-binding-model
tags: [condensed-matter, many-body, strong-correlation, hopping, superexchange]
aliases: [modello di Hubbard]
references:
  - title: The Hubbard Model
    author: D. P. Arovas, E. Berg, S. A. Kivelson, S. Raghu
    url: https://arxiv.org/abs/2103.12097
    license: CC-BY-4.0
    note: Checked the Hamiltonian, particle-hole symmetry, the exchange 4t²/U, the four-site energy -12t²/U, Nagaoka's theorem, the solved chain and the open questions in two dimensions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Band theory lets each electron move through a crystal as if the others were only an average background. In many transition-metal compounds this fails, because two electrons that meet on the same ion repel each other with an energy larger than the bandwidth. The Hubbard model keeps the two ingredients of this conflict and nothing else: electrons hop from site to site, and they pay a price when two of them share a site. John Hubbard studied it in 1963. It is written in one line, yet in two and three dimensions no general solution is known.

## The idea in words

Take a lattice with one orbital per site. The Pauli principle allows four states of a site: empty, one electron with spin up, one with spin down, and two electrons of opposite spin.

Hopping favours electrons that spread over the whole crystal. A spread electron does not care who occupies a site, so at one electron per site it finds each of the four states a quarter of the time. Repulsion favours the opposite: exactly one electron on every site, so that no pair is ever formed. The first tendency gives waves, the second gives localized particles. The physics of the model is decided by the ratio of the repulsion to the hopping, by the number of electrons per site, and by the shape of the lattice.

![Left: electrons with spin up and down on a square lattice; one hops with amplitude t, and a doubly occupied site costs U. Right: energy per site of a chain with one electron per site; the exact curve (solid) leaves the result of one determinant without magnetic order (dashed) and approaches the one of pure spins (dotted)](../../../figures/condensed-matter-physics/many-body-physics/hubbard-lattice-and-energy.svg)

## Precise statement

Let $a_{i\sigma}^\dagger$ create an electron with spin $\sigma = {\uparrow},{\downarrow}$ in the orbital of site $i$. These operators satisfy the fermionic rules of [second quantization](../../quantum-mechanics/identical-particles/second-quantization.md), and $\hat n_{i\sigma} = a_{i\sigma}^\dagger a_{i\sigma}$. The Hamiltonian is

$$
H = -t\sum_{\langle ij\rangle\sigma}\big(a_{i\sigma}^\dagger a_{j\sigma}+a_{j\sigma}^\dagger a_{i\sigma}\big)+U\sum_i\hat n_{i\uparrow}\hat n_{i\downarrow}
$$

- $\langle ij\rangle$ runs over pairs of nearest neighbours, each counted once.
- $t$ is the hopping energy, with the sign convention of the [tight-binding model](../electrons-in-solids/tight-binding-model.md).
- $U$ is the on-site repulsion, positive for electrons.
- The on-site energy $\varepsilon$ of the tight-binding model is taken as the zero of energy.

The **filling** $n = N/N_\text{s}$ is the number of electrons per site, between $0$ and $2$. The value $n = 1$ is called **half filling**. $H$ conserves the number of electrons of each spin.

## Where it comes from

**Hopping.** With one orbital per site, the one-electron part of the Hamiltonian is $\sum h_{ij}a_{i\sigma}^\dagger a_{j\sigma}$. Its elements are $h_{ii} = \varepsilon = 0$ and $h_{ij} = -t$ between neighbours. The rest are neglected.

**Repulsion.** The general pair term is $\tfrac12\sum v_{klmn}a_k^\dagger a_l^\dagger a_na_m$. Keep only the elements in which all four orbitals are on the same site, and call their value $U$. The interaction does not act on the spin, so the remaining sum is

$$
\frac U2\sum_{i\sigma\sigma'}a_{i\sigma}^\dagger a_{i\sigma'}^\dagger a_{i\sigma'}a_{i\sigma} = U\sum_i\hat n_{i\uparrow}\hat n_{i\downarrow}
$$

The terms with $\sigma = \sigma'$ vanish because $(a^\dagger)^2 = 0$. The two with $\sigma\ne\sigma'$ are equal and cancel the $\tfrac12$. Dropping the repulsion between different sites is justified when other electrons of the solid screen it.

**Two easy limits.** For $U = 0$ the model is solved by Bloch waves with the tight-binding energies $E(\vec k)$. For a chain with spacing $a$ this is $-2t\cos ka$, a band of width $W = 4t$. For $t = 0$ each site is independent, and the energy is $U$ times the number of doubly occupied sites. At half filling the ground state then has one electron per site. Each spin can point either way, so for $N_\text{s}$ sites there are $2^{N_\text{s}}$ states of the same energy.

## Two sites, solved exactly

Put two electrons on two sites. If both spins are up, hopping is blocked and the energy is $0$. Two electrons of opposite spin have four states. Define

$$
|C\rangle = \frac{a_{1\uparrow}^\dagger a_{2\downarrow}^\dagger-a_{1\downarrow}^\dagger a_{2\uparrow}^\dagger}{\sqrt2}|0\rangle,\qquad
|I\rangle = \frac{a_{1\uparrow}^\dagger a_{1\downarrow}^\dagger+a_{2\uparrow}^\dagger a_{2\downarrow}^\dagger}{\sqrt2}|0\rangle
$$

$|C\rangle$ has one electron on each site and total spin zero. $|I\rangle$ has both on the same site. The combination with a plus sign in $|C\rangle$ belongs to the spin triplet, and hopping cancels in it, so its energy is $0$. The combination with a minus sign in $|I\rangle$ has energy $U$.

Now apply the hopping term to $a_{1\uparrow}^\dagger a_{2\downarrow}^\dagger|0\rangle$. Either electron can move, and the result is $-t\,(a_{1\uparrow}^\dagger a_{1\downarrow}^\dagger+a_{2\uparrow}^\dagger a_{2\downarrow}^\dagger)|0\rangle$. The other half of $|C\rangle$ gives the same. Adding, $\langle I|H|C\rangle = -2t$. The matrix in the basis $|C\rangle$, $|I\rangle$ and its eigenvalues are

$$
\begin{pmatrix}0&-2t\\-2t&U\end{pmatrix},\qquad
E_\pm = \frac U2\pm\sqrt{\frac{U^2}4+4t^2}
$$

The ground state is the singlet at $E_-$. The probability of finding both electrons on one site is the weight of $|I\rangle$ in it,

$$
P = \frac12\left(1-\frac U{\sqrt{U^2+16t^2}}\right)
$$

**Numbers.** Take $t = 0.5\unit{eV}$ and $U = 4\unit{eV}$. Then $E_- = 2-\sqrt5 = -0.236\unit{eV}$ and $P = 0.053$. The electrons avoid each other almost completely, but not entirely, and the singlet lies $0.236\unit{eV}$ below the triplet.

**One determinant.** Let both electrons occupy the lower orbital of the pair, as in the simplest *Hartree-Fock approximation*. Each has energy $-t$ and each site is doubly occupied with probability $\tfrac14$, so $E = -2t+\tfrac U2 = +1\unit{eV}$. This is higher than the energy zero of two parallel spins. The product of spread orbitals forces the electrons together half of the time, whatever $U$ is. The avoidance contained in the exact state is what the word **correlation** means.

## Strong repulsion: spins remain

For $U\gg t$ at half filling, double occupation is only a brief visit. Expanding the root,

$$
E_-\approx-\frac{4t^2}U
$$

In the example this gives $-0.25\unit{eV}$, close to the exact value. The triplet stays at $0$. An operator that reproduces both energies is $\vec S_1\cdot\vec S_2-\tfrac14$, where $\vec S_i$ is the spin in units of $\hbar$: it equals $0$ in the triplet and $-1$ in the singlet. To second order in $t$ each pair of neighbours contributes in this way, and the model reduces to

$$
H_\text{eff} = \frac{4t^2}U\sum_{\langle ij\rangle}\Big(\vec S_i\cdot\vec S_j-\frac14\Big)
$$

This is the *Heisenberg model* with antiferromagnetic coupling. The mechanism is called **kinetic exchange**: antiparallel neighbours can lower their energy by a virtual hop, and parallel ones cannot. No magnetic force appears in it. For a square of four sites it gives $-12t^2/U$. Diagonalizing the full model at $U = 100\,t$ gives $-11.99\,t^2/U$.

## What is known on larger lattices

**One dimension.** Elliott Lieb and Fa-Yueh Wu solved the chain exactly in 1968. The energy per site at half filling is the solid curve of the figure. A determinant without magnetic order gives $-4t/\pi+U/4$, which is right only at small $U$. The spin limit gives $-4\ln2\;t^2/U$. At $U = 8t$ the three values are $-0.328\,t$, $+0.727\,t$ and $-0.347\,t$.

**Two and three dimensions.** Only special cases are settled. On the half-filled square lattice, simulations show that the ground state is an antiferromagnetic insulator for every $U>0$. For $U\to\infty$ and exactly one electron less than half filling, Nagaoka's theorem states that the ground state is ferromagnetic on finite square and cubic lattices. On some other lattices, such as the triangular one, this depends on the sign of $t$. Away from half filling, stripes of charge and spin and superconductivity compete within very small energy differences.

**Why it is hard.** The number of states grows as $4^{N_\text{s}}$. For $16$ sites at half filling with zero total spin projection there are already $1.66\times10^8$ states. Quantum Monte Carlo sampling avoids this growth at half filling on bipartite lattices, where all neighbours of one sublattice belong to the other. In general, fermionic signs make its cost grow exponentially.

## Checks

**Dimensions.** $t$ and $U$ are energies and $a^\dagger a$ is a number.

**No repulsion.** For $U = 0$ the two-site energies are $\pm2t$, both electrons in the lower or in the upper orbital, and $P = \tfrac12$.

**Atomic limit.** For $t\to0$, $E_-\to0$ and $P\to0$.

## Common mistakes

- **Comparing $U$ with $t$ instead of with the bandwidth.** On a cubic lattice $W = 12t$, so $U = 4t$ is a moderate repulsion.
- **Reading $U$ as the repulsion of an isolated ion.** In a solid it is an effective parameter, much reduced by screening.
- **Believing that $U$ acts between parallel spins.** Two such electrons never share the single orbital of a site.
- **Expecting an attraction from exchange.** The antiferromagnetic coupling is an energy difference due to blocked hopping.

## Limits and connections

The model neglects the repulsion between neighbours, further orbitals and the motion of the ions. Real $d$ shells have five orbitals, and a quantitative theory needs them. The value of the model lies in showing what repulsion and motion can produce by themselves. Cold atoms in optical lattices realize it closely, with adjustable $t$ and $U$. At half filling and strong repulsion it describes *Mott insulators*. Doped versions are studied in connection with the copper-oxide superconductors.
