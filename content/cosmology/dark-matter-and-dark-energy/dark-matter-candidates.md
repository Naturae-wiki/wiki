---
id: cosmology/dark-matter-and-dark-energy/dark-matter-candidates
title: Dark matter candidates
summary: Hypothetical particles such as WIMPs and axions, and other proposals for the nature of dark matter.
prerequisites: [cosmology/dark-matter-and-dark-energy/dark-matter-evidence]
tags: [cosmology, dark-matter, wimp, axion, sterile-neutrino, primordial-black-holes]
aliases: [candidati di materia oscura]
references:
  - title: "Constraints on asteroid-mass primordial black holes in dwarf galaxies using Hubble Space Telescope photometry"
    author: Esser et al.
    url: https://arxiv.org/abs/2503.03352
    license: CC-BY-4.0
    note: "Abstract: asteroid-mass range so far unconstrained; near 1e19 g, more than about 55% of the dark matter excluded at 2 sigma in Triangulum II."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [evidence for dark matter](dark-matter-evidence.md) tells us how much of it there is and how it is spread, and almost nothing about what it is. Gravity responds to the total mass and does not care whether it comes as a few heavy objects or as very many light ones. So the mass of one unit of dark matter is unknown by more than seventy powers of ten.

A candidate is therefore judged by a list of requirements. It must be dark, stable for longer than the age of the universe, cold enough not to erase small structures, nearly collisionless, and not made of baryons. It must also have been produced in the right amount, $\Omega_ch^2 = 0.120$. No particle of the Standard Model qualifies. This page derives the general limits that any candidate must respect and then describes the main proposals. At the end of 2026 none of them has been confirmed.

## How light can it be?

Let $m$ be the mass of one particle, $v$ its typical speed in a halo and $\rho$ the mass density there. The smallest galaxies, dwarfs with a size of about $r = 1\unit{kpc}$ and speeds of about $10\unit{km/s}$, give the strongest limits. The two estimates below use only quantum mechanics and the observed halos, and assume that dark matter is made of one kind of particle.

**Any particle.** A quantum particle cannot be confined to a region smaller than about its de Broglie wavelength $h/mv$, where $h$ is the Planck constant. To form a halo of size $r$ we need $h/mv < r$:

$$
m > \frac{h}{vr} .
$$

With the numbers above, $mc^2 > 1.2\times10^{-21}\unit{eV}$. This is an order of magnitude. Detailed studies give stronger limits. One based on the motions of stars in two of the faintest dwarf galaxies (2022) requires more than $3\times10^{-19}\unit{eV}$.

**Fermions.** Particles with half-integer spin obey the Pauli principle, so only a limited number fit in a halo. The states with momentum up to $p_F$, for $g$ spin states, have number density

$$
n_\text{max} = g\,\frac{4\pi p_F^3/3}{(2\pi\hbar)^3} = \frac{g\,p_F^3}{6\pi^2\hbar^3} .
$$

Particles bound in the halo have $p \lesssim mv$. Requiring $\rho \le m\,n_\text{max}$ with $p_F = mv$,

$$
m^4 \ge \frac{6\pi^2\hbar^3\rho}{g\,v^3} .
$$

For $\rho = 0.1$ solar masses per cubic parsec, $v = 10\unit{km/s}$ and $g = 2$ this gives $mc^2 \gtrsim 0.4\unit{keV}$. The argument is due to Tremaine and Gunn (1979). It excludes the known neutrinos, with masses below about $1\unit{eV}$, as the dark matter of dwarf galaxies, whatever their number elsewhere.

So a very light candidate must be a boson, and a fermion must weigh at least a good fraction of a keV.

![(a) Approximate mass ranges of the main candidates on a logarithmic scale. The dotted lines are the lower limits derived in the text for bosons and for fermions. The scale runs over some eighty powers of ten. (b) A field of small mass in the expanding, radiation-filled universe. It stays put while the expansion is fast, then oscillates with decreasing amplitude (solid). Its energy density multiplied by the volume (dashed) becomes constant, as for matter at rest.](../../../figures/cosmology/dark-matter-and-dark-energy/candidate-masses-and-oscillating-field.svg)

