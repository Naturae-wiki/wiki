---
id: general-chemistry/chemical-bonding/molecular-orbitals-of-diatomic-molecules
title: "Molecular orbitals of diatomic molecules"
summary: "Orbital energy diagrams for the diatomic molecules of the second period, bond order, and the paramagnetism of oxygen."
prerequisites: [general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures, atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding]
tags: [molecular-orbitals, diatomic-molecules, bond-order, paramagnetism, orbital-diagram]
aliases: ["orbitali molecolari delle molecole biatomiche", "diagrammi degli orbitali molecolari", "ordine di legame"]
references:
  - title: "Chemistry 2e, Molecular Orbital Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68747/index.cnxml"
    license: "CC-BY-4.0"
    note: "Configurations and bond orders from Li2 to Ne2, change of level order between N2 and O2, s-p mixing, magnetic behaviour of oxygen."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of the gaseous atoms, CO and NO, from which the bond enthalpies in the text were computed."
  - title: "Molecular orbital diagram"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Molecular_orbital_diagram"
    license: "CC-BY-SA-4.0"
    note: "Photoelectron energies of N2, paramagnetism of B2, bond orders and magnetism of NO and its cation, order of levels in CO, weak bond of Be2."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The [Lewis structure](covalent-bonding-and-lewis-structures.md) of oxygen, $\mathrm{O{=}O}$, satisfies the octet rule and pairs all the electrons. Yet liquid oxygen poured between the poles of a strong magnet stays there, and a substance is attracted in this way when its molecules contain unpaired electrons. The structure counts the electrons correctly but tells the wrong story about two of them. Molecular orbitals tell the right one, and with a single filling scheme they account for the whole row from $\mathrm{Li_2}$ to $\mathrm{Ne_2}$.

## The idea in words

The page on [LCAO](../../atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding.md) shows that two atomic orbitals combine into a bonding orbital, lower in energy, and an antibonding one, higher in energy and marked with an asterisk. In a molecule of two equal atoms of the second period, every valence orbital of one atom meets its twin on the other. The four valence orbitals $2s$, $2p_x$, $2p_y$, $2p_z$ of each atom thus give eight molecular orbitals. Electrons then fill them from the bottom, following the same rules as in atoms.

One diagram, used with a different number of electrons, describes the whole family. It is a building with eight rooms, and the molecules differ in how many are occupied.

## The levels and the rules

Let the bond lie along $z$. The orbitals are:

- $\sigma_{2s}$ and $\sigma^*_{2s}$, from the two $2s$;
- $\sigma_{2p}$ and $\sigma^*_{2p}$, from the two $2p_z$, which point at each other;
- a pair $\pi_{2p}$ of equal energy, and a pair $\pi^*_{2p}$, from $2p_x$ and $2p_y$, which overlap sideways.

The inner $1s$ electrons fill both a bonding and an antibonding orbital and have practically no net effect. Three rules decide the filling: lower levels first; at most two electrons per orbital, with opposite spins (Pauli); and, among orbitals of equal energy, one electron each with parallel spins before any pairing (Hund). The **bond order** is

$$
b=\tfrac12\,(n_\text{b}-n_\text{a}),
$$

where $n_\text{b}$ and $n_\text{a}$ are the numbers of electrons in bonding and antibonding orbitals. It is a pure number and can be a half-integer. A molecule with unpaired electrons is **paramagnetic**, attracted by a magnetic field; one with all electrons paired is normally **diamagnetic**, weakly repelled.

![Valence orbital diagrams of nitrogen, left, and oxygen, right; the heights show the order of the levels and are not to scale. Solid levels are bonding, dashed ones antibonding, and arrows are electrons. In nitrogen the sigma level from 2p lies above the pi pair, in oxygen below it. The last two electrons of oxygen sit alone in the two antibonding pi orbitals.](../../../figures/general-chemistry/chemical-bonding/molecular-orbitals-n2-and-o2.svg)

## Two orders of the levels, and why

End-on overlap of two $2p_z$ orbitals would be expected to give a deeper bonding level than sideways overlap. This is the order found in $\mathrm{O_2}$ and $\mathrm{F_2}$:

$$
\sigma_{2s}<\sigma^*_{2s}<\sigma_{2p}<\pi_{2p}<\pi^*_{2p}<\sigma^*_{2p}.
$$

