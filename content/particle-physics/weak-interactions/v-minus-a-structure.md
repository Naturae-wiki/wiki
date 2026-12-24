---
id: particle-physics/weak-interactions/v-minus-a-structure
title: V-A structure
summary: The weak current has vector minus axial-vector form, coupling only to left-handed fermions.
prerequisites: [particle-physics/weak-interactions/fermi-theory, particle-physics/symmetries/intrinsic-parity]
tags: [particle-physics, weak-interaction, parity-violation, chirality, pion-decay]
aliases: [struttura V-A, teoria V-A, corrente V-A]
references:
  - title: Weak interaction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Weak_interaction
    license: CC-BY-SA-4.0
    note: Checked the V-A proposals of 1957-58, the restriction to left-handed particles and right-handed antiparticles, parity violation, and the coupling of the Z to both chiralities.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A positive pion almost always decays into a muon and a neutrino, and only about once in 8000 cases into an electron and a neutrino. This looks absurd, because the electron is much lighter and the decay releases far more energy. The explanation is that the weak interaction distinguishes left from right. The current that takes part in it is the difference between a **vector** current, V, and an **axial-vector** current, A. This combination, called **V minus A**, contains only the left-handed part of each particle. The short formula accounts for the violation of [parity](../symmetries/intrinsic-parity.md), for the strange preference of the pion, and for the fact that neutrinos are observed with one sense of spin only, and antineutrinos with the opposite one. It was proposed by Robert Marshak and George Sudarshan in 1957, and soon afterwards by Richard Feynman and Murray Gell-Mann.

## The idea in words

A particle with spin $\tfrac12$ moving along a line can have its spin along the motion, like a right-handed screw, or against it, like a left-handed one. The sign is called **helicity**, $h=+1$ or $h=-1$. A mirror exchanges the two, because it reverses the motion and not the spin. An interaction that treats left and right equally is symmetric under parity.

The interaction responsible for beta decay is not. In 1956 and 1957 Chien-Shiung Wu and collaborators found that the electrons from polarized cobalt-60 nuclei come out mostly opposite to the nuclear spin. The effect was not small. It is as large as it can be: only left-handed particles and right-handed antiparticles take part.

For a particle with mass, helicity cannot be the exact criterion. An observer who overtakes the particle sees its motion reversed, and hence the opposite helicity. The property that all observers agree on is a closely related one, **chirality**. The two coincide at the speed of light.

## Precise statement

We use $\hbar=c=1$. The field $\psi$ of a spin-$\tfrac12$ particle has four components, and $\gamma^\mu$, $\mu=0,1,2,3$, are the Dirac matrices of [Fermi theory](fermi-theory.md). Different ones anticommute, and $\gamma^0$ squares to 1. Define

$$
\gamma^5=\mathrm i\gamma^0\gamma^1\gamma^2\gamma^3,\qquad(\gamma^5)^2=1,\qquad\gamma^5\gamma^\mu=-\gamma^\mu\gamma^5 .
$$

Since $\gamma^5$ squares to 1 its eigenvalues are $\pm1$. The matrices

$$
P_L=\tfrac12(1-\gamma^5),\qquad P_R=\tfrac12(1+\gamma^5)
$$

are projectors: $P_L^2=P_L$, $P_R^2=P_R$, $P_LP_R=0$ and $P_L+P_R=1$. They split the field into its left-chiral and right-chiral parts, $\psi_L=P_L\psi$ and $\psi_R=P_R\psi$. The charged weak interaction at low energy has the energy density

$$
\mathcal H=\frac{G_F}{\sqrt2}\,J^{\mu\dagger}J_\mu,\qquad J^\mu=\bar\psi_{\nu_e}\gamma^\mu(1-\gamma^5)\psi_e+\bar\psi_{\nu_\mu}\gamma^\mu(1-\gamma^5)\psi_\mu+\dots
$$

The dots stand for the $\tau$ and for the quarks. $G_F=1.16638\times10^{-5}\unit{GeV^{-2}}$ is the Fermi constant, and each current has dimension (energy)$^3$. The term with $\gamma^\mu$ alone is $V^\mu$, and the term with $\gamma^\mu\gamma^5$ is $A^\mu$.

