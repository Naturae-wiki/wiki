---
id: particle-physics/symmetries/cpt-theorem
title: CPT theorem
summary: Any Lorentz-invariant local quantum field theory is symmetric under the combination of C, P and T.
prerequisites: [particle-physics/symmetries/charge-conjugation, particle-physics/symmetries/intrinsic-parity, quantum-mechanics/symmetries/time-reversal]
tags: [particle-physics, cpt, discrete-symmetries, antimatter, quantum-field-theory]
aliases: [teorema CPT, simmetria CPT, invarianza CPT]
references:
  - title: A 16 Parts per Trillion Comparison of the Antiproton-to-Proton q/m Ratios
    author: BASE collaboration
    url: https://arxiv.org/abs/2311.16006
    license: CC-BY-4.0
    note: Checked the charge-to-mass result and its uncertainty of 16 parts per trillion, the 1.5 ppb comparison of magnetic moments, the field of 1.945 T and the frequency of 29.6 MHz.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Three operations turn a physical process into a different one. [Charge conjugation](charge-conjugation.md) $C$ replaces particles by antiparticles, [parity](intrinsic-parity.md) $P$ reverses positions, and [time reversal](../../quantum-mechanics/symmetries/time-reversal.md) $T$ reverses motion. The weak interaction respects none of them: it violates $C$ and $P$ as strongly as possible, and $T$ slightly. Yet no experiment has established a violation of the three applied together. The **CPT theorem** explains why. In any quantum field theory that is local and obeys special relativity, the combined operation is a symmetry, whether or not the separate ones are. It follows that a particle and its antiparticle have exactly the same mass and the same lifetime.

## The idea in words

Draw a process in space and time. Parity turns every position $\vec r$ into $-\vec r$, and time reversal turns every time $t$ into $-t$. Together they send each event to the opposite point through the origin. The left panel of the figure does this to a pion decay. Read upwards, in the direction of time, the image shows two particles that meet and form a pion.

In a plane, inversion through the origin is not a reflection at all. It is a rotation by $180°$. In a space of four dimensions the same is true: reversing all four axes is a succession of two rotations, whereas reversing one axis or three is a mirror reflection, which no rotation can produce. Relativity treats time almost as a fourth direction of space. A theory that is symmetric under the "rotations" of space-time is therefore, once the word "almost" is dealt with, also symmetric under the complete inversion.

Why does $C$ come in? A quantum field that removes a particle, with time dependence $\mathrm e^{-\mathrm iEt/\hbar}$, also creates the antiparticle, with time dependence $\mathrm e^{+\mathrm iEt/\hbar}$. Reversing the sign of $t$ in the field interchanges the two roles. In a relativistic theory the inversion of space-time carries the exchange of matter and antimatter with it.

![Left: a pion decay in space and time and its CPT image, obtained by reflecting every event through the origin and replacing each particle by its antiparticle; the arrows follow increasing time. Right: relative precision of three comparisons between particles and antiparticles, from 1.5 in a billion for magnetic moments to about one in 10¹⁸ for neutral kaon masses](../../../figures/particle-physics/symmetries/cpt-inversion-and-tests.svg)

## Precise statement

We use $\hbar=c=1$ and write $x=(t,\vec r)$ for an event. Assume that

1. the theory is invariant under rotations and boosts, the continuous transformations of the [Lorentz group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md);
2. it is **local**: the energy density at a point is built from fields and a finite number of their derivatives at that point, and fields obey the usual relation between spin and statistics;
3. the Hamiltonian $H$ is Hermitian and there is a state of lowest energy.

Then there is an antiunitary operator $\Theta$, the product of $C$, $P$ and $T$, that commutes with $H$. On a one-particle state with momentum $\vec p$ and spin component $s$ along a fixed axis it acts, up to a phase, as

$$
\Theta\,|a;\vec p,s\rangle=|\bar a;\vec p,-s\rangle ,
$$

where $\bar a$ is the antiparticle. Momentum is reversed twice, by $P$ and by $T$, and spin once, by $T$. In this page $\Theta$ always means the combined operator, while on the page about time reversal it means $T$ alone.

