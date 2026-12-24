---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/bose-einstein-condensates
title: Bose-Einstein condensates
summary: Macroscopic occupation of the ground state of a dilute gas of bosons cooled below a critical temperature.
prerequisites: [atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling]
tags: [bose-einstein-condensate, evaporative-cooling, thomas-fermi-approximation, time-of-flight, cold-atoms]
aliases: [condensati di Bose-Einstein, condensati atomici]
references:
  - title: Bose–Einstein condensate
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bose%E2%80%93Einstein_condensate
    license: CC-BY-SA-4.0
    note: Checked the 1995 experiments (atom numbers, 170 nK), the loss of over 99% of the atoms in evaporation, the behaviour of attractive lithium and the validity of the Gross-Pitaevskii equation.
  - title: "Trapping, manipulating and probing ultracold atoms: a quantum technologies tutorial"
    author: L. Wolswijk, L. Cavicchioli, G. Vinelli et al.
    url: https://arxiv.org/abs/2510.20790
    license: CC-BY-4.0
    note: Checked the condition 2.612 on phase-space density, the principle of evaporative cooling (Sec. 2.5) and the time-of-flight signatures of a condensate (Sec. 4.1).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At room temperature the atoms of a gas are spread over an enormous number of quantum states, and it is rare for two of them to share one. If a gas of bosons is made cold and dense enough, a large part of the atoms gathers in a single state, the lowest of the trap that holds them. The gas has then become a **Bose-Einstein condensate**: often thousands to millions of atoms described by one wave function, large enough to be photographed. This page explains how such a gas is made in the laboratory, what it looks like, and how the weak forces between atoms shape it.

## The idea in words

Quantum mechanics gives each atom a wave whose length increases as the atom slows down. In a warm gas these waves are much shorter than the distance between atoms, and the atoms behave as small billiard balls. When the wavelength reaches the distance between neighbours, the waves overlap and it matters that the atoms are identical.

Identical particles are of two kinds. Atoms with an even total number of protons, neutrons and electrons are **bosons**, and any number of them can occupy the same state. At a given temperature the excited states of a trap can hold only a limited number of bosons. If there are more, the rest must go into the lowest state.

Laser cooling is not enough to reach this point. The atoms must also be close together, and in a dense cloud they absorb each other's scattered light, which heats them and pushes them apart. The last step is done without resonant light, by **evaporation**: the most energetic atoms are allowed to escape, and those left behind become colder, like coffee in an open cup.

## Precise statement

Consider $N$ bosonic atoms of mass $m$ in a harmonic trap with potential $V=\tfrac12m(\omega_x^2x^2+\omega_y^2y^2+\omega_z^2z^2)$ at temperature $T$. Let $\bar\omega=(\omega_x\omega_y\omega_z)^{1/3}$ be the mean angular frequency, $k_\text{B}$ the Boltzmann constant and $\lambda_T=h/\sqrt{2\pi mk_\text{B}T}$ the thermal wavelength. If the forces between atoms are neglected and $N$ is large, a condensate exists below the **critical temperature**

$$
T_\text{c}=\frac{\hbar\bar\omega}{k_\text{B}}\left(\frac{N}{\zeta(3)}\right)^{1/3},\qquad \zeta(3)=\sum_{j=1}^\infty\frac1{j^3}=1.202,
$$

and the number of atoms in the lowest state is

$$
\frac{N_0}{N}=1-\left(\frac{T}{T_\text{c}}\right)^3 .
$$

An equivalent condition concerns the centre of the trap, where the density is $n$: condensation starts when the **phase-space density** $n\lambda_T^3$ reaches $2.612$. This is the same number as for a gas in a box, treated on the page *Bose-Einstein condensation*.

**Interactions.** At these temperatures the force between two atoms enters through one length, the **scattering length** $a$, positive for repulsion and negative for attraction. An atom in a gas of density $n$ made of atoms in the same state has the extra energy $gn$, with $g=4\pi\hbar^2a/m$. If $n|a|^3\ll1$ and $T\ll T_\text{c}$, the wave function $\psi$ of the condensate, normalized so that $|\psi|^2=n$, obeys the **Gross-Pitaevskii equation**

$$
\left(-\frac{\hbar^2}{2m}\nabla^2+V+g|\psi|^2\right)\psi=\mu\,\psi ,
$$

