---
id: condensed-matter-physics/optical-and-dielectric-properties/excitons
title: Excitons
summary: Bound electron-hole pairs in insulators and semiconductors that give absorption features below the band gap.
prerequisites:
  - condensed-matter-physics/optical-and-dielectric-properties/dielectric-function
tags: [condensed-matter, semiconductors, optical-absorption, quasiparticles, bound-states]
aliases: [eccitoni, eccitone]
references:
  - title: "Exciton"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Exciton
    license: CC-BY-SA-4.0
    note: "Checked Frenkel's 1931 proposal, the Frenkel and Wannier-Mott types with typical binding energies, and the GaAs masses and permittivity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photon with energy below the band gap should pass through a pure semiconductor. Yet very cold, very pure gallium arsenide has sharp absorption lines a few millielectronvolts *below* its gap. The band picture misses something: when light lifts an electron into the conduction band, the empty state left behind acts as a positive charge, and the two attract. They can form a bound pair, similar to a hydrogen atom, whose energy is lower than that of a separate electron and hole. This pair is an **exciton**.

## The idea in words

A full valence band with one electron missing behaves as if it contained a single particle of charge $+e$, the **hole**. To create an electron and a hole far apart costs the gap energy $E_g$. If they stay close together, their attraction gives part of this energy back.

The pair is like a hydrogen atom, with two large differences. The electrons of the crystal weaken the attraction, by a factor of about ten in a typical semiconductor. And the masses are those of motion in the energy bands, often much smaller than the free-electron mass. Both effects make the pair weakly bound and large, so that it extends over many atoms.

An exciton is neutral. It can travel through the crystal and carry energy, but no net charge. It does not last: sooner or later the electron falls back into the hole, for example by emitting light.

## Precise statement

Near the band edges let the electron have the effective mass $m_n$ and the hole $m_p$: the energies are $E_c+\hbar^2q^2/2m_n$ and $E_v-\hbar^2q^2/2m_p$, at the wave-vector distance $q$ from the edge. Define the total mass $M = m_n+m_p$ and the reduced mass $\mu = m_nm_p/(m_n+m_p)$. Let $\varepsilon_r$ be the static value of the [dielectric function](dielectric-function.md). For a pair much larger than the unit cell, the energies above the ground state of the crystal are

$$
E_n(\vec K) = E_g-\frac R{n^2}+\frac{\hbar^2K^2}{2M},\qquad n = 1,2,3,\dots
$$

- $R = \dfrac{\mu e^4}{2(4\pi\varepsilon_0\varepsilon_r)^2\hbar^2}$ is the **exciton Rydberg**, the binding energy of the lowest state, with $\varepsilon_0$ the vacuum permittivity.
- $a_X = \dfrac{4\pi\varepsilon_0\varepsilon_r\hbar^2}{\mu e^2}$ is the **exciton Bohr radius**.
- $\vec K$ is the wave vector of the motion of the pair as a whole.

Compared with hydrogen, whose Rydberg energy is $13.6\unit{eV}$ and Bohr radius $0.0529\unit{nm}$ (for an infinitely heavy nucleus),

$$
R = 13.6\unit{eV}\times\frac{\mu/m_e}{\varepsilon_r^2},\qquad a_X = 0.0529\unit{nm}\times\frac{\varepsilon_r}{\mu/m_e}
$$

where $m_e$ is the free-electron mass. Large, weakly bound pairs of this kind are called **Wannier-Mott excitons**.

## Derivation

Treat the electron at $\vec r_1$ and the hole at $\vec r_2$ as particles with their effective masses. The energy above the crystal's ground state is given by

$$
\left[E_g-\frac{\hbar^2}{2m_n}\nabla_1^2-\frac{\hbar^2}{2m_p}\nabla_2^2-\frac{e^2}{4\pi\varepsilon_0\varepsilon_r|\vec r_1-\vec r_2|}\right]\Psi = E\,\Psi
$$

