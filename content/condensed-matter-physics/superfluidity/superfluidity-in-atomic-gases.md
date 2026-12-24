---
id: condensed-matter-physics/superfluidity/superfluidity-in-atomic-gases
title: Superfluidity in atomic gases
summary: Bose-Einstein condensation and fermionic pairing in ultracold gases, with tunable interactions.
prerequisites:
  - condensed-matter-physics/superfluidity/superfluid-helium-4
tags: [superfluidity, ultracold-atoms, bogoliubov-spectrum, feshbach-resonance, bcs-bec-crossover]
aliases: [superfluidità nei gas atomici, superfluidità dei gas ultrafreddi]
references:
  - title: Feshbach resonance
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Feshbach_resonance
    license: CC-BY-SA-4.0
    note: "Checked the open and closed channels, tuning by the Zeeman shift in a magnetic field, the quantities in the scattering-length formula, and the link to the BCS-BEC crossover."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Superfluid helium](superfluid-helium-4.md) is a dense liquid. Its atoms are always in contact, and no simple calculation starts from the force between two atoms and arrives at the properties of the whole. A gas of atoms held in a magnetic or optical trap, and cooled to less than a millionth of a kelvin, is a hundred million times more dilute. It shows the same phenomena, namely flow without friction and quantized vortices, but here they can be computed. Moreover the strength of the interaction can be changed by turning a knob.

## The idea in words

Which atoms can become superfluid depends on whether they are bosons or fermions. An atom with an even total number of protons, neutrons and electrons, such as rubidium-87 or sodium-23, is a **boson**. Any number of bosons can share one quantum state. When the gas is cold enough, a large fraction of them collect in the lowest one and form a *Bose-Einstein condensate*. Their common wave is the macroscopic wave function of the helium page.

An atom with an odd number, such as lithium-6, is a **fermion**, and two identical fermions cannot share a state. Fermions must first form pairs, which behave as bosons. In an equal mixture of two spin states an attraction can bind them. If it is strong, the pairs are small molecules that condense like ordinary bosons. If it is weak, they are wide, overlapping *Cooper pairs*, as the electrons in a superconductor. By tuning the attraction one passes continuously from one case to the other. This is the **BCS-BEC crossover**.

## Precise statement

At these temperatures atoms collide with very little momentum. The details of the force do not matter, and one length sums up its effect: the **scattering length** $a$. If $a>0$ the atoms act on each other like hard spheres of diameter $a$. If $a<0$ they effectively attract. In a condensate of atoms of mass $m$ at density $n$, each atom then feels a mean potential $gn$ due to the others, with

$$
g=\frac{4\pi\hbar^2a}m ,
$$

in $\mathrm{J\,m^3}$. The gas is **weakly interacting** if $n|a|^3\ll1$.

A condensate of bosons with $a>0$ is described by a wave function $\psi(\vec r,t)$ with $|\psi|^2=n$. It obeys the **Gross-Pitaevskii equation**

$$
\mathrm i\hbar\frac{\partial\psi}{\partial t}=\left(-\frac{\hbar^2}{2m}\nabla^2+U(\vec r)+g|\psi|^2\right)\psi ,
$$

where $U$ is the potential of the trap. It is a Schrödinger equation in which each atom also feels the mean effect of all the others. In a uniform gas its excitations of momentum $p$ have the **Bogoliubov energy**

$$
\varepsilon(p)=\sqrt{\frac{p^2}{2m}\left(\frac{p^2}{2m}+2gn\right)} .
$$

At small $p$ this is sound, $\varepsilon\approx cp$, with $c=\sqrt{gn/m}$. The passage from sound to free atoms occurs at a wavelength set by the **healing length** $\xi=\hbar/\sqrt{2mgn}=1/\sqrt{8\pi na}$. This is also the distance over which the density recovers near a wall or a vortex core.

![Left: energy of an excitation of a weakly interacting Bose gas, solid. It starts along the sound line, dashed, and runs parallel to the free-atom curve, dotted, at large momentum. The straight line of slope c touches it only at zero. Right: scattering length of lithium-6 near its broad resonance, from a fit that is accurate close to the resonance; it is positive below 83.2 mT and negative above](../../../figures/condensed-matter-physics/superfluidity/bogoliubov-spectrum-and-feshbach-resonance.svg)

