---
id: particle-physics/symmetries/intrinsic-parity
title: "Intrinsic parity of particles"
summary: "Spatial inversion symmetry and the intrinsic parities of particles: the sign a particle's state takes when every position is turned into its mirror point through the origin."
prerequisites: [particle-physics/overview/particles-and-interactions]
tags: [particle-physics, symmetry, parity, intrinsic-parity, pion, discrete-symmetries]
aliases: [parità intrinseca, parità delle particelle, inversione spaziale]
references:
  - title: "Parity (physics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Parity_(physics)"
    license: "CC-BY-SA-4.0"
    note: "Parity of many-particle states as a product, orbital parity, fermions and antifermions opposite, photon odd, pion pseudoscalar from pi- d capture (1954), P squared, weak violation."
  - title: "Meson"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Meson"
    license: "CC-BY-SA-4.0"
    note: "Quark and antiquark have opposite intrinsic parities, so mesons with L = 0 have odd parity; spin-parity types pseudoscalar, vector, scalar, pseudovector, tensor."
  - title: "Wu experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wu_experiment"
    license: "CC-BY-SA-4.0"
    note: "Lee and Yang 1956, cobalt-60 experiment of Wu and collaborators (1956, published 1957), Nobel Prize 1957, the tau-theta puzzle of kaon decays into two and three pions."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Look at a physical process in a mirror, then turn the mirror image upside down: what you see is the process with every position $\vec r$ replaced by $-\vec r$. This operation, **spatial inversion** or **parity**, asks whether nature distinguishes a process from its inverted copy. For gravity, electromagnetism and the strong interaction the answer is no. That symmetry gives a conserved quantum number, and it brings a surprise: besides the familiar parity of a wave function, which depends on its shape, a particle can carry a sign of its own, fixed once and for all, as it carries a charge. That sign is its **intrinsic parity**. This page defines it, shows how it was measured for the pion, and explains why the weak interaction spoils the whole picture. It uses the particles listed in [particles and interactions](../overview/particles-and-interactions.md).

## The parity operator

The parity operator $P$ acts on positions and momenta as

$$
\vec r \to -\vec r,\qquad \vec p \to -\vec p,\qquad \vec L = \vec r\times\vec p \to \vec L,\qquad \vec S \to \vec S .
$$

Orbital angular momentum and spin do not change, because they are products of two vectors that both flip, or behave as such. Applying $P$ twice restores every position, so $P^2$ can change a state at most by an overall phase, which can be chosen to be $1$; the eigenvalues of $P$ are then $\pm1$.

For a single particle with wave function $\psi(\vec r)$ the most general action allowed by this is

$$
P\,\psi(\vec r) = \eta\,\psi(-\vec r),\qquad \eta = \pm1 .
$$

The number $\eta$ is the **intrinsic parity**. It does not depend on where the particle is or how it moves; it belongs to the particle species, like its spin. For a particle at rest it is the whole parity.

## Parity of a system of particles

The parity of a state of several particles is the product of their single-particle parities. For two particles with relative orbital angular momentum $L$, the relative wave function is a radial function times a [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md) $Y_L^m(\theta,\varphi)$. Inversion sends the direction $(\theta,\varphi)$ to $(\pi-\theta,\varphi+\pi)$, and $Y_L^m$ picks up $(-1)^L$. Hence

$$
P_\text{total} = \eta_1\,\eta_2\,(-1)^L .
$$

For more particles one multiplies all intrinsic parities and one factor $(-1)^{\ell}$ for each relative orbital angular momentum. If the interaction that drives a reaction commutes with $P$, the total parity before and after must be equal.

## What can be measured, and what is a convention

A conserved charge stops us from measuring some intrinsic parities. A reaction always produces or absorbs particles in combinations that conserve electric charge, baryon number and lepton number, so a sign $\eta\to-\eta$ for, say, every baryon cannot show up in any amplitude. The usual conventions are therefore:

- the proton and the neutron have $\eta = +1$;
- the $u$ and $d$ quarks, and the other quarks, have $\eta = +1$.

Other parities are then real measurements relative to these choices. Two results of relativistic quantum theory, derived from the Dirac equation and from the theory of boson fields, fix the rest:

- a **fermion and its antifermion have opposite intrinsic parity**, so an antiquark or antiproton has $\eta = -1$;
- a **boson and its antiboson have the same intrinsic parity**.

Fields have parities too. A vector field such as the electromagnetic potential gives particles of odd parity, so the **photon has $\eta_\gamma = -1$**; a scalar field gives even parity. A meson made of a quark and an antiquark with orbital angular momentum $L$ therefore has

$$
P = (+1)(-1)(-1)^L = (-1)^{L+1},
$$

and every meson with $L = 0$, such as the pion, the kaon and the $\rho$, has odd parity. A baryon of three quarks with no orbital excitation has $P = +1$. Particles are labelled by $J^P$: the pion, with spin 0 and odd parity, is a **pseudoscalar** ($0^-$); the $\rho$ is a **vector** ($1^-$); the nucleon is $\tfrac12^+$.

## Derivation: the parity of the pion

The pion's parity was found in 1954 by Chinowsky and Steinberger from the capture of a negative pion by a deuteron, $\pi^- d\to n\,n$. The argument uses only conservation laws.

**Initial state.** A slow $\pi^-$ stopped in deuterium is caught in an atomic orbit around the deuteron and falls to the lowest state, an $s$ orbit with $L = 0$, before it is absorbed. The deuteron has spin 1 and positive parity, the pion has spin 0. So the initial state has total angular momentum $J = 1$ and parity

$$
P_i = \eta_\pi\,\eta_d\,(-1)^0 = \eta_\pi .
$$

**Final state.** Two neutrons are identical fermions, so their state must change sign when they are exchanged. Exchanging them multiplies the spatial part by $(-1)^L$ and the spin part by $(-1)^{S+1}$ (the triplet $S = 1$ is symmetric, the singlet $S = 0$ antisymmetric). The total sign is $(-1)^{L+S+1}$, and it must be $-1$, so $L+S$ must be even. Angular momentum conservation demands $J = 1$.

**Enumeration.** The two-neutron states with $J = 1$ are $^3S_1$, $^1P_1$, $^3P_1$ and $^3D_1$. Their values of $L+S$ are $1$, $1$, $2$ and $3$. Only $^3P_1$ has $L + S$ even, so it is the only possible final state. Its parity is $\eta_n^2(-1)^1 = -1$.

**Conclusion.** Parity is conserved by the strong interaction, so $\eta_\pi = -1$. Because the pion has spin 0, it is a pseudoscalar.

![Grid of two-neutron states, with orbital angular momentum L from 0 to 3 across and total spin S equal to 0 or 1 down. Solid green frames mark states antisymmetric under exchange of the neutrons, dashed frames symmetric ones, and blue dots the states that contain total angular momentum 1. The only state with both properties, 3P1, is framed in red.](../../../figures/particle-physics/symmetries/pion-parity-nn-states.svg)

The figure runs the enumeration for $L$ up to 3: the frames encode the Pauli principle, the dots encode angular momentum conservation, and their only overlap is the $P$ wave.

## Worked example: which decays parity allows

A short calculation, done in Python, applies the rule $P = \eta_1\eta_2(-1)^L$ to decays into two pions, $X\to\pi\pi$. Both pions have spin 0, so the orbital angular momentum must equal the spin of the parent, $L = J$, and the final parity is $(-1)(-1)(-1)^J = (-1)^J$. A parent can decay to two pions through the strong or electromagnetic interaction only if its parity is $(-1)^J$: the allowed combinations are $0^+$, $1^-$, $2^+$, $3^-$, and so on.