## WIMPs: relics of a hot beginning

A **weakly interacting massive particle** has a mass from a few GeV to about $100\unit{TeV}$ and interactions of roughly the strength of the weak force. In the hot early universe it was created and destroyed in collisions. As the universe cooled, creation stopped first, and later the survivors became too sparse to meet and annihilate. Their number *froze out*.

The survivors are fewer when annihilation is more efficient. The condition is that the annihilation rate per particle, $n\langle\sigma v\rangle$, falls to the expansion rate $H$. So the number left is $n \sim H/\langle\sigma v\rangle$, and the calculation on the page *dark matter* of particle physics gives the observed density for

$$
\langle\sigma v\rangle \approx 3\times10^{-26}\unit{cm^3/s},
$$

almost independently of the mass. This is about what a weak-scale interaction gives. The coincidence, and the fact that theories such as supersymmetry contain suitable particles, made the WIMP the favourite candidate for decades.

The simplest versions are now under pressure. Detectors with several tonnes of liquid xenon have found no established signal of dark matter. The LZ experiment published in 2025 an upper limit of $2.2\times10^{-48}\unit{cm^2}$ ($90\%$ confidence) on the cross-section with a nucleon for a mass of $40\unit{GeV}$ (spin-independent interaction, standard model of the local halo). Many models predicted much more. In September 2026 LZ reported one event at an unusually high recoil energy, about $248\unit{keV}$, where little background is expected. Its significance is $2.6$ standard deviations once the number of models tested is allowed for, too little to claim a detection. Heavier particles, weaker couplings, and particles that interact with nuclei only indirectly are still possible.

## Axions and other light fields

The **axion** was proposed for another reason. The theory of the strong interaction allows a term that would give the neutron an electric dipole moment, and experiments find none. In 1977 Peccei and Quinn suggested a new symmetry that cancels it, and Weinberg and Wilczek pointed out in 1978 that a light particle must follow. Its mass is inversely proportional to the energy scale $f_a$ of the symmetry,

$$
m_ac^2 \approx 5.7\unit{\mu eV}\times\frac{10^{12}\unit{GeV}}{f_a} .
$$

How can a particle tens of billions of times lighter than the electron be *cold*? Because it was never in thermal equilibrium. It is better described as a classical field $\phi$, nearly uniform, that begins away from its minimum. Its equation is that of an oscillator with friction from the expansion,

$$
\ddot\phi + 3H\dot\phi + \omega^2\phi = 0,\qquad \omega = \frac{mc^2}{\hbar} .
$$

- While $3H \gg \omega$, friction holds the field at its starting value and its energy is constant.
- When $H$ falls below about $\omega/3$, it oscillates. Multiply the equation by $\dot\phi$. With the energy density proportional to $u = \frac12\dot\phi^2 + \frac12\omega^2\phi^2$, this gives $\dot u = -3H\dot\phi^2$. Over one fast oscillation the average of $\dot\phi^2$ equals that of $\omega^2\phi^2$, that is, the average of $u$. So $\dot u = -3Hu$, and

$$
u \propto a^{-3} .
$$

This is the law for particles at rest. The right panel shows a numerical solution. The amount of dark matter depends on the starting value and on $m$, and can match the observed density for axion masses of about $10^{-6}$ to $10^{-2}\unit{eV}$, depending on the history assumed.

The same mechanism works for any light boson. At the lower end, near $10^{-21}$ to $10^{-18}\unit{eV}$, the wavelength is comparable with the size of small galaxies or not far below it, and would affect their inner structure ("fuzzy" dark matter).

## Sterile neutrinos

The known neutrinos have mass, and the simplest explanations add partners that do not feel even the weak force. Such a **sterile neutrino** with a mass of some keV could be dark matter, and warmer than a WIMP. Because it mixes slightly with ordinary neutrinos, it would very slowly decay into a neutrino and a photon. In the decay of a particle at rest into two nearly massless ones, each takes half the energy, so there should be an X-ray line at $E = mc^2/2$. A faint line at $3.5\unit{keV}$ reported in 2014 would correspond to $7\unit{keV}$, but its reality is disputed. Limits on X-ray lines together with the requirement on small structures leave little room for the simplest production mechanism.

