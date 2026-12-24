---
id: quantum-mechanics/approximation-methods/berry-phase
title: Berry phase
summary: Geometric phase acquired by a state transported adiabatically around a closed loop in parameter space.
prerequisites:
  - quantum-mechanics/approximation-methods/adiabatic-approximation
tags: [quantum-mechanics, geometric-phase, adiabatic-theorem, spin]
aliases: [fase di Berry, fase geometrica]
references:
  - title: Geometric phase
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Geometric_phase
    license: CC-BY-SA-4.0
    note: Checked the history (Pancharatnam 1956, Longuet-Higgins 1958, Berry 1984), the curvature-over-surface statement and the optical fibre, molecular and Aharonov-Bohm examples.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Change a quantum system slowly and bring it back exactly to where it started. The Hamiltonian is the same as before, and the system is in the same energy level. Its state, however, may have gained a phase that does not depend on how long the trip took, only on the path that was followed. This is the Berry phase. It is measurable, and it links quantum mechanics to the geometry of curved spaces.

Shivaramakrishnan Pancharatnam found such a phase in optics in 1956, and Christopher Longuet-Higgins and coworkers found one in molecules in 1958. Michael Berry gave the general theory in 1984.

## The idea in words

Stand at the north pole of a globe holding an arrow that points along some meridian. Walk down to the equator, then along it for a quarter of a turn, then back to the pole. All the way, never twist the arrow with respect to the ground. When you return, the arrow has turned by $90^\circ$. Nobody rotated it. The angle comes from the curvature of the surface and equals the solid angle enclosed by the path.

The phase of a quantum state behaves like the direction of the arrow. An energy eigenstate is defined only up to a phase, and the Schrödinger equation gives a rule for carrying that phase from one Hamiltonian to the next without unnecessary twisting. Around a closed loop the carried phase may fail to return to its initial value.

## Precise statement

Let the Hamiltonian $H(\vec R)$ depend on a set of parameters $\vec R=(R_1,R_2,\dots)$, for example the components of a magnetic field. For each $\vec R$ let $|n(\vec R)\rangle$ be a normalized eigenstate with energy $E_n(\vec R)$, not degenerate. The parameters go slowly around a closed loop $C$ in a time $T$. By the [adiabatic approximation](adiabatic-approximation.md) the state returns to itself up to a phase:

$$
|\psi(T)\rangle = e^{\mathrm i\theta_n}\,e^{\mathrm i\gamma_n}\,|\psi(0)\rangle,\qquad \theta_n = -\frac1\hbar\int_0^TE_n\,\dd t
$$

Here $\theta_n$ is the dynamical phase, which grows with $T$, and $\gamma_n$ is the **Berry phase**:

$$
\gamma_n(C) = \oint_C\vec A_n\cdot\dd\vec R,\qquad \vec A_n(\vec R) = \mathrm i\,\langle n(\vec R)|\nabla_{\vec R}\,n(\vec R)\rangle
$$

The vector $\vec A_n$ is the **Berry connection**. Its units are the inverse of those of $\vec R$, so $\gamma_n$ is a pure number, in radians. In the formula $|n(\vec R)\rangle$ must be chosen smooth and single-valued along the loop.

## Derivation

**The phase.** Insert $|\psi(t)\rangle = e^{\mathrm i\theta_n(t)}e^{\mathrm i\gamma_n(t)}|n(\vec R(t))\rangle$ in the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) and apply $\langle n|$. The dynamical phase cancels the energy term, and there remains $\dot\gamma_n = \mathrm i\langle n|\dot n\rangle$. The state depends on time only through $\vec R$, so $|\dot n\rangle = |\nabla_{\vec R}n\rangle\cdot\dot{\vec R}$, and

$$
\gamma_n = \int_0^T\mathrm i\,\langle n|\nabla_{\vec R}n\rangle\cdot\dot{\vec R}\,\dd t = \oint_C\vec A_n\cdot\dd\vec R
$$

Time has dropped out: going twice as slowly along the same loop gives the same result. The phase is real, because differentiating $\langle n|n\rangle=1$ shows that $\langle n|\nabla n\rangle$ is imaginary.

**Freedom of phase.** Replace $|n(\vec R)\rangle$ by $e^{\mathrm i\chi(\vec R)}|n(\vec R)\rangle$, which is an equally good eigenstate. The connection becomes $\vec A_n-\nabla\chi$, so $\vec A_n$ has no direct physical meaning, like the vector potential of electromagnetism. On an open path the phase changes by a difference of $\chi$ at the two ends and can be made zero. Around a loop, $e^{\mathrm i\chi}$ must return to its value, so $\chi$ can change only by a multiple of $2\pi$. Hence $e^{\mathrm i\gamma_n}$ cannot be altered: $\gamma_n$ is defined up to multiples of $2\pi$, and it is observable.

**Curvature.** With three parameters, [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) turns the loop integral into a flux through any surface $S$ bounded by $C$, on which $|n\rangle$ is smooth:

$$
\gamma_n = \int_S\vec F_n\cdot\dd\vec S,\qquad \vec F_n = \nabla\times\vec A_n = -\,\mathrm{Im}\sum_{m\neq n}\frac{\langle n|\nabla H|m\rangle\times\langle m|\nabla H|n\rangle}{(E_m-E_n)^2}
$$

The **Berry curvature** $\vec F_n$ does not depend on the choice of phases. The last form follows by writing $\nabla\times\vec A_n = \mathrm i\,\langle\nabla n|\times|\nabla n\rangle$, inserting $\sum_m|m\rangle\langle m|=\mathbb 1$ and using $\langle m|\nabla n\rangle = \langle m|\nabla H|n\rangle/(E_n-E_m)$, a relation proved in the same way as for time derivatives in the adiabatic approximation. The denominator shows where the curvature is large: near points where another level comes close.

