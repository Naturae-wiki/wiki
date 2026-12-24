---
id: particle-physics/neutrinos/neutrino-oscillations
title: Neutrino oscillations
summary: Flavor change of neutrinos in flight due to mixing and mass differences, evidence for nonzero neutrino mass.
prerequisites: [particle-physics/weak-interactions/w-and-z-bosons]
tags: [particle-physics, neutrinos, flavor-physics, quantum-interference, neutrino-mass]
aliases: [oscillazioni di neutrini, oscillazione dei neutrini]
references:
  - title: "NuFit 7.0: global analysis of three-flavor neutrino oscillations"
    author: Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni, Ivan Martinez-Soler, João Paulo Pinheiro, Thomas Schwetz
    url: https://arxiv.org/abs/2612.27390
    license: CC-BY-4.0
    note: "Source of the mixing angles, phase and mass-squared differences (December 2026, normal ordering, fit with ATM-IC23) and of the ordering preference."
  - title: "Neutrino Physics"
    author: P. Hernandez
    url: https://arxiv.org/abs/1708.01046
    license: CC-BY-4.0
    note: "Checked the derivation, coherence condition, matter effect, solar and atmospheric deficits, the 1998, 2001 and 2002 results and the 2015 Nobel Prize."
  - title: "Measurement of Neutrino Oscillation Parameters at JUNO and Indication of the Neutrino Mass Ordering"
    author: JUNO Collaboration
    url: https://arxiv.org/abs/2609.37895
    license: CC-BY-4.0
    note: "Source of the 52.5 km baseline and of the JUNO values of the solar mass-squared difference and mixing angle (2026)."
  - title: "Global fit analysis of neutrino oscillations in the JUNO era"
    author: M. Beccaria, D. V. Forero, P. Martínez-Miravé, C. A. Ternes, M. Tórtola, J. W. F. Valle
    url: https://arxiv.org/abs/2612.18488
    license: CC-BY-4.0
    note: "Source of the T2K distance of 295 km and beam energy of about 0.6 GeV, and second source for the ordering preference (December 2026)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A neutrino that is born together with a muon can be caught, some hundreds of kilometres later, producing a tau or an electron. Nothing has struck it on the way. This change of identity in flight is called **neutrino oscillation**, because the probability of finding each kind rises and falls periodically with distance. It happens only if neutrinos have different masses, so its discovery showed that at least two of the three have a mass that is not zero. The original Standard Model gives them none.

## The idea in words

The weak interaction defines three neutrinos by their partners. The $W$ boson creates $\nu_e$ with a positron, $\nu_\mu$ with an antimuon and $\nu_\tau$ with an antitau. These are the **flavour states**. A particle that travels freely, however, is described by states of definite mass, which we call $\nu_1,\nu_2,\nu_3$. The two sets do not coincide: a $\nu_\mu$ is a definite quantum superposition of the three **mass states**.

Think of two tuning forks of nearly equal pitch, struck together. At first they are in step, then they drift apart, cancel, and come back in step. The mass states behave in the same way. Each is a wave whose phase advances at a rate that depends on its mass. At birth the waves are combined with the proportions and phases that make a pure $\nu_\mu$. Later the relative phases have changed, and the sum is no longer a pure $\nu_\mu$. It contains some $\nu_e$ and $\nu_\tau$, and a detector can find them.

## Precise statement

We use $\hbar=c=1$ in the formulas. Let $|\nu_\alpha\rangle$, $\alpha=e,\mu,\tau$, be the flavour states and $|\nu_i\rangle$, $i=1,2,3$, the mass states, with masses $m_i$. They are related by a unitary matrix $U$ of dimensionless numbers,

$$
|\nu_\alpha\rangle=\sum_iU_{\alpha i}^*\,|\nu_i\rangle .
$$

A neutrino of energy $E\gg m_i$ is created as $\nu_\alpha$ and detected at a distance $L$. The probability that it acts as $\nu_\beta$ is

$$
P(\nu_\alpha\to\nu_\beta)=\left|\sum_iU_{\alpha i}^*U_{\beta i}\,e^{-\mathrm im_i^2L/2E}\right|^2 .
$$

Only differences of the squared masses matter, $\Delta m^2_{ij}=m_i^2-m_j^2$. If two flavours and two masses suffice, $U$ is a rotation by one **mixing angle** $\theta$ and

$$
P(\nu_\alpha\to\nu_\beta)=\sin^22\theta\,\sin^2\frac{\Delta m^2L}{4E}\qquad(\beta\ne\alpha).
$$

