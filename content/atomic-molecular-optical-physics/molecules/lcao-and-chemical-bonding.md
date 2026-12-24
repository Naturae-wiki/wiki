---
id: atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding
title: LCAO and chemical bonding
summary: Molecular orbitals as linear combinations of atomic orbitals, explaining bonding and antibonding states.
prerequisites: [atomic-molecular-optical-physics/molecules/hydrogen-molecular-ion]
tags: [molecules, chemical-bond, molecular-orbitals, lcao, bond-order]
aliases: [combinazione lineare di orbitali atomici, metodo LCAO, legame chimico]
references:
  - title: Molecular orbital diagram
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Molecular_orbital_diagram
    license: CC-BY-SA-4.0
    note: Checked the symmetry and energy conditions for mixing, the s-p mixing and level order up to N2 and for O2, the bond orders, and the paramagnetism of O2 and B2.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Why is the nitrogen molecule so hard to break, while fluorine falls apart easily and two helium atoms hardly stick at all? Why is liquid oxygen attracted by a magnet? A single idea answers these questions at least roughly: electrons in a molecule occupy orbitals that extend over several atoms, and these orbitals can be built by adding and subtracting the orbitals of the separate atoms. The method is called **LCAO**, for *linear combination of atomic orbitals*. The page on the [hydrogen molecular ion](hydrogen-molecular-ion.md) used it for two equal nuclei and one electron. Here we extend it to different atoms and to many electrons.

## The idea in words

An atomic orbital is a wave. When two atoms come close, their waves overlap and combine in two ways. In the **bonding** combination they reinforce each other between the nuclei, and the energy goes down. In the **antibonding** combination they cancel there, and the energy goes up. Two atomic orbitals always give two molecular orbitals, one lower and one higher.

If the atomic orbitals have the same energy, the electron is shared equally. If they differ, the lower molecular orbital resembles the lower atomic orbital: the electron spends more time on that atom and the bond is *polar*. If they differ greatly, hardly any mixing occurs.

Once the molecular orbitals are known, the electrons fill them from the bottom, two per orbital with opposite spins, just as in an atom. The bond is strong when many more electrons are in bonding than in antibonding orbitals.

![Left: energies of the two molecular orbitals against the difference of the two atomic energies, for zero overlap; percentages give the share of the lower atomic orbital in the bonding one. Right: valence levels of the oxygen molecule, not to scale, with their twelve electrons as arrows; solid levels are bonding and dashed ones antibonding](../../../figures/atomic-molecular-optical-physics/molecules/lcao-two-level-mixing.svg)

## Precise statement

Work in the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md), with fixed nuclei, and assume that each electron moves independently in an average field, described by a one-electron Hamiltonian $h$. Let $\phi_A$ and $\phi_B$ be real, normalized atomic orbitals on atoms A and B. The trial molecular orbital is

$$
\psi=c_A\phi_A+c_B\phi_B .
$$

Four quantities determine the result:

- $\alpha_A=\int\phi_Ah\phi_A\,\dd^3r$ and $\alpha_B=\int\phi_Bh\phi_B\,\dd^3r$, the **Coulomb integrals**: the mean energy of an electron in each atomic orbital, close to the energy in the free atom.
- $\beta=\int\phi_Ah\phi_B\,\dd^3r$, the **resonance integral**, an energy. It is negative when the lobes that overlap have the same sign.
- $S=\int\phi_A\phi_B\,\dd^3r$, the **overlap**, a pure number between $-1$ and $1$.

The possible energies $E$ are the solutions of the **secular equation**

$$
(\alpha_A-E)(\alpha_B-E)-(\beta-ES)^2=0 .
$$

## Derivation of the secular equation

The mean energy of $\psi$ is

$$
E=\frac{c_A^2\alpha_A+c_B^2\alpha_B+2c_Ac_B\beta}{c_A^2+c_B^2+2c_Ac_BS}.
$$

