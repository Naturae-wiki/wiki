---
id: atomic-molecular-optical-physics/molecules/hydrogen-molecule
title: Hydrogen molecule
summary: The two-electron molecule H2, treated with the Heitler-London and molecular orbital methods.
prerequisites: [atomic-molecular-optical-physics/molecules/hydrogen-molecular-ion]
tags: [molecules, chemical-bond, heitler-london, molecular-orbitals, exchange]
aliases: [molecola di idrogeno, metodo di Heitler-London]
references:
  - title: Valence bond theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Valence_bond_theory
    license: CC-BY-SA-4.0
    note: Checked the 1927 date of the Heitler-London theory and that the simple molecular-orbital function is an equal mixture of covalent and ionic terms with the wrong dissociation limit.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two hydrogen atoms that meet can form a molecule, $\mathrm{H_2}$, bound by about $4.5\unit{eV}$. Two helium atoms do not form such a bond. Classical physics has no explanation for the difference, nor for why hydrogen stops at two atoms. The hydrogen molecule is the smallest system in which the answer can be worked out, because it is the smallest molecule with a *pair* of electrons. In 1927 Walter Heitler and Fritz London showed that quantum mechanics gives an attraction when the spins of the two electrons are opposite, and a repulsion when they are parallel. Theirs was the first quantum theory of the electron-pair bond. This page derives it and compares it with a second method, that of molecular orbitals.

## The idea in words

The two methods start from opposite pictures.

**Heitler-London, or valence bond.** Begin with two complete atoms, one electron on each. Electrons are identical, so we cannot say which electron is on which atom, and the wave function must contain both assignments. They can be added or subtracted. The sum raises the probability of finding electrons between the protons and lowers the energy. The difference does the opposite.

**Molecular orbitals.** Begin with the molecule. Take the bonding orbital of the [hydrogen molecular ion](hydrogen-molecular-ion.md), which already extends over both protons, and put both electrons in it, with opposite spins.

The first picture keeps the electrons apart too strictly, since each atom always has exactly one. The second lets them ignore each other, so that both are often near the same proton. The truth lies in between, as the figure shows.

![Left: energy of two hydrogen atoms against the proton distance, for the Heitler-London singlet and triplet and for the molecular-orbital function; dots mark the minima and the square the measured one. Right: amplitude of the ionic terms relative to the covalent ones in each function and in their best mixture](../../../figures/atomic-molecular-optical-physics/molecules/h2-heitler-london-curves.svg)

## Precise statement

In the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md) the protons A and B are fixed at a distance $R$. Write $k_e=e^2/4\pi\varepsilon_0$, where $e$ is the elementary charge and $\varepsilon_0$ the vacuum permittivity. The Hamiltonian of electrons 1 and 2 is

$$
H = \sum_{i=1}^{2}\Big(-\frac{\hbar^2}{2m_e}\nabla_i^2-\frac{k_e}{r_{iA}}-\frac{k_e}{r_{iB}}\Big)+\frac{k_e}{r_{12}}+\frac{k_e}{R},
$$

where $m_e$ is the electron mass, $r_{iA}$ the distance of electron $i$ from proton A, and $r_{12}$ the distance between the electrons. The term $k_e/r_{12}$ is new compared with the ion, and it prevents an exact separation of the equation.

The Pauli principle requires the total wave function, position part times spin part, to change sign when the two electrons are exchanged. Two spins one-half combine into one **singlet** state (total spin 0), which changes sign under exchange, and three **triplet** states (total spin 1), which do not. Therefore a singlet needs a *symmetric* position part and a triplet an *antisymmetric* one. Although $H$ contains no spin, the energy depends on the spin state through this rule.

## Derivation: the Heitler-London energies

Let $\phi_A$ and $\phi_B$ be the hydrogen ground-state orbitals around the two protons, with energy $E_{1s}=-13.606\unit{eV}$ and overlap $S=\int\phi_A\phi_B\,\dd^3r$. The trial functions are

