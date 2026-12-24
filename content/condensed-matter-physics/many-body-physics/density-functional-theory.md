---
id: condensed-matter-physics/many-body-physics/density-functional-theory
title: Density functional theory
summary: Reformulation of the electronic ground state problem in terms of the density, as in the Hohenberg-Kohn theorems and Kohn-Sham equations.
prerequisites:
  - condensed-matter-physics/many-body-physics/hartree-fock-approximation
tags: [condensed-matter, many-body, electronic-structure, kohn-sham, exchange-correlation]
aliases: [teoria del funzionale densità, teoria del funzionale della densità, equazioni di Kohn-Sham]
references:
  - title: Density functional theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Density_functional_theory
    license: CC-BY-SA-4.0
    note: "Checked the 1964 and 1965 dates, the non-degeneracy assumption of the original theorems, the LDA, GGA and hybrid families, and the listed weak points."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The wave function of ten electrons depends on thirty coordinates. Storing it on a coarse grid of ten points per coordinate would take $10^{30}$ numbers. The density of the same ten electrons depends on three coordinates, whatever their number, and takes a thousand. Density functional theory shows that for the ground state the density is enough: the energy is determined by it, and minimizing over densities gives the exact answer. The price is that one part of the energy is not known in closed form and must be approximated.

## The idea in words

The nuclei attract the electrons with some potential, and the electrons settle into a cloud. Different potentials give different clouds. Pierre Hohenberg and Walter Kohn proved in 1964 that the relation can be read backwards: from the ground-state cloud one can, in principle, reconstruct the potential, and with it everything else about the system.

This alone does not say how to compute anything. The practical step came in 1965 from Kohn and Lu Jeu Sham. They imagined a second system, made of electrons that do not repel each other, moving in a potential chosen so that its density equals that of the real system. Independent electrons are easy to treat. All the difficulty is moved into one term of that potential, called **exchange-correlation**, which turns out to be small enough and smooth enough to be approximated well in many cases.

## Precise statement

Consider $N$ electrons with Hamiltonian $H = T+W+\sum_iV_\text{ext}(\vec r_i)$. Here $T$ is the kinetic energy, $W$ the Coulomb repulsion between electrons, and $V_\text{ext}(\vec r)$ the potential energy of one electron in the field of the nuclei. The density $n(\vec r)$, in $\mathrm{m^{-3}}$, satisfies $\int n\,\dd^3r = N$.

**First theorem.** If the ground state is not degenerate, its density determines $V_\text{ext}$ up to an additive constant.

**Second theorem.** There is a functional $F[n]$, the same for every $V_\text{ext}$, such that

$$
E[n] = F[n]+\int V_\text{ext}(\vec r)\,n(\vec r)\,\dd^3r
$$

has as its minimum over densities with $N$ electrons the exact ground-state energy, reached at the ground-state density.

**Kohn-Sham equations.** The density is written with orbitals $\varphi_i$ of independent electrons, $n = \sum_{i=1}^N|\varphi_i|^2$ (sums over spin included), which solve

$$
\Big[-\frac{\hbar^2}{2m_\text{e}}\nabla^2+V_\text{s}(\vec r)\Big]\varphi_i = \varepsilon_i\varphi_i,\qquad V_\text{s} = V_\text{ext}+V_\text{H}+V_\text{xc}
$$

$V_\text{H}$ is the Hartree potential energy of the [Hartree-Fock page](hartree-fock-approximation.md) and $V_\text{xc}$ is defined below. Since $V_\text{s}$ depends on $n$, the equations are solved by iteration.

## Derivation

**First theorem.** Suppose two potentials $V_1$ and $V_2$, differing by more than a constant, had the same ground-state density $n$. Their ground states $\Psi_1$ and $\Psi_2$ are different: if they were equal, subtracting the two Schrödinger equations would leave $\sum_i(V_1-V_2)(\vec r_i)$ equal to a constant. Use $\Psi_2$ as a trial state for $H_1$. By the variational principle, and because the ground state is unique,

