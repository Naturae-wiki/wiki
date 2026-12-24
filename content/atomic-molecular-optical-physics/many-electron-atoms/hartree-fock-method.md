---
id: atomic-molecular-optical-physics/many-electron-atoms/hartree-fock-method
title: Hartree-Fock method
summary: Self-consistent mean-field method using a single Slater determinant to approximate many-electron states.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/central-field-approximation]
tags: [hartree-fock, self-consistent-field, slater-determinant, exchange-energy, correlation-energy]
aliases: [metodo di Hartree-Fock, metodo del campo autoconsistente]
references:
  - title: "Hartree–Fock method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hartree%E2%80%93Fock_method"
    license: "CC-BY-SA-4.0"
    note: "History (1927, 1928, 1930), common radial functions within a shell for atoms, neglect of Coulomb but not Fermi correlation, iteration that may fail to converge and damping."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The central field approximation puts each electron of an atom in an average potential, but it leaves open which potential is best. The Hartree-Fock method answers with the variational principle: among all states in which the electrons occupy definite orbitals and the total state is antisymmetric, take the one of lowest energy. The potential then follows from the calculation, with no adjustable parameter. The result is accurate to within about 1.5 per cent for the total energy of the atoms treated below, and it is the usual starting point for more exact calculations.

## The idea in words

Guess the orbitals of all the electrons. From them compute the average charge cloud, and the field in which each electron moves. Find the orbitals in this field. They differ from the guess, so use them to compute a new field, and go on until the orbitals reproduce themselves. The field is then **self-consistent**.

Douglas Hartree introduced this scheme for atoms in 1927, with each electron assigned its own orbital and no antisymmetry. In 1928 John Slater and J. A. Gaunt showed that it follows from the variational principle applied to a simple product of orbitals. In 1930 Slater and Vladimir Fock independently replaced the product by an antisymmetric state. This adds a second term to the field, the **exchange** term, already met in [helium](helium-atom.md) as the integral $K$ that separates triplets from singlets.

## Precise statement

A **spin-orbital** $\chi_i(\xi) = \varphi_i(\vec r)\,\sigma_i$ is an orbital times a spin state, up or down. The symbol $\xi$ stands for position and spin together. The trial state for $N$ electrons is a **Slater determinant**

$$
\Phi(\xi_1,\dots,\xi_N) = \frac1{\sqrt{N!}}\det\big[\chi_i(\xi_j)\big],\qquad \int\chi_i^*\chi_j\,\dd\xi = \delta_{ij},
$$

which changes sign when two electrons are exchanged and vanishes if two spin-orbitals coincide. Let $h = p^2/2m-Ze^2/4\pi\varepsilon_0r$ be the energy operator of one electron in the field of the nucleus, and $v = e^2/4\pi\varepsilon_0|\vec r-\vec r'|$ the pair repulsion. The energy of the determinant is

$$
E = \sum_iI_i+\frac12\sum_{ij}\big(J_{ij}-K_{ij}\big),
$$

with

