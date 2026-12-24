---
id: condensed-matter-physics/many-body-physics/hartree-fock-approximation
title: Hartree-Fock approximation
summary: Mean-field treatment of interacting electrons with a single Slater determinant including direct and exchange terms.
prerequisites:
  - quantum-mechanics/identical-particles/second-quantization
tags: [condensed-matter, many-body, mean-field, exchange-interaction, electron-gas]
aliases: [approssimazione di Hartree-Fock, metodo di Hartree-Fock, campo autoconsistente]
references:
  - title: Hartree–Fock method
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hartree%E2%80%93Fock_method
    license: CC-BY-SA-4.0
    note: Checked the history (1927, 1928, 1930), the variational upper bound, the neglect of Coulomb correlation only, and that the energy is not the sum of orbital energies.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Electrons repel each other, so the motion of each one depends on where all the others are. That makes the exact state of many electrons impossible to compute in general. The Hartree-Fock approximation replaces the true repulsion by an average one: each electron moves independently in a field produced by all the others. The field is not guessed. It is determined, together with the states of the electrons, by asking for the lowest energy that independent particles can reach.

## The idea in words

Suppose we knew the state of every electron. We could compute the average charge cloud, find the states of one electron in the field of that cloud and of the nuclei, and fill the lowest ones. If the new states reproduce the cloud we started from, the picture is **self-consistent**. If not, we repeat with the new cloud.

This is the scheme that Douglas Hartree proposed for atoms in 1927. It treats the electrons as distinguishable. In 1930 John Slater and Vladimir Fock independently repaired this by using antisymmetric states. The correction is an additional term, called **exchange**, which acts only between electrons of the same spin. The Pauli principle keeps such electrons apart, so they repel each other less than two independent clouds would.

## Precise statement

Let $a_k^\dagger$ create an electron in the one-particle state $|k\rangle$, spin included, as in [second quantization](../../quantum-mechanics/identical-particles/second-quantization.md). The Hamiltonian is

$$
H = \sum_{kl}h_{kl}\,a_k^\dagger a_l+\frac12\sum_{klmn}v_{klmn}\,a_k^\dagger a_l^\dagger a_na_m
$$

Here $h$ contains the kinetic energy (with $m_\text{e}$ the electron mass) and the attraction of the nuclei, and $v_{klmn} = \langle k|\langle l|\,v\,|m\rangle|n\rangle$ is a matrix element of the pair repulsion. All are energies.

The approximation restricts the state to a single *Slater determinant*, a state in which $N$ one-particle states are full and all others are empty:

$$
|\Phi\rangle = a_1^\dagger a_2^\dagger\cdots a_N^\dagger|0\rangle
$$

The states $|1\rangle,\dots,|N\rangle$ are unknown. They are fixed by requiring that $\langle\Phi|H|\Phi\rangle$ be a minimum. Below, $i$ and $j$ denote occupied states, $p$ an empty one, and $k,l,m,n$ any state. The result is an eigenvalue problem for one electron:

$$
f|k\rangle = \varepsilon_k|k\rangle,\qquad f_{kl} = h_{kl}+\sum_j\big(v_{kjlj}-v_{kjjl}\big)
$$

The operator $f$ is the **Fock operator**, and $\varepsilon_k$ are the **orbital energies**. The first term in the sum is the **direct** or Hartree term, the second is the **exchange** term. The equation is nonlinear, because $f$ is built from the states it determines.

In the position representation, with orbitals $\varphi_i(\vec r)$ and $v = e^2/4\pi\varepsilon_0|\vec r-\vec r'|$, it reads

$$
\Big[-\frac{\hbar^2}{2m_\text{e}}\nabla^2+V_\text{ext}(\vec r)+V_\text{H}(\vec r)\Big]\varphi_i(\vec r)-\sum_{j\parallel i}\varphi_j(\vec r)\int\varphi_j^*(\vec r')\,v\,\varphi_i(\vec r')\,\dd^3r' = \varepsilon_i\varphi_i(\vec r)
$$