where $\mu$ is the [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md), the energy needed to add one atom.

## Derivation of the critical temperature

For bosons, a state of energy $\varepsilon$ above the lowest one contains on average $1/(e^{(\varepsilon-\mu)/k_\text{B}T}-1)$ atoms, with $\mu\le0$. This is the *Bose-Einstein distribution*. The occupation is largest for $\mu=0$, so the excited states can hold at most the number found by setting $\mu=0$.

**Counting states.** The levels of the trap, measured from the lowest, are $\varepsilon=\hbar(n_x\omega_x+n_y\omega_y+n_z\omega_z)$ with integers $n_i\ge0$. The number of states below $\varepsilon$ is about the volume of the pyramid $\sum_in_i\hbar\omega_i<\varepsilon$, which is $\varepsilon^3/6\hbar^3\bar\omega^3$. The number of states per unit energy is its derivative, $\varepsilon^2/2\hbar^3\bar\omega^3$.

**The capacity.** With $u=\varepsilon/k_\text{B}T$,

$$
N_\text{ex}^\text{max}=\frac12\left(\frac{k_\text{B}T}{\hbar\bar\omega}\right)^3\int_0^\infty\frac{u^2\,\dd u}{e^u-1}=\zeta(3)\left(\frac{k_\text{B}T}{\hbar\bar\omega}\right)^3 .
$$

The integral follows from $1/(e^u-1)=\sum_je^{-ju}$ and $\int_0^\infty u^2e^{-ju}\dd u=2/j^3$. Setting $N_\text{ex}^\text{max}=N$ gives $T_\text{c}$. Below it, the excited states hold $N(T/T_\text{c})^3$ atoms and the others are in the lowest state.

## Evaporative cooling

Magnetic or optical traps hold atoms up to a certain energy. Lowering this limit removes the most energetic ones, and elastic collisions restore thermal equilibrium among the rest.

Let the trap frequencies stay fixed, and suppose each lost atom carries away on average the energy $\eta k_\text{B}T$. The energy of a classical gas in a harmonic trap is $E=3Nk_\text{B}T$. When $N$ changes by $\dd N<0$, $\dd E=\eta k_\text{B}T\,\dd N$, so $3N\dd T+3T\dd N=\eta T\dd N$ and

$$
\frac{\dd T}{T}=\alpha\,\frac{\dd N}{N},\qquad \alpha=\frac\eta3-1 .
$$

The temperature falls as $N^\alpha$ if $\eta>3$. The quantity that must grow is $N(\hbar\bar\omega/k_\text{B}T)^3$, which has to reach $\zeta(3)=1.2$. For a classical gas it equals the phase-space density at the centre. (Close to $T_\text{c}$ the Bose distribution raises the central density above the classical value, and $1.2$ becomes $2.612$.) It varies as $N^{1-3\alpha}$.

For $\eta=7$, $\alpha=4/3$ and the phase-space density grows as $N^{-3}$. Raising it from $10^{-6}$, a typical value after laser cooling, to $1.2$ requires $N$ to fall by a factor $106$, while $T$ falls by a factor $500$. About $99\,\%$ of the atoms are sacrificed. The rate of collisions is proportional to $N/T$ and increases during the process, so evaporation does not slow down. Unwanted losses make real evaporation less efficient.

## The shape of the condensate

With repulsion and many atoms, the kinetic energy in the Gross-Pitaevskii equation is negligible except near the edge. Dropping it is the **Thomas-Fermi approximation**, and leaves $gn=\mu-V$ where this is positive. The density is an inverted parabola with half-lengths $R_i=\sqrt{2\mu/m\omega_i^2}$. Integrating it over the ellipsoid gives

$$
N_0=\frac{8\pi}{15}\,\frac\mu g\,R_xR_yR_z\quad\Rightarrow\quad \mu=\frac{\hbar\bar\omega}{2}\left(\frac{15N_0a}{\ell}\right)^{2/5},\qquad \ell=\sqrt{\frac{\hbar}{m\bar\omega}} .
$$

The approximation holds if $N_0a/\ell\gg1$. The length $\ell$ is the size the cloud would have without interactions.

## Worked example: rubidium in a cigar-shaped trap