$$
E_1<\langle\Psi_2|H_1|\Psi_2\rangle = E_2+\int(V_1-V_2)\,n\,\dd^3r
$$

Exchanging the labels gives $E_2<E_1+\int(V_2-V_1)\,n\,\dd^3r$. The sum of the two inequalities is $E_1+E_2<E_1+E_2$, which is impossible.

**Second theorem.** Divide the search for the lowest energy into two steps, an argument due to Mel Levy (1979). First take all antisymmetric states with a given density, and among them the one that minimizes $T+W$:

$$
F[n] = \min_{\Psi\to n}\langle\Psi|T+W|\Psi\rangle
$$

The term with $V_\text{ext}$ has the same value for all these states, so it does not take part. Then minimize $F[n]+\int V_\text{ext}\,n\,\dd^3r$ over $n$. The two steps together run over all states, so the result is the exact ground-state energy. This argument does not need the ground state to be unique.

**Kohn-Sham.** Let $T_\text{s}[n]$ be the lowest kinetic energy of *independent* electrons with density $n$, and $E_\text{H}[n] = \frac12\int V_\text{H}\,n\,\dd^3r$. Define $E_\text{xc}$ as whatever is left:

$$
F[n] = T_\text{s}[n]+E_\text{H}[n]+E_\text{xc}[n]
$$

It contains the exchange energy, the correlation energy, and the difference between the true kinetic energy and $T_\text{s}$. Now minimize $E[n]$ at fixed $N$, with a Lagrange multiplier $\mu$, using the functional derivative of the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md):

$$
\frac{\delta T_\text{s}}{\delta n}+V_\text{ext}+V_\text{H}+V_\text{xc} = \mu,\qquad V_\text{xc}(\vec r) = \frac{\delta E_\text{xc}}{\delta n(\vec r)}
$$

For independent electrons in a potential $V_\text{s}$ the same condition reads $\delta T_\text{s}/\delta n+V_\text{s} = \mu$. The two agree if $V_\text{s} = V_\text{ext}+V_\text{H}+V_\text{xc}$. The minimizing density is therefore found by filling the lowest orbitals in this potential. We assume here that such a potential exists.

**The energy.** The orbital energies add up to $\sum_i\varepsilon_i = T_\text{s}+\int V_\text{s}\,n\,\dd^3r$. Solving for $T_\text{s}$ and inserting it in $E$,

$$
E = \sum_i\varepsilon_i-E_\text{H}+E_\text{xc}-\int V_\text{xc}\,n\,\dd^3r
$$

## The local density approximation

Up to here nothing has been approximated for the Hamiltonian above. The simplest choice for $E_\text{xc}$, the **LDA**, treats each small volume as a piece of uniform electron gas with the local density:

$$
E_\text{xc}\approx\int n(\vec r)\,\epsilon_\text{xc}\big(n(\vec r)\big)\,\dd^3r,\qquad V_\text{xc} = \frac{\dd\,(n\,\epsilon_\text{xc})}{\dd n}
$$

$\epsilon_\text{xc}$ is an energy per electron. Its exchange part is known from the Hartree-Fock page, for equal numbers of the two spins:

$$
\epsilon_\text{x} = -\frac3{4\pi}\frac{e^2(3\pi^2n)^{1/3}}{4\pi\varepsilon_0},\qquad V_\text{x} = \frac43\,\epsilon_\text{x}
$$

The factor $\frac43$ comes from differentiating $n^{4/3}$. The correlation part has no simple formula. It is fitted to *quantum Monte Carlo* calculations of the uniform gas. At the density of sodium ($r_\text{s} = 3.99$) exchange contributes $-3.13\unit{eV}$ per electron and correlation about $-0.87\unit{eV}$.

Improved functionals add the gradient of the density (generalized gradient approximations, GGA) or mix in part of the Hartree-Fock exchange (hybrid functionals).