$$
I_i = \int\varphi_i^*h\,\varphi_i\,\dd^3r,\qquad
J_{ij} = \iint|\varphi_i(\vec r)|^2\,v\,|\varphi_j(\vec r')|^2\,\dd^3r\,\dd^3r',
$$

$$
K_{ij} = \delta_{\sigma_i\sigma_j}\iint\varphi_i^*(\vec r)\varphi_j^*(\vec r')\,v\,\varphi_j(\vec r)\varphi_i(\vec r')\,\dd^3r\,\dd^3r' .
$$

All three are energies. The orbitals of lowest energy satisfy the **Hartree-Fock equations**

$$
h\varphi_i(\vec r)+\Big[\sum_j\int v\,|\varphi_j(\vec r')|^2\,\dd^3r'\Big]\varphi_i(\vec r)-\sum_{j\parallel i}\varphi_j(\vec r)\int v\,\varphi_j^*(\vec r')\varphi_i(\vec r')\,\dd^3r' = \varepsilon_i\varphi_i(\vec r),
$$

where $j\parallel i$ means the occupied states with the same spin as $i$, and $\varepsilon_i$ is the **orbital energy**.

## Derivation

**The energy.** Expand both determinants into products. A term of $\langle\Phi|H|\Phi\rangle$ survives only if every electron that the operator does not touch is in the same spin-orbital on both sides. For the one-electron part this leaves $\sum_iI_i$. For the repulsion of a pair it leaves two possibilities. Either the two electrons occupy the same states on both sides, which gives $J_{ij}$, or they are swapped, which gives $-K_{ij}$ because one exchange changes the sign. The spin states are orthogonal, so $K_{ij}$ is zero for opposite spins. Each pair is counted twice in the double sum, hence the factor $\tfrac12$. The terms $i=j$ cancel, since $J_{ii} = K_{ii}$: an electron does not act on itself.

**The minimum.** We minimize $E$ while keeping the orbitals orthonormal, using [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md) $\lambda_{ij}$. Change one orbital, $\varphi_i^*\to\varphi_i^*+\delta\varphi_i^*$. In the double sum $\varphi_i^*$ appears once through the first index and once through the second, which cancels the $\tfrac12$. The condition that the first-order change of $E-\sum_{ij}\lambda_{ij}\int\chi_i^*\chi_j\,\dd\xi$ vanishes for every $\delta\varphi_i^*$ is the equation above, with $\sum_j\lambda_{ij}\varphi_j$ on the right-hand side.

Replacing the occupied spin-orbitals by a unitary combination of themselves multiplies the determinant by a phase and leaves the left-hand operator unchanged. We may therefore choose the combination that makes the Hermitian matrix $\lambda_{ij}$ diagonal. Its eigenvalues are the $\varepsilon_i$.

**Meaning of the orbital energies.** Multiply the equation by $\varphi_i^*$ and integrate:

$$
\varepsilon_i = I_i+\sum_j(J_{ij}-K_{ij}),\qquad E = \sum_i\varepsilon_i-\frac12\sum_{ij}(J_{ij}-K_{ij}).
$$

The terms in $\varepsilon_i$ are exactly those of $E$ that contain electron $i$. So $-\varepsilon_i$ is the energy needed to remove that electron if the other orbitals stay frozen. This is **Koopmans' theorem**.

## The equations for an atom

For closed subshells the electron density is spherical, the direct term is the central potential of the [previous page](central-field-approximation.md), and each orbital keeps the form $r^{-1}P_{n\ell}(r)Y_{\ell m_\ell}$. For open subshells one usually imposes this form, averaging the energy over directions and giving one radial function to a whole subshell.

Take beryllium, $1s^2\,2s^2$, with radial functions $P_1$ and $P_2$. Define

$$
Y_{ab}(r) = \frac{e^2}{4\pi\varepsilon_0}\left[\frac1r\int_0^rP_aP_b\,\dd r'+\int_r^\infty\frac{P_aP_b}{r'}\,\dd r'\right].
$$

Each electron feels the direct field $2Y_{11}+2Y_{22}$ of all four, and exchange with the one $1s$ and the one $2s$ electron of its own spin. For $P_1$ the exchange with its own state removes one $Y_{11}$:

$$
-\frac{\hbar^2}{2m}P_1''+\left[-\frac{Ze^2}{4\pi\varepsilon_0r}+Y_{11}+2Y_{22}\right]P_1-Y_{12}P_2 = \varepsilon_1P_1 .
$$

The equation for $P_2$ has the labels 1 and 2 exchanged. The last term is not a potential multiplying $P_1$. It couples the two equations, and it involves $P_1$ at every distance through $Y_{12}$.

## Worked example: beryllium

Start from the orbitals of a bare nucleus with $Z=4$ and iterate. The energy after each round is $-373.23$, $-396.29$, $-396.54$, $-396.55\unit{eV}$, and it no longer changes at this precision. The converged integrals, in electronvolts, are

$$
I_1 = -216.116,\quad I_2 = -43.238,\quad J_{11} = 61.851,\quad J_{22} = 9.340,\quad J_{12} = 13.086,\quad K_{12} = 0.690 .
$$

Of the six pairs, one is $1s1s$, one is $2s2s$ and four are $1s2s$, of which two have parallel spins. So

$$
E = 2I_1+2I_2+J_{11}+J_{22}+4J_{12}-2K_{12} = -396.55\unit{eV}.
$$

The energy needed to remove all four electrons, the sum of the measured ionization energies, is $399.15\unit{eV}$. The method misses $2.60\unit{eV}$, or $0.65\,\%$.

![Left: radial density of the two 1s electrons (dashed), of the two 2s electrons (dotted) and their sum (thin line) in beryllium, showing two shells. Right: height of the energy above its converged value after each round, on a logarithmic scale; the dashed line marks the 2.6 eV that separate the converged value from the measured one.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/beryllium-hartree-fock.svg)

The $2s$ orbital energy is $\varepsilon_2 = I_2+J_{22}+2J_{12}-K_{12} = -8.42\unit{eV}$. The first ionization energy can be estimated in two ways: from Koopmans' theorem, or as the difference of two separate Hartree-Fock calculations, for the atom and for the ion (for the open $2p$ subshell of the neon ion, with one radial function and the spherical average).

| Atom | Koopmans | Two calculations | Measured |
|---|---|---|---|
| He | $24.98\unit{eV}$ | $23.45\unit{eV}$ | $24.59\unit{eV}$ |
| Be | $8.42\unit{eV}$ | $8.04\unit{eV}$ | $9.32\unit{eV}$ |
| Ne | $23.14\unit{eV}$ | $19.84\unit{eV}$ | $21.56\unit{eV}$ |

The two-calculation value is the smaller one in each row, because letting the ion's orbitals relax lowers its energy. For these three atoms it is not the better one. The neutral atom has more electron pairs than the ion and loses more by the neglect of correlation, so the difference comes out too small. In Koopmans' estimate this error and the missing relaxation have opposite signs and partly cancel.

## What is missing

The difference between the exact non-relativistic energy and the Hartree-Fock energy is the **correlation energy**. In the true state two electrons avoid each other at every moment, not just on average. A determinant includes this avoidance for equal spins, through antisymmetry, but not for opposite spins.

The measured energy also contains relativistic effects. They lower the Hartree-Fock energy by less than $0.1\unit{eV}$ in beryllium, so almost all of the $2.60\unit{eV}$ is correlation. In neon the total misses $13.8\unit{eV}$ out of $3511.7\unit{eV}$, and a relativistic calculation accounts for about $3.7\unit{eV}$ of it.

## Checks

- **Dimensions.** $\int v|\varphi|^2\,\dd^3r'$ is an energy, since $|\varphi|^2\,\dd^3r'$ is a pure number.
- **One electron.** For $N=1$ direct and exchange terms cancel, and the equation is the exact one for hydrogen. A Hartree potential built from the total density would leave a spurious self-repulsion.
- **Upper bound.** All the total energies found here lie above the measured ones, as they should for a variational ground state.
- **Virial theorem.** At convergence the kinetic energy equals $-E$. The calculation satisfies this to better than one part in a million for beryllium.

## Common mistakes and limits

- **Adding orbital energies.** For beryllium $2\varepsilon_1+2\varepsilon_2 = -274.40\unit{eV}$, with $\varepsilon_1 = -128.78\unit{eV}$. This counts every repulsion twice and is far from $E$.
- **Calling exchange a new force.** It is the Coulomb repulsion evaluated in an antisymmetric state.
- **Expecting iteration to succeed always.** It can oscillate. Mixing the new orbitals with the old ones is a common remedy.
- **Trusting small energy differences.** An error of $1\unit{eV}$ is tiny in the total and large for chemistry or spectroscopy.
- **Forgetting that some states need several determinants.** The singlet $1s2s$ of helium is one example.

## Connections

The method completes the program of the [central field approximation](central-field-approximation.md). Its orbitals supply the integrals that separate the terms in *LS coupling*. The page *Hartree-Fock approximation* derives the same equations in second quantization and applies them to electrons in metals. *Density functional theory* keeps one-electron equations but describes exchange and correlation through the density.
