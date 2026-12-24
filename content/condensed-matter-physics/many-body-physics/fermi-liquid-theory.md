---
id: condensed-matter-physics/many-body-physics/fermi-liquid-theory
title: Fermi liquid theory
summary: Description of interacting fermions at low energy in terms of long-lived quasiparticles that resemble a free Fermi gas.
prerequisites:
  - condensed-matter-physics/many-body-physics/hartree-fock-approximation
tags: [condensed-matter, many-body, quasiparticles, landau-parameters, helium-3]
aliases: [teoria dei liquidi di Fermi, liquido di Fermi, liquido di Fermi di Landau]
references:
  - title: Fermi liquid theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi_liquid_theory
    license: CC-BY-SA-4.0
    note: Checked Landau's 1956 theory, adiabatic continuity, the reduced jump of the occupation at the Fermi surface and the T-squared resistivity as a test.
  - title: Postmodern Fermi Liquids
    author: Umang Mehta
    url: https://arxiv.org/abs/2307.02536
    license: CC-BY-4.0
    note: Checked Landau's argument from phase space, the energy functional and the link between Galilean invariance, F1 and the effective mass (given there in two dimensions).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The conduction electrons of a metal repel each other with energies of several electronvolts, as large as their kinetic energies. Yet many metals behave as if their electrons were independent: the heat capacity is proportional to temperature, and there is a sharp Fermi surface. Fermi liquid theory, proposed by Lev Landau in 1956, explains why. It does not claim that the interaction is weak. It claims that the low-energy states can still be counted as those of a gas, and that the interaction hides in a few numbers.

## The idea in words

Start from a [free Fermi gas](../electrons-in-solids/free-fermi-gas.md) and switch the interaction on slowly. If no phase transition occurs on the way, each low-energy state of the gas turns continuously into a state of the interacting system. The labels survive: a state with one extra particle of momentum $\vec p$ above a filled sphere becomes a state with one extra **quasiparticle** of momentum $\vec p$.

A quasiparticle is a particle together with the disturbance it creates around itself. It has the same charge, spin and momentum as the original particle, but another mass, because the surroundings must move when it moves. Think of a person walking through a crowd: the others step aside and close in behind, and the walker seems heavier.

This works only if the quasiparticle lives long enough to be identified. The Pauli principle ensures that it does, close to the Fermi surface. There, almost all final states of a collision are already occupied.

## Precise statement

Let $\delta n_{\vec p\sigma}$ be the change in the number of quasiparticles of momentum $\vec p$ and spin $\sigma$, measured from the ground state. In a volume $V$ the change of the energy minus $\mu$ times the particle number, with $\mu$ the chemical potential, is

$$
\delta E = \sum_{\vec p\sigma}\xi_p\,\delta n_{\vec p\sigma}+\frac1{2V}\sum_{\vec p\sigma,\vec p'\sigma'}f_{\sigma\sigma'}(\vec p,\vec p')\,\delta n_{\vec p\sigma}\,\delta n_{\vec p'\sigma'}
$$

The first term contains the energy $\xi_p = v_\text{F}^*(p-p_\text{F})$ of one quasiparticle, with $p_\text{F} = \hbar k_\text{F}$ the Fermi momentum. The velocity defines the **effective mass** $m^* = p_\text{F}/v_\text{F}^*$. The second term is the interaction between quasiparticles. The function $f$ has the units of an energy times a volume.

Near the Fermi surface $f$ depends only on the angle $\theta$ between $\vec p$ and $\vec p'$, if the liquid is isotropic. Let $g^* = m^*k_\text{F}/\pi^2\hbar^2$ be the density of quasiparticle states per unit energy and volume, for both spins. The dimensionless **Landau parameters** $F_l^\text{s}$ and $F_l^\text{a}$ are defined with the Legendre polynomials $P_l$ by

