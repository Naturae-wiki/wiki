---
id: particle-physics/electromagnetic-and-strong-interactions/phenomenological-qed
title: Phenomenological QED
summary: Electromagnetic scattering and annihilation processes such as Bhabha and Compton scattering, at tree level.
prerequisites: [particle-physics/overview/cross-sections, particle-physics/overview/relativistic-kinematics]
tags: [particle-physics, quantum-electrodynamics, bhabha-scattering, compton-scattering, cross-section]
aliases: [QED fenomenologica, processi elettromagnetici elementari]
references:
  - title: Bhabha scattering
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bhabha_scattering
    license: CC-BY-SA-4.0
    note: Checked the two diagrams and their relative sign, the neglect of the electron mass and of Z exchange, the 1936 date, and the use as a luminosity monitor.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quantum electrodynamics (QED) is the theory of electrons, muons and other charged particles interacting with light. Its predictions for simple collisions are short formulas that agree with experiment over an enormous range of energies, and experimenters use them every day: to measure the luminosity of a collider, to calibrate detectors, to know how gamma rays cross matter. This page collects the basic processes at **tree level**, the lowest order of approximation, and shows how much of their behaviour follows from a few general principles without the full machinery of quantum field theory.

## The idea in words

In QED every electromagnetic process is built from one elementary event: a charged particle emits or absorbs a photon. Each such event, or **vertex**, contributes a factor of the charge $e$ to the quantum amplitude. A collision of two charged particles needs at least two vertices, one where the photon is emitted and one where it is absorbed. The amplitude is then proportional to $e^2$ and the probability to $e^4$, that is to $\alpha^2$, where

$$
\alpha=\frac{e^2}{4\pi}\approx\frac1{137.036}
$$

is the fine-structure constant. More complicated histories with extra photons cost extra powers of $\alpha$. Because $\alpha$ is small, the simplest histories already give a good answer. "Tree level" means keeping only them. The drawings of these histories are *Feynman diagrams*, whose lines have no closed loops at this order.

The exchanged photon is **virtual**: its four-momentum $q$ does not satisfy $q^2=0$. The amplitude contains a factor $1/q^2$ for it. Much of what follows is the story of that factor.

## Precise statement

We use $\hbar=c=1$ and $p\cdot q=E_pE_q-\vec p\cdot\vec q$. For $1+2\to3+4$ define the invariants $s=(p_1+p_2)^2$, $t=(p_1-p_3)^2$ and $u=(p_1-p_4)^2$, the *Mandelstam variables*. In the centre-of-mass frame $\sqrt s$ is the total energy. If the masses are negligible and $\theta$ is the angle between particles 1 and 3,

$$
t=-\frac s2(1-\cos\theta),\qquad u=-\frac s2(1+\cos\theta).
$$

For unpolarized beams and massless particles the [cross sections](../overview/cross-sections.md) per unit solid angle at tree level all have the form $\dfrac{\dd\sigma}{\dd\Omega}=\dfrac{\alpha^2}{2s}\,F$, with

| Process | $F$ |
|---|---|
| $e^+e^-\to\mu^+\mu^-$ | $\dfrac{t^2+u^2}{s^2}$ |
| $e^-\mu^-\to e^-\mu^-$ | $\dfrac{s^2+u^2}{t^2}$ |
| $e^+e^-\to e^+e^-$ (Bhabha) | $\dfrac{s^2+u^2}{t^2}+\dfrac{2u^2}{st}+\dfrac{t^2+u^2}{s^2}$ |
| $e^+e^-\to\gamma\gamma$ | $\dfrac ut+\dfrac tu$ |

Particle 1 is the incoming electron. Particle 3 is the $\mu^-$ in the first row, the outgoing electron in the second and third, and one of the photons in the last. For scattering of a photon of energy $\omega$ on an electron of mass $m$ at rest, **Compton scattering**, the mass cannot be neglected, and the result is the **Klein-Nishina formula**