Take $N=5\times10^5$ atoms of rubidium-87, $m=1.443\times10^{-25}\unit{kg}$, $a=5.3\unit{nm}$, in a trap with frequencies $200$, $200$ and $20\unit{Hz}$. Then $\bar\omega/2\pi=92.8\unit{Hz}$.

**Critical temperature.** $\hbar\bar\omega/k_\text{B}=4.46\unit{nK}$ and $(N/1.202)^{1/3}=74.6$, so $T_\text{c}=333\unit{nK}$. The thermal energy at this point is $35$ times the largest level spacing. The atoms condense although excitation would be easy.

**At half this temperature** $N_0=0.875\,N=4.4\times10^5$. With $\ell=1.12\unit{\mu m}$, $N_0a/\ell=2.1\times10^3$ and $\mu/k_\text{B}=140\unit{nK}$. The condensate is $4.1\unit{\mu m}$ in half-width and $41\unit{\mu m}$ in half-length. Its central density is $\mu/g=3.8\times10^{20}\unit{m^{-3}}$, about $150$ times lower than without interactions. The gas is still dilute: $na^3=6\times10^{-5}$.

## Seeing the condensate

The trap is switched off, the cloud falls and expands freely, and its shadow in a resonant beam is recorded.

![Left: calculated column density of the rubidium gas of the example 20 ms after release, along a direction of tight confinement. At 1.1 Tc, dotted, it is one broad hump; at 0.8 Tc, dashed, and 0.5 Tc, solid, a narrow peak of about 100 μm half-width stands on the thermal cloud. Right: radial size divided by axial size during expansion. The condensate, solid, crosses 1 at 9.1 ms and keeps growing; a thermal gas, dotted, tends to 1](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/condensate-time-of-flight.svg)

Two features identify the condensate. First, a narrow peak appears on top of the broad thermal distribution. Second, its shape inverts. A thermal gas has equal velocities in all directions and becomes round. The condensate expands fastest along the direction in which it was squeezed most, because the repulsive energy pushes hardest there. Without interactions the uncertainty principle would produce a similar inversion.

In June 1995 Eric Cornell and Carl Wieman observed the peak with about $2000$ rubidium-87 atoms below $170\unit{nK}$. Wolfgang Ketterle's group followed some four months later with sodium and about a hundred times more atoms. Two separate condensates that overlap were later seen to produce interference fringes, as two coherent waves do.

## Checks

**Dimensions.** $\hbar\bar\omega/k_\text{B}$ is a temperature. $\hbar^2an/m$ is an energy.

**Limits.** For $T\to0$, $N_0\to N$. For $\bar\omega\to0$ at fixed $N$, $T_\text{c}\to0$, because the gas becomes infinitely dilute.

**Corrections.** In the example repulsion lowers $T_\text{c}$ by about $6\,\%$, since it reduces the central density, and the finite number of atoms by $1.4\,\%$. Below $T_\text{c}$ the effect of repulsion is larger. The condensate pushes the thermal atoms outwards and leaves them more room, and at $T_\text{c}/2$ the condensed fraction is about $0.73$ instead of $0.875$. The example and the figure use the ideal-gas fraction.

## Common mistakes

- **Thinking that the atoms are at rest.** They are in the lowest state of the trap, which has zero-point motion.
- **Requiring $k_\text{B}T<\hbar\bar\omega$.** Condensation starts at a much higher temperature.
- **Picturing the atoms as merged.** They stay on average $n^{-1/3}=0.14\unit{\mu m}$ apart at the centre of the example, over twenty times $a$.
- **Using the Thomas-Fermi formula for attraction.** If $a<0$ a large condensate collapses. In a spherical trap theory gives a largest number $0.575\,\ell/|a|$, of the order of a thousand atoms for lithium-7.

## Limits and connections

The gas is not in its state of lowest energy, which for rubidium or sodium at these temperatures is a solid. It survives because collisions of three atoms, needed to form molecules, are rare at low density. This sets a practical limit on the density.

The page starts from [laser cooling](laser-cooling.md), usually in a *magneto-optical trap*. The statistical theory is on the page *Bose-Einstein condensation*. *Superfluidity in atomic gases* treats sound, vortices and the tuning of $a$ with a magnetic field. Condensates loaded into *optical lattices* imitate electrons in crystals.
