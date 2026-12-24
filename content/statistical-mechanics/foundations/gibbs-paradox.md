---
id: statistical-mechanics/foundations/gibbs-paradox
title: Gibbs paradox
summary: The spurious entropy of mixing for identical gases, resolved by counting particles as indistinguishable.
prerequisites:
- statistical-mechanics/foundations/boltzmann-entropy
tags: [statistical-mechanics, entropy, indistinguishability, ideal-gas, mixing]
aliases: [paradosso di Gibbs]
references:
  - title: Gibbs paradox
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gibbs_paradox
    license: CC-BY-SA-4.0
    note: Checked the 1874-1875 origin, the non-extensive entropy, the role of the N! factor, the mixing version and Jaynes's and Swendsen's views.
  - title: Sackur–Tetrode equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sackur%E2%80%93Tetrode_equation
    license: CC-BY-SA-4.0
    note: Checked the independent 1912 derivations by Sackur and Tetrode and the conditions of validity of the equation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Remove a partition between two samples of the same gas at the same temperature and pressure, and nothing happens. Put the partition back and you have the two samples you started from. The entropy cannot have changed. Yet the most direct way of counting the microstates of a classical gas, giving every atom its own label, predicts an increase of entropy proportional to the amount of gas. This contradiction is the Gibbs paradox. Its solution says something about what a microstate is: exchanging two identical atoms does not produce a new one.

## The idea in words

First take two different gases, say argon on the left and neon on the right. When the partition is removed, each spreads through the whole box. This is a real change: the gases do not separate again by themselves, and work is needed to sort them. The [entropy of mixing](../../thermodynamics/open-and-chemical-systems/entropy-of-mixing.md) is positive.

Now take argon on both sides. If we imagine that each atom carries an invisible number, atoms 1 to $N$ start on the left and $N+1$ to $2N$ on the right, and after the partition is removed the numbers get mixed exactly as argon and neon did. Counting labelled atoms therefore gives the same increase of entropy. But no experiment can see the numbers, and in quantum mechanics they do not exist: identical particles have no individual identity to be tracked. Counting arrangements that differ only by a permutation of labels as different states is the error.

![Left: when the partition is removed, two different gases mix and the entropy rises, while for the same gas on both sides nothing changes. Right: the entropy change per particle predicted by counting for the same gas; it stays at ln 2 when atoms are labelled and tends to zero as N grows when the count is divided by the number of permutations. In the labels k is the Boltzmann constant](../../../figures/statistical-mechanics/foundations/gibbs-paradox-counting.svg)

## Precise statement

For $N$ atoms of mass $m$ in a volume $V$ with total energy $E$, let $\Omega_\text{lab}$ be the number of microstates counted as if the atoms were labelled. The [microcanonical count](microcanonical-ensemble.md) for an ideal gas, without the permutation factor, gives

$$
\Omega_\text{lab} = \frac{V^N}{h^{3N}}\,\frac{(2\pi mE)^{3N/2}}{\Gamma(3N/2)}\,\frac{\delta E}{E}
$$

where $h$ is the Planck constant, $\delta E$ the small width of the energy shell and $\Gamma$ the gamma function. For $N$ identical atoms the correct number is

$$
\Omega = \frac{\Omega_\text{lab}}{N!}
$$

because $N!$ labelled states correspond to each physical state. The [Boltzmann entropy](boltzmann-entropy.md) is $S=k_\text{B}\ln\Omega$, with $k_\text{B}$ the Boltzmann constant. Entropy must be **extensive**: joining two equal samples at equal temperature and pressure must double it, up to corrections that are negligible for large $N$. The paradox is that $k_\text{B}\ln\Omega_\text{lab}$ is not extensive; the resolution is that $k_\text{B}\ln\Omega$ is.

## Derivation

**Entropy of labelled atoms.** Use Stirling's formula $\ln\Gamma(3N/2)\simeq\frac{3N}2\ln\frac{3N}2-\frac{3N}2$ and drop $\ln(\delta E/E)$, which does not grow with $N$:

$$
S_\text{lab} = Nk_\text{B}\left[\ln V+\frac32\ln\frac{4\pi mE}{3Nh^2}+\frac32\right]
$$

Insert $E=\frac32Nk_\text{B}T$, where $T$ is the temperature, and define the **thermal wavelength** $\lambda=h/\sqrt{2\pi mk_\text{B}T}$, a length in metres. The logarithm of the momentum part becomes $\frac32\ln(2\pi mk_\text{B}T/h^2)=-3\ln\lambda$, so

$$
S_\text{lab} = Nk_\text{B}\left[\ln\frac{V}{\lambda^3}+\frac32\right]
$$

**The paradox.** Join two samples, each with $N$ atoms in $V$ at the same temperature. The change is

$$
\Delta S_\text{lab} = S_\text{lab}(2N,2V)-2S_\text{lab}(N,V) = 2Nk_\text{B}\ln\frac{2V}{V} = 2Nk_\text{B}\ln2
$$

This is the entropy of mixing of two *different* gases, obtained here for a gas that has not changed at all. The origin is the lone $V$ in the logarithm: doubling the system doubles $N$ but also raises $\ln V$.

**The correct entropy.** Subtract $k_\text{B}\ln N!\simeq k_\text{B}(N\ln N-N)$:

$$
S = Nk_\text{B}\left[\ln\frac{V}{N\lambda^3}+\frac52\right]
$$

This is the **Sackur–Tetrode equation**, found independently by Otto Sackur and Hugo Tetrode in 1912. Now only the volume per atom $V/N$ appears. Doubling $N$ and $V$ leaves the bracket unchanged, so $S$ doubles exactly and $\Delta S=0$.