**Only left-handed fields appear.** Because $1-\gamma^5=2P_L=2P_L^2$, and moving $\gamma^\mu$ past $P_L$ turns it into $P_R$,

$$
\bar\psi_1\gamma^\mu(1-\gamma^5)\psi_2=2\,\bar\psi_1P_R\,\gamma^\mu P_L\psi_2=2\,\overline{\psi_{1L}}\,\gamma^\mu\,\psi_{2L} .
$$

In the last step $\bar\psi=\psi^\dagger\gamma^0$ was used: $\overline{P_L\psi}=\psi^\dagger P_L\gamma^0=\bar\psi P_R$. The right-chiral parts have dropped out of both fields.

## Why the combination violates parity

Under parity $\psi(t,\vec r)\to\gamma^0\psi(t,-\vec r)$. Inserting this in the two currents and moving the matrices gives

$$
V^0\to+V^0,\quad\vec V\to-\vec V;\qquad A^0\to-A^0,\quad\vec A\to+\vec A .
$$

$V$ behaves like a velocity and $A$ like an angular momentum. The product of the currents contains $V\cdot V$ and $A\cdot A$, which do not change, and the mixed terms $V\cdot A$, which change sign. A pure V theory, or a pure A theory, would conserve parity. Violation needs both, and it is greatest when they have equal strength.

[Charge conjugation](../symmetries/charge-conjugation.md) reverses $V$ and leaves $A$ alone, apart from exchanging each current with its adjoint. The mixed term is therefore odd under $C$ as well, and even under the product $CP$. The left part of the figure shows this for pion decay.

![Left: the decay of a positive pion and its images under P, C and CP, with thin arrows for momenta and thick arrows for spins; only the original and the CP image occur. Right: intensity of electrons from fully polarized cobalt-60 against the cosine of the angle with the nuclear spin, for the highest electron energy; the dashed line is the parity image and the dotted line an unpolarized source](../../../figures/particle-physics/weak-interactions/pion-decay-images-and-beta-asymmetry.svg)

## Chirality and helicity of a massive particle

How much of the "wrong" helicity does a left-chiral field contain? For a free particle of mass $m$, energy $E$ and momentum $p$, the Dirac equation couples the two parts, each of which has two components:

$$
(E+\vec\sigma\cdot\vec p)\,\psi_L=m\,\psi_R,
$$

where $\vec\sigma$ are the Pauli matrices. In a state of helicity $h$ we can replace $\vec\sigma\cdot\vec p$ by $hp$. Then, using $m^2=(E-hp)(E+hp)$,

$$
\frac{|\psi_L|^2}{|\psi_R|^2}=\frac{m^2}{(E+hp)^2}=\frac{E-hp}{E+hp}\quad\Rightarrow\quad\frac{|\psi_L|^2}{|\psi_L|^2+|\psi_R|^2}=\frac{1-hv}2,
$$

with $v=p/E$ the velocity. The V-A interaction therefore produces a particle with helicity $-1$ with weight $(1+v)/2$, and with helicity $+1$ with weight $(1-v)/2$. The mean helicity of beta electrons is $-v$. For antiparticles the signs are opposite. A massless neutrino has $v=1$ and helicity $-1$ always; an antineutrino has $+1$.

## Worked example 1: the pion prefers the muon

The $\pi^+$ has spin 0. At rest, it emits the neutrino and the charged antilepton $\ell^+$ back to back with equal momenta $p$. The spins must cancel, so both particles have the same helicity. The neutrino imposes $-1$. But the $\ell^+$ is an antiparticle, for which $-1$ is the wrong helicity, with weight $(1-v)/2$. The faster the lepton, the stronger the suppression.

Energy conservation gives $E+p=m_\pi$, because the neutrino energy is $p$. Then $E-p=m_\ell^2/(E+p)=m_\ell^2/m_\pi$ and $p=(m_\pi^2-m_\ell^2)/2m_\pi$. The squared amplitude is proportional to the energies of the two leptons and to the weight,

$$
|\mathcal M|^2\propto p\,E(1-v)=p\,(E-p)=\frac{p\,m_\ell^2}{m_\pi},
$$

and the two-body phase space gives another factor $p$. So $\Gamma\propto m_\ell^2p^2$ and

