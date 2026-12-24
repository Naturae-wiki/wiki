---
id: quantum-mechanics/scattering/scattering-resonances
title: Scattering resonances
summary: Sharp peaks in the cross section where the phase shift rises through pi over two, signaling quasi-bound states.
prerequisites:
  - quantum-mechanics/scattering/phase-shifts
tags: [quantum-mechanics, scattering, resonance, breit-wigner, quasi-bound-states]
aliases: [risonanze di scattering, risonanze di diffusione, formula di Breit-Wigner]
references:
  - title: Resonance (particle physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Resonance_(particle_physics)
    license: CC-BY-SA-4.0
    note: Checked the description of a resonance as a peak in the cross section and the inverse relation between width and lifetime.
  - title: Delta baryon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Delta_baryon
    license: CC-BY-SA-4.0
    note: Checked the mass 1232 MeV, the spin 3/2, the lifetime 5.63e-24 s and the decay of the doubly charged state into a proton and a positive pion.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The cross section of a target often changes slowly with energy, and then, within a narrow interval, shoots up to a peak and falls again. Such a peak is a resonance. It reveals that the projectile and the target can form a state that is almost bound: the particle is held for a time much longer than a simple crossing would take, and then escapes. The position of the peak gives the energy of this state, and the width of the peak gives its lifetime.

## The idea in words

Imagine a region surrounded by a barrier that is nearly impenetrable. If the barrier were perfect, a particle inside would have discrete energy levels, as in a box. A real barrier leaks. Each level survives as a state that lasts for a finite time, called a **quasi-bound state**.

Now send a particle from outside. At most energies the barrier reflects it, and the wave inside is tiny. If the energy is close to one of the levels, the little that leaks in is reflected back and forth in step with itself and adds up. The wave inside grows large. This is the same mechanism by which a weak periodic push builds up a large [oscillation at resonance](../../mechanics/oscillations/resonance.md). In both cases weak losses mean a high and narrow peak.

The barrier may be a repulsive part of the potential. Often it is the centrifugal term $\hbar^2\ell(\ell+1)/2\mu r^2$, which exists for every $\ell\ge1$ and can enclose an attractive well.

## Precise statement

A particle of mass $\mu$, energy $E$ and wave number $k=\sqrt{2\mu E}/\hbar$ is scattered by a central potential. Its [phase shift](phase-shifts.md) for angular momentum $\ell$ is $\delta_\ell(E)$. Near an isolated, narrow resonance

$$
\delta_\ell(E)=\delta_\text{bg}+\delta_\text{res}(E),\qquad \tan\delta_\text{res}=\frac{\Gamma/2}{E_r-E}
$$

- $E_r$ is the **resonance energy**.
- $\Gamma>0$ is the **width**, also an energy.
- $\delta_\text{bg}$ is the **background**, the slowly varying phase that would be there without the quasi-bound state.

As $E$ goes from well below $E_r$ to well above it, $\delta_\text{res}$ rises from $0$ to $\pi$ and passes $\pi/2$ at $E_r$. When the background is negligible (modulo $\pi$), the cross section of the wave $\ell$ is the **Breit-Wigner formula**

$$
\sigma_\ell(E)=\frac{4\pi(2\ell+1)}{k^2}\,\frac{\Gamma^2/4}{(E-E_r)^2+\Gamma^2/4}
$$

At $E=E_r$ it reaches the largest value that conservation of probability allows. At $E=E_r\pm\Gamma/2$ it has fallen to one half, apart from the slow change of $k$, so $\Gamma$ is the full width at half maximum. The lifetime of the quasi-bound state is $\tau=\hbar/\Gamma$.

## Derivation

**The shape of the peak.** Take $\delta_\text{bg}=0$ and let $\delta_\ell$ increase through $\pi/2$ at $E_r$. There $\cot\delta_\ell=0$, and its slope is negative. Define $\Gamma$ by calling this slope $-2/\Gamma$. For $E$ close to $E_r$ a straight line is a good approximation:

$$
\cot\delta_\ell\approx-\frac{2}{\Gamma}(E-E_r)
$$

This is the statement above for $\tan\delta_\text{res}$. Then $\sin^2\delta_\ell=1/(1+\cot^2\delta_\ell)$ gives the Breit-Wigner factor. The factor $S_\ell=e^{2\mathrm i\delta_\ell}=(\cot\delta_\ell+\mathrm i)/(\cot\delta_\ell-\mathrm i)$ becomes

$$
S_\ell=\frac{E-E_r-\mathrm i\Gamma/2}{E-E_r+\mathrm i\Gamma/2}
$$

A background multiplies this by $e^{2\mathrm i\delta_\text{bg}}$, because phases add.

**The lifetime.** The function $S_\ell$ is infinite at the complex energy $E=E_r-\mathrm i\Gamma/2$. Recall that $S_\ell$ is the ratio of the outgoing to the incoming wave. An infinite ratio means a solution with an outgoing wave and no incoming one: a state that only decays. Its time factor is $e^{-\mathrm iEt/\hbar}=e^{-\mathrm iE_rt/\hbar}\,e^{-\Gamma t/2\hbar}$. The probability of still finding the particle inside is the squared modulus, $e^{-\Gamma t/\hbar}$. This is an exponential [decay law](../../nuclear-physics/decays/radioactive-decay-law.md) with mean life $\tau=\hbar/\Gamma$.

**The delay.** Build a wave packet from energies near $E$. Its outgoing part is a sum of terms with phase $kr+2\delta_\ell(E)-Et/\hbar$. The packet is found where this phase is stationary with respect to $E$. Since $\dd k/\dd E=1/\hbar v$, with $v$ the speed, this means

$$
t=\frac rv+2\hbar\,\frac{\dd\delta_\ell}{\dd E}
$$

The second term is the **time delay** caused by the potential. From the formula for $\delta_\text{res}$ it equals $4\hbar/\Gamma=4\tau$ at the centre of the resonance. A steep rise of the phase shift is the signature of a particle that stays.

## Worked example: a shell that leaks

A neutron hits a fixed target surrounded by a thin repulsive shell, $V(r)=\lambda\,\delta(r-R)$, with $R=5.00\unit{fm}$ and $\lambda=82.9\unit{MeV\,fm}$. With $\hbar^2/2\mu=20.72\unit{MeV\,fm^2}$ the dimensionless strength is $g=2\mu\lambda R/\hbar^2=20$. Consider $\ell=0$.

**Phase shift.** Inside, $u=\sin kr$; outside, $u\propto\sin(kr+\delta_0)$. The delta makes the slope of $u$ jump by $(g/R)\,u(R)$, so

$$
k\cot(kR+\delta_0)=k\cot kR+\frac gR
$$

For $g\to\infty$ the shell becomes a hard sphere with $\delta_0=-kR$, and the inside has the levels of a box, $kR=n\pi$. The first is at $8.18\unit{MeV}$.

**Position and width.** A purely outgoing solution has $u\propto e^{\mathrm ikr}$ outside, which requires $k\cot kR+g/R=\mathrm ik$. The first root, found numerically, is $kR=2.996-0.0205\,\mathrm i$. Therefore

$$
E=\frac{\hbar^2k^2}{2\mu}=(7.438-0.102\,\mathrm i)\unit{MeV}
$$

that is $E_r=7.438\unit{MeV}$ and $\Gamma=0.204\unit{MeV}$. The lifetime is $\tau=\hbar/\Gamma=3.23\times10^{-21}\unit{s}$. A free neutron with this energy crosses the diameter of the shell in $2R/v=2.7\times10^{-22}\unit{s}$, twelve times less.

**The curve.** The figure shows the exact result. The peak is at $7.41\unit{MeV}$, where $\delta_0=-90°$ and $\sigma_0=4\pi/k^2=0.351\unit{b}$. It lies slightly below $E_r$ and is not symmetric, because the background is not zero. At $E_r$ the background is $15.7°$ modulo $180°$: about $8.4°$ come from the hard-sphere value $-kR$, and the rest from the other, more distant resonances. Above the peak, background and resonance cancel, and the cross section falls to zero at $8.18\unit{MeV}$. This is the box level $kR=\pi$, where the wave has a node on the shell and does not feel it.

![Left: phase shift of the leaking shell; it falls like that of a hard sphere, then rises steeply near 7.4 MeV and less steeply near 29.5 MeV. Right: the exact cross section near the first resonance touches the limit 4π/k²; the Breit-Wigner form with a constant background phase follows it closely near the peak](../../../figures/quantum-mechanics/scattering/shell-resonances.svg)

## Checks

**Counting attempts.** Treat the trapped neutron as a ball that hits the shell once every $2R/v$. For a delta barrier the transmission probability is $1/(1+(g/2kR)^2)=0.082$. The expected lifetime is $2.65\times10^{-22}\unit{s}/0.082=3.2\times10^{-21}\unit{s}$, in agreement with $\hbar/\Gamma$.

**Higher levels.** The second resonance has $E_r=29.9\unit{MeV}$ and $\Gamma=1.48\unit{MeV}$. A faster neutron leaks out more easily, so the width grows and the peak is less distinct.

**Limit $g\to\infty$.** The transmission vanishes like $1/g^2$, so $\Gamma\to0$ and the quasi-bound state becomes a true bound state of the box.

**Dimensions.** $\hbar\,\dd\delta/\dd E$ is $\mathrm{J\,s/J=s}$, a time.

## An example from particle physics

When positive pions hit protons, the cross section has a large peak at a total centre-of-mass energy of about $1232\unit{MeV}$. It is a resonance with $\ell=1$, the $\Delta^{++}$, with total angular momentum $J=3/2$. Its lifetime, $5.63\times10^{-24}\unit{s}$, corresponds to $\Gamma=117\unit{MeV}$. For particles with spins $s_1$ and $s_2$ the factor $2\ell+1$ is replaced by $(2J+1)/(2s_1+1)(2s_2+1)$, here $4/2=2$. Relativistic kinematics gives $k=1.15\unit{fm^{-1}}$ at the peak, so the largest cross section is $8\pi/k^2=19\unit{fm^2}=190\unit{mb}$. A lifetime this short cannot be timed; it is known only from the width.

## Common mistakes

- **Calling every $\delta_\ell=90°$ a resonance.** In the figure $\delta_0$ also crosses $-90°$ at $2.3$ and $20.5\unit{MeV}$, going *down*. The cross section is maximal there for its $k$, but nothing is trapped. A resonance needs a rapid rise.
- **Expecting always a peak.** If $\delta_\text{bg}=90°$, the resonance adds up to $180°$ at its centre, and $\sigma_\ell$ has a dip that reaches zero.
- **Confusing $\Gamma$ and $\Gamma/2$.** The amplitude decays with $\Gamma/2\hbar$, the probability with $\Gamma/\hbar$.
- **Treating the quasi-bound state as a stationary state.** A complex energy cannot be an eigenvalue of the Hamiltonian on normalizable states. Here the outgoing wave grows with $r$, so it is not normalizable.

## Limits and connections

The formula assumes one narrow level, with $\Gamma\ll E_r$, far from other levels and from the threshold $E=0$. A very broad resonance has no clear peak, and its energy and width then depend on the definition used. If the state can decay in several ways, each way has its own partial width, and $\Gamma$ is their sum.

The escape from a quasi-bound state is tunnelling when the barrier is higher than the energy. The complex energies found here are poles of the *Scattering matrix*.