$$
\frac{\dd\sigma}{\dd\Omega}=\frac{\alpha^2}{2m^2}\left(\frac{\omega'}{\omega}\right)^2\left[\frac{\omega'}{\omega}+\frac{\omega}{\omega'}-\sin^2\theta\right],
$$

where $\omega'$ is the energy of the photon scattered at angle $\theta$.

## Muon pairs from helicity

The first row can be obtained with little effort. Write the cross section in terms of a dimensionless amplitude $\mathcal M$.

**Flux and phase space.** With each state normalized to $2E$ particles per unit volume, the rate is divided by $2E_1\,2E_2\,|\vec v_1-\vec v_2|$. For massless beams of energy $\sqrt s/2$ meeting head-on this is $s\times2=2s$. The sum over final states of two massless particles is $\dd\Omega/(32\pi^2)$. Hence

$$
\frac{\dd\sigma}{\dd\Omega}=\frac{\overline{|\mathcal M|^2}}{64\pi^2s},
$$

where the bar means average over initial and sum over final spins.

**Spin.** For massless particles the helicity, the spin component along the direction of motion, is $\pm\tfrac12$ and is conserved at a photon vertex. In an annihilation this forces electron and positron to have opposite helicities. Their spins then point the same way along the beam, and the total spin component on the beam axis is $\pm1$. The muons have total spin component $\pm1$ along *their* axis. The amplitude for a state of angular momentum 1 with component $+1$ along one axis to have component $\pm1$ along another axis, at angle $\theta$, is $\tfrac12(1\pm\cos\theta)$.

**Strength.** The vertices and the factor $1/q^2=1/s$ of the photon combine with the wave-function factors, which are proportional to $s$, to give $|\mathcal M|=e^2(1\pm\cos\theta)$. We take this normalization from the full calculation. Two of the four combinations have the plus sign and two the minus sign. Dividing by the 4 initial spin states,

$$
\overline{|\mathcal M|^2}=\frac{e^4}{4}\left[2(1+\cos\theta)^2+2(1-\cos\theta)^2\right]=e^4(1+\cos^2\theta).
$$

With $e^4=16\pi^2\alpha^2$ this gives

$$
\frac{\dd\sigma}{\dd\Omega}=\frac{\alpha^2}{4s}(1+\cos^2\theta),\qquad\sigma=\frac{\alpha^2}{4s}\cdot2\pi\cdot\frac83=\frac{4\pi\alpha^2}{3s}.
$$

Since $t^2+u^2=\tfrac12s^2(1+\cos^2\theta)$, this is the first row of the table.

## Crossing, Bhabha scattering and Compton scattering

**Crossing.** An outgoing particle and an incoming antiparticle of opposite four-momentum enter the amplitude in the same way. Turning the annihilation $e^+e^-\to\mu^+\mu^-$ on its side gives $e^-\mu^-\to e^-\mu^-$, and in the formula it exchanges $s$ and $t$ in $\overline{|\mathcal M|^2}$. That is the second row. The photon now carries $q^2=t$, which vanishes at $\theta=0$, so the cross section has a tall forward peak.

**Bhabha scattering.** For $e^+e^-\to e^+e^-$ both histories lead to the same final state: exchange of a photon between the electron and the positron, and annihilation followed by pair creation. The amplitudes are added before squaring. The third row therefore contains the two previous results plus an interference term $2u^2/(st)$, which is negative because $t<0$. Substituting the angle, the sum becomes a square:

$$
\frac{\dd\sigma}{\dd\Omega}=\frac{\alpha^2}{4s}\left(\frac{3+\cos^2\theta}{1-\cos\theta}\right)^2 .
$$

Homi J. Bhabha derived the cross section in 1936. Its large and precisely calculable rate at small angles makes it the standard way to measure the luminosity of electron-positron colliders.

**Compton kinematics.** Let $p$ be the electron at rest and $k,k'$ the photon four-momenta. Conservation gives $p'=p+k-k'$. Squaring, with $p^2=p'^2=m^2$ and $k^2=k'^2=0$, leaves $p\cdot k-p\cdot k'=k\cdot k'$, that is $m(\omega-\omega')=\omega\omega'(1-\cos\theta)$, so

$$
\omega'=\frac{\omega}{1+(\omega/m)(1-\cos\theta)} .
$$

Except at $\theta=0$, the scattered photon has less energy. The dynamics comes from two diagrams, in which the electron absorbs the first photon before or after emitting the second.

![Left: angular distributions of three QED processes, in units of α²/s; Bhabha and electron-muon scattering rise steeply in the forward direction, muon-pair production varies only by a factor of two. Right: Klein-Nishina cross section against photon angle for three energies; as the energy grows, backward scattering is suppressed](../../../figures/particle-physics/electromagnetic-and-strong-interactions/qed-angular-distributions.svg)

## Worked examples

**A collider at $\sqrt s=10\unit{GeV}$.** With $(\hbar c)^2=3.894\times10^5\unit{nb\,GeV^2}$, the total muon-pair cross section is $4\pi\alpha^2(\hbar c)^2/(3\times100\unit{GeV^2})=0.869\unit{nb}$. At $90°$ the muon-pair cross section is $0.0518\unit{nb/sr}$. There $t=u=-s/2$, so the Bhabha factor is $F=5-1+\tfrac12=4.5$ against $\tfrac12$ for muons, and Bhabha events are 9 times more frequent, $0.467\unit{nb/sr}$. At $10°$ the Bhabha value is $3.54\times10^3\unit{nb/sr}$, more than thirty thousand times that for muon pairs at the same angle.

**A gamma ray from caesium-137.** For $\omega=0.662\unit{MeV}$, $\omega/m=1.295$. A photon scattered through $90°$ keeps $0.662/2.295=0.288\unit{MeV}$, and one scattered straight back keeps $0.184\unit{MeV}$. Integrating the Klein-Nishina formula over all angles gives $0.256\unit{b}$ per electron, $39\%$ of the low-energy value found below. This process dominates the [attenuation of photons](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md) of this energy in light materials.

## Checks

- **Dimensions.** Every $F$ is dimensionless and $\alpha^2/s$ is an inverse energy squared, an area in natural units. For Compton scattering the area is set by $r_e=\alpha/m=2.818\unit{fm}$, the classical electron radius.
- **Low photon energy.** For $\omega\ll m$, $\omega'=\omega$ and the bracket becomes $1+\cos^2\theta$. Integration gives the classical Thomson cross section $\sigma_T=\tfrac{8\pi}{3}r_e^2=0.665\unit{b}$.
- **Small angles.** For $\theta\to0$, $u\to-s$ and $t\to-s\theta^2/4$, so the second row gives $16\alpha^2/(s\theta^4)$. With beam energy $E=\sqrt s/2$ this is $4\alpha^2/(E^2\theta^4)$, the $1/\theta^4$ law of [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md).

## Common mistakes and limits

- **Adding cross sections instead of amplitudes.** Leaving out the interference term changes the Bhabha rate at $90°$ from $4.5$ to $5.5$ in the units above.
- **Quoting a total Bhabha cross section.** The integral diverges at $\theta\to0$. Only the cross section outside a minimum angle has a meaning.
- **Using massless formulas everywhere.** They require $s\gg m^2$ for all particles involved, and fail near the threshold for muon pairs, $\sqrt s=2m_\mu=0.211\unit{GeV}$. In $e^+e^-\to\gamma\gamma$ the electron mass also matters very close to the beam direction.
- **Counting identical photons twice.** For $e^+e^-\to\gamma\gamma$, integrate over one hemisphere only.
- **Trusting tree level beyond its accuracy.** Corrections are of order $\alpha/\pi$, but often multiplied by large logarithms such as $\ln(s/m_e^2)$, so they can reach several percent. They include radiation of real photons.
- **Forgetting the $Z$.** The weak interaction contributes in the same reactions through $Z$ exchange. Its effect is small at $\sqrt s\ll91\unit{GeV}$ and dominant at the $Z$ peak.

## Connections

The formulas rest on [cross sections](../overview/cross-sections.md) and [relativistic kinematics](../overview/relativistic-kinematics.md). The *Mandelstam variables* page treats crossing in general, and *Compton scattering* gives the historical experiment. Quantum field theory derives the amplitudes from *Feynman rules*. Electron-muon scattering is the model for *deep inelastic scattering*, where the muon is replaced by a constituent of the proton, and the muon-pair cross section is the yardstick for the production of quarks, discussed under *color* and *jets*.