$V_\text{ext}$ is the potential energy due to the nuclei. $V_\text{H}(\vec r) = \int v\,n(\vec r')\,\dd^3r'$ is the electrostatic energy in the total density $n$. The sum runs over occupied states $j$ with the same spin as $i$. The exchange term is not a potential: it involves $\varphi_i$ at all points of space.

## Derivation

**The energy.** We need $\langle\Phi|a_k^\dagger a_l|\Phi\rangle$, which is $1$ if $k = l$ is occupied and $0$ otherwise. In $\langle\Phi|a_k^\dagger a_l^\dagger a_na_m|\Phi\rangle$ the two states emptied must be the two states refilled. Either $m = k$ and $n = l$, which gives $+1$, or $m = l$ and $n = k$, which gives $-1$ because one exchange of fermionic operators is needed. Therefore

$$
E = \langle\Phi|H|\Phi\rangle = \sum_ih_{ii}+\frac12\sum_{ij}\big(J_{ij}-K_{ij}\big),\qquad J_{ij} = v_{ijij},\quad K_{ij} = v_{ijji}
$$

The terms with $i = j$ cancel, since $J_{ii} = K_{ii}$: an electron does not repel itself.

**The minimum.** Mix a little of an empty state into an occupied one, $|i\rangle\to|i\rangle+\eta|p\rangle$, with $\eta$ a small complex number. The norm changes only at order $|\eta|^2$. In the double sum the state $i$ can be the first or the second index, which cancels the $\tfrac12$. To first order

$$
\delta E = 2\,\mathrm{Re}\Big\{\eta^*\Big[h_{pi}+\sum_j\big(v_{pjij}-v_{pjji}\big)\Big]\Big\} = 2\,\mathrm{Re}\,(\eta^*f_{pi})
$$

At a minimum this vanishes for every $\eta$, so $f_{pi} = 0$ for every occupied $i$ and empty $p$. The matrix $f$ then splits into an occupied and an empty block. Mixing occupied states among themselves changes neither $|\Phi\rangle$, apart from a phase, nor $f$. We may choose the combinations that diagonalize each block, and this gives $f|k\rangle = \varepsilon_k|k\rangle$.

**What the energies mean.** From the definition $\varepsilon_i = h_{ii}+\sum_j(J_{ij}-K_{ij})$. Removing electron $i$ from $E$, with all other states unchanged, removes exactly these terms. So $-\varepsilon_i$ is the energy needed to extract electron $i$ if the others do not readjust. This is **Koopmans' theorem**. Summing the $\varepsilon_i$ counts each pair twice, and

$$
E = \sum_i\varepsilon_i-\frac12\sum_{ij}\big(J_{ij}-K_{ij}\big)
$$

## Worked example: helium

Two electrons of opposite spin share one orbital, so there is no exchange between them. Each moves in the field of the nucleus and of the charge cloud of the other. Starting from the orbital of a bare nucleus of charge $2$ and iterating, the energy goes $-74.83$, $-77.62$, $-77.85$, $-77.87\unit{eV}$, and then no longer changes at this precision.

At convergence $\varepsilon = -24.98\unit{eV}$ and $J = 27.91\unit{eV}$. The total is $2\varepsilon-J = -77.87\unit{eV}$, not $2\varepsilon$. Koopmans' theorem predicts an ionization energy of $24.98\unit{eV}$, and the measured one is $24.59\unit{eV}$.

The exact non-relativistic energy is $-79.01\unit{eV}$. The difference, $1.14\unit{eV}$, is called the **correlation energy**. It is only $1.4\%$ of the total, but it is of the size of a weak chemical bond.

## Worked example: the uniform electron gas

In a simple metal replace the ions by a uniform positive background. By symmetry plane waves are a self-consistent solution, and the direct term cancels against the background. What remains is the kinetic energy and the exchange with the electrons of equal spin inside the Fermi sphere, of radius $k_\text{F} = (3\pi^2n)^{1/3}$ as in the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md). The Fourier transform of the Coulomb repulsion is $e^2/\varepsilon_0q^2$, so