## Primordial black holes

Black holes made from stars are baryonic and formed too late. Black holes formed in the first second, from strong density fluctuations, would count as cold dark matter. No new particle is needed, but fluctuations on small scales must have been far larger than those seen in the microwave background.

- Below about $5\times10^{14}\unit g$ they would have evaporated by *Hawking radiation* by now. Somewhat heavier ones would shine in gamma rays.
- From about $10^{23}\unit g$, a thousandth of the mass of the Moon, to tens of solar masses, *microlensing* surveys indicate that they are not the main component.
- Between roughly $10^{17}$ and $10^{22}\unit g$, the masses of asteroids, no generally accepted limit prevents them from making up everything. A 2025 study of the stars in a faint dwarf galaxy disfavours this for masses near $10^{19}\unit g$.

## Worked example: what passes through a room

The dark matter density near the Sun is about $0.35\unit{GeV/cm^3}$, or $6.2\times10^{-22}\unit{kg/m^3}$. Its speed is about $220\unit{km/s}$.

| Candidate | Mass | Number density | $h/mv$ |
|---|---|---|---|
| WIMP | $100\unit{GeV}$ | $3.5\times10^3\unit{m^{-3}}$ | $1.7\times10^{-14}\unit m$ |
| sterile neutrino | $7\unit{keV}$ | $5\times10^{10}\unit{m^{-3}}$ | $0.24\unit{\mu m}$ |
| axion | $10\unit{\mu eV}$ | $3.5\times10^{19}\unit{m^{-3}}$ | $170\unit m$ |

The number of particles in a cube one wavelength on a side is $2\times10^{-38}$ for the WIMP and $2\times10^{26}$ for the axion. The first arrives as single particles, and one looks for single impacts. The second is a wave of frequency $m_ac^2/h = 2.4\unit{GHz}$, and one tunes a receiver to it. For primordial black holes of $10^{20}\unit g$ the average spacing is $5\times10^{12}\unit m$, or $36$ times the distance from the Earth to the Sun.

## Dark matter or different gravity?

All the evidence is gravitational, so one can ask whether gravity is what we do not understand. Modified Newtonian dynamics (MOND) changes the law at accelerations below about $10^{-10}\unit{m/s^2}$ and describes the rotation of many galaxies with one constant. It still needs unseen mass in clusters, and it has not reproduced the acoustic peaks of the microwave background without adding a component that behaves like dark matter. Most cosmologists regard it as an unlikely replacement, though the regularities it describes need an explanation.

A milder change keeps dark matter and lets it collide with itself (*self-interacting* dark matter). Colliding clusters limit the cross-section per unit mass to less than about $1\unit{cm^2/g}$ at their high speeds.

## Checks

- **Dimensions.** $h/vr$ is $\mathrm{J\,s/(m^2/s) = kg}$. $\hbar^3\rho/v^3$ is $\mathrm{(kg\,m^2/s)^3\,(kg/m^3)/(m/s)^3 = kg^4}$.
- **Classical limit.** As $\hbar \to 0$ both mass limits vanish: they are purely quantum.
- **Field at rest.** For $H = 0$ the field oscillates for ever with constant energy.

## Common mistakes

- **Equating dark matter with WIMPs.** Excluding a WIMP model does not touch the evidence.
- **Assuming that light means hot.** It does for particles that were in thermal equilibrium. Axions were not.
- **Treating the limits as sharp.** They depend on assumptions about halos, on spin and on how the particles were made.
- **Requiring a single candidate.** Dark matter could be a mixture. Limits quoted in searches usually assume that one kind accounts for all of it.

## Connections

The required properties come from [evidence for dark matter](dark-matter-evidence.md). The freeze-out calculation is on the page *dark matter* in particle physics, and *axions* develops the strong-interaction problem. *Dark matter searches* explains how each candidate is looked for.