- The $\rho^0$ is $1^-$; the rule gives $(-1)^1 = -1$, so $\rho^0\to\pi^+\pi^-$ is allowed. It is the dominant decay of the $\rho$.
- The $\eta$ meson is $0^-$; the rule needs $+1$ for $J = 0$, so $\eta\to\pi^+\pi^-$ is forbidden by parity. The $\eta$ instead decays to three pions or to photons.
- For three pions with zero total angular momentum, let $\ell$ be the orbital angular momentum of one pair and $\ell'$ that of the third pion about the pair. Total $J = 0$ needs $\ell' = \ell$, so the orbital factors give $(-1)^{2\ell} = +1$ and the parity is the intrinsic $(-1)^3 = -1$: three pions with $J = 0$ always form a $0^-$ state.

This last pair of results is the **$\tau$–$\theta$ puzzle** of the 1950s. Two kaons, called $\tau$ and $\theta$, seemed identical in mass and lifetime, but one decayed into three pions, which pointed to odd parity, and the other into two pions, which requires even parity for spin 0. In 1956 Lee and Yang noticed that parity conservation had never been tested in weak interactions, and suggested that the two were one particle decaying by a parity-violating force. Later that year Wu and collaborators found that electrons from the beta decay of polarized cobalt-60 come out preferentially opposite to the nuclear spin. A mirror reverses the momentum of an electron but not the spin of a nucleus, so the inverted process would favour the other direction: parity is violated.

## Checks

- **Photon emission in atoms.** An electric dipole photon carries one unit of angular momentum and odd parity. In the hydrogen transition $2p\to1s$ the initial parity is $(-1)^1 = -1$ and the final one is $(-1)^0$ for the atom times $-1$ for the photon, again $-1$: parity is conserved, as the dipole selection rule $\Delta\ell = \pm1$ requires.
- **Conventions drop out.** In $\pi^- d\to nn$ the nucleon parity appears as $\eta_p\eta_n$ in the deuteron and $\eta_n^2$ in the final state. Taking $\eta_p = \eta_n = -1$ instead changes neither side, so the result for the pion does not depend on that choice.
- **Spin-statistics.** Replacing the neutrons by two identical bosons of spin 0 would allow only even $L$ and could not produce $J = 1$ at all; the argument really uses the fermion nature of the neutron.

## Common mistakes

- **Forgetting the orbital factor.** Total parity is $\eta_1\eta_2(-1)^L$, not just the product of the intrinsic parities.
- **Giving antiparticles the same parity in every case.** That holds for bosons; for fermions the antiparticle has opposite parity, which is why mesons with $L = 0$ are odd.
- **Treating every intrinsic parity as measurable.** The parity of a single proton, or of a single electron, is a convention. Only parities of neutral, self-conjugate combinations, or relative parities in allowed reactions, are physical.
- **Thinking spin flips under parity.** Spin, like orbital angular momentum, is an axial vector and is unchanged.
- **Assuming parity is exact.** The weak interaction violates it, so intrinsic parities are assigned through strong and electromagnetic processes, and weak decays such as $K\to\pi\pi$ need not respect them.
- **Assuming $P^2 = 1$ always.** With Majorana neutrinos the phases can only be fixed so that $P^4 = 1$, and intrinsic parities $\pm i$ appear; for the Standard Model with ordinary charges, $\pm1$ is enough.

## Connections

Parity sits beside *charge conjugation*, which swaps particles and antiparticles, and time reversal. The *CPT theorem* states that the combination of all three is an exact symmetry of any local relativistic quantum field theory, and builds on the parities defined here. In the weak interaction, the *V-A structure* turns parity violation into a precise statement: only left-handed fermions couple to the $W$. The combination of charge conjugation and parity survives much better, and its small breakdown is the subject of *CP violation*. The mathematics of the orbital factor is the parity of [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md), and the symmetric and antisymmetric two-particle states come from coupling spins with [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md).