$$
g^*f_{\sigma\sigma'} = \sum_l\big(F_l^\text{s}\pm F_l^\text{a}\big)P_l(\cos\theta)
$$

with the plus sign for equal spins and the minus sign for opposite spins. For a system in which all particles have the bare mass $m$ and no lattice is present, the theory predicts

$$
\frac{m^*}m = 1+\frac{F_1^\text{s}}3,\qquad
\frac{C}{C_0} = \frac{m^*}m,\qquad
\frac{\kappa}{\kappa_0} = \frac{m^*/m}{1+F_0^\text{s}},\qquad
\frac{\chi}{\chi_0} = \frac{m^*/m}{1+F_0^\text{a}}
$$

Here $C$ is the heat capacity at low temperature $T$, $\kappa$ the compressibility and $\chi$ the spin susceptibility. The index $0$ marks the free gas of the same density.

## Why quasiparticles live long

Put a quasiparticle at energy $\xi>0$ above a filled sphere at $T = 0$. It can decay by hitting a partner of energy $\xi_1<0$ inside the sphere. Both must end in empty states, $\xi_2>0$ and $\xi_3>0$, with $\xi_2+\xi_3 = \xi+\xi_1$. The partner must therefore lie within $\xi$ of the surface. The number of possibilities is the area of the region $\xi_2,\xi_3>0$, $\xi_2+\xi_3<\xi$. This is a triangle of area $\xi^2/2$. If the strength of the collision tends to a constant, the decay rate $1/\tau$ satisfies

$$
\frac\hbar\tau\sim\frac{\xi^2+(\pi k_\text{B}T)^2}{E_\text{F}^*}
$$

with $E_\text{F}^* = p_\text{F}^2/2m^*$. The second term comes from repeating the count with thermal occupations. The prefactor depends on the interaction and is not given by this argument. What matters is the power: as $\xi\to0$ the uncertainty of the energy vanishes faster than the energy itself, and the quasiparticle becomes sharp.

At $T = 0$ the momentum distribution of the real particles keeps a jump at $p_\text{F}$, of height $Z$ with $0<Z\le1$. The **weight** $Z$ is the probability that a particle added just above the Fermi surface produces the quasiparticle and nothing else.

![Left: occupation of the bare one-particle states in a model Fermi liquid, solid, compared with the free gas, dashed; the jump at the Fermi level has height Z = 0.5. Right: energies at which a particle can be removed from three states below the Fermi level. The peak lies near half the energy ξ of the state without interaction, since the effective mass is doubled, and sharpens rapidly towards the Fermi level](../../../figures/condensed-matter-physics/many-body-physics/fermi-liquid-quasiparticles.svg)

The curves are computed from a simple model in which all states lose energy at a rate proportional to $E^2$ for small $E$, with $W$ the energy scale of the interaction.

## Derivation of the four formulas

**Energy of one quasiparticle among others.** Differentiating $\delta E$, a quasiparticle at the Fermi surface has the energy

$$
\tilde\xi_{\vec p\sigma} = \xi_p+\frac1V\sum_{\vec p'\sigma'}f_{\sigma\sigma'}(\vec p,\vec p')\,\delta n_{\vec p'\sigma'}
$$

**Heat capacity.** Heating moves quasiparticles from just below to just above the surface. The changes $\delta n$ cancel in the sum, up to corrections that vanish faster. So $C$ is that of a free gas with density of states $g^*$, which is proportional to $m^*$.

**Compressibility.** Raise the chemical potential by $\delta\mu$. The density grows by $\delta n$ uniformly around the sphere, and only the $l = 0$ term survives: every energy shifts by $F_0^\text{s}\,\delta n/g^*$. States are filled up to $\delta\mu$, so $\delta n = g^*(\delta\mu-F_0^\text{s}\,\delta n/g^*)$, and

$$
\frac{\partial n}{\partial\mu} = \frac{g^*}{1+F_0^\text{s}}
$$

Since $\kappa = n^{-2}\,\partial n/\partial\mu$ and $g^*/g = m^*/m$, the third formula follows.

**Susceptibility.** A magnetic field raises one spin direction and lowers the other. The same steps apply, with $F_0^\text{a}$ in place of $F_0^\text{s}$.

**Effective mass.** Look at the liquid from a frame in which it moves with a small velocity $\vec u$. A quasiparticle carries one particle of mass $m$. If its momentum is $\vec p$ in the new frame, it was $\vec p-m\vec u$ in the rest frame, and its energy is $\xi(\vec p-m\vec u)+\vec p\cdot\vec u$. At the Fermi surface this differs from $\xi_p$ by

$$
\vec p\cdot\vec u-m\vec u\cdot\frac{\vec p}{m^*} = \vec p\cdot\vec u\left(1-\frac m{m^*}\right)
$$

Landau's formula must give the same. In the moving liquid the Fermi sphere is displaced by $m\vec u$, so $\delta n$ is proportional to $m u\cos\theta'$. The sum picks out $l = 1$ and yields $m\,\vec u\cdot\vec p\,F_1^\text{s}/3m^*$. The factor $\tfrac13$ is the average of $\cos^2$ over directions. Equating the two results, $m^*/m-1 = F_1^\text{s}/3$.

## Worked example: liquid helium-3

Helium-3 atoms are fermions of spin $\tfrac12$. At zero pressure and low temperature the liquid has $n = 16.28\unit{nm^{-3}}$, so $k_\text{F} = (3\pi^2n)^{1/3} = 7.84\unit{nm^{-1}}$.

**From the heat capacity.** Its measured slope gives $m^*/m = 2.80$, hence $F_1^\text{s} = 5.4$. The Fermi velocity is $v_\text{F}^* = \hbar k_\text{F}/m^* = 59.0\unit{m/s}$, and $E_\text{F}^*/k_\text{B} = 1.77\unit K$, instead of $4.94\unit K$ for free atoms.

**From sound.** The sound velocity $c$ obeys $mc^2 = n\,\partial\mu/\partial n$. With the results above, $c^2 = \tfrac13(v_\text{F}^*)^2(m^*/m)(1+F_0^\text{s})$. The measured $c\approx183\unit{m/s}$ gives $1+F_0^\text{s} = 10.3$. The liquid is thus harder to compress than the free gas by a factor $10.3/2.80 = 3.7$: the atoms have hard cores.

**From magnetism.** The measured susceptibility is about ten times that of the free gas and corresponds to $F_0^\text{a} = -0.723$, since $\chi/\chi_0 = 2.80/0.277 = 10.1$. The large factor is due more to $F_0^\text{a}$ than to the mass.

None of these corrections is small, and still a few numbers are enough to describe the response of the cold liquid. Below about $1\unit{mK}$ the liquid becomes superfluid and the description changes.

## Checks

**Dimensions.** $g^*$ is in $\mathrm{J^{-1}m^{-3}}$ and $f$ in $\mathrm{J\,m^3}$, so the $F_l$ are numbers.

**Free gas.** With $f = 0$, all ratios are $1$. The sound formula gives $c = v_\text{F}/\sqrt3$, the known result for the Fermi gas.

**Stability.** For $F_0^\text{s}\to-1$ the compressibility diverges and the liquid collapses. For $F_0^\text{a}\to-1$ it becomes ferromagnetic. In general every $F_l^\text{s}$ and $F_l^\text{a}$ must exceed $-(2l+1)$.

**Size of the lifetime.** In copper at $300\unit K$, with $E_\text{F} = 7.04\unit{eV}$, the estimate gives $\hbar/\tau\sim0.9\unit{meV}$, against a thermal energy $k_\text{B}T = 26\unit{meV}$.

## Common mistakes

- **Taking quasiparticles for weakly interacting particles.** In helium-3 $F_0^\text{s}\approx9$. They are weakly *damped*, which is a different matter.
- **Describing the whole system with them.** The total energy is not the sum of quasiparticle energies. The theory concerns small changes near the Fermi surface.
- **Using $m^*/m = 1+F_1^\text{s}/3$ in a crystal.** The lattice breaks Galilean invariance, and the band mass and lattice vibrations also enter.
- **Expecting a resistance from every collision.** Collisions between electrons conserve total momentum. A resistance proportional to $T^2$ needs the lattice to take up momentum. It is often used as a sign of a Fermi liquid, but at high temperature the vibrations dominate.
- **Mixing conventions.** Some authors include a factor $2l+1$ in the definition of $F_l$, and then the $\tfrac13$ disappears.

## Limits and connections

The [Hartree-Fock approximation](hartree-fock-approximation.md) also gives independent electrons, but with an infinite velocity at $k_\text{F}$ for the bare Coulomb force. Screening, treated in the *random phase approximation*, makes the interaction between quasiparticles short-ranged. The weight $Z$ and the lifetime can be computed with *Green's functions* and *Feynman diagrams*.

The argument fails when the switching on crosses a transition: an attraction between quasiparticles, however weak, leads to pairing at low enough temperature, the subject of *BCS theory*, and a strong lattice repulsion can produce a *Mott insulator*. It also fails in one dimension, where quasiparticles dissolve into waves and *Luttinger liquids* appear.