## Worked example: a spin one-half in a turning field

A spin one-half has two states, up and down along $z$. In a field of fixed strength, whose direction has polar angle $\theta$ and azimuth $\phi$, its Hamiltonian is

$$
H = \frac{\hbar\omega_0}{2}\begin{pmatrix}\cos\theta&e^{-\mathrm i\phi}\sin\theta\\ e^{\mathrm i\phi}\sin\theta&-\cos\theta\end{pmatrix}
$$

with $\omega_0>0$ proportional to the field. The state "up along the field" has energy $+\hbar\omega_0/2$:

$$
|+\rangle = \begin{pmatrix}\cos\frac\theta2\\ e^{\mathrm i\phi}\sin\frac\theta2\end{pmatrix}
$$

Let the field go once around a cone, with $\theta$ fixed and $\phi$ from $0$ to $2\pi$. Only $\partial_\phi$ matters. It gives $\langle+|\partial_\phi+\rangle = \mathrm i\sin^2\frac\theta2$, so $A_\phi = -\sin^2\frac\theta2$ and

$$
\gamma_+ = -2\pi\sin^2\frac\theta2 = -\pi(1-\cos\theta) = -\frac\Omega2
$$

where $\Omega=2\pi(1-\cos\theta)$ is the solid angle of the cone. The opposite spin state has $\gamma_-=+\Omega/2$. The result holds for a loop of any shape: in the space of field vectors $\vec B$, the sum formula gives $\vec F_+ = -\vers B/2B^2$, whose flux through a surface is minus half of the solid angle seen from the origin. The curvature is that of a point source at $\vec B=0$, exactly where the two levels meet.

![Left: the direction of the field goes around a cone of half-angle 60 degrees and encloses a cap of solid angle π on the unit sphere. Right: Berry phase of the two spin states against the polar angle; markers from numerically diagonalized Hamiltonians lie on the curves minus and plus half of the solid angle](../../../figures/quantum-mechanics/approximation-methods/berry-phase-solid-angle.svg)

**Numbers.** Take an electron in a field of $1\unit{mT}$, where $\omega_0 = 1.761\times10^8\unit{s^{-1}}$, so the spin precesses at $28.0\unit{MHz}$. The field direction goes around a cone with $\theta=60^\circ$ in $T=10\unit{\mu s}$. Then $\Omega=\pi$ and $\gamma_+=-\pi/2=-1.571$. The dynamical phase is much larger, $\theta_+=-\omega_0T/2=-880.4$, and doubles if the loop takes twice as long.

**How it is seen.** The phase of a single state is unobservable. Prepare instead a superposition of $|+\rangle$ and $|-\rangle$. After the loop their relative phase contains $\gamma_+-\gamma_-=-\Omega=-\pi$, which turns the spin by an extra half turn about the field. The dynamical part can be removed: exchange the two states, then run the loop backwards. The dynamical phases cancel and the geometric ones add, because only the latter change sign with the direction of travel.

## Checks

**Exact solution.** For uniform rotation at $\omega=2\pi/T$ the problem can be solved exactly. In a frame that turns with the field, $H$ is constant, and the spin precesses at $\omega_e = \sqrt{\omega_0^2-2\omega_0\omega\cos\theta+\omega^2}$. A state aligned with the effective field in that frame gains in one turn the total phase $-\omega_eT/2-\pi$, where the $-\pi$ comes from the full rotation of a spin one-half. For $\omega\ll\omega_0$, $\omega_e\approx\omega_0-\omega\cos\theta$, and the phase becomes $-\omega_0T/2+\pi\cos\theta-\pi$. That is $\theta_++\gamma_+$, as found above. With the numbers of the example, the exact phase beyond $\theta_+$ is $-1.575$. The difference of $0.004$ is of order $\omega/\omega_0=1/280$, as expected for an adiabatic result.

**Limits.** For $\theta\to0$ the loop shrinks to a point and $\gamma_+\to0$. For $\theta\to180^\circ$ the loop also shrinks to a point, and $\gamma_+\to-2\pi$, which is the same as zero. For a field turning in a plane, $\theta=90^\circ$, the phase is $-\pi$: the state changes sign.

## Common mistakes and limits

- **Dropping $\gamma_n$ by a choice of phase.** This is allowed on an open path, not on a closed one.
- **Using a state that is not single-valued.** If $|+\rangle$ above is multiplied by $e^{-\mathrm i\phi/2}$, the integral changes by $\pi$, but the state no longer returns to itself after a turn. The mismatch at the ends restores the correct phase.
- **Thinking that it requires a time-dependent energy.** In the example the energies are constant.
- **Forgetting the conditions.** The loop must be slow compared with $\hbar$ divided by the gap, yet short enough for the phase not to be lost to noise. If the level is degenerate, the phase is replaced by a matrix.
- **Expecting a Berry phase only with curvature on the path.** What matters is what the loop encloses. A loop around a degeneracy of a real Hamiltonian gives a sign change even if the curvature vanishes everywhere on it.

## Connections

The derivation completes the [adiabatic approximation](adiabatic-approximation.md), where $\gamma_n$ first appears. The *Aharonov-Bohm effect* can be read as a Berry phase: a charge $q$ carried around a magnetic flux $\Phi$ gains the phase $q\Phi/\hbar$, with the ordinary vector potential in the role of $\vec A_n$. In molecules, the sign change around a point where two electronic levels meet affects the vibrations of the nuclei. In optics, the polarization of light rotates in a coiled fibre by an amount fixed by the solid angle that the direction of the fibre traces. In crystals the parameter is the wave vector of an electron, and the curvature affects how electrons move in applied fields.
