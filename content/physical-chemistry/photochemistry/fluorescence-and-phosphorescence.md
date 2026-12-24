---
id: physical-chemistry/photochemistry/fluorescence-and-phosphorescence
title: "Fluorescence and phosphorescence"
summary: "The fates of an excited molecule in a Jablonski diagram, with internal conversion, intersystem crossing, lifetimes and the Stokes shift."
prerequisites: [physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield, general-chemistry/atoms-and-amounts/valence-electrons-and-electron-configurations]
tags: [photochemistry, fluorescence, phosphorescence, jablonski-diagram, excited-states, stokes-shift]
aliases: ["Fluorescenza e fosforescenza", "Diagramma di Jablonski", "Spostamento di Stokes"]
references:
  - title: "Fluorescence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fluorescence"
    license: "CC-BY-SA-4.0"
    note: "Lifetimes 0.5 to 20 ns against microseconds to about a second for triplets, Kasha's rule and azulene, Stokes shift, mirror image, 1852 naming, quinine yield 0.60."
  - title: "Jablonski diagram"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Jablonski_diagram"
    license: "CC-BY-SA-4.0"
    note: "Vibrational relaxation, internal conversion and intersystem crossing; role of spin-orbit coupling; no vibrational relaxation in an isolated molecule."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Tonic water glows blue under an ultraviolet lamp, and the glow vanishes the instant the lamp is switched off. A glow-in-the-dark star keeps shining long after the light is out. In both cases light was absorbed first and a different light came out later, but between the two events the energy waited in very different places.

A molecule that has absorbed a photon holds a few hundred kilojoules per mole more than its surroundings, and it gets rid of this excess in one of several ways. **Fluorescence** is the emission of light from an excited state with the same spin as the ground state; it is quick, typically over in nanoseconds. **Phosphorescence** is emission from a state of different spin; it is slow, from microseconds to seconds. The picture to keep in mind is a building with several floors and a few exits: how brightly and how long the molecule shines depends on which exit is the fastest.

## The states: singlets and triplets

In most stable organic molecules all electrons are paired, with opposite [spins](../../general-chemistry/atoms-and-amounts/valence-electrons-and-electron-configurations.md), in the lowest orbitals. This ground state is called $\mathrm{S_0}$; S stands for **singlet**, a state with no net spin.

Absorbing a photon lifts one electron into an empty orbital. Now two electrons occupy different orbitals, so the Pauli principle no longer forces their spins to be opposite. There are two possibilities:

- spins still opposite: an excited singlet, $\mathrm{S_1}, \mathrm{S_2},\dots$ in order of energy;
- spins parallel: a **triplet**, $\mathrm{T_1}, \mathrm{T_2},\dots$ The name records that the total spin of two parallel electrons can point in three ways.

For the same pair of orbitals the triplet normally lies below the singlet. The reason is the one behind Hund's rule: electrons with parallel spins avoid each other more, and repel less.

Light acts on the motion of electrons and hardly at all on their spins. Transitions that keep the spin, such as $\mathrm{S_0\rightarrow S_1}$, are **allowed**, and those that change it, such as $\mathrm{S_0\rightarrow T_1}$, are **forbidden**. "Forbidden" means very improbable, not impossible: a small interaction between the spin of an electron and its orbital motion, the *spin-orbit coupling*, mixes singlets and triplets slightly. It grows quickly with nuclear charge, so heavy atoms make spin-changing processes faster.

## The Jablonski diagram

The figure arranges the states by energy, singlets on the left and triplet on the right. Each electronic state (thick line) has a ladder of vibrational levels above it (thin lines).

![Jablonski diagram. Straight arrows show absorption from the ground state to two excited singlets, fluorescence from S1 and, dashed, phosphorescence from T1. Wavy arrows show processes without a photon: vibrational relaxation (VR), internal conversion (IC) and intersystem crossing (ISC). The phosphorescence arrow is shorter than the fluorescence arrow, so its photon has less energy.](../../../figures/physical-chemistry/photochemistry/jablonski-diagram.svg)