By the variational principle the best coefficients make $E$ stationary. Multiply by the denominator and differentiate with respect to $c_A$, using $\partial E/\partial c_A=0$. This gives $E(2c_A+2c_BS)=2c_A\alpha_A+2c_B\beta$. The derivative with respect to $c_B$ is analogous, so

$$
(\alpha_A-E)c_A+(\beta-ES)c_B=0,\qquad(\beta-ES)c_A+(\alpha_B-E)c_B=0 .
$$

These equations have a solution other than $c_A=c_B=0$ only if their determinant vanishes, which is the secular equation.

**Equal atoms.** With $\alpha_A=\alpha_B=\alpha$ the equation becomes $\alpha-E=\pm(\beta-ES)$, so

$$
E_\pm=\frac{\alpha\pm\beta}{1\pm S},\qquad E_\pm-\alpha=\pm\frac{\beta-\alpha S}{1\pm S},\qquad c_B=\pm c_A .
$$

When $\beta-\alpha S$ is negative, $E_+$ is the bonding level. For positive $S$ the denominators make the antibonding level rise by more than the bonding level falls.

**Different atoms.** To see the main effect, set $S=0$. Solving the quadratic equation gives

$$
E=\frac{\alpha_A+\alpha_B}2\pm\sqrt{\Big(\frac{\alpha_A-\alpha_B}2\Big)^2+\beta^2}.
$$

These are the curves in the figure. If $\alpha_A<\alpha_B$ and the difference is much larger than $|\beta|$, expanding the square root gives for the lower level $E\approx\alpha_A-\beta^2/(\alpha_B-\alpha_A)$: the gain fades as the atomic energies move apart.

## Which orbitals combine

Two conditions follow.

**Similar energy.** Because of the denominator above, only orbitals of comparable energy mix appreciably. Inner-shell electrons stay on their atoms, and only the outer, or *valence*, electrons form bonds.

**Same symmetry about the axis.** Let the bond lie along $z$. An $s$ orbital and a $p_x$ orbital have $S=\beta=0$, because the integrand takes opposite values at $x$ and $-x$. An $s$ orbital can combine with $p_z$. Combinations that are unchanged by rotation around the axis are called $\sigma$. Two $p_x$ or two $p_y$ orbitals overlap sideways and give $\pi$ orbitals, which come in pairs of equal energy. An asterisk marks antibonding orbitals.

For two atoms with $2s$ and $2p$ valence orbitals, the result is the diagram on the right of the figure. The **bond order** is

$$
b=\tfrac12\,(n_\text{bonding}-n_\text{antibonding}),
$$

where the two $n$ are the numbers of electrons in each kind of orbital. It corresponds to the number of lines a chemist draws between the atoms.

## Worked examples

**From nitrogen to fluorine.** Oxygen has six valence electrons per atom, so $\mathrm{O_2}$ has twelve. Eight are in bonding orbitals and four in antibonding ones, and $b=2$. The last two electrons enter the pair of $\pi^*$ orbitals. The electrons repel less if they occupy different orbitals with parallel spins, so $\mathrm{O_2}$ has a net magnetic moment and is attracted by a magnet. A drawing with two shared pairs would not predict this. Counting the others in the same way, and comparing with rounded measured values:

| Molecule | Valence electrons | $b$ | Bond length | $D_0$ |
|---|---|---|---|---|
| $\mathrm{N_2}$ | 10 | 3 | $0.110\unit{nm}$ | $9.75\unit{eV}$ |
| $\mathrm{N_2^+}$ | 9 | 2.5 | $0.112\unit{nm}$ | $8.71\unit{eV}$ |
| $\mathrm{O_2^+}$ | 11 | 2.5 | $0.112\unit{nm}$ | $6.66\unit{eV}$ |
| $\mathrm{O_2}$ | 12 | 2 | $0.121\unit{nm}$ | $5.12\unit{eV}$ |
| $\mathrm{F_2}$ | 14 | 1 | $0.141\unit{nm}$ | $1.60\unit{eV}$ |

Here $D_0$ is the energy needed to break the molecule. Removing an electron weakens $\mathrm{N_2}$ but *strengthens* $\mathrm{O_2}$, because in oxygen the lost electron was antibonding.

