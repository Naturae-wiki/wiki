---
id: particle-physics/beyond-the-standard-model/axions
title: Axions
summary: Light pseudoscalar particles proposed to solve the strong CP problem and as dark matter candidates.
prerequisites: [particle-physics/weak-interactions/cp-violation, particle-physics/beyond-the-standard-model/dark-matter]
tags: [particle-physics, axion, strong-cp-problem, peccei-quinn-symmetry, dark-matter]
aliases: [assioni, assione]
references:
  - title: Axion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Axion
    license: CC-BY-SA-4.0
    note: Checked the 1977 and 1978 proposals, the origin of the name, the exclusion of the first models, the KSVZ and DFSZ classes and the types of experiment.
  - title: Search for Axion Dark Matter from 1.1 to 1.3 GHz with ADMX
    author: ADMX Collaboration
    url: https://arxiv.org/abs/2504.07279
    license: CC-BY-4.0
    note: Source of the 2025 mass range and limit, the reference signal power, the model constants and the assumed density of 0.45 GeV per cubic centimetre.
  - title: A new upper limit on the axion-photon coupling with an extended CAST run with a Xe-based Micromegas detector
    author: CAST Collaboration
    url: https://arxiv.org/abs/2406.16840
    license: CC-BY-4.0
    note: Source of the 2024 limit from solar axions, the magnet of 9 T and 9.26 m and the conversion probability.
  - title: "Any Light Particle Searches with ALPS II: first science results"
    author: ALPS II Collaboration
    url: https://arxiv.org/abs/2512.14110
    license: CC-BY-4.0
    note: Source of the 2025 laboratory limit of 1.5e-9 per GeV for masses below about 0.1 meV.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The strong interaction seems to treat matter and antimatter alike. Nothing in its equations requires this. They allow a term that violates $CP$, multiplied by a number that could be anything between $0$ and $2\pi$, and experiments show that this number is smaller than about $10^{-10}$. The **axion** is a hypothetical particle that would explain why. It would also be a natural constituent of [dark matter](dark-matter.md). It has not been found.

## The idea in words

Imagine a billiard table that is horizontal to one part in ten billion. One explanation is luck. Another is that the table hangs from a pivot and has swung into the horizontal position by itself. Once it was tilted, and gravity levelled it. The second explanation makes a prediction: something that hangs can also swing.

The axion idea turns the CP-violating number into a quantity that can move, a field filling space. The energy of the strong interaction is lowest where CP is respected, so the field settles there. Its small oscillations about that point are, in quantum theory, particles.

## The strong CP problem

Let $G^a_{\mu\nu}$ be the gluon field strength, $\tilde G^{a\mu\nu}=\tfrac12\epsilon^{\mu\nu\rho\sigma}G^a_{\rho\sigma}$ its dual and $g_s$ the strong coupling. In natural units ($\hbar=c=1$) the equations allow the term

$$
\mathcal L_\theta=\theta\,\frac{g_s^2}{32\pi^2}\,G^a_{\mu\nu}\tilde G^{a\mu\nu}.
$$

It is proportional to $\vec E^a\cdot\vec B^a$, the product of the electric and magnetic gluon fields. Under parity $\vec E^a$ changes sign and $\vec B^a$ does not, so the term violates $P$, and it violates $CP$. The expression is a total derivative, but field configurations of the type called *instantons* make it count. The angle $\theta$ here includes a contribution from the phases of the quark masses, and only the sum can be observed.

**The evidence.** A non-zero $\theta$ would give the neutron an electric dipole moment, a separation of charge along its spin. Calculations of the strong interaction on a lattice give $|d_n|\approx1.5\times10^{-16}\,\theta\;e\unit{cm}$, with an error of about a quarter, where $e$ is the elementary charge. Other estimates are up to about two and a half times larger. The measurement at the Paul Scherrer Institute, published in 2020, is

$$
d_n=(0.0\pm1.1\pm0.2)\times10^{-26}\,e\unit{cm},\qquad |d_n|<1.8\times10^{-26}\,e\unit{cm}\ (90\,\%).
$$

Dividing, $|\theta|\lesssim1.2\times10^{-10}$. The [CP violation](../weak-interactions/cp-violation.md) of the weak interaction has a large phase, so CP is not a symmetry that could forbid $\theta$ in general. This is the **strong CP problem**.

## The Peccei-Quinn solution

In 1977 Roberto Peccei and Helen Quinn proposed a new global symmetry, broken spontaneously at a high energy. In 1978 Steven Weinberg and Frank Wilczek pointed out that it implies a light particle. Wilczek named it after a detergent, because it cleans up the problem.