The angle sets the size of the oscillation, and $\Delta m^2$ its length.

## Derivation

**The phase of one mass state.** A plane wave with energy $E_i$ and momentum $p_i$ acquires the phase $-(E_it-p_iL)$ after a time $t$ and a distance $L$. The neutrino is very fast, so we set $t=L$. Then

$$
(E_i-p_i)L=\frac{E_i^2-p_i^2}{E_i+p_i}\,L=\frac{m_i^2}{E_i+p_i}\,L\approx\frac{m_i^2L}{2E}.
$$

We did not need to assume that the mass states have equal energies or equal momenta. A tiny difference between $t$ and $L$ would shift all three phases by almost the same amount, and a common phase has no effect.

**The amplitude.** After the flight the state is $\sum_iU_{\alpha i}^*e^{-\mathrm im_i^2L/2E}|\nu_i\rangle$. We project it on $\langle\nu_\beta|=\sum_jU_{\beta j}\langle\nu_j|$ and use $\langle\nu_j|\nu_i\rangle=\delta_{ij}$. The square of the result is the general formula above.

**Two flavours.** Take $|\nu_\alpha\rangle=\cos\theta\,|\nu_1\rangle+\sin\theta\,|\nu_2\rangle$ and $|\nu_\beta\rangle=-\sin\theta\,|\nu_1\rangle+\cos\theta\,|\nu_2\rangle$. With $\varphi=\Delta m^2L/2E$, and dropping a common phase, the amplitude is $\sin\theta\cos\theta\,(e^{-\mathrm i\varphi}-1)$. Since $|e^{-\mathrm i\varphi}-1|^2=4\sin^2(\varphi/2)$,

$$
P=4\sin^2\theta\cos^2\theta\,\sin^2\frac\varphi2=\sin^22\theta\,\sin^2\frac{\Delta m^2L}{4E}.
$$

**Practical units.** Restoring $\hbar$ and $c$, with $\hbar c=1.97327\times10^{-7}\unit{eV\,m}$,

$$
\frac{\Delta m^2L}{4\hbar cE}=1.267\;\frac{\Delta m^2}{\mathrm{eV^2}}\,\frac{L}{\mathrm{km}}\,\frac{\mathrm{GeV}}{E}.
$$

A full cycle corresponds to a change of this phase by $\pi$. The **oscillation length** is therefore $L_\text{osc}=2.480\unit{km}\times(E/\mathrm{GeV})/(\Delta m^2/\mathrm{eV^2})$.

## What has been measured

A global analysis of the data available in December 2026 (NuFIT 7.0) gives, if $\nu_3$ is the heaviest,

$$
\Delta m^2_{21}=(7.45\pm0.07)\times10^{-5}\unit{eV^2},\qquad\Delta m^2_{31}=(2.514\pm0.015)\times10^{-3}\unit{eV^2}.
$$

The second is 34 times the first, so there are two very different oscillation lengths. The three mixing angles are $\theta_{12}=33.5°$, $\theta_{23}=43.9°$ and $\theta_{13}=8.6°$; the *PMNS matrix* explains how they enter $U$. The angle $\theta_{23}$ is the least certain, with a $3\sigma$ range from $41.6°$ to $49.7°$.

The sign of $\Delta m^2_{31}$ is not settled. Current fits prefer $\nu_3$ heaviest (**normal ordering**) to $\nu_3$ lightest (**inverted ordering**), but the strength of the preference depends on which atmospheric data are included.

![Left: survival probability of reactor antineutrinos of 4 MeV against distance; a slow wave of length 133 km, dashed, carries a fast ripple of length 3.9 km. Right: muon neutrinos after 295 km against energy; survival, solid, nearly vanishes at 0.58 GeV, while appearance as electron neutrinos, dashed, stays at about 5 percent there](../../../figures/particle-physics/neutrinos/reactor-and-beam-oscillations.svg)

## Worked example 1: antineutrinos from a reactor

Reactors emit $\bar\nu_e$ with energies of a few MeV. The JUNO detector stands $52.5\unit{km}$ from its reactors. For three flavours the general formula becomes

$$
P(\bar\nu_e\to\bar\nu_e)=1-\cos^4\theta_{13}\sin^22\theta_{12}\sin^2\Delta_{21}-\sin^22\theta_{13}\left(\cos^2\theta_{12}\sin^2\Delta_{31}+\sin^2\theta_{12}\sin^2\Delta_{32}\right),
$$