$$
\Psi_\pm=\frac{\phi_A(1)\phi_B(2)\pm\phi_B(1)\phi_A(2)}{\sqrt{2(1\pm S^2)}},
$$

with $+$ for the singlet and $-$ for the triplet. The two products each have norm 1, and their mutual overlap is $S\cdot S=S^2$, which explains the denominator.

Apply $H$ to the first product. Each orbital solves the hydrogen problem around its own proton, so what remains is the energy of two atoms plus the interactions between them:

$$
H\,\phi_A(1)\phi_B(2)=\Big(2E_{1s}-\frac{k_e}{r_{1B}}-\frac{k_e}{r_{2A}}+\frac{k_e}{r_{12}}+\frac{k_e}{R}\Big)\phi_A(1)\phi_B(2).
$$

Now multiply by one of the products and integrate. The attraction terms give the integrals $J=\int(k_e/r_B)\phi_A^2\,\dd^3r$ and $K=\int(k_e/r_B)\phi_A\phi_B\,\dd^3r$ of the ion. The electron repulsion gives two new ones:

$$
J_{12}=\iint\frac{k_e}{r_{12}}\,\phi_A^2(1)\,\phi_B^2(2)\,\dd^3r_1\dd^3r_2,\qquad K_{12}=\iint\frac{k_e}{r_{12}}\,\phi_A(1)\phi_B(1)\,\phi_A(2)\phi_B(2)\,\dd^3r_1\dd^3r_2 .
$$

Multiplying by the same product, $\phi_A(1)\phi_B(2)$, gives $2E_{1s}+Q$. Multiplying by the exchanged one, $\phi_B(1)\phi_A(2)$, gives $2E_{1s}S^2+A$. Here

$$
Q=\frac{k_e}{R}+J_{12}-2J,\qquad A=S^2\frac{k_e}{R}+K_{12}-2SK .
$$

$Q$ is the classical electrostatic energy of two rigid neutral atoms. $A$, the **exchange energy**, exists only because both assignments of the electrons are present. In the mean value of $H$ each appears twice, and the factor 2 cancels with the normalization:

$$
E_\pm(R)=2E_{1s}+\frac{Q\pm A}{1\pm S^2}.
$$

## Worked example: the energies near the minimum

Take $R=1.64\,a_0=0.0868\unit{nm}$, with $a_0$ the Bohr radius, and give energies in hartrees, $E_\text h=k_e/a_0=27.211\unit{eV}$. The integrals are $S=0.6860$, $J=0.5492$, $K=0.5121$, $J_{12}=0.4719$ and $K_{12}=0.2618$, and the proton repulsion is $k_e/R=0.6098$. Then

$$
Q=0.6098+0.4719-1.0984=-0.0167,\qquad A=0.2870+0.2618-0.7026=-0.1539 .
$$

The singlet and triplet energies, measured from two separate atoms, are

$$
\frac{Q+A}{1+S^2}=\frac{-0.1706}{1.4706}=-0.1160=-3.16\unit{eV},\qquad \frac{Q-A}{1-S^2}=\frac{0.1372}{0.5294}=0.2591=+7.05\unit{eV}.
$$

The classical part alone would give only $-0.45\unit{eV}$. Most of the bond comes from the exchange energy, and the same term with the opposite sign makes the triplet repulsive.

## The molecular-orbital method

Put both electrons in the bonding orbital $\sigma_g=(\phi_A+\phi_B)/\sqrt{2(1+S)}$. The position part $\sigma_g(1)\sigma_g(2)$ is symmetric, so the spins form a singlet. Expanding the product,

$$
\sigma_g(1)\sigma_g(2)=\frac{\overbrace{\phi_A(1)\phi_B(2)+\phi_B(1)\phi_A(2)}^{\text{covalent}}+\overbrace{\phi_A(1)\phi_A(2)+\phi_B(1)\phi_B(2)}^{\text{ionic}}}{2(1+S)} .
$$