Let $a(x)$ be the field and $f_a$ its **decay constant**, an energy that measures the scale of the symmetry breaking. The field enters through

$$
\theta\;\to\;\theta+\frac{a(x)}{f_a}.
$$

By itself $a$ would be a massless Goldstone boson. But the vacuum energy of the strong interaction depends on the total angle, and this gives $a$ a potential.

**Derivation of the potential.** At low energy the two light quarks matter, with masses $m_u$ and $m_d$. The angle can be moved into the phases of their mass terms, $\varphi_u$ and $\varphi_d$, with $\varphi_u+\varphi_d=\theta$. How it is shared is not fixed, because a shift from one to the other corresponds to a neutral pion field, which adjusts to the lowest energy. In lowest order the energy density is

$$
V=-C\left(m_u\cos\varphi_u+m_d\cos\varphi_d\right),\qquad C(m_u+m_d)=m_\pi^2f_\pi^2 ,
$$

where $m_\pi=135\unit{MeV}$ is the pion mass and $f_\pi=92.1\unit{MeV}$ the pion decay constant. The second relation says that the same constant $C$ gives the pion its mass. For small angles $V\approx\text{const}+\tfrac12C(m_u\varphi_u^2+m_d\varphi_d^2)$. This is the energy of two springs in series, stretched by a total of $\theta$. The minimum has $m_u\varphi_u=m_d\varphi_d$, and

$$
V\approx\text{const}+\frac12\,C\,\frac{m_um_d}{m_u+m_d}\,\theta^2 .
$$

The minimum is at $\theta=0$, where CP is respected. With $\theta=a/f_a$ measured from there, the coefficient of $\tfrac12a^2$ is the squared mass:

$$
m_a=\frac{\sqrt{m_um_d}}{m_u+m_d}\,\frac{m_\pi f_\pi}{f_a}.
$$

With $m_u/m_d=0.47$ this gives $5.8\unit{\mu eV}$ for $f_a=10^{12}\unit{GeV}$. A calculation with higher corrections (2015) gives

$$
m_a=5.70(7)\unit{\mu eV}\times\frac{10^{12}\unit{GeV}}{f_a}.
$$

A quark without mass would make the potential flat: $\theta$ could then be shifted at no cost and would be unobservable.

![Left: energy density against the effective angle, in units of the pion mass times decay constant squared; the solid curve is the lowest-order result for two light quarks, the dashed one a cosine with the same curvature, and an arrow shows the field rolling to zero. Right: coupling to photons against mass; the KSVZ line, solid, lies above the DFSZ line, dashed; horizontal lines mark the CAST and ALPS II limits and two bars the ranges searched by ADMX](../../../figures/particle-physics/beyond-the-standard-model/axion-potential-and-coupling.svg)

## Coupling to light

Axions can turn into two photons, or into one in the presence of a magnetic field. The interaction is $\mathcal L=g_{a\gamma\gamma}\,a\,\vec E\cdot\vec B$, with

$$
g_{a\gamma\gamma}=\frac{\alpha}{2\pi f_a}\left(\frac{E}{N}-1.92\right),
$$

where $\alpha=1/137$ and $E/N$ is a ratio fixed by the charges of the particles that carry the new symmetry. Two benchmark models are named after the initials of their authors: **KSVZ** has $E/N=0$ and **DFSZ** has $8/3$. Both mass and coupling fall as $1/f_a$, so each model is a line in the figure.

The first models took $f_a$ near the weak scale, $246\unit{GeV}$. The mass would be about $23\unit{keV}$, and such axions were soon excluded. For large $f_a$ the axion is almost invisible.

## Axions as dark matter

In an expanding universe with expansion rate $H$, a small uniform angle obeys

$$
\ddot\theta+3H\dot\theta+m_a^2\theta=0 .
$$

Early on $H\gg m_a$, and friction holds $\theta$ at whatever initial value $\theta_\text{i}$ it had. When $3H$ falls to about $m_a$, the field starts to oscillate. Once $m_a$ is constant, its energy density $\rho=\tfrac12f_a^2(\dot\theta^2+m_a^2\theta^2)$ changes at the rate $\dot\rho=-3Hf_a^2\dot\theta^2$. Averaged over a cycle, half of the energy is in the first term, so $f_a^2\langle\dot\theta^2\rangle=\rho$ and

$$
\dot\rho=-3H\rho .
$$