## Derivation of the spectrum

Take $U=0$ and real constant density $n$. The equation is solved by $\psi=\sqrt n\,e^{-\mathrm i\mu t/\hbar}$ with $\mu=gn$, the [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md). Add a small wave of wave vector $\vec k=\vec p/\hbar$:

$$
\psi=e^{-\mathrm i\mu t/\hbar}\left[\sqrt n+u\,e^{\mathrm i(\vec k\cdot\vec r-\omega t)}+v^*e^{-\mathrm i(\vec k\cdot\vec r-\omega t)}\right].
$$

Both waves are needed, because the term $|\psi|^2\psi$ mixes $\psi$ with its complex conjugate. To first order in $u$ and $v$, the change of $|\psi|^2\psi$ is $2n\,\delta+n\,\delta^*$, where $\delta$ is the sum of the two waves. Let $\varepsilon_0=\hbar^2k^2/2m$ and compare the coefficients of each exponential:

$$
\hbar\omega\,u=(\varepsilon_0+gn)u+gn\,v,\qquad-\hbar\omega\,v=(\varepsilon_0+gn)v+gn\,u .
$$

These have a nonzero solution only if $(\varepsilon_0+gn-\hbar\omega)(\varepsilon_0+gn+\hbar\omega)=(gn)^2$. So $(\hbar\omega)^2=(\varepsilon_0+gn)^2-(gn)^2=\varepsilon_0(\varepsilon_0+2gn)$, which is the Bogoliubov energy.

**Critical velocity.** By Landau's criterion, explained on the helium page, flow is free of friction below $v_\text L=\min\varepsilon(p)/p$. Here

$$
\frac{\varepsilon(p)}p=\sqrt{c^2+\frac{p^2}{4m^2}} ,
$$

which is smallest at $p\to0$. Hence $v_\text L=c$. There are no rotons, and sound sets the limit. Without interactions $c=0$: the ideal condensate is not superfluid. The interaction is what makes it so.

## Tuning the interaction

Two atoms of given spins approach each other in an *open channel*. With their spins arranged differently they may have a bound state, in a *closed channel*. The two arrangements have different magnetic moments, so a magnetic field $B$ shifts one energy against the other. When the bound state crosses the energy of the free pair, scattering is resonant. This is a **Feshbach resonance**, near which

$$
a(B)=a_\text{bg}\left(1-\frac{\Delta B}{B-B_\text{res}}\right).
$$

Here $a_\text{bg}$ is the value far away, $B_\text{res}$ the position and $\Delta B$ the width. For the two lowest spin states of lithium-6 a precise fit gives $B_\text{res}=83.218\unit{mT}$, $\Delta B=-26.23\unit{mT}$ and $a_\text{bg}=-83.7\unit{nm}$, valid close to the resonance.

Now let $n$ be the total density of an equal mixture of two spin states. The natural scale of length is $1/k_\text F$, with $k_\text F=(3\pi^2n)^{1/3}$ the Fermi wave number, and that of temperature is $T_\text F=\hbar^2k_\text F^2/2mk_\text B$. The dimensionless number $1/k_\text Fa$ describes the crossover:

- **BEC side**, $1/k_\text Fa\gg1$. Two atoms form a molecule of size about $a$ and binding energy $\hbar^2/ma^2$. Molecules condense at $T_c=0.218\,T_\text F$, the ideal Bose formula for mass $2m$ and density $n/2$.
- **Unitarity**, $1/k_\text Fa=0$. The scattering length is infinite and drops out. Only $k_\text F$ remains, so at zero temperature every energy is a pure number times $k_\text BT_\text F$. Experiment gives $T_c=0.167(13)\,T_\text F$.
- **BCS side**, $1/k_\text Fa\ll-1$. Pairs are much wider than their spacing, and $T_c\approx0.28\,T_\text F\,e^{-\pi/2k_\text F|a|}$, exponentially small.

No phase transition separates these regimes at low temperature. The superfluid only changes its character.

## Worked example