From $\mathrm{Li_2}$ to $\mathrm{N_2}$, however, $\sigma_{2p}$ lies *above* $\pi_{2p}$. The cause is **s-p mixing**. The orbitals $\sigma_{2s}$ and $\sigma_{2p}$ have the same symmetry, so they can combine further with each other. Let their energies before mixing be $\varepsilon_1<\varepsilon_2$ and let $V$ be the coupling between them, all in electronvolts. Neglecting their overlap, the two-level formula of the LCAO page gives

$$
E=\frac{\varepsilon_1+\varepsilon_2}2\pm\sqrt{\left(\frac{\varepsilon_2-\varepsilon_1}2\right)^2+V^2}.
$$

The lower level goes down and the upper one goes up. If $|V|$ is much smaller than $\varepsilon_2-\varepsilon_1$, the shift is about $V^2/(\varepsilon_2-\varepsilon_1)$. The $\pi$ orbitals have a different symmetry and do not take part. Along the period the nuclear charge grows and lowers $2s$ more than $2p$. The gap $\varepsilon_2-\varepsilon_1$ widens, the mixing fades, and $\sigma_{2p}$ sinks back below $\pi_{2p}$.

A simple calculation of the extended Hückel type, with overlaps computed at the measured bond lengths, shows the trend. It gives for the upward shift of $\sigma_{2p}$ about $2.4\unit{eV}$ in $\mathrm{N_2}$, $1.7\unit{eV}$ in $\mathrm{O_2}$ and $1.0\unit{eV}$ in $\mathrm{F_2}$. In $\mathrm{N_2}$ it moves the level from $0.3\unit{eV}$ below $\pi_{2p}$ to $2.1\unit{eV}$ above. The model is too crude to place the crossing exactly: it puts it between $\mathrm{O_2}$ and $\mathrm{F_2}$, one element later than observed.

Experiment sees the order directly. In photoelectron spectroscopy light of known energy ejects electrons, and the energy needed for each level is measured. For $\mathrm{N_2}$ the first three ionisations come near $15.5$, $17$ and $19\unit{eV}$, from $\sigma_{2p}$, $\pi_{2p}$ and $\sigma^*_{2s}$ in this order: the $\sigma_{2p}$ electrons are indeed the least tightly bound.

## The second period, molecule by molecule

| Molecule | Valence electrons | Configuration above $\sigma_{2s}^2$ | $b$ | Unpaired |
|---|---|---|---|---|
| $\mathrm{Li_2}$ | 2 | none | 1 | 0 |
| $\mathrm{Be_2}$ | 4 | $\sigma_{2s}^{*2}$ | 0 | 0 |
| $\mathrm{B_2}$ | 6 | $\sigma_{2s}^{*2}\,\pi_{2p}^2$ | 1 | 2 |
| $\mathrm{C_2}$ | 8 | $\sigma_{2s}^{*2}\,\pi_{2p}^4$ | 2 | 0 |
| $\mathrm{N_2}$ | 10 | $\sigma_{2s}^{*2}\,\pi_{2p}^4\,\sigma_{2p}^2$ | 3 | 0 |
| $\mathrm{O_2}$ | 12 | $\sigma_{2s}^{*2}\,\sigma_{2p}^2\,\pi_{2p}^4\,\pi_{2p}^{*2}$ | 2 | 2 |
| $\mathrm{F_2}$ | 14 | $\sigma_{2s}^{*2}\,\sigma_{2p}^2\,\pi_{2p}^4\,\pi_{2p}^{*4}$ | 1 | 0 |
| $\mathrm{Ne_2}$ | 16 | all orbitals full | 0 | 0 |

The bond order climbs to three at nitrogen and falls again as the antibonding orbitals fill. $\mathrm{B_2}$ is a test of the level order. With $\sigma_{2p}$ below $\pi_{2p}$ its last two electrons would be paired in one orbital; the molecule is paramagnetic, so they occupy the two $\pi_{2p}$ orbitals singly.

## Worked example 1: oxygen and its ions

Oxygen has $2\times6=12$ valence electrons. Ten fill the levels up to $\pi_{2p}$. The remaining two enter the $\pi^*_{2p}$ pair, and by Hund's rule they go one in each orbital with parallel spins. So $n_\text{b}=2+2+4=8$, $n_\text{a}=2+2=4$ and $b=2$: the double bond of Lewis *and* two unpaired electrons. The paramagnetism needs no extra hypothesis.