1. **Absorption.** The molecule goes from the lowest level of $\mathrm{S_0}$ to some vibrational level of an excited singlet. The electron jumps so quickly that the nuclei do not move meanwhile, and the molecule arrives in the new state with bond lengths suited to the old one. It therefore usually arrives vibrating.
2. **Vibrational relaxation** (VR). Collisions carry the vibrational energy away as heat. In a liquid this takes only picoseconds. A completely isolated molecule cannot do it, because it has nothing to give the energy to.
3. **Internal conversion** (IC). The molecule passes without light from one electronic state to another *of the same spin*, for example from $\mathrm{S_2}$ to a strongly vibrating level of $\mathrm{S_1}$ with equal energy; then VR takes it to the bottom of $\mathrm{S_1}$. From $\mathrm{S_1}$ to $\mathrm{S_0}$ the gap is much wider, and IC is usually far slower.
4. **Fluorescence.** From the bottom of $\mathrm{S_1}$ a photon is emitted and the molecule lands on one of the vibrational levels of $\mathrm{S_0}$.
5. **Intersystem crossing** (ISC). The molecule passes without light to a state *of different spin*, from $\mathrm{S_1}$ to a vibrating level of the triplet, and relaxes to the bottom of $\mathrm{T_1}$.
6. **Phosphorescence.** The triplet emits a photon and returns to $\mathrm{S_0}$. The transition is spin-forbidden, so it is slow. ISC back to $\mathrm{S_0}$, without light, competes with it.

Because the first steps are so fast, emission nearly always comes from the lowest excited state of its kind, $\mathrm{S_1}$ or $\mathrm{T_1}$, whichever state was reached first. This is **Kasha's rule**. A few molecules violate it; the hydrocarbon azulene, which emits from $\mathrm{S_2}$, is the standard example.

## Lifetimes and quantum yields

Once at the bottom of $\mathrm{S_1}$, a molecule can leave by fluorescence, internal conversion or intersystem crossing, with rate constants $k_\text{F}$, $k_\text{IC}$ and $k_\text{ISC}$, all in $\mathrm{s^{-1}}$. After a short flash creates a concentration $[\mathrm{S_1}]_0$,

$$
\frac{\dd[\mathrm{S_1}]}{\dd t} = -(k_\text{F}+k_\text{IC}+k_\text{ISC})[\mathrm{S_1}]
$$

Dividing by $[\mathrm{S_1}]$ and integrating from $0$ to $t$ gives an exponential decay,

$$
[\mathrm{S_1}] = [\mathrm{S_1}]_0\,e^{-t/\tau_\text{F}},
\qquad
\tau_\text{F} = \frac{1}{k_\text{F}+k_\text{IC}+k_\text{ISC}}
$$

The time $\tau_\text{F}$ is the **fluorescence lifetime**: after it $1/e = 37\%$ of the molecules are still excited. The brightness is $k_\text{F}[\mathrm{S_1}]$, so it falls with the same lifetime. All three exits shorten $\tau_\text{F}$, although only one gives light.

The [quantum yield](photochemical-laws-and-quantum-yield.md) of fluorescence is the share of molecules that leave through the light-emitting exit:

$$
\Phi_\text{F} = \frac{k_\text{F}}{k_\text{F}+k_\text{IC}+k_\text{ISC}} = k_\text{F}\,\tau_\text{F}
$$

This assumes that every absorbed photon leads to $\mathrm{S_1}$, as Kasha's rule suggests.

For the triplet, let $k_\text{P}$ be the constant of phosphorescence and $k_\text{T}$ that of all non-radiative losses. By the same argument $\tau_\text{P} = 1/(k_\text{P}+k_\text{T})$. The yield has two factors, because the molecule must first get into the triplet:

$$
\Phi_\text{P} = \underbrace{\frac{k_\text{ISC}}{k_\text{F}+k_\text{IC}+k_\text{ISC}}}_{\Phi_\text{ISC}}\times\frac{k_\text{P}}{k_\text{P}+k_\text{T}}
$$

## Worked example

Take a dye with $k_\text{F} = 1.2\times10^{8}$, $k_\text{IC} = 0.3\times10^{8}$ and $k_\text{ISC} = 0.5\times10^{8}\unit{s^{-1}}$ (values chosen for illustration).