**A rubidium condensate.** Take $m=1.443\times10^{-25}\unit{kg}$, $a=5.3\unit{nm}$ and $n=10^{20}\unit{m^{-3}}$.

- $na^3=1.5\times10^{-5}$: the gas is weakly interacting.
- $g=5.1\times10^{-51}\unit{J\,m^3}$, and $gn/k_\text B=37\unit{nK}$.
- $c=1.9\unit{mm/s}$. In helium sound travels at $238\unit{m/s}$.
- $\xi=0.27\unit{\mu m}$, over two thousand times the core size of a helium vortex, about $0.1\unit{nm}$.

**Rotation.** As in helium, the circulation comes in units of $h/m$, here $4.6\times10^{-9}\unit{m^2/s}$. A cloud of radius $10\unit{\mu m}$ turning $50$ times a second should hold $(2\Omega m/h)\,\pi R^2=43$ vortices, spaced by about $2.7\unit{\mu m}$. They can be photographed after the cloud has been released and has expanded.

**A lithium gas at unitarity.** With $n=3\times10^{18}\unit{m^{-3}}$, $1/k_\text F=0.22\unit{\mu m}$ and $T_\text F=0.80\unit{\mu K}$, so $T_c=0.13\unit{\mu K}$. The temperature is tiny, but the ratio $T_c/T_\text F$ is not. In lead it is $7\times10^{-5}$. A metal with the ratio of the unitary gas would be superconducting far above room temperature.

## Evidence for superfluidity

A condensate shows that atoms share a state. It does not by itself show that they flow without friction. Two kinds of experiment do.

**Critical velocity.** A laser beam moved through a sodium condensate heated it only above a certain speed, as a group at MIT reported in 1999. Later work with lithium-6 followed the critical velocity across the crossover. It was largest near the resonance, at about $0.3$ times the Fermi velocity $\hbar k_\text F/m$. On the BEC side the limit comes from sound, on the BCS side from the breaking of pairs.

**Vortices.** Stirring a rubidium condensate with a laser produced one vortex, then several, above a critical rate of rotation. In 2005 the MIT group observed regular vortex lattices in lithium-6 on both sides of the resonance. For pairs the quantum of circulation is $h/2m$, not $h/m$, and the number of vortices agreed with this value.

## Checks

**Dimensions.** $\hbar^2a/m$ is in $\mathrm{J^2\,s^2\,m/kg}=\mathrm{J\,m^3}$, and $gn/m$ in $\mathrm{J/kg}=\mathrm{m^2/s^2}$.

**Large momentum.** For $p^2/2m\gg gn$, $\varepsilon\approx p^2/2m+gn$: a free atom, raised by the interaction with the condensate.

**Negative $a$.** With $g<0$ the energy $\varepsilon$ is imaginary at small $p$, so small waves grow exponentially. A large uniform condensate with attraction collapses. For fermions with $a<0$ the exclusion principle prevents this.

## Common mistakes and limits

- **Calling every condensate a superfluid, or the reverse.** The ideal gas condenses but has $v_\text L=0$. In helium all of the liquid is superfluid at $T=0$, with under $10\%$ condensed.
- **Thinking that at the resonance the force is infinite.** $a$ diverges, but the probability of a collision stays finite, limited by the wavelength of the atoms.
- **Expecting friction to start exactly at $c$.** Large obstacles create vortices at lower speed, and the density varies across a trap.
- **Applying the Gross-Pitaevskii equation everywhere.** It needs $na^3\ll1$ and a temperature well below that of condensation. It fails near a resonance and for fermions on the BCS side.
- **Regarding the gas as the stable state.** At these temperatures the true equilibrium is a solid. The gas survives for seconds or minutes because collisions of three atoms, needed to start clustering, are rare.

## Connections

The page applies Landau's criterion and quantized circulation from [superfluid helium-4](superfluid-helium-4.md) to a system where the spectrum is calculable. The healing length plays the part of the coherence length in *Ginzburg-Landau theory*. The BCS side is the neutral counterpart of the superconductor of *BCS theory*, and *superfluid helium-3* is another paired fermionic superfluid. *Bose-Einstein condensation* gives the statistics behind the condensate.