**A polar bond: hydrogen fluoride.** The fluorine $2p_z$ orbital combines with hydrogen $1s$. As Coulomb integrals take minus the ionization energies, $\alpha_\mathrm F=-17.42\unit{eV}$ and $\alpha_\mathrm H=-13.60\unit{eV}$. At the bond length of $0.0917\unit{nm}$, a simple exponential model of the fluorine orbital (Slater's, with exponent $2.6/a_0$, where $a_0$ is the Bohr radius) gives $S=0.30$. For $\beta$ use the empirical Wolfsberg-Helmholz estimate, $\beta\approx1.75\,S\,(\alpha_\mathrm F+\alpha_\mathrm H)/2=-8.14\unit{eV}$. The secular equation is then

$$
0.910\,E^2+(26.14\unit{eV})\,E+170.6\unit{eV^2}=0,
$$

with solutions $E=-18.69\unit{eV}$ and $E=-10.03\unit{eV}$. The bonding level is $1.27\unit{eV}$ below the fluorine orbital, and the antibonding one $3.57\unit{eV}$ above the hydrogen orbital.

The bonding coefficients are $c_\mathrm F=0.804$ and $c_\mathrm H=0.401$. Dividing the overlap term equally between the atoms, the share of fluorine is $c_\mathrm F^2+c_\mathrm Fc_\mathrm HS=0.74$. The two bonding electrons therefore place $1.49$ electrons on fluorine instead of one, a charge of about $-0.5e$, where $e$ is the elementary charge. The measured electric dipole moment, $1.83$ debye, corresponds to charges of about $\pm0.4e$ at the bond length. The agreement in size is encouraging, but the model is too crude for more.

## Checks

**Back to the molecular ion.** For $\mathrm{H_2^+}$ at $R=2.5\,a_0$, the values of $S$, $J$ and $K$ on that page give $\alpha=-0.4906$ and $\beta=-0.3331$ hartree with $S=0.4583$, the proton repulsion included. Then $E_+=-0.8237/1.4583=-0.5648$ hartree, which is $0.0648$ below a hydrogen atom, as found there.

**Dimensions.** Each term of the secular equation is an energy squared, and $S$ is a pure number.

**No coupling.** If $\beta=S=0$, the solutions are $E=\alpha_A$ and $E=\alpha_B$: the atoms ignore each other.

**Helium.** Two helium atoms have two bonding and two antibonding electrons, so $b=0$. Since the antibonding shift is the larger, the net effect is a repulsion.

## Common mistakes

- **Losing an orbital.** The number of molecular orbitals equals the number of atomic orbitals combined, even when some remain empty.
- **Using the oxygen level order everywhere.** In $\mathrm{N_2}$ and lighter molecules of this row, the $2s$ and $2p_z$ orbitals are closer in energy and also mix with each other. This pushes the upper bonding $\sigma$ level above the $\pi$ levels. The bond order of $\mathrm{N_2}$ does not change, but the order matters for $\mathrm{B_2}$, which is paramagnetic for this reason.
- **Identifying bond order with bond energy.** $\mathrm{N_2^+}$ and $\mathrm{O_2^+}$ have the same $b$ but different strengths. The trend is reliable only among similar molecules.
- **Taking $S=0$ literally.** It hides the asymmetry between bonding and antibonding shifts, and with it the repulsion between closed shells.
- **Expecting accurate energies.** Independent electrons and a few atomic orbitals explain trends. Quantitative work needs many more basis functions and the repulsion between electrons.

## Connections

The method generalizes the two-centre problem of the [hydrogen molecular ion](hydrogen-molecular-ion.md). The *hydrogen molecule* page shows what the independent-electron picture omits when two electrons share an orbital. With $N$ atoms in a row, $N$ atomic orbitals give $N$ molecular orbitals, and in a crystal they merge into energy bands, the subject of the *tight-binding model*. Jumps of electrons between molecular orbitals produce *electronic spectra*.
