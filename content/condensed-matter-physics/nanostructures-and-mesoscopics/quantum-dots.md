---
id: condensed-matter-physics/nanostructures-and-mesoscopics/quantum-dots
title: Quantum dots
summary: Nanoscale semiconductor structures confining electrons in all three directions with atom-like discrete levels.
prerequisites:
  - condensed-matter-physics/semiconductors/quantum-wells
  - condensed-matter-physics/nanostructures-and-mesoscopics/coulomb-blockade
tags: [condensed-matter, nanostructures, quantum-dot, artificial-atom, nanocrystals]
aliases: [punti quantici, atomi artificiali]
references:
  - title: Quantum dot
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_dot
    license: CC-BY-SA-4.0
    note: Checked the history from 1981 to the 2023 Nobel Prize, the sizes, the fabrication methods, the three terms of the exciton energy and the confinement regimes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A quantum well confines electrons in one direction. If we confine them in all three, no direction is left for free motion, and the whole spectrum becomes a set of separate levels, as in an atom. A piece of semiconductor small enough for this to matter is a **quantum dot**. It may contain from hundreds to millions of atoms, yet its electrons occupy shells and it absorbs light at definite frequencies. Unlike an atom, it can be made with the size we want.

## The idea in words

An electron confined to a region of size $R$ has a wavelength of at most a few times $R$, and a kinetic energy that grows as $1/R^2$. This sets the distance between the levels. There is a second scale: electrons on the dot repel each other, and the energy to add one more grows as $1/R$. This is the charging energy of the [Coulomb blockade](coulomb-blockade.md).

Two families of dots show the two sides of the subject. In the first, gates or etching cut a small disk from a [two-dimensional electron gas](../semiconductors/two-dimensional-electron-gas.md). It is tens to hundreds of nanometres wide, connected to contacts, and studied by passing single electrons through it. In the second, chemical growth in solution gives nearly spherical crystals a few nanometres across. They are studied with light, and their colour depends on their size.

![Left: addition energy of a flat dot in a simple model with charging energy and level spacing both equal to 3 meV; the full shells at 2, 6 and 12 electrons stand out. Right: lowest optical transition of CdSe spheres against radius. The effective-mass estimate, dashed, lies above the fit to measurements, solid, most of all for small radii; the dotted line is the bulk gap](../../../figures/condensed-matter-physics/nanostructures-and-mesoscopics/addition-energies-and-size-tuning.svg)

## Precise statement

**Levels.** Within the effective-mass approximation, the envelope function of an electron with mass $m$ in the confining potential energy $U(\vec r)$ satisfies

$$
-\frac{\hbar^2}{2m}\nabla^2\psi+U(\vec r)\,\psi = E\,\psi ,
$$

and all its bound states have discrete energies. Two shapes can be solved exactly.

- **Flat dot.** Only the lowest level along $z$ is occupied, and $U = \frac12m\omega_0^2(x^2+y^2)$ in the plane. Then $E = \hbar\omega_0(n_x+n_y+1)$, plus the constant energy along $z$, with $n_x,n_y = 0,1,2,\dots$
- **Sphere with impenetrable walls,** of radius $R$. Then $E = \hbar^2\chi^2/2mR^2$, where the numbers $\chi$ are $\pi$, $4.493$, $5.763$, … for the lowest states, called $1S$, $1P$ and $1D$.

**Adding electrons.** The **addition energy** $\Delta\mu(N)$ is the difference between the energies needed to add electron $N+1$ and electron $N$. In the *constant interaction model* the repulsion is described by one capacitance $C$, and

$$
\Delta\mu(N) = \frac{e^2}C+\varepsilon_{N+1}-\varepsilon_N ,
$$

where $\varepsilon_N$ is the level occupied by the $N$-th electron. If both electrons go into the same level with opposite spins, the difference vanishes.

**Light.** For a sphere much smaller than the exciton in the bulk crystal, the lowest optical transition is approximately

$$
E(R) = E_g+\frac{\hbar^2\pi^2}{2\mu R^2}-\frac{1.786\,e^2}{4\pi\varepsilon_0\varepsilon_rR} ,
$$

where $E_g$ is the bulk gap, $\mu = m_nm_p/(m_n+m_p)$ the reduced mass of electron and hole (not the chemical potential of the previous page), and $\varepsilon_r$ the relative permittivity. This is often called the **Brus equation**.

## Derivation

**The shells of the flat dot.** The equation separates into two harmonic oscillators, one along $x$ and one along $y$, each with energies $\hbar\omega_0(n+\frac12)$. The level with $n_x+n_y = p$ can be made in $p+1$ ways. With two spin states it holds $2(p+1)$ electrons: $2,4,6,8,\dots$ The shells are therefore full at

$$
N = 2,\ 6,\ 12,\ 20,\dots
$$

These are the "magic numbers" of a round flat dot. They differ from those of atoms, because the motion has two dimensions and the potential is a parabola instead of the attraction of a nucleus.

**The ground state of the sphere.** Look for a solution that depends only on $r$ and write $\psi = u(r)/r$. Then $\nabla^2\psi = u''/r$, and the equation becomes $-\hbar^2u''/2m = Eu$. For $\psi$ to be finite at the centre, $u(0) = 0$, so $u = \sin kr$. The wall requires $\sin kR = 0$, and the lowest solution is $k = \pi/R$:

$$
\psi_{1S} = \frac1{\sqrt{2\pi R}}\,\frac{\sin(\pi r/R)}r,\qquad E_{1S} = \frac{\hbar^2\pi^2}{2mR^2} .
$$

States with angular momentum $l$ contain spherical Bessel functions $j_l(kr)$, and $\chi$ is a zero of $j_l$.