The first group is the Heitler-London function. The second describes $\mathrm H^-$ next to a bare proton. Both groups have the same amplitude at every $R$, which is reasonable in the molecule but wrong for distant atoms. A better function lets the ionic amplitude vary, $\Psi=\text{covalent}+c\cdot\text{ionic}$, and chooses $c$ to minimize the energy. It is equivalent to mixing the configurations $\sigma_g^2$ and $\sigma_u^2$, where $\sigma_u$ is the antibonding orbital, and is the simplest example of **configuration interaction**.

The table gives the minima computed for this page from the same integrals. In the last two columns the size of the atomic orbitals was also optimized, $\phi\propto e^{-\zeta r/a_0}$.

| Method | $R$ | $D_e$ | $\zeta$ | $D_e$ with best $\zeta$ |
|---|---|---|---|---|
| Molecular orbital | $0.0848\unit{nm}$ | $2.70\unit{eV}$ | $1.193$ | $3.49\unit{eV}$ |
| Heitler-London | $0.0869\unit{nm}$ | $3.16\unit{eV}$ | $1.166$ | $3.78\unit{eV}$ |
| Covalent and ionic | $0.0883\unit{nm}$ | $3.23\unit{eV}$ | $1.194$ | $4.03\unit{eV}$ |
| Measured | $0.0741\unit{nm}$ | $4.75\unit{eV}$ | | |

All the calculated depths are below the measured one, as the variational principle demands. What is still missing is mainly *correlation*: the electrons avoid each other at every instant, and a product of orbitals cannot fully describe this. Calculations that include the distance $r_{12}$ explicitly in the trial function reach the measured value.

## Checks

**Separated atoms.** As $R\to\infty$, $S$, $K$ and $K_{12}$ vanish, while $J_{12}$ and $J$ both tend to $k_e/R$. So $Q\to0$, $A\to0$ and both Heitler-London energies tend to $2E_{1s}$, as they should.

**The molecular orbital at large distance.** Half of its weight is then ionic. Two electrons in one unscaled $1s$ orbital repel each other with energy $\tfrac58E_\text h$, so the energy tends to $2E_{1s}+\tfrac5{16}E_\text h$, that is $8.50\unit{eV}$ too high. The dotted curve in the figure is on its way to this wrong limit.

**Why there is no helium molecule of this kind.** Four electrons cannot all enter the bonding orbital, which holds two. The other two must occupy the antibonding orbital, whose rise in energy exceeds the gain. A third hydrogen atom meets a similar obstacle: its electron must have its spin parallel to one of the two already paired, and the exchange term between parallel spins is repulsive.

## Common mistakes

- **Thinking a magnetic force between spins makes the bond.** That force is far too weak. The spins matter only because they fix the symmetry of the position part.
- **Reading the exchange energy as a separate force of nature.** Every term in $A$ is a Coulomb energy. It is a consequence of using a superposition of products.
- **Imagining electrons that swap places in time.** The ground state is stationary. "Exchange" refers to the labels in the wave function.
- **Confusing $D_e$ and $D_0$.** The well depth is $D_e=4.75\unit{eV}$. The energy needed to break the molecule is smaller by the zero-point vibration, $D_0=4.48\unit{eV}$.
- **Expecting the long-range attraction from these functions.** Real distant atoms attract weakly, with an energy proportional to $-1/R^6$ (the van der Waals attraction). It requires orbitals deformed by the other atom, which are absent here.

## Connections

The page extends the [hydrogen molecular ion](hydrogen-molecular-ion.md) by one electron, and its potential curve is the one used as an example for the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md). *LCAO and chemical bonding* applies the molecular-orbital picture to other molecules. The splitting between singlet and triplet reappears in the *exchange interaction*, which orders the spins in magnetic solids.