**Different gases.** For $N$ atoms of A and $N$ of B, permutations within each species are divided out, giving a factor $1/(N!\,N!)$ both before and after mixing. It cancels in the difference. Each gas goes from $V$ to $2V$, and $\Delta S=2Nk_\text{B}\ln2$ survives, as it must.

**Beyond Stirling.** At fixed temperature only the factors $V^N$ and $N!$ matter, and the comparison can be made without approximating the factorials:

$$
\frac{\Delta S}{k_\text{B}} = \ln\frac{(2V)^{2N}/(2N)!}{(V^N/N!)^2} = \ln\frac{2^{2N}(N!)^2}{(2N)!}\simeq\frac12\ln(\pi N)
$$

The fraction $(2N)!/[2^{2N}(N!)^2]$ is the probability that $2N$ independent atoms divide exactly equally between the two halves. So the small remainder has a clear meaning: with the partition in place the division is exactly $N$ and $N$, while without it the numbers can fluctuate. For one mole on each side it is $28\,k_\text{B}$, or $3.9\times10^{-22}\unit{J/K}$, compared with a labelled prediction of order $10^{24}\,k_\text{B}$.

## Worked example: argon

Take argon, with atomic mass $m=39.948\unit u=6.634\times10^{-26}\unit{kg}$, at $T=298.15\unit K$ and pressure $p=10^5\unit{Pa}$.

**Thermal wavelength.** $\lambda=h/\sqrt{2\pi mk_\text{B}T}=1.60\times10^{-11}\unit m$, smaller than an atom.

**Volume per atom.** $V/N=k_\text{B}T/p=4.12\times10^{-26}\unit{m^3}$, so $V/(N\lambda^3)=1.006\times10^7$.

**Molar entropy.** With $R=8.314\unit{J/(mol\,K)}$ the gas constant,

$$
S_m = R\left[\ln(1.006\times10^7)+\tfrac52\right] = 8.314\times(16.124+2.5)\unit{J/(mol\,K)} = 154.8\unit{J/(mol\,K)}
$$

The CODATA table of key thermodynamic values lists $154.846\unit{J/(mol\,K)}$ for argon under these conditions. Tabulated entropies of noble gases are usually calculated with this same equation, so the agreement mainly confirms the arithmetic. The first experimental test came in 1912, when Sackur and Tetrode compared the equation with data on mercury vapour and recovered a satisfactory value of $h$. Without the factor $1/N!$ the molar entropy would be about $602\unit{J/(mol\,K)}$, and the entropy per mole would depend on how many moles are taken.

**Joining two moles.** For one mole of argon on each side the labelled count predicts $\Delta S_\text{lab}=2R\ln2=11.5\unit{J/K}$. If that were real, separating the two halves again would cost at least $T\Delta S=3.4\unit{kJ}$. In fact, sliding the partition back costs nothing. With neon in place of one of the argon samples, the $11.5\unit{J/K}$ is real and so is the work.

## Checks

**Dimensions.** $V/(N\lambda^3)$ is a volume divided by a volume, so the logarithm has a pure number as its argument. In $S_\text{lab}$, $V/\lambda^3$ is also a pure number: dimensional analysis alone does not reveal the error, but extensivity does.

**Equation of state.** Since $N!$ does not depend on $E$ or $V$, the derivatives $1/T=\partial S/\partial E$ and $p/T=\partial S/\partial V$ are the same with and without it. Both counts give $pV=Nk_\text{B}T$. This is why the error can go unnoticed until $N$ changes. The [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md), which is a derivative with respect to $N$, does depend on it.

**One atom on each side.** For $N=1$ the exact formula gives $\Delta S=k_\text{B}\ln2$, not zero. Two atoms known to be one per side have half as many states as two atoms free to be anywhere. Extensivity is a property of large systems.

**Where the count fails.** Dividing by $N!$ is right only if the atoms almost always occupy different one-particle states, which requires $V/(N\lambda^3)\gg1$. For argon here this ratio is $10^7$. As $T\to0$, $\lambda$ grows, and the Sackur–Tetrode entropy becomes negative, a sign that it no longer applies. Then bosons and fermions must be counted separately.

## Common mistakes

- **Dividing by $N!$ for different gases together.** The factor is $1/(N_A!\,N_B!)$, one factorial per species, not $1/(N_A+N_B)!$.
- **Thinking that $\Delta S$ should vanish gradually as the gases become similar.** The entropy of mixing depends on whether the two species can be told apart, not on how different they are. Species are discrete, so there is no continuous path from "different" to "identical".
- **Dividing by $N!$ for atoms fixed in a crystal.** Atoms attached to lattice sites are distinguished by their positions, and swapping is not an available motion. The oscillators of a solid are counted without $N!$.
- **Believing that classical physics cannot resolve the paradox.** Quantum mechanics makes the indistinguishability of identical particles fundamental. There is also a purely classical argument, defended by Swendsen among others: if two systems can exchange labelled particles, the number of ways to choose which $N_1$ of the $N$ particles are in the first, $N!/(N_1!\,N_2!)$, supplies the same factorials. Jaynes stressed a related point: entropy refers to the variables that we choose to control and distinguish.

## Connections

Gibbs discussed the problem in the 1870s, in the work that founded chemical thermodynamics, before quantum mechanics existed. The page completes the counting begun with the [microcanonical ensemble](microcanonical-ensemble.md) and the [Boltzmann entropy](boltzmann-entropy.md), and fixes the constant left open in the thermodynamic [entropy of an ideal gas](../../thermodynamics/second-law/entropy-of-an-ideal-gas.md). The factor $1/N!$ returns in the partition function of the *classical ideal gas*. Its replacement by an exact treatment of identical particles leads to *Bose-Einstein statistics* and *Fermi-Dirac statistics*.