- Sum of constants: $2.0\times10^{8}\unit{s^{-1}}$, so $\tau_\text{F} = 5.0\unit{ns}$.
- $\Phi_\text{F} = 1.2/2.0 = 0.60$, $\Phi_\text{IC} = 0.15$, $\Phi_\text{ISC} = 0.25$. They add to $1$, as they must.
- In a rigid, cold sample let $k_\text{P} = 0.5\unit{s^{-1}}$ and $k_\text{T} = 2.0\unit{s^{-1}}$. Then $\tau_\text{P} = 1/2.5 = 0.40\unit{s}$ and $\Phi_\text{P} = 0.25\times0.5/2.5 = 0.05$.

The triplet lives almost $10^8$ times longer than the singlet. If the exciting light is cut off, after $20\unit{ns}$ (four lifetimes) fluorescence has dropped to $e^{-4} = 1.8\%$, while phosphorescence has hardly changed. That is how instruments separate them: they wait a little before measuring.

The long life is also a weakness. A loss process with $k = 1000\unit{s^{-1}}$ would leave the fluorescence of this dye untouched, but would cut $\Phi_\text{P}$ to $0.25\times0.5/1002.5 = 1.2\times10^{-4}$. In fluid solution, collisions and traces of dissolved oxygen supply such losses easily. This is why phosphorescence is usually seen in frozen or rigid samples without oxygen.

## The Stokes shift

Energy is lost as heat both before emission (relaxation in $\mathrm{S_1}$) and after it (relaxation in $\mathrm{S_0}$). The emitted photon therefore has less energy than the absorbed one, and the emission band lies at longer wavelength. The distance between the two band maxima is the **Stokes shift**, after George Stokes, who named fluorescence after the mineral fluorspar in 1852. It is properly given as an energy or as a wavenumber $\tilde\nu = 1/\lambda$.

If the dye absorbs at $420\unit{nm}$ and emits at $460\unit{nm}$, the shift is

$$
\tilde\nu_\text{abs}-\tilde\nu_\text{em} = \frac{1}{420\unit{nm}}-\frac{1}{460\unit{nm}} = 23809.5-21739.1 = 2070\unit{cm^{-1}}
$$

or $284.8-260.1 = 24.8\unit{kJ/mol}$ (from unrounded values). The *energy* returned as fluorescence is then less than the quantum yield: $0.60\times420/460 = 0.55$ of the energy absorbed.

When the vibrational ladders of $\mathrm{S_0}$ and $\mathrm{S_1}$ are similar, the emission spectrum looks like the absorption spectrum reflected in a mirror. Absorption climbs the ladder of $\mathrm{S_1}$, towards higher energy; emission falls on the ladder of $\mathrm{S_0}$, towards lower energy. The **phosphorescence** band is shifted further still, because $\mathrm{T_1}$ lies below $\mathrm{S_1}$.

## Common mistakes and limits

- **Defining the two by duration alone.** The difference is the change of spin. Lifetimes usually follow, but a complex of a heavy metal can phosphoresce in microseconds. Moreover, some long glows are not phosphorescence in this sense: in many glow-in-the-dark materials the energy is stored in traps of a solid and released slowly by heat.
- **Reading $1/k_\text{F}$ as the lifetime.** For the dye above $1/k_\text{F} = 8.3\unit{ns}$, but the molecules last $5.0\unit{ns}$. The two agree only if $\Phi_\text{F} = 1$.
- **Expecting a bright substance to have a long lifetime.** Brightness needs a large $k_\text{F}$ compared with its rivals, and this can go with a very short life.
- **Expecting the colour of the emission to follow the lamp.** By Kasha's rule, changing the exciting wavelength within the absorption bands changes the intensity, normally not the emitted spectrum.
- **Confusing fluorescence with scattering.** Scattered light has not been stored in an excited state and mostly keeps its wavelength.

The model of a few states with constant rates assumes that the molecules do not disturb each other. In concentrated solutions the emitted light may be reabsorbed, and excited molecules may meet others.

## Connections

The race between first-order exits is the one introduced with the [quantum yield](photochemical-laws-and-quantum-yield.md). *Excited-state quenching* adds one more exit, collisions with another substance, and *resonance energy transfer* one that works at a distance. *Fluorescence spectroscopy* turns the emitted light into a sensitive method of analysis. The vertical jump of step 1 is made precise by the *Franck-Condon principle*, which rests on the *Born-Oppenheimer approximation*.
