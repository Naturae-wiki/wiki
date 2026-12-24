---
id: quantum-mechanics/approximation-methods/sudden-approximation
title: Sudden approximation
summary: For abrupt changes of the Hamiltonian the state is unchanged at the moment of change and then projected onto new eigenstates.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, time-evolution, transition-probability, beta-decay]
aliases: [approssimazione improvvisa, approssimazione istantanea]
references:
  - title: Tritium
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tritium
    license: CC-BY-SA-4.0
    note: Checked the beta decay to helium-3, the released energy of 18.6 keV and the mean electron energy of 5.7 keV.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sometimes the Hamiltonian of a system changes almost at once. A nucleus decays and its charge jumps, a trap is switched off, a field is reversed. The electrons or atoms involved are then in a state that was stationary for the old Hamiltonian and is not stationary for the new one. The sudden approximation tells us what happens: at the moment of the change, nothing happens to the state. Everything interesting comes from describing the same state in terms of the new energy levels.

## The idea in words

Pull a tablecloth away fast enough and the plates stay where they were. They have inertia, and the force acts too briefly to move them. A quantum state has a similar inertia. The [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) sets the *rate* at which the state changes, and in a very short time a finite rate produces a very small change.

After the change, the old state is a superposition of the new stationary states. Each component evolves with its own phase from then on. If the energy is measured, the result is one of the new levels, with a probability given by the overlap between the old state and the new one. The system may therefore end up excited, even though no photon or collision has excited it.

## Precise statement

Let the Hamiltonian be $H$ for $t<0$ and $H'$ for $t>\tau$, where $\tau$ is the duration of the change. Let the state just before be $|\psi\rangle$, normalized. The sudden approximation is

$$
|\psi(\tau)\rangle\approx|\psi(0)\rangle=|\psi\rangle
$$

Suppose $H'$ has eigenstates $|n'\rangle$ with energies $E'_n$. Then for $t>\tau$, with $\tau$ negligible,

