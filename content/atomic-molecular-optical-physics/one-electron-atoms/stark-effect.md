---
id: atomic-molecular-optical-physics/one-electron-atoms/stark-effect
title: "Stark effect"
summary: "Shift and splitting of atomic levels in an external electric field, linear in hydrogen."
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/fine-structure]
tags: [hydrogen-atom, stark-effect, electric-field, perturbation-theory, polarizability, parity]
references:
  - title: "Stark effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stark_effect"
    license: "CC-BY-SA-4.0"
    note: "History (Stark and Lo Surdo 1913), parity argument, first-order effect for hydrogen with n > 1, quadratic effect negative for the ground state, field ionization."
aliases: [effetto Stark, effetto Stark-Lo Surdo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An electric field pulls the electron of an atom one way and the nucleus the other. The atom responds by deforming a little, and its energy changes. For most atoms and most levels the deformation is itself proportional to the field, so the energy changes as the square of the field: this is the **quadratic Stark effect**, and it is tiny. Excited hydrogen is the exception. Its levels with the same $n$ but different $\ell$ have the same energy, and states of opposite parity can be mixed at no cost. The right mixtures have the electron's charge cloud sitting on one side of the proton: they carry a permanent electric dipole moment, and their energy changes in proportion to the field. This **linear Stark effect** was observed by Johannes Stark in 1913, and independently in the same year by Antonino Lo Surdo, for which the effect is called Stark–Lo Surdo in Italy. The picture to keep in mind is a ball that is already off-centre, which a field can only tilt, versus a centred ball, which the field must first push off-centre.

## Statement

Put a uniform field of magnitude $F$ (in $\mathrm{V/m}$) along $z$. The electron, of charge $-e$, gains the potential energy

$$
H' = eFz ,
$$

an operator added to the atomic Hamiltonian $H_0$. Let $a_0 = 5.292\times10^{-11}\unit{m}$ be the Bohr radius.

**Non-degenerate level.** If the level $|0\rangle$ of energy $E_0$ is not degenerate with any state of opposite parity, the first-order shift vanishes and the second-order shift is

$$
\Delta E = -\tfrac12\,\alpha_\text{d} F^2, \qquad
\alpha_\text{d} = 2e^2\sum_{k\neq0}\frac{|\langle k|z|0\rangle|^2}{E_k-E_0} ,
$$

where $\alpha_\text{d}$ (in $\mathrm{C\,m^2/V}$) is the **static polarizability**. For the ground state every $E_k - E_0$ is positive, so $\alpha_\text{d} > 0$ and the level always moves down. For hydrogen's $1s$ state the exact value is $\alpha_\text{d} = \tfrac92\,(4\pi\varepsilon_0)\,a_0^3$.

**Hydrogen, level $n$.** Ignoring fine structure, the $n^2$ states of level $n$ split to first order into the energies

$$
\Delta E = \tfrac32\,n\,(n_1-n_2)\,e a_0 F ,
$$

where $n_1, n_2 \ge 0$ are integers with $n_1 + n_2 + |m| + 1 = n$, and $m$ is the magnetic quantum number, which the field along $z$ leaves good. For $n = 2$ this gives $+3ea_0F$, $-3ea_0F$, and $0$ twice.

## Derivation

**Why there is no linear effect without degeneracy.** The first-order shift is $\langle0|H'|0\rangle = eF\langle0|z|0\rangle$. The Coulomb Hamiltonian is unchanged by the inversion $\vec r\to-\vec r$, so its non-degenerate eigenstates have definite parity, and $|\psi(\vec r)|^2$ is even. The function $z$ is odd, and the integral of an odd function times an even one vanishes. The same holds for any matrix element of $z$ between two states of equal parity. A state with orbital quantum number $\ell$ has parity $(-1)^\ell$, so $z$ connects only $\ell$ to $\ell\pm1$.

**Second order.** Standard non-degenerate perturbation theory gives $\Delta E^{(2)} = -\sum_k|\langle k|H'|0\rangle|^2/(E_k-E_0)$, which is the formula above. The physical reading: the field mixes into $|0\rangle$ a little of each state $|k\rangle$ of opposite parity, which creates an induced dipole $d = \alpha_\text{d}F$; the energy of building it is $-\tfrac12 dF$, the factor $\tfrac12$ appearing because the dipole grows from zero as the field is switched on.

A quick estimate for hydrogen shows the size. Every excited state lies at least $E_2 - E_1 = \tfrac34\times13.6\unit{eV}$ above $1s$. Replacing each denominator by this smallest one gives an upper bound, and the remaining sum is $\sum_k|\langle k|z|0\rangle|^2 = \langle z^2\rangle = a_0^2$ for $1s$ (since $\langle r^2\rangle = 3a_0^2$ and the state is spherical). With $e^2/(4\pi\varepsilon_0 a_0) = 27.2\unit{eV}$, this bound is $\alpha_\text{d} \le \tfrac{16}{3}(4\pi\varepsilon_0)a_0^3$, a little above the exact $\tfrac92 = 4.5$.

**The $n = 2$ level of hydrogen.** Here four orbital states share one energy: $2s$ and $2p$ with $m = -1, 0, +1$. Perturbation theory for a degenerate level means diagonalizing $H'$ within it. Because $z$ commutes with $L_z$, it connects only states of equal $m$; because of parity, it connects $2s$ only to $2p$. The single non-zero element follows from the radial functions $R_{20} = (2a_0^3)^{-1/2}(1 - r/2a_0)e^{-r/2a_0}$ and $R_{21} = (24a_0^3)^{-1/2}(r/a_0)e^{-r/2a_0}$:

$$
\langle 2s|z|2p,m{=}0\rangle = \int_0^\infty R_{20}R_{21}\,r^3\dd r\cdot\frac{1}{\sqrt3} = -3a_0 .
$$

Within the pair $\{2s,\,2p_0\}$ the perturbation is therefore the matrix with zero diagonal and off-diagonal elements $-3ea_0F$. Its eigenvalues are $\pm3ea_0F$, with eigenvectors $(2s\mp2p_0)/\sqrt2$. These are the lopsided mixtures from the introduction: each has a dipole moment of magnitude $3ea_0$, one parallel to the field and one antiparallel. The states $2p_{\pm1}$ have no partner and stay at zero shift. The general formula is obtained the same way, most easily by separating the Schrödinger equation in parabolic coordinates, whose quantum numbers are $n_1$ and $n_2$; diagonalizing $z$ numerically in the nine states of $n = 3$ gives $0, \pm4.5, \pm9$ in units of $ea_0$ (with $0$ three times), as the formula predicts.

## The role of fine structure

The linear effect needs exact degeneracy, and the [fine structure](fine-structure.md) page shows that $n = 2$ is not exactly degenerate: $2p_{3/2}$ lies $10.97\unit{GHz}$ above $2p_{1/2}$, and the [Lamb shift](lamb-shift.md) puts $2s_{1/2}$ $1.058\unit{GHz}$ above $2p_{1/2}$. What matters is the size of the Stark matrix element $3ea_0F$ compared with these gaps. Since $ea_0/h = 1.280\times10^{4}\unit{Hz}$ per $\mathrm{V/m}$, $3ea_0F$ equals the Lamb shift at $F = 0.28\unit{kV/cm}$ and the fine-structure splitting at $F = 2.9\unit{kV/cm}$.

![Hydrogen n = 2 in an electric field, computed by diagonalizing the eight states of n = 2 with the measured fine structure and Lamb shift included. Solid, dashed and dotted coloured curves are the levels, each doubly degenerate; grey dashed lines are the pure linear Stark effect, plus or minus 3 e a0 F, drawn from the centre of gravity of n = 2.](../../../figures/atomic-molecular-optical-physics/one-electron-atoms/stark-effect-n2.svg)

The figure shows the three regimes. Far below $0.28\unit{kV/cm}$ the levels move quadratically, though much faster than the ground state because the nearby $2p_{1/2}$ level makes one denominator very small. At several $\mathrm{kV/cm}$ the outer levels run parallel to the lines $\pm3ea_0F$, offset by amounts of the order of the fine structure. The states with $|m_j| = 3/2$ contain no $s$ admixture and never move to this order.

## Worked example

Take $F = 1.0\times10^6\unit{V/m}$, that is $10\unit{kV/cm}$, a field easily reached between laboratory electrodes.

**Excited hydrogen.** For $n = 2$, $3ea_0F = 3\times5.292\times10^{-11}\unit{m}\times10^6\unit{V/m}\times e = 1.588\times10^{-4}\unit{eV}$, which is $38.4\unit{GHz}$. This is 3.5 times the fine-structure splitting, so the linear formula is a good first description: the $n = 2$ level spreads over $2\times38.4 = 76.8\unit{GHz}$. It is still only $8.4\times10^{-5}$ of the distance $1.89\unit{eV}$ to $n = 3$, which justifies keeping only states within $n = 2$.

**Ground state.** With $\alpha_\text{d} = 4.5\times4\pi\varepsilon_0a_0^3 = 7.42\times10^{-41}\unit{C\,m^2/V}$, the shift is $\Delta E = -\tfrac12\alpha_\text{d}F^2 = -3.71\times10^{-29}\unit{J} = -2.32\times10^{-10}\unit{eV}$, or $-56\unit{kHz}$ in frequency units. The induced dipole is $\alpha_\text{d}F = 8.8\times10^{-6}\,ea_0$, compared with $3ea_0$ for the $n = 2$ mixtures. The same field shifts $n = 2$ about $7\times10^5$ times more than $1s$.

## Checks

- **Dimensions.** $ea_0F$ is $\mathrm{C\cdot m\cdot V/m} = \mathrm{J}$. In $\alpha_\text{d}$, $e^2|\langle z\rangle|^2/E$ is $\mathrm{C^2m^2/J} = \mathrm{C\,m^2/V}$, and $\tfrac12\alpha_\text{d}F^2$ is again joules.
- **Sum of shifts.** The first-order shifts within a level add to zero, since $H'$ has zero trace in that subspace: $3 - 3 + 0 + 0 = 0$ for $n = 2$.
- **Weak-field condition.** Perturbation theory needs $F$ far below the atomic field $e/(4\pi\varepsilon_0a_0^2) = 5.14\times10^{11}\unit{V/m}$. In any field the potential $eFz$ eventually falls below the bound energy on one side, so strictly the levels become resonances that decay by tunnelling, called field ionization; it matters for highly excited states and strong fields.
- **Upper bound.** The closure estimate $\tfrac{16}{3}$ lies above the exact $\tfrac92$, as an upper bound must.

## Common mistakes and limits

- **Expecting a linear effect in the ground state.** A state of definite parity has no permanent dipole moment; the $1s$ shift is quadratic.
- **Applying the linear formula to other atoms.** In alkali atoms the inner electrons lift the $\ell$ degeneracy, so low levels show the quadratic effect; only highly excited states with nearly degenerate $\ell$ behave like hydrogen.
- **Ignoring fine structure.** The formula $\tfrac32n(n_1-n_2)ea_0F$ holds when $3ea_0F$ greatly exceeds the fine-structure splitting but is small compared with the spacing of levels $n$.
- **Using states of definite $\ell$ in degenerate perturbation theory.** In the $2s$, $2p$ basis the diagonal of $H'$ is zero, which wrongly suggests no first-order shift; the correct states are mixtures.
- **Sign conventions.** Writing the electron's charge as $+e$, or the field the other way, flips which mixture goes up, not the size of the splitting.

## Where it leads

The Stark effect is the electric partner of the *Zeeman effect*, where a magnetic field shifts levels in proportion to their magnetic moment. It ties together the hydrogen pages. The $\ell$ degeneracy that makes it linear is the hidden symmetry of the $1/r$ potential, associated with the [Runge–Lenz vector](../../mechanics/gravitation-and-central-forces/runge-lenz-vector.md), and the parabolic states are the eigenstates of its component along the field. The matrix elements of $z$ are those of *electric dipole transitions*, with the same rules $\Delta\ell = \pm1$ and $\Delta m = 0$ for a field along $z$; this is why the polarizability is a sum over the states an atom can absorb to. Through the [Wigner–Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md) all such matrix elements reduce to one radial integral times a Clebsch–Gordan coefficient. Because a field mixes $2s$ with the short-lived $2p$, electric fields shorten the life of the metastable $2s$ state, a fact used in measurements of the Lamb shift.
