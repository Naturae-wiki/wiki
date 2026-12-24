---
id: quantum-mechanics/scattering/s-matrix
title: Scattering matrix
summary: Unitary operator that maps incoming asymptotic states to outgoing ones and encodes all scattering information.
prerequisites:
  - quantum-mechanics/scattering/phase-shifts
tags: [quantum-mechanics, scattering, s-matrix, unitarity]
aliases: [matrice S, matrice di scattering, matrice di diffusione]
references:
  - title: S-matrix
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/S-matrix
    license: CC-BY-SA-4.0
    note: Checked in words the 1937 and 1940s history, the map from in to out states, unitarity from conserved probability, symmetry under time reversal and the meaning of poles.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A scattering experiment prepares particles that are far apart and free, and detects particles that are again far apart and free. What happens in between is brief and out of sight. The scattering matrix, or S-matrix, is the operator that connects the two ends. It takes the state that was prepared and returns the state that comes out. Every probability that a scattering experiment can measure is contained in it.

## The idea in words

Follow a wave packet that approaches a target. Long before the collision the potential does not act on it, and it moves exactly like some free packet; call this the *in* state. Long after the collision the scattered wave is again far from the target and moves like another free packet, the *out* state. The rule that turns the first into the second is $S$.

If there is no potential the packet is not changed, and $S$ is the identity. In all cases the total probability is the same before and after. An operator that preserves all probabilities is unitary, and this single property has strong consequences.

John Wheeler introduced the scattering matrix in 1937 in work on light nuclei. In the 1940s Werner Heisenberg developed it independently. He wanted a theory built only on quantities that would survive if the description of short distances turned out to be wrong.

## Precise statement

Let $H=H_0+V$, where $H_0$ is the kinetic energy of a particle of mass $\mu$ and $V$ is a localized potential energy. A scattering state $|\psi(t)\rangle$ approaches a free evolution at both ends:

$$
|\psi(t)\rangle\to e^{-\mathrm iH_0t/\hbar}|\phi_\text{in}\rangle\ \ (t\to-\infty),\qquad
|\psi(t)\rangle\to e^{-\mathrm iH_0t/\hbar}|\phi_\text{out}\rangle\ \ (t\to+\infty)
$$

The **S-operator** is defined by $|\phi_\text{out}\rangle=S\,|\phi_\text{in}\rangle$. Its matrix elements between free states form the **S-matrix**. The probability of finding the final state $|b\rangle$ when $|a\rangle$ was prepared is $|\langle b|S|a\rangle|^2$. The operator $S$ is dimensionless, and it has these properties:

- **Unitarity**: $S^\dagger S=SS^\dagger=\mathbb 1$.
- **Energy conservation**: $S$ commutes with $H_0$.
- **Symmetry**: if $V$ is central, $S$ commutes with the angular momentum. It is then diagonal in the basis $|k,\ell,m\rangle$ of free states with wave number $k$ and angular momentum quantum numbers $\ell,m$:

$$
S\,|k,\ell,m\rangle=S_\ell(k)\,|k,\ell,m\rangle,\qquad S_\ell=e^{2\mathrm i\delta_\ell}
$$

where $\delta_\ell$ is the [phase shift](phase-shifts.md).

## Where the properties come from

**Unitarity.** The evolution with $H$ preserves the norm, and so does the evolution with $H_0$. Hence $\langle\phi_\text{in}|\phi_\text{in}\rangle=\langle\psi|\psi\rangle=\langle\phi_\text{out}|\phi_\text{out}\rangle$. This holds for every $|\phi_\text{in}\rangle$, so $S^\dagger S=\mathbb 1$. The other relation, $SS^\dagger=\mathbb 1$, says that every free state can occur as an out state. It holds because we can run the argument backwards in time, starting from any chosen $|\phi_\text{out}\rangle$. For ordinary short-range potentials this is a theorem.

**Energy.** If $|\psi(t)\rangle$ is a solution, so is $|\psi(t+s)\rangle$ for any time shift $s$. Both free states are then multiplied by $e^{-\mathrm iH_0s/\hbar}$. So $S\,e^{-\mathrm iH_0s/\hbar}=e^{-\mathrm iH_0s/\hbar}S$ for all $s$, and $S$ commutes with $H_0$.