**The optical transition.** Light creates an electron and a hole. If both are in their $1S$ states, their confinement energies add up to $\frac{\hbar^2\pi^2}{2R^2}\left(\frac1{m_n}+\frac1{m_p}\right) = \hbar^2\pi^2/2\mu R^2$. Their attraction is a small correction when $R$ is small, because it grows only as $1/R$. To first order it is the average of $-e^2/4\pi\varepsilon_0\varepsilon_r|\vec r_1-\vec r_2|$ over the two densities $\psi_{1S}^2$. The average of $1/|\vec r_1-\vec r_2|$ is $1.786/R$, which gives the last term.

## Worked example: counting electrons

Take a flat GaAs dot with $m = 0.067\,m_e$, $\hbar\omega_0 = 3\unit{meV}$ and $e^2/C = 3\unit{meV}$, that is $C = 53\unit{aF}$. The wave function of the lowest level has the characteristic length $\sqrt{\hbar/m\omega_0} = 19\unit{nm}$.

The third electron must go to the second shell: $\Delta\mu(2) = 3+3 = 6\unit{meV}$. The same happens for $N = 6$ and $N = 12$. For all other $N$ up to $12$ the model gives $3\unit{meV}$. The gate voltage between two peaks of conductance is proportional to $\Delta\mu$, so wider gaps in the series of peaks reveal the full shells.

Experiments on round dots of this type, with confinement near $3\unit{meV}$, do show large addition energies at $2$, $6$ and $12$. They also show smaller maxima at $4$ and $9$, where a shell is half full. The simple model misses these. Electrons in a partly filled shell reduce their repulsion by keeping their spins parallel and occupying different orbitals, which is Hund's first rule, as in atoms.

To resolve the shells, $k_\text{B}T$ must be well below $3\unit{meV}$, which corresponds to $35\unit K$. The experiments were done at $0.3\unit K$ or below.

## Worked example: colour from size

For cadmium selenide take $E_g = 1.84\unit{eV}$ at low temperature, $m_n = 0.13\,m_e$, $m_p = 0.45\,m_e$ and $\varepsilon_r = 10$. Then $\mu = 0.101\,m_e$, and the exciton radius of the bulk is $5.2\unit{nm}$.

| $R$ (nm) | confinement (eV) | attraction (eV) | estimate (eV) | measured (eV) |
|---|---|---|---|---|
| $2$ | $0.93$ | $-0.13$ | $2.64$ | $2.34$ |
| $3$ | $0.41$ | $-0.09$ | $2.17$ | $2.08$ |
| $4$ | $0.23$ | $-0.06$ | $2.01$ | $1.93$ |

The last column comes from a published fit to optical measurements at $10\unit K$. The estimate gives the right trend and order of magnitude, but for $R = 2\unit{nm}$ the shift from the bulk gap is $0.80\unit{eV}$ instead of $0.50$. The real wall is not infinitely high, and at such energies the bands are no longer parabolas. The measured sizes are uncertain too: another published fit, at room temperature, gives about $2.1\unit{eV}$ for $R = 2\unit{nm}$, and the change of the gap with temperature, about $0.1\unit{eV}$, explains less than half of the difference. The measured transition moves from $1.93\unit{eV}$, red light of $643\unit{nm}$, to $2.34\unit{eV}$, green light of $531\unit{nm}$, in the same material.

At $R = 2\unit{nm}$ the measured energy changes by $0.36\unit{eV}$ per nanometre. A spread of $5\%$ in the radii, $0.1\unit{nm}$, spreads the transitions over $36\unit{meV}$. An ensemble of dots therefore has broad lines even if each dot has narrow ones.

## Checks

**Dimensions.** $\hbar^2/mR^2$ has units $\mathrm{J^2\,s^2/(kg\,m^2)} = \mathrm J$.

**Large sphere.** For $R\to\infty$ the formula tends to $E_g$. It should tend to the exciton energy, slightly below $E_g$. It fails there because the attraction is no longer a small correction. When $R$ is well above the exciton radius, the pair binds as in the bulk, and its centre of mass is confined as a whole.

**Large flat dot.** For $\hbar\omega_0\ll e^2/C$ the peaks become equally spaced, as for a metallic island.

## Common mistakes and limits

- **Identifying the peak spacing with the level spacing.** It contains the charging energy too, which is often the larger part.
- **Calling every small island a quantum dot.** A metal grain with the same capacitance shows the blockade, but its levels are usually too close to be resolved.
- **Taking the analogy with atoms too far.** Energies are of the order of meV in dots cut from an electron gas, against eV in atoms. No two dots are exactly equal, and their levels are coupled to the vibrations of the crystal.
- **Trusting the constant interaction model with few electrons.** The capacitance changes with $N$, and exchange matters.
- **Ignoring the surface.** In crystals of a few nanometres a large part of the atoms is at the surface. Unsaturated bonds there trap carriers and quench the light, unless a shell of another material covers them.

## History and connections

Alexei Ekimov and Alexei Onushchenko obtained semiconductor nanocrystals in glass in 1981, and in 1983 Louis Brus and coworkers observed size effects in crystals grown in solution. In 1993 Moungi Bawendi's group published a synthesis that gives uniform sizes. Bawendi, Brus and Ekimov received the Nobel Prize in Chemistry in 2023.

Dots complete the sequence begun with [quantum wells](../semiconductors/quantum-wells.md): the density of states is a staircase in two dimensions and a series of separate peaks here. Their transport combines the [Coulomb blockade](coulomb-blockade.md) with quantum levels. The *infinite square well* and the *quantum harmonic oscillator* supply the solutions used on this page. A single electron spin held in a dot is one of the systems studied as a *qubit*, and a dot with an odd number of electrons can show the *Kondo effect*.