$$
\frac{\Gamma(\pi\to e\nu)}{\Gamma(\pi\to\mu\nu)}=\frac{m_e^2}{m_\mu^2}\left(\frac{m_\pi^2-m_e^2}{m_\pi^2-m_\mu^2}\right)^2 .
$$

With $m_\pi=139.570$, $m_\mu=105.658$ and $m_e=0.51100\unit{MeV}$:

| | $p$ (MeV) | $v$ | $(1-v)/2$ |
|---|---|---|---|
| $\mu^+$ | $29.79$ | $0.271$ | $0.364$ |
| $e^+$ | $69.78$ | $0.99997$ | $1.34\times10^{-5}$ |

The ratio is $1.283\times10^{-4}$. The PIENU experiment measured $(1.2344\pm0.0030)\times10^{-4}$. The difference of 4 % is accounted for by electromagnetic corrections, which lower the prediction to $1.235\times10^{-4}$, within the experimental uncertainty. Without the helicity factor the electron would be favoured by its larger phase space.

## Worked example 2: electrons from polarized cobalt

The cobalt-60 nucleus has spin 5 and the nickel-60 state it decays to has spin 4. If the cobalt spin points along $+z$, one unit of angular momentum must be taken away. In this decay the two light particles carry no orbital angular momentum to a good approximation, so the electron and the antineutrino both have spin $+\tfrac12$ along $z$.

An electron emitted at angle $\theta$ to the $z$ axis with helicity $-1$ has its spin along the direction opposite to its motion. The probability that this spin is found "up" along $z$ is $(1-\cos\theta)/2$. For helicity $+1$ it is $(1+\cos\theta)/2$. With the weights found above,

$$
W(\theta)\propto\frac{1+v}2\,\frac{1-\cos\theta}2+\frac{1-v}2\,\frac{1+\cos\theta}2=\frac{1-v\cos\theta}2 .
$$

The largest kinetic energy of the electrons is $0.318\unit{MeV}$, which means $v=0.787$. Emission along the spin is then $0.213/1.787=0.12$ times as intense as emission against it. A parity-symmetric law would have no term in $\cos\theta$. In an experiment the nuclei are only partly polarized, and the coefficient $v$ is multiplied by the degree of polarization.

## Hadrons are not exactly V-A

Quarks couple with the pure form, just like leptons. In a proton or a neutron the strong interaction modifies the axial part. The vector part is protected because it belongs to a conserved current, as electric charge does. For neutron decay the current is effectively $\gamma^\mu(1-g_A\gamma^5)$ with $g_A\approx1.275$. This is the origin of the factor $1+3g_A^2$ in the neutron lifetime on the page about [Fermi theory](fermi-theory.md).

## Checks

- **Massless limit.** For $m_e\to0$ the decay $\pi\to e\nu$ is forbidden, as conservation of angular momentum requires when both helicities are fixed.
- **Slow particles.** For $v\to0$ both helicities have weight $\tfrac12$ and the asymmetry vanishes. A particle at rest has no direction of motion to compare with its spin.
- **Dimensions.** Every term in the ratio of rates is a mass to the same power, so the ratio is a pure number. $G_FJJ$ has dimension $-2+6=4$, an energy density.

## Common mistakes and limits

- **Identifying chirality with helicity.** They agree only for $v=1$. Muons from pion decay at rest have the "wrong" helicity in every single event.
- **Saying that the weak force does not act on right-handed electrons at all.** This holds for the exchange of $W$ bosons. The $Z$ boson couples to both chiralities of charged particles, with different strengths.
- **Thinking that V-A means that V and A have different sizes.** For leptons they have equal strength, and the sign fixes left rather than right.
- **Expecting an explanation.** The form is taken from experiment. The *Standard Model* builds it in by assigning left- and right-handed fields to different multiplets; it does not say why nature chose left.
- **Forgetting neutrino masses.** They are not zero, so the opposite helicity has a weight of about $(m_\nu/2E)^2$. For masses below $1\unit{eV}$ and energies of MeV this is less than $10^{-12}$.

## Connections

This page completes the interaction introduced in [Fermi theory](fermi-theory.md) and gives a quantitative form to the violation of [parity](../symmetries/intrinsic-parity.md). The product $CP$ survives here; its small breaking needs several families of quarks and is treated in *CP violation*. *W and Z bosons* shows which particles carry the current, and the *CKM matrix* how the quarks enter it.