with $\Delta_{ij}=\Delta m^2_{ij}L/4E$. At $E=4\unit{MeV}$ the slow phase is $\Delta_{21}=1.267\times7.45\times10^{-5}\times52.5/0.004=1.239$, so $\sin^2\Delta_{21}=0.894$. The first coefficient is $0.809$, and the slow term removes $0.723$. The fast term can remove at most $0.088$ more. At exactly this energy it removes $0.043$, which leaves $P=0.234$. Roughly three antineutrinos in four have become $\bar\nu_\mu$ or $\bar\nu_\tau$, which have too little energy to make a muon or a tau. The experiment sees a deficit. In 2026 JUNO reported $\Delta m^2_{21}=(7.388\pm0.078)\times10^{-5}\unit{eV^2}$ from the shape of the spectrum.

## Worked example 2: a beam of muon neutrinos

The T2K experiment sends $\nu_\mu$ of about $0.6\unit{GeV}$ over $295\unit{km}$. With $\Delta m^2_{31}$ the phase is $1.267\times2.514\times10^{-3}\times295/0.6=1.566$, very close to $\pi/2=1.571$. The experiment sits at the first oscillation maximum. In vacuum the three-flavour formula, with the complex phase of $U$ at its best-fit value of $207°$, gives probabilities $0.006$ for $\nu_\mu$, $0.048$ for $\nu_e$ and $0.946$ for $\nu_\tau$. Their sum is 1: neutrinos are not lost, they are relabelled. A $\nu_\tau$ of this energy cannot produce a tau, so it goes unseen in this channel.

## How it was discovered

Experiments from Homestake onwards had counted only about a third to a half of the neutrinos expected from the Sun. Atmospheric neutrinos, produced by cosmic rays, showed too few muons.

- In 1998 Super-Kamiokande found that the muon-neutrino deficit depends on the direction of arrival. Neutrinos from above travel some $15\unit{km}$, and those from below up to about $12\,800\unit{km}$. For $1\unit{GeV}$ the first distance is a small fraction of $L_\text{osc}\approx990\unit{km}$ and the second is many times longer.
- In 2001 and the following year the SNO experiment compared a reaction open to $\nu_e$ alone with one open to all flavours. About two thirds of the high-energy solar neutrinos arrive as $\nu_\mu$ or $\nu_\tau$, and the total agrees with the solar model.
- In 2002 KamLAND saw the disappearance of reactor $\bar\nu_e$ at an average distance of about $175\unit{km}$.

Takaaki Kajita and Arthur McDonald received the 2015 Nobel Prize in Physics.

## Checks and limits

- **Dimensions.** $\Delta m^2L/E$ is (energy)$^2\times$(energy)$^{-1}/$(energy), a pure number.
- **Equal masses.** If all $m_i$ are equal, the phases factor out and unitarity gives $P=\delta_{\alpha\beta}$. No mixing, $\theta=0$, gives the same result.
- **Many cycles.** When $L\gg L_\text{osc}$ and the energy is spread, $\sin^2$ averages to $\frac12$ and $P\to\frac12\sin^22\theta$.
- **Coherence.** A real neutrino is a wave packet. The mass states move at slightly different speeds and separate by $L\,\Delta m^2/2E^2$, which is about $10^{-13}\unit{m}$ for $\Delta m^2_{21}$ in example 1. Interference requires a separation smaller than the packet.
- **Matter.** Electrons in the Sun and the Earth affect $\nu_e$ differently from the other flavours. The vacuum formula then needs corrections. High-energy solar neutrinos leave the Sun mostly as $\nu_2$, whose electron fraction is about $0.30$. Their flavour change is an effect of matter and mixing rather than a vacuum oscillation.

## Common mistakes

- **"A neutrino changes its mass as it oscillates."** The content in mass states stays constant in vacuum. Only their relative phases change.
- **"Oscillations measure the masses."** They give differences of squares. We learn that one mass is at least $\sqrt{2.514\times10^{-3}}\unit{eV}=0.050\unit{eV}$, but not the value of the lightest.
- **"Each flavour has its own mass."** A $\nu_e$ has no definite mass. It is a superposition.
- **Mixing units.** The factor $1.267$ holds for km and GeV, or equally for m and MeV.

## Connections

Flavour states are defined by the coupling of the $W$ described in [W and Z bosons](../weak-interactions/w-and-z-bosons.md), and their left-handedness by the [V-A structure](../weak-interactions/v-minus-a-structure.md). The conversions use [natural units](../overview/natural-units.md). The *PMNS matrix* studies $U$ and the difference between neutrinos and antineutrinos. *Dirac and Majorana masses* asks what kind of mass a neutrino can have.