The density falls as the inverse of the volume, like that of particles at rest. This **misalignment** mechanism produces cold dark matter however small $m_a$ is, with no thermal contact. The amount depends on $\theta_\text{i}$ and on how the mass grows as the universe cools. If all initial angles occurred in different patches of space, their average effect is that of $\theta_\text{i}\approx2.15$, and a simple estimate gives the observed density at $m_a\approx28\unit{\mu eV}$. If one patch with a small $\theta_\text{i}$ grew into our whole universe, smaller masses are possible.

**Worked example.** Take $m_a=5.7\unit{\mu eV}$ and the local density $0.45\unit{GeV/cm^3}$ used by the experiments.

- There are $0.45\times10^9/5.7\times10^{-6}=7.9\times10^{13}$ axions per cubic centimetre.
- At $v=220\unit{km/s}$ the de Broglie wavelength $h/m_av$ is about $300\unit{m}$. The axions overlap enormously and act as a classical wave.
- The wave oscillates at $m_ac^2/h=1.38\unit{GHz}$, a microwave frequency, with a relative spread of order $(v/c)^2\sim10^{-6}$.
- The coupling is $2.2\times10^{-15}\unit{GeV^{-1}}$ (KSVZ). The lifetime for $a\to\gamma\gamma$, $64\pi/(g_{a\gamma\gamma}^2m_a^3)$, is about $5\times10^{42}$ years.

## How axions are searched for

**Haloscopes** look for the local dark matter. In a strong magnetic field the axion wave drives an oscillating electric field. If a microwave cavity resonates at $m_ac^2/h$, the signal builds up. The expected power in the ADMX experiment is of order $10^{-23}\unit{W}$, some tens of photons per second. The mass is unknown, so the cavity is tuned in small steps, as one searches for a radio station. ADMX covered most of $2.7$ to $4.2\unit{\mu eV}$ in earlier runs. In 2025 it reported no signal between $1.10$ and $1.31\unit{GHz}$ ($4.5$ to $5.4\unit{\mu eV}$), which excludes KSVZ axions there, apart from narrow gaps, if they form the dark matter. That run did not reach the DFSZ level.

**Helioscopes** look for axions made in the Sun, with energies of a few keV. In a transverse field $B$ of length $L$ an axion becomes an X-ray photon with probability $(g_{a\gamma\gamma}BL/2)^2$, as long as the two waves stay in step. CAST at CERN used $9\unit{T}$ over $9.26\unit{m}$. Its 2024 limit is $g_{a\gamma\gamma}<5.8\times10^{-11}\unit{GeV^{-1}}$ (95 %) for $m_a\lesssim0.02\unit{eV}$. At this limit the probability is $6\times10^{-18}$. Old stars give a similar bound, $6.6\times10^{-11}\unit{GeV^{-1}}$, because axions would drain their energy too fast.

**Light through a wall.** Laser light in a magnet may become axions, pass a wall and turn back into light. This needs no axions from the sky. ALPS II in Hamburg reported in 2025 a limit of $1.5\times10^{-9}\unit{GeV^{-1}}$ below about $0.1\unit{meV}$.

## Checks

**Dimensions.** In natural units $m_\pi f_\pi/f_a$ is energy squared over energy, a mass. $g_{a\gamma\gamma}$ is an inverse energy, and $g^2m_a^3$ an energy, so its inverse is a time.

**Limits.** For $f_a\to\infty$ the axion becomes massless and decouples. If $m_u\to0$ the mass vanishes, as expected from the argument about a massless quark.

**Staying in step.** The waves lose step when $m_a^2L/2E\approx\pi$. For $E=4.2\unit{keV}$ and $L=9.26\unit{m}$ this gives $0.024\unit{eV}$, close to the quoted range of CAST.

## Common mistakes

- **Taking light for hot.** Misalignment produces axions almost at rest. Their small mass does not make them fast.
- **Confusing axions with axion-like particles.** For the axion of the strong CP problem mass and coupling are linked. *Axion-like particles* have the two unrelated, and need not solve the problem.
- **Reading a haloscope limit as absolute.** It assumes that axions are all, or a stated part, of the local dark matter.
- **Taking the final $\theta$ as exactly zero.** The CP violation of the weak interaction shifts the minimum slightly, by far less than present experiments can see.

## Limits and connections

The formula for $V$ is a lowest-order approximation at zero temperature. The mechanism also needs the new symmetry to be broken almost only by the strong interaction. Any other breaking would move the minimum away from $\theta=0$, and why it should be so good a symmetry is an open question.

The page answers the question left open by [CP violation](../weak-interactions/cp-violation.md) and gives the alternative to the WIMPs of [dark matter](dark-matter.md). The $\theta$ term is explained in *instantons*, and the massless particle of a broken symmetry in *Goldstone theorem*.