## Why inversion can be reached continuously

A boost along $z$ with rapidity $\eta$, where $\tanh\eta$ is the velocity, multiplies the combinations $t\pm z$ by $\mathrm e^{\pm\eta}$. Now let $\eta$ be imaginary and increase it from $0$ to $\mathrm i\pi$. The factor becomes $\mathrm e^{\pm\mathrm i\pi}=-1$ for both, so

$$
(t,x,y,z)\to(-t,x,y,-z).
$$

An ordinary rotation by $\pi$ about the $z$ axis changes the signs of $x$ and $y$. The product of the two is the complete inversion. Every matrix along the way has determinant $+1$, as has the inversion, $(-1)^4=1$. Parity alone, $(-1)^3$, and time reversal alone have determinant $-1$ and cannot be reached.

This path runs through complex boosts, which are not physical changes of observer. The hard part of a rigorous proof is to show that vacuum averages of products of fields can be continued along it. Locality and the existence of a lowest energy are what make this possible.

## Derivation for a field theory given by a Lagrangian

The result can be checked directly in the theories used in particle physics. Their Lagrangian density $\mathcal L(x)$, the function from which the field equations follow, is a sum of products of fields. Consider the bosonic building blocks: scalars, four-vectors, and tensors with more indices. The combined operation acts on one with $n$ space-time indices as

$$
\Theta\,O_{\mu_1\dots\mu_n}(x)\,\Theta^{-1}=(-1)^n\,O^\dagger_{\mu_1\dots\mu_n}(-x).
$$

The sign is the tensor rule for reversing all four axes. The following table shows how it arises for bilinear densities of a spin-$\tfrac12$ field; the entries are the signs of the time component and of the space components.

| Density | $C$ | $P$ | $T$ | Product |
|---|---|---|---|---|
| scalar | $+$ | $+$ | $+$ | $+$ |
| pseudoscalar | $+$ | $-$ | $-$ | $+$ |
| vector current | $-,-$ | $+,-$ | $+,-$ | $-,-$ |
| axial current | $+,+$ | $-,+$ | $+,-$ | $-,-$ |
| derivative $\partial_\mu$ | $+,+$ | $+,-$ | $-,+$ | $-,-$ |

The vector current is familiar: its components are the charge density and the electric current. Charge density changes sign under $C$ only, current under all three. The space part of the axial current is a density of spin, unchanged by $C$ and $P$ and reversed by $T$. Under $C$ and under $P$ the vector and axial currents behave differently, but in the last column they agree.

Now use the three assumptions.

- **Lorentz invariance**: every term of $\mathcal L$ has all its indices contracted in pairs, so the total number of indices is even and the signs cancel.
- **Hermiticity**: a term $g\,O$ with complex constant $g$ appears together with $g^*O^\dagger$. Because $\Theta$ is antiunitary, $\Theta\,g\,O(x)\,\Theta^{-1}=g^*O^\dagger(-x)$, so the two terms exchange places.
- **Spin and statistics**: taking the adjoint reverses the order of the factors. Restoring it uses the fact that fields commute, or anticommute for fermions, and the signs in the table already include this.

Hence $\Theta\,\mathcal L(x)\,\Theta^{-1}=\mathcal L(-x)$. Integrating over all $x$, the action is unchanged, and the operation is a symmetry. No property of the separate symmetries was used. A product of a vector and an axial current violates $P$ and $C$, and a complex $g$ can violate $CP$, yet both pass the test.

## Consequences

**Equal masses.** Let $|a\rangle$ be a particle at rest. For an antiunitary operator $\langle\Theta\phi|\Theta\psi\rangle=\langle\phi|\psi\rangle^*$. Since $\Theta$ commutes with $H$,

$$
m_{\bar a}=\langle\Theta a|H|\Theta a\rangle=\langle\Theta a|\Theta Ha\rangle=\langle a|H|a\rangle^*=m_a .
$$