$$
\varepsilon_k = \frac{\hbar^2k^2}{2m_\text{e}}-\int_{k'<k_\text{F}}\frac{\dd^3k'}{(2\pi)^3}\,\frac{e^2}{\varepsilon_0|\vec k-\vec k'|^2} = \frac{\hbar^2k^2}{2m_\text{e}}-\frac{e^2k_\text{F}}{4\pi\varepsilon_0}\,\frac2\pi F\!\left(\frac k{k_\text{F}}\right)
$$

$$
F(x) = \frac12+\frac{1-x^2}{4x}\ln\left|\frac{1+x}{1-x}\right|
$$

$F$ falls from $1$ at $x = 0$ to $\tfrac12$ at $x = 1$, and its average over the Fermi sphere is $\tfrac34$. Counting each pair once, the energy per electron is

$$
\frac EN = \frac35\,\frac{\hbar^2k_\text{F}^2}{2m_\text{e}}-\frac3{4\pi}\,\frac{e^2k_\text{F}}{4\pi\varepsilon_0} = \left(\frac{30.07}{r_\text{s}^2}-\frac{12.47}{r_\text{s}}\right)\unit{eV}
$$

where $r_\text{s}$ is the radius of the sphere that contains one electron on average, divided by the Bohr radius.

Sodium has $2.54\times10^{28}$ conduction electrons per cubic metre, so $k_\text{F} = 9.10\unit{nm^{-1}}$ and $r_\text{s} = 3.99$. The kinetic term is $1.89\unit{eV}$ and the exchange term $-3.13\unit{eV}$, in total $-1.24\unit{eV}$. The minimum of the formula, $-1.29\unit{eV}$, lies at $r_\text{s} = 4.82$. Exchange alone is thus enough to bind electrons to a uniform background, at a density typical of alkali metals.

![Left: energy of one electron against wave number at the density of sodium, for free electrons (dashed) and in the Hartree-Fock approximation (solid), which is steeper at the Fermi wave number. Right: kinetic (dashed), exchange (dotted) and total (solid) energy per electron against the spacing parameter; the dot marks sodium, close to the minimum](../../../figures/condensed-matter-physics/many-body-physics/hartree-fock-electron-gas.svg)

## Where it fails

The left panel shows a serious defect. The occupied band is $7.3\unit{eV}$ wide, against $3.2\unit{eV}$ for free electrons, and the slope of $\varepsilon_k$ is infinite at $k_\text{F}$, because of the logarithm. An infinite Fermi velocity means a vanishing density of states there. The electronic heat capacity would then not be proportional to temperature, in contradiction with experiment. The cause is the long range of the bare Coulomb force. In a real metal the other electrons rearrange and screen it, and a frozen average field cannot describe this.

## Checks

**Dimensions.** $e^2k_\text{F}/4\pi\varepsilon_0$ is a charge squared over $4\pi\varepsilon_0$ and a length, an energy.

**No interaction.** For $v = 0$, $f = h$, and the filled determinant is the exact ground state.

**High density.** For $r_\text{s}\to0$ the kinetic term dominates. The interaction becomes a small correction when electrons are close together, not when they are far apart.

**Upper bound.** By the variational principle the Hartree-Fock ground-state energy is never below the exact one, as in helium.

## Common mistakes

- **Adding the orbital energies** to obtain the total energy. This counts the repulsion twice.
- **Saying that Hartree-Fock ignores all correlation.** Electrons of equal spin avoid each other already in a determinant. What is missing is the avoidance due to the repulsion itself, most visible for opposite spins.
- **Treating exchange as a new force.** It is the Coulomb repulsion evaluated in an antisymmetric state.
- **Expecting the minimum to be unique.** The equations are nonlinear and may have several solutions. Some have less symmetry than $H$, for instance a magnetic order.

## Connections

The *random phase approximation* cures the divergence at $k_\text{F}$ by including screening, and *Fermi liquid theory* explains why independent electrons remain a good picture. *Density functional theory* keeps equations of the same form but puts exchange and correlation into a functional of the density. For strong local repulsion a single determinant without magnetic order fails badly, as the *Hubbard model* shows.