The spins alone would give a magnetic moment $\sqrt{n(n+2)}\,\mu_\mathrm B=\sqrt8\,\mu_\mathrm B=2.83\,\mu_\mathrm B$ for $n=2$ unpaired electrons, where $\mu_\mathrm B$ is the Bohr magneton.

Removing or adding electrons acts on the same $\pi^*_{2p}$ level:

| Species | $\pi^*_{2p}$ electrons | $b$ | Unpaired |
|---|---|---|---|
| $\mathrm{O_2^+}$ | 1 | 2.5 | 1 |
| $\mathrm{O_2}$ | 2 | 2 | 2 |
| $\mathrm{O_2^-}$ (superoxide) | 3 | 1.5 | 1 |
| $\mathrm{O_2^{2-}}$ (peroxide) | 4 | 1 | 0 |

The bond should weaken and lengthen down the table, and it does. Peroxide ion has as many electrons as $\mathrm{F_2}$, and like it a single bond.

## Worked example 2: carbon monoxide and nitrogen monoxide

When the atoms differ, the lower orbitals resemble those of the more electronegative atom and the upper ones those of the other, but the counting is unchanged. $\mathrm{CO}$ has $4+6=10$ valence electrons, as $\mathrm{N_2}$ has, and $b=3$. Its highest occupied orbital is a $\sigma$ orbital located mostly on carbon, and its lowest empty ones are the $\pi^*$ pair, also larger on carbon. This is why $\mathrm{CO}$ usually binds to metals through carbon.

$\mathrm{NO}$ has $5+6=11$ electrons, one of them in $\pi^*$, so $b=2.5$ and the molecule is paramagnetic. No Lewis structure can pair an odd number of electrons. Losing that electron gives $\mathrm{NO^+}$, with $b=3$.

## Check: bond order against bond enthalpy

The enthalpy needed to separate a gaseous molecule into atoms follows from tabulated enthalpies of formation at $25\unit{^\circ C}$. For $\mathrm{NO}$ it is $472.7+249.2-90.3=631.6\unit{kJ/mol}$. In the same way:

| Molecule | $b$ | Bond enthalpy ($\mathrm{kJ/mol}$) |
|---|---|---|
| $\mathrm{CO}$ | 3 | 1076 |
| $\mathrm{N_2}$ | 3 | 945 |
| $\mathrm{NO}$ | 2.5 | 632 |
| $\mathrm{O_2}$ | 2 | 498 |
| $\mathrm{F_2}$ | 1 | 159 |

The order is right throughout. The values are not proportional to $b$, though, and two molecules with the same $b$ can differ by more than $100\unit{kJ/mol}$. Bond order is a guide, not a measurement.

## Common mistakes and limits

- **Using one level order for all.** The order changes between $\mathrm{N_2}$ and $\mathrm{O_2}$. It alters the magnetism of $\mathrm{B_2}$ and $\mathrm{C_2}$, but not the bond order of $\mathrm{N_2}$, $\mathrm{O_2}$ or $\mathrm{F_2}$.
- **Pairing the last electrons of oxygen.** Two orbitals of equal energy are available, and Hund's rule applies.
- **Taking the names literally.** After s-p mixing, "$\sigma_{2p}$" also contains $2s$. The labels say where an orbital mainly comes from.
- **Reading $b=0$ as "no attraction at all".** $\mathrm{Be_2}$ is known in the gas phase as a very weakly bound molecule, and dispersion forces act between neon atoms. The simple model misses these effects.
- **Expecting everything from independent electrons.** The scheme ignores how electrons avoid one another in detail. In $\mathrm{C_2}$ this matters so much that its bonding is still discussed.

## Connections

The page completes the picture of [Lewis structures](covalent-bonding-and-lewis-structures.md), which remain the quicker tool for most molecules, and applies [LCAO](../../atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding.md) to a whole period. The frontier orbitals of $\mathrm{CO}$ return in *ligand field theory*, where it acts as a ligand that both gives and accepts electrons. The $\pi$ and $\pi^*$ orbitals reappear in alkenes, in benzene and in the absorption of ultraviolet light, and with very many atoms the levels merge into the bands of a solid.