## Worked example: helium

Two electrons share one orbital. Start from the orbital of electrons that do not repel, then solve, update the density and repeat. Each new density is mixed from $70\%$ of the computed one and $30\%$ of the previous one, which speeds up convergence. With LDA exchange and correlation, the successive energies are $-73.29$, $-76.43$, $-77.12$, $-77.12\unit{eV}$. The figure shows how the repulsion spreads the density.

![Left: radial density of helium for two electrons that do not repel (dashed) and after self-consistency in the local density approximation (solid), which is lower and wider. Right: at convergence, the potential energy due to the nucleus (dotted), the Hartree term (dashed), the exchange-correlation term (dash-dotted) and their sum (solid)](../../../figures/condensed-matter-physics/many-body-physics/helium-kohn-sham.svg)

At convergence $\varepsilon = -15.52\unit{eV}$, $E_\text{H} = 54.30\unit{eV}$, $E_\text{xc} = -26.46\unit{eV}$ and $\int V_\text{xc}\,n\,\dd^3r = -34.67\unit{eV}$. The energy formula gives

$$
E = 2(-15.52)-54.30-26.46+34.67 = -77.13\unit{eV}
$$

which agrees with the converged $-77.12\unit{eV}$ within rounding. The exact non-relativistic value is $-79.01\unit{eV}$ and Hartree-Fock gives $-77.87\unit{eV}$. For this atom the LDA total is thus worse than Hartree-Fock, with an error of $2.4\%$. In molecules and solids the comparison often goes the other way, because part of the error is the same in the separated atoms and cancels in energy differences.

## Checks

**Dimensions.** $\delta E_\text{xc}/\delta n$ is an energy divided by density times volume, a pure number. So $V_\text{xc}$ is an energy.

**Uniform density.** If $n$ is constant, the LDA is exact by construction.

**One electron.** A single electron does not repel itself, so $E_\text{xc} = -E_\text{H}$ exactly. For the density of the hydrogen atom $E_\text{H} = 8.50\unit{eV}$. The LDA exchange, in its version for one spin direction, gives $-7.29\unit{eV}$. The remainder, $1.21\unit{eV}$, is a spurious **self-interaction**, which Hartree-Fock does not have. The LDA correlation energy, which should be zero for one electron, adds an error of opposite sign, about $-0.6\unit{eV}$.

## Common mistakes and limits

- **"Density functional theory is an approximation."** The theory is exact for the ground state. The functionals used in practice are approximate, and an error should be attributed to them.
- **Reading $\varepsilon_i$ as energies for removing electrons.** Koopmans' theorem does not apply. With the exact functional the highest occupied $\varepsilon_i$ equals minus the ionization energy. In LDA helium it is $-15.52\unit{eV}$, against a measured ionization energy of $24.59\unit{eV}$. Far from a neutral atom the exact $V_\text{s}$ approaches $-e^2/4\pi\varepsilon_0r$, while in LDA it decays exponentially, so the electron is held too weakly.
- **Trusting Kohn-Sham band gaps.** The gap between filled and empty orbitals differs from the true gap even with the exact functional. With the LDA it is usually much too small.
- **Assuming that a lower energy means a better functional.** The variational principle holds for the exact $E[n]$. An approximate functional can give an energy below the exact one.
- **Using it everywhere.** Local functionals miss the attraction between distant neutral atoms (van der Waals forces). They often fail for *Mott insulators*, where strong repulsion localizes the electrons.

## Connections

The Kohn-Sham equations look like the [Hartree-Fock equations](hartree-fock-approximation.md), with one difference: the nonlocal exchange term is replaced by an ordinary potential, which also includes correlation. The reference system for the LDA is the interacting version of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md). In a crystal the potential $V_\text{s}$ is periodic, and the orbitals are Bloch waves. Most computed band structures and lattice vibrations of real materials start from this method, and *molecular dynamics* can take its forces from it.