$$
|\psi(t)\rangle = \sum_n a_n\,e^{-\mathrm iE'_nt/\hbar}\,|n'\rangle,\qquad a_n = \langle n'|\psi\rangle,\qquad P_n = |\langle n'|\psi\rangle|^2
$$

The $P_n$ are pure numbers that add up to 1; if $H'$ also has a continuous spectrum, an integral over it is included. They do not depend on time once $H'$ is constant.

The approximation is good when

$$
\tau\ll\frac{\hbar}{\Delta\bar H}
$$

where $\bar H$ is the average of the Hamiltonian over the interval $\tau$, and $\Delta\bar H$ is its standard deviation in the initial state, in joules. In practice $\Delta\bar H$ is estimated by the typical energy differences between the new levels that are populated.

## Derivation

**Continuity of the state.** Integrate the Schrödinger equation over the interval of the change:

$$
|\psi(\tau)\rangle-|\psi(0)\rangle = -\frac{\mathrm i}{\hbar}\int_0^\tau H(t)\,|\psi(t)\rangle\,\dd t
$$

If $H(t)|\psi(t)\rangle$ stays finite, the right-hand side is at most $\tau$ times a constant and vanishes as $\tau\to0$. A jump of the Hamiltonian causes a jump in the time *derivative* of the state, never in the state.

**How sudden is sudden.** For small $\tau$ the integral is $-(\mathrm i\tau/\hbar)\bar H|\psi\rangle$ to first order, where $\bar H = \frac1\tau\int_0^\tau H(t)\,\dd t$. Split $\bar H|\psi\rangle$ into a part along $|\psi\rangle$ and a part orthogonal to it:

$$
\bar H|\psi\rangle = \langle\bar H\rangle|\psi\rangle+|\phi\rangle,\qquad \langle\psi|\phi\rangle=0,\qquad \langle\phi|\phi\rangle = \langle\bar H^2\rangle-\langle\bar H\rangle^2 = (\Delta\bar H)^2
$$

The first part only changes the phase of the state. The second brings in something new, with amplitude $\tau\Delta\bar H/\hbar$. The probability that the system is no longer in $|\psi\rangle$ at time $\tau$ is therefore

$$
Q\approx\frac{\tau^2(\Delta\bar H)^2}{\hbar^2}
$$

and asking for $Q\ll1$ gives the condition above. A constant added to $\bar H$ does not matter, as it should not.

**Mean energy.** The expectation value just after the change is $\langle\psi|H'|\psi\rangle = \sum_nP_nE'_n$. It differs from the old one by $\langle\psi|(H'-H)|\psi\rangle$. This energy is supplied, or taken, by whatever changed the Hamiltonian.

## First example: a box that doubles

An electron is in the ground state of a box of width $L=1\unit{nm}$ between impenetrable walls, with energy $E_1=\pi^2\hbar^2/2mL^2=0.376\unit{eV}$. The right wall is suddenly moved to $2L$. The potential jump is infinite here, but the electron has no probability of being where it occurs, so the state is still unchanged. The old state is $\psi(x)=\sqrt{2/L}\,\sin(\pi x/L)$ for $0<x<L$ and zero beyond. The new states are $\sqrt{1/L}\,\sin(n\pi x/2L)$ with $E'_n=n^2E_1/4$. The overlap is

$$
a_n = \frac{\sqrt2}{L}\int_0^L\sin\frac{\pi x}{L}\,\sin\frac{n\pi x}{2L}\,\dd x
$$

For $n=2$ the two sines are equal, the integral is $L/2$, and $P_2=\tfrac12$. For other $n$, writing the product of sines as a difference of cosines gives $|a_n| = \frac{4\sqrt2}{\pi}\,\frac{|\sin(n\pi/2)|}{|n^2-4|}$. So the remaining even levels are empty, and for odd $n$

$$
P_n = \frac{32}{\pi^2(n^2-4)^2}:\qquad P_1=0.360,\quad P_3=0.130,\quad P_5=0.007
$$

![Left: the old ground state fills half of the doubled box and is compared with the three lowest new states; the state n = 2 matches it exactly on the left half. Right: bars with the probabilities of the new levels, 0.360, 0.500, 0.130, 0 and 0.007, against energy; the mean stays at the old energy](../../../figures/quantum-mechanics/approximation-methods/sudden-box-expansion.svg)

The probabilities add to 1. The mean energy $\sum_nP_nn^2E_1/4$ equals $E_1$: the wall left without being pushed, so no work was done. If the wall moves *slowly* instead, the electron stays in the ground state and ends with $0.094\unit{eV}$, having done work on the wall. The time that separates the two regimes is of order $\hbar/E_1=1.75\unit{fs}$.

## Second example: beta decay of a tritium atom

A tritium nucleus has charge $+e$. It decays into helium-3, of charge $+2e$, by emitting a fast electron and an antineutrino. The atomic electron, bound in the ground state, suddenly finds itself in the field of a doubled charge. What is the probability that the resulting $\mathrm{He^+}$ ion is in its ground state?

**Is the change sudden?** The energy released is $18.6\unit{keV}$ and the emitted electron carries on average $5.7\unit{keV}$. At that energy its speed is $4.4\times10^7\unit{m/s}$, and it crosses one Bohr radius $a_0=5.29\times10^{-11}\unit{m}$ in $1.2\times10^{-18}\unit{s}$. The two lowest levels of $\mathrm{He^+}$ are $-54.4$ and $-13.6\unit{eV}$, and $\hbar/(40.8\unit{eV})=1.6\times10^{-17}\unit{s}$. The change is more than ten times faster, so the approximation is reasonable.

**The overlap.** The ground state of an electron near a charge $Ze$ is $\psi_Z(r)=\sqrt{Z^3/\pi a_0^3}\,e^{-Zr/a_0}$. The overlap of the states with $Z=1$ and $Z=2$ is

$$
a_1 = \frac{\sqrt8}{\pi a_0^3}\int_0^\infty e^{-3r/a_0}\,4\pi r^2\,\dd r = \frac{4\sqrt8}{a_0^3}\cdot\frac{2a_0^3}{27} = \frac{16\sqrt2}{27}=0.838
$$

using $\int_0^\infty r^2e^{-br}\,\dd r=2/b^3$. Therefore $P_1 = 512/729 = 0.702$. The same calculation with the 2s state gives exactly $P_2=\tfrac14$. Excited s states with higher $n$ share $2.1\%$, and the remaining $2.6\%$ is the probability that the electron is torn off. States with non-zero orbital angular momentum are never reached, because the initial state and the change of potential are both spherically symmetric.

**Energy.** In the old state the mean kinetic energy is $13.6\unit{eV}$ and the mean potential energy $-27.2\unit{eV}$. Doubling the charge doubles only the second, so the mean new energy is $13.6-54.4=-40.8\unit{eV}$. This is $13.6\unit{eV}$ above the ground state of $\mathrm{He^+}$. Experiments that measure the spectrum of tritium decay must account for this excitation; if the source is a gas of tritium molecules, the probabilities differ from those of the atom.

## Checks

**Dimensions.** $\hbar/\Delta\bar H$ has units $\mathrm{J\,s/J}=\mathrm s$, and overlaps are pure numbers.

**No change.** If $H'=H$, the new states are the old ones, $a_n=\delta_{n1}$ for an initial ground state, and nothing happens. In the tritium formula, the general overlap $8(ZZ')^{3/2}/(Z+Z')^3$ is 1 for $Z'=Z$.

**Neglected effects.** The recoiling nucleus moves at no more than $1.5\times10^4\unit{m/s}$, small compared with the electron's typical speed of $2.2\times10^6\unit{m/s}$. The interaction between the two electrons during the escape is also neglected.

## Common mistakes

- **Projecting at the wrong moment.** The change of $H$ is not a measurement. The state stays a coherent superposition of the $|n'\rangle$ until something measures the energy or destroys the relative phases.
- **Assuming that the system follows its level.** A ground state stays a ground state in a slow change. In a sudden one it generally does not.
- **Assuming that energy is conserved during the change.** Only the box example has equal mean energies, because the potential changed only where the electron was not. In the decay the mean falls by $27.2\unit{eV}$.
- **Using one time scale for all levels.** The condition involves energy differences. A change can be sudden for closely spaced levels and slow for widely spaced ones of the same system.
- **Forgetting the continuum.** If the discrete probabilities add up to less than 1, the rest is ionization or escape.

## Connections

The method uses only the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) and the expansion of a state in eigenstates, written in [Dirac notation](../postulates-and-formalism/dirac-notation.md). Its opposite is the *Adiabatic approximation*, valid when the change is slow compared with $\hbar$ divided by the gaps. Changes weak enough to transfer little probability, whether fast or slow, belong to *Time-dependent perturbation theory*. A Hamiltonian changed on purpose in this way, and the motion that follows, is called a quantum quench, a common experiment with cold atoms.