**Separating the motions.** Use the relative position $\vec r = \vec r_1-\vec r_2$ and the centre of mass $\vec X = (m_n\vec r_1+m_p\vec r_2)/M$. The chain rule gives $\nabla_1 = \nabla_r+(m_n/M)\nabla_X$ and $\nabla_2 = -\nabla_r+(m_p/M)\nabla_X$. In the sum of the kinetic terms the mixed products cancel, and what remains is

$$
-\frac{\hbar^2}{2M}\nabla_X^2-\frac{\hbar^2}{2\mu}\nabla_r^2
$$

The solution is $\Psi = e^{\mathrm i\vec K\cdot\vec X}\varphi(\vec r)$. The first factor contributes $\hbar^2K^2/2M$.

**The lowest state.** Try $\varphi = e^{-r/a}$. Since $\nabla^2\varphi = (1/a^2-2/ar)\varphi$, the equation for the relative motion becomes

$$
-\frac{\hbar^2}{2\mu}\left(\frac1{a^2}-\frac2{ar}\right)-\frac{e^2}{4\pi\varepsilon_0\varepsilon_r r} = E-E_g-\frac{\hbar^2K^2}{2M}
$$

The right side is constant, so the terms in $1/r$ must cancel. This fixes $a = a_X$, and the constant that remains is $-\hbar^2/(2\mu a_X^2) = -R$. The excited states follow from the hydrogen series in the same way, with energies $-R/n^2$.

## What light sees

**Which pairs.** A photon gives its wave vector to the whole pair. In gallium arsenide a photon of $1.5\unit{eV}$ has $K\approx2.8\times10^7\unit{m^{-1}}$, for which $\hbar^2K^2/2M$ is about $10^{-4}\unit{eV}$. Light therefore creates excitons almost at rest, and the absorption consists of sharp lines at $E_g-R/n^2$.

**How strongly.** Light creates the electron and the hole at the same place. If the transition between the two bands is allowed, the strength of each line is proportional to the probability that the two coincide, $|\varphi(0)|^2$. This is nonzero only for states without angular momentum, for which $|\varphi_n(0)|^2 = 1/(\pi a_X^3n^3)$.

**Above the gap.** The attraction also changes the pairs that are not bound, since it increases the probability of finding the particles together. With $D = (\hbar\omega-E_g)/R$, the absorption is multiplied by

$$
S(D) = \frac{2\pi/\sqrt D}{1-e^{-2\pi/\sqrt D}}
$$

compared with free pairs, whose absorption grows as $\sqrt D$. This result is part of Elliott's formula for excitonic absorption. Just above the gap the product $\sqrt D\,S$ tends to the constant $2\pi$ instead of zero.

![Left: energy of an electron-hole pair in GaAs against its total wave vector. The bound states n = 1, solid, and n = 2, dashed, lie below the shaded region of free pairs; light creates pairs near the dotted line. Right: calculated absorption near the gap, slightly smoothed. The attraction adds lines below the gap and raises the absorption above it](../../../figures/condensed-matter-physics/optical-and-dielectric-properties/exciton-levels-and-absorption.svg)

## Worked example: gallium arsenide and cuprous oxide

**Gallium arsenide.** Take $m_n = 0.067\,m_e$, an average hole mass $m_p = 0.2\,m_e$ and $\varepsilon_r = 12.8$. Then $\mu = 0.050\,m_e$ and

$$
R = 13.6\unit{eV}\times\frac{0.0502}{12.8^2} = 4.2\unit{meV},\qquad a_X = 0.0529\unit{nm}\times\frac{12.8}{0.0502} = 13.5\unit{nm}
$$

Absorption measurements on very pure crystals also give $4.2\unit{meV}$, with an uncertainty of $0.2\unit{meV}$. A sphere of radius $a_X$ contains more than $2\times10^5$ primitive cells, so treating the crystal as a uniform medium is justified.

**Temperature.** The binding energy equals $k_\text{B}T$, with $k_\text{B}$ the Boltzmann constant, at $48\unit K$. At $300\unit K$, $k_\text{B}T = 25.9\unit{meV}$ is six times $R$, and heat easily separates the pairs. In liquid helium, at $4.2\unit K$, $k_\text{B}T$ is $0.36\unit{meV}$ and the exciton is stable against heat.