**The eigenvalues.** For a central potential $V$ and $\hat{\vec L}$ commute, so $S$ cannot change $\ell$ or $m$. It also cannot mix different energies. On each $|k,\ell,m\rangle$ it is multiplication by a number. The [partial wave expansion](partial-wave-expansion.md) identified this number: at large distance each component is proportional to

$$
S_\ell\,e^{\mathrm ikr}-(-1)^\ell e^{-\mathrm ikr}
$$

The incoming part $e^{-\mathrm ikr}$ is the same as without the target. A packet built from it determines $|\phi_\text{in}\rangle$. The outgoing part, which determines $|\phi_\text{out}\rangle$, has been multiplied by $S_\ell$. Unitarity requires $|S_\ell|=1$, so that a single real angle is enough.

**The amplitude.** We can now go back to plane waves $|\vec k\rangle$, normalized as $\langle\vec k'|\vec k\rangle=\delta^3(\vec k'-\vec k)$. In spherical coordinates, with $\theta$ the angle between $\vec k$ and $\vec k'$,

$$
\delta^3(\vec k'-\vec k)=\frac{\delta(k'-k)}{k^2}\sum_\ell\frac{2\ell+1}{4\pi}P_\ell(\cos\theta)
$$

The sum is the expansion of a delta function on the unit sphere in Legendre polynomials $P_\ell$. Applying $S$ multiplies each term by $S_\ell=1+2\mathrm ikf_\ell$, where $f_\ell$ is the partial-wave amplitude. Since $f(\theta)=\sum(2\ell+1)f_\ell P_\ell$,