**Opposite charges and magnetic moments.** The charge comes from a density with one index, so it changes sign. The magnetic moment operator belongs to a tensor with two indices, so it does not. Its mean value in $|\bar a,-s\rangle$ equals that in $|a,s\rangle$. Relative to the spin, the magnetic moments are therefore equal in size and opposite.

**Equal lifetimes.** For an unstable particle, $T$ exchanges initial and final states. Summing over all final states removes the difference, and the total decay rates $\Gamma_a$ and $\Gamma_{\bar a}$ are equal. The rate into one particular channel need not be, if the final particles can scatter into another channel.

**$CP$ and $T$ go together.** If $CPT$ is exact, a violation of $CP$ implies a violation of $T$. The small $CP$ violation in decays of neutral kaons, discovered in 1964, is thus also evidence that microscopic physics distinguishes a direction of time.

## Worked example: how good are the tests?

**Protons.** In a magnetic field $B$ a charge circles with frequency $\nu=|q|B/2\pi m$. For a proton in $B=1.945\unit{T}$, $\nu=29.65\unit{MHz}$. The BASE experiment at CERN compared antiprotons with protons, using negative hydrogen ions as stand-ins, and found charge-to-mass ratios of equal size within 16 parts in $10^{12}$. In this field that corresponds to a frequency difference of $29.65\unit{MHz}\times16\times10^{-12}=0.47\unit{mHz}$, less than one extra turn in half an hour.

**Neutral kaons.** The $K^0$ and $\bar K^0$ turn into each other through the weak interaction. A mass difference between them would disturb this oscillation, whose own energy scale is tiny: the two states of definite lifetime differ by only $3.48\times10^{-15}\unit{GeV}$. An analysis of KLOE data published in 2006, which assumed equal decay widths, gave $m_{K^0}-m_{\bar K^0}$ between $-5.3\times10^{-19}$ and $6.3\times10^{-19}\unit{GeV}$ at 95 % confidence. Compared with the mass $0.4976\unit{GeV}$ this is a relative limit of

$$
\frac{6.3\times10^{-19}}{0.4976}=1.3\times10^{-18}.
$$

## Checks: what happens without the assumptions

- **Dimensions.** The operation only changes signs of coordinates and conjugates constants, so $m_a$ and $m_{\bar a}$ are compared in the same units.
- **Breaking Lorentz invariance.** Suppose empty space contained a fixed vector $b^\mu$ coupled to the axial current. The term has one field index instead of an even number, because $b^\mu$ is a constant and does not transform. It is odd under $CPT$. (Other terms that break Lorentz invariance, with a constant tensor of two indices, are even: Lorentz violation permits $CPT$ violation but does not always bring it.) Searches for violation are often expressed as limits on such constants.
- **Non-relativistic limit.** Ordinary quantum mechanics with a fixed number of electrons needs no antiparticles, and the theorem says nothing about it. The exchange of matter and antimatter is forced only by relativity.

## Common mistakes and limits

- **Saying that $CPT$ relates a decay to the decay of the antiparticle.** It relates the decay to the *formation* of the antiparticle. Equality of total rates is a consequence that needs the sum over channels.
- **Thinking that each symmetry must hold.** The theorem constrains only the product. If one factor is broken, the product of the other two must be broken as well.
- **Treating it as a law of logic.** It is proved from assumptions. An observed violation would mean that one of them fails.
- **Concluding that matter and antimatter behave identically.** Masses and lifetimes agree, but $C$ and $CP$ are violated, and partial decay rates can differ.
- **Applying the proof to gravity.** It is formulated in flat space-time. Its extension to quantum gravity is an open question.

## Connections

The page combines [charge conjugation](charge-conjugation.md), [intrinsic parity](intrinsic-parity.md) and [time reversal](../../quantum-mechanics/symmetries/time-reversal.md). The locality used in the proof is closely related to [microcausality](../../quantum-field-theory/canonical-quantization/causality-and-microcausality.md) in quantum field theory. *V-A structure* describes the interaction that breaks $C$ and $P$ separately, and *CP violation* the one that breaks their product. *K and B mesons* explains the oscillations that make the kaon test so precise.