**Cuprous oxide.** In $\mathrm{Cu_2O}$ the lines with $n\ge2$ follow $E_g-R/n^2$ with $R\approx98\unit{meV}$, and lines up to $n = 25$ have been seen. The last one lies only $0.16\unit{meV}$ below the edge. With $a_X = 1.1\unit{nm}$, the mean electron-hole distance in this state is calculated as $1.04\unit{\mu m}$. In this crystal the band-to-band transition is forbidden in the simplest approximation, and the lines belong to states with one unit of angular momentum, so the intensity rule given above does not apply.

The state $n = 1$ does not fit the series. It lies at $2.033\unit{eV}$, about $0.14\unit{eV}$ below the gap of $2.17\unit{eV}$ instead of $0.098\unit{eV}$. Its radius is only a few times the distance between atoms, and the picture of two particles in a uniform medium begins to fail.

## Small excitons

When the attraction is strong and the bands are narrow, the electron and hole sit on the same atom or molecule, or on neighbouring ones. Such **Frenkel excitons** are found in molecular crystals such as anthracene and have binding energies of about $0.1$ to $1\unit{eV}$. The idea is due to Yakov Frenkel, who described in 1931 how the excitation of one atom can pass from site to site through a crystal. The hydrogen formula does not apply to them. Many real excitons lie between the two limits.

In a sheet one atomic layer thick the field lines run partly outside the material, where the attraction is hardly screened. Binding energies there can reach several tenths of an electronvolt, and excitons dominate the optical spectrum even at room temperature.

## Checks

**Dimensions.** $e^2/4\pi\varepsilon_0$ is an energy times a length, and $\hbar^2/\mu$ an energy times a length squared. Their ratio $a_X$ is a length, and $\hbar^2/\mu a_X^2$ an energy.

**No attraction.** As $e^2/\varepsilon_r\to0$, $R\to0$, $a_X\to\infty$ and $S\to1$: the free pairs of the band picture return. Far above the gap $S$ also tends to $1$, but slowly. It is still $1.8$ at $D = 25$.

**Continuity at the gap.** In the units of the figure, line $n$ has the area $4\pi/n^3$. For large $n$ the lines are $2/n^3$ apart in $D$. Their mean height, area divided by spacing, is $2\pi$, exactly the value just above the gap. Nothing special happens to the absorption at $E_g$ itself.

## Common mistakes and limits

- **Reading the first absorption peak as the band gap.** It lies at $E_g-R$. The difference is small in gallium arsenide, but large in molecular crystals and atomically thin sheets.
- **Placing exciton levels in the band diagram of one electron.** $E_n(\vec K)$ is the energy of a *pair*, not a state in the gap that an electron can occupy.
- **Using the static $\varepsilon_r$ without thought.** It includes the response of the ions, which can follow only if $R$ is much smaller than the energy $\hbar\omega$ of the optical lattice vibrations. In gallium arsenide this is about $36\unit{meV}$, and the condition holds.
- **Treating excitons as perfect bosons at any density.** They are pairs of fermions. As their density rises towards $1/a_X^3$, screening and the exclusion principle break them up into an electron-hole plasma. In gallium arsenide $1/a_X^3 = 4\times10^{23}\unit{m^{-3}}$, and experiments see the change at a density a few times lower.
- **Expecting excitons in ordinary metals.** The mobile electrons screen the attraction, and bound pairs are generally suppressed.

## Connections

Excitons add resonances to the [dielectric function](dielectric-function.md) just below the gap. With the time dependence $e^{-\mathrm i\omega t}$ used there, each allowed line adds a term proportional to $1/(\omega_n^2-\omega^2-\mathrm i\gamma\omega)$, with $\hbar\omega_n = E_n$ and $\gamma$ its damping rate. When this coupling to light is stronger than the damping, exciton and photon merge into the mixed modes of the page on *Polaritons*. In *Quantum wells* and *Quantum dots* the confinement of the particles increases the binding.