$$
\langle\vec k'|S|\vec k\rangle=\delta^3(\vec k'-\vec k)+\frac{\mathrm i}{2\pi k}\,\delta(k'-k)\,f(\theta)
$$

The first term is the part of the beam that passes undisturbed. The second is the scattered wave. Thus $S$ and the scattering amplitude contain the same information.

## Beyond elastic scattering

If the target can absorb the particle or be excited by it, the elastic part of the outgoing wave is weaker than the incoming one, and $|S_\ell|<1$. The full S-matrix, with all possible final states, is still unitary; $S_\ell$ is only one of its elements. The incoming part of the wave $\ell$ carries the rate $v\,\pi(2\ell+1)/k^2$ for a beam of unit density and speed $v$. A fraction $1-|S_\ell|^2$ of it is lost. The elastic, absorption and total cross sections of this wave are therefore

$$
\sigma_\text{el}=\frac{\pi(2\ell+1)}{k^2}|1-S_\ell|^2,\quad
\sigma_\text{abs}=\frac{\pi(2\ell+1)}{k^2}\left(1-|S_\ell|^2\right),\quad
\sigma_\text{tot}=\frac{2\pi(2\ell+1)}{k^2}\left(1-\mathrm{Re}\,S_\ell\right)
$$

The third is the sum of the first two, because $|1-S|^2+1-|S|^2=2-2\,\mathrm{Re}\,S$.

## Worked example: neutron and proton

Use the square well of the page on phase shifts: depth $V_0=33.73\unit{MeV}$, radius $R=2.10\unit{fm}$, $\hbar^2/2\mu=41.47\unit{MeV\,fm^2}$. For $\ell=0$ the inside wave is $\sin Kr$ with $K=\sqrt{k^2+2\mu V_0/\hbar^2}$. Continuity with $S_0e^{\mathrm ikr}-e^{-\mathrm ikr}$ outside gives

$$
S_0=e^{-2\mathrm ikR}\,\frac{K\cot KR+\mathrm ik}{K\cot KR-\mathrm ik}
$$

For real $k$ the numerator and the denominator are complex conjugates, so $|S_0|=1$.

**At 10 MeV.** Here $k=0.4911\unit{fm^{-1}}$ and $S_0=-0.986+0.169\,\mathrm i$. Its phase is $170.3°=2\times85.1°$, twice the known phase shift. The cross section is $\pi|1-S_0|^2/k^2=0.517\unit{b}$, as found there.

**With absorption.** Replace $-V_0$ by $-V_0-\mathrm iW$, with $W=10\unit{MeV}$. This is not a model of the neutron and proton, but an illustration of the effect. The Hamiltonian is no longer Hermitian, and probability disappears inside the well. Now $S_0=-0.555+0.006\,\mathrm i$. The fraction of the wave absorbed is $1-|S_0|^2=0.69$. The cross sections are $\sigma_\text{el}=0.315\unit{b}$, $\sigma_\text{abs}=0.090\unit{b}$ and $\sigma_\text{tot}=0.405\unit{b}$.

![Left: S₀ in the complex plane; for the real well it moves along the unit circle as the energy grows from near 0 to 50 MeV, and with absorption it moves inside the circle. Dots and squares mark 1, 10 and 50 MeV. Right: poles of S₀ for the real well, one on the positive imaginary axis for the deuteron and pairs in the lower half plane](../../../figures/quantum-mechanics/scattering/s-matrix-circle-and-poles.svg)

## Poles and bound states

The formula for $S_0$ makes sense also for complex $k$. It becomes infinite when $K\cot KR=\mathrm ik$. A pole means an outgoing wave $e^{\mathrm ikr}$ without an incoming one. Set $k=\mathrm i\kappa$ with $\kappa>0$: the outgoing wave becomes $e^{-\kappa r}$, which is normalizable. This is a bound state with energy $-\hbar^2\kappa^2/2\mu$. The well has such a pole at $\kappa=0.2316\unit{fm^{-1}}$, and $41.47\times0.2316^2=2.22\unit{MeV}$ is the binding energy of the deuteron.

For a potential of finite range, such as this well, the upper half plane can contain no other poles. A pole there is a normalizable eigenstate of a Hermitian operator, so $k^2$ must be real, and $k$ imaginary. In the lower half plane poles lie on the imaginary axis or come in pairs $\pm k_1-\mathrm ik_2$, with $k_1,k_2>0$. When $k_2$ is small they produce resonances (page *Scattering resonances*). The first pair of the well, at $\pm1.89-0.81\,\mathrm i\unit{fm^{-1}}$, is too far from the real axis to give a visible peak.

## Checks

**No potential.** With $V_0=0$ we have $K=k$, and the fraction becomes $e^{2\mathrm ikR}$. The product is $S_0=1$.

**Dimensions.** $\delta^3(\vec k)$ has the dimension $[L]^3$. In the second term $1/k$, $\delta(k'-k)$ and $f$ are each a length.

**Largest effect.** On the unit circle $|1-S_\ell|\le2$, which gives $\sigma_\text{el}\le4\pi(2\ell+1)/k^2$. The largest absorption, $\pi(2\ell+1)/k^2$, occurs for $S_\ell=0$, and it comes with an equal elastic cross section.

## Common mistakes

- **Reading $S_\ell=0$ as no scattering.** No scattering is $S_\ell=1$. The value $0$ means that the whole outgoing wave has been removed, and a missing wave is itself a scattered wave.
- **Taking $|S_\ell|=1$ as a general law.** It holds when only elastic scattering is possible. In general unitarity applies to the complete matrix.
- **Confusing $S$ with the time evolution operator.** $S$ compares the interacting evolution with the free one, from $-\infty$ to $+\infty$. It says nothing about intermediate times.
- **Treating every pole as a state.** For potentials with exponential tails, some poles on the positive imaginary axis do not correspond to bound states.

## Limits and connections

The definition needs forces that decrease fast enough for the motion to become free. For the Coulomb potential the reference evolution must be modified. The S-matrix also does not determine by itself what happens inside the target: different potentials can give the same $S_\ell$.

Unitarity, applied to the forward direction, gives the *Optical theorem*. The states with incoming and outgoing boundary conditions are constructed by the *Lippmann-Schwinger equation*. In relativistic quantum field theory, where particles are created and destroyed, the S-matrix is the central object, and Feynman diagrams are a method to calculate it.
