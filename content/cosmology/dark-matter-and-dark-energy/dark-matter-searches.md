---
id: cosmology/dark-matter-and-dark-energy/dark-matter-searches
title: Dark matter searches
summary: Direct, indirect and collider experiments looking for non-gravitational signals of dark matter.
prerequisites: [cosmology/dark-matter-and-dark-energy/dark-matter-candidates]
tags: [cosmology, dark-matter, direct-detection, indirect-detection, wimp, axion]
aliases: [ricerca della materia oscura, rivelazione diretta e indiretta della materia oscura]
references:
  - title: Combination of searches for invisible decays of the Higgs boson using 139 fb-1 of proton-proton collision data at 13 TeV collected with the ATLAS experiment
    author: ATLAS Collaboration
    url: https://arxiv.org/abs/2301.10731
    license: CC-BY-4.0
    note: Abstract only. Checked the limit of 0.107 (95 percent confidence) on the invisible fraction of Higgs decays.
  - title: Legacy Analysis of Dark Matter Annihilation from the Milky Way Dwarf Spheroidal Galaxies with 14 Years of Fermi-LAT Data
    author: Alex McDaniel, Marco Ajello, Christopher M. Karwin et al.
    url: https://arxiv.org/abs/2311.04982
    license: CC-BY-4.0
    note: Abstract only. Checked that no significant signal is found in the dwarf galaxies, the slight local excesses, and the tension with some readings of the Galactic centre excess.
  - title: Probing the Solar 8B Neutrino Fog with XENONnT
    author: E. Aprile, J. Aalbers, K. Abe et al. (XENON Collaboration)
    url: https://arxiv.org/abs/2604.06002
    license: CC-BY-4.0
    note: Abstract only. Checked the 3.3 sigma neutrino signal, and that 93 percent more exposure improved the sensitivity at 5 GeV by only 10 percent.
  - title: Search for Axion Dark Matter from 1.1 to 1.3 GHz with ADMX
    author: ADMX Collaboration
    url: https://arxiv.org/abs/2504.07279
    license: CC-BY-4.0
    note: Abstract only. Checked the haloscope principle, the range 1.10 to 1.31 GHz, and that the sensitivity reached a standard (KSVZ) axion model.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Everything we know about dark matter comes from its gravity, which says how much there is but not what it is. To identify it we need another effect: a push on an atom, a flash of radiation, a radio signal, a missing piece in a particle collision. Each of the [dark matter candidates](dark-matter-candidates.md) predicts such effects, usually very feeble ones.

For a particle $\chi$ that interacts with ordinary matter there are three ways to look, and they are the same process read in different directions.

- **Direct detection**: $\chi$ from the halo of our galaxy scatters on a nucleus or an electron in a detector.
- **Indirect detection**: two $\chi$ annihilate, or one decays, somewhere in space, and we observe the ordinary particles produced.
- **Colliders**: ordinary particles collide and produce $\chi$.

This page explains what each method measures and gives the state of the results at the end of 2026. In short, there are several hints and no confirmed detection.

## Direct detection: the kick

Let a particle of mass $m$ and speed $v$ hit a nucleus of mass $m_N$ at rest, elastically. Both are slow compared with light. In the centre-of-mass frame each has momentum $\mu v$, with $\mu = m\,m_N/(m+m_N)$ the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md), and an elastic collision only turns this momentum by an angle $\theta$. The momentum given to the nucleus is therefore $q = 2\mu v\sin(\theta/2)$, the same in every frame, and its recoil energy is

$$
E_R = \frac{q^2}{2m_N} = \frac{\mu^2v^2}{m_N}(1-\cos\theta) \;\le\; \frac{2\mu^2v^2}{m_N} .
$$

For xenon, $m_Nc^2 = 122\unit{GeV}$. With $v = 220\unit{km/s}$ the maximum is $27\unit{keV}$ for $mc^2 = 100\unit{GeV}$, and only $0.75\unit{keV}$ for $10\unit{GeV}$. The fastest particles in the halo, near $800\unit{km/s}$, give about thirteen times more. Light particles are hard to see because they barely move a heavy nucleus.

**The rate.** If the local mass density is $\rho$, the number density is $\rho/m$ and the flux $\rho v/m$. With $N_T$ target nuclei per unit mass of detector and a cross-section $\sigma_N$ on a nucleus,

$$
R = N_T\,\frac{\rho}{m}\,\sigma_N\,v .
$$

If the force does not depend on spin and is the same for protons and neutrons, the amplitudes of the $A$ nucleons add in step at small $q$. The cross-section then grows as $A^2$. It is also proportional to $\mu^2$, so in terms of the cross-section $\sigma$ on one nucleon

$$
\sigma_N = \sigma A^2\left(\frac{\mu}{\mu_n}\right)^2 ,
$$

where $\mu_n$ is the reduced mass with a nucleon. At larger $q$ the waves scattered from different parts of the nucleus no longer add in step, and the rate falls. This is described by a *form factor*.

**Example.** Take $mc^2 = 40\unit{GeV}$, xenon ($A = 131$), $\sigma = 2.2\times10^{-48}\unit{cm^2}$, and the conventional density $\rho c^2 = 0.3\unit{GeV/cm^3}$. The flux is $1.7\times10^5$ particles per $\mathrm{cm^2}$ and second. The factor $A^2(\mu/\mu_n)^2$ is $1.9\times10^7$, so $\sigma_N = 4.1\times10^{-41}\unit{cm^2}$, and

$$
R \approx 1\ \text{event per tonne and year} .
$$

Such a particle would cross about two light years of liquid xenon between collisions. Including the form factor and a threshold of $5\unit{keV}$ leaves $0.5$ events per tonne and year.

![(a) Computed recoil spectra in xenon for three particle masses and a cross-section on a nucleon of 1e-47 square centimetres. The spectra have no peak: they fall with energy, and very steeply for a light particle. (b) Cross-section that would give 2.3 events in 4.2 tonne-years between 5 and 60 keV in an ideal detector without background. The diamond is the best limit published by LZ. Light particles give recoils below threshold, heavy ones are too few.](../../../figures/cosmology/dark-matter-and-dark-energy/xenon-recoils-and-reach.svg)

## Fighting the background

One event per tonne and year must be found among natural radioactivity. One kilogram of ordinary material typically has many decays per second. So detectors are built of selected materials, purified continuously, and placed deep underground to stop cosmic rays. The outer layers of the target shield the centre.

The leading instruments are tanks with several tonnes of liquid xenon. A recoil gives a flash of light, and frees electrons that drift upward and give a second flash. The delay gives the depth, the pattern of the second flash gives the position. The ratio of the two flashes separates nuclear recoils, as expected from a WIMP, from electron recoils, produced by most radioactivity.

If no excess is seen, one quotes a limit. With no background and no event, any model that predicts more than $2.3$ events is excluded at $90\%$ confidence, because the Poisson probability of seeing none is $e^{-2.3} = 0.10$. Panel (b) uses this rule. For large $m$ the limit rises in proportion to $m$, because $\rho/m$ falls.

**Results (spin-independent, xenon).** With $4.2$ tonne-years, published in 2025, LZ set the limit $\sigma < 2.2\times10^{-48}\unit{cm^2}$ at $40\unit{GeV}$ ($90\%$ confidence). Our ideal estimate gives $2.3\times10^{-48}$. The close agreement is partly luck, since the real experiment has background and its median sensitivity was $5.1\times10^{-48}\unit{cm^2}$.

**The neutrino fog.** Detectors are now so sensitive that they see neutrinos from the Sun scattering on xenon nuclei. LZ reported this at $4.5$ standard deviations in December 2025, and XENONnT at $3.3$ in 2026. For a particle of about $5\unit{GeV}$ the signal looks nearly the same, so more data help only slowly. In XENONnT, $93\%$ more exposure improved the sensitivity at that mass by $10\%$.

**An odd event.** In September 2026 LZ reported, from $2.84$ tonne-years, one event compatible with a nuclear recoil of about $248\unit{keV}$ (uncertain by some $30\unit{keV}$), where little background is expected. The tension with background alone is at most $3.4$ standard deviations for a single model, and $2.6$ once the number of models tested is taken into account. An ordinary WIMP would give many more recoils at low energy, which are not seen, so an explanation by dark matter needs less simple interactions. One event is not a discovery.

## A seasonal signal

The Sun moves through the halo at more than $200\unit{km/s}$. The plane of the Earth's orbit is inclined by about $60^\circ$ to that motion, so the orbital velocity of $30\unit{km/s}$ adds at most $30\cos60^\circ = 15\unit{km/s}$ around the beginning of June, and subtracts as much six months later. The rate should typically vary by a few per cent in the year.

The DAMA experiments, with sodium iodide crystals in Italy, have reported such a modulation for more than two decades. Under the usual assumptions, the cross-section it needs is excluded by other targets. The cleanest test uses the same material. In 2025 the combination of ANAIS-112 (Spain) and COSINE-100 (South Korea), with six years of data each, was consistent with no modulation. It disagrees with DAMA by $4.7$ and $3.5$ standard deviations in the two energy ranges studied. The origin of the DAMA signal is not known.

## Tuning in to axions

An axion of a few microelectronvolts carries too little energy to kick a nucleus. But in a strong magnetic field it can turn into a photon with frequency

$$
f = \frac{m_ac^2}{h}\left(1 + \tfrac12\frac{v^2}{c^2}\right),
$$

where $m_a$ is its mass and $h$ the Planck constant. The bracket adds the kinetic energy. As $v^2/c^2 \approx 5\times10^{-7}$ the signal is a very narrow line, about one part in a million wide. A *haloscope* is a cold microwave cavity in a magnet. When its resonance is tuned to $f$ the conversion is enhanced, and since $m_a$ is unknown the cavity is tuned step by step.

The ADMX experiment searched from $1.10$ to $1.31\unit{GHz}$, in results published in 2025. This is $m_ac^2 = 4.5$ to $5.4\unit{\mu eV}$. It reached the coupling of one of the two standard models (KSVZ) and found no signal. Most of the possible range of masses has not been explored at this sensitivity.

## Indirect detection: products of annihilation

Let dark matter be its own antiparticle, with annihilation rate coefficient $\langle\sigma v\rangle$. The number of pairs per unit volume is $n^2/2$, with $n = \rho/m$, so annihilations occur at a rate $\rho^2\langle\sigma v\rangle/2m^2$ per unit volume. If each gives $N_\gamma$ photons, a volume element $\dd V = s^2\,\dd s\,\dd\Omega$ at distance $s$ sends to a detector the flux (its emission)$/4\pi s^2$. The factors $s^2$ cancel, and

$$
\Phi = \frac{\langle\sigma v\rangle}{8\pi m^2}\,N_\gamma\,J,
\qquad
J = \int\dd\Omega\int\rho^2\,\dd s .
$$

The first factor is particle physics. The second, the **$J$-factor**, is astronomy: how much dark matter there is along the line of sight. Because of the square, dense regions dominate, and errors in the density profile count twice.

**Example.** A nearby dwarf galaxy has $J \approx 10^{19}\unit{GeV^2/cm^5}$. With the value $\langle\sigma v\rangle = 3\times10^{-26}\unit{cm^3/s}$ that a thermal relic needs, and $mc^2 = 100\unit{GeV}$, we find $\Phi = 1.2\times10^{-12}N_\gamma\unit{cm^{-2}\,s^{-1}}$. A detector of $1\unit{m^2}$ collects $0.38\,N_\gamma$ photons per year of exposure.

| Target or messenger | Advantage | Difficulty |
|---|---|---|
| Galactic centre, gamma rays | largest $J$ | bright ordinary sources |
| Dwarf galaxies, gamma rays | almost no gamma rays from ordinary sources in the galaxy itself | few photons |
| Positrons and antiprotons | rare among cosmic rays | directions lost in magnetic fields |
| Neutrinos from the Sun | the neutrinos of solar fusion have much lower energies | need a large detector; background from cosmic rays in the atmosphere |
| Microwave background | does not depend on halos | limits total energy only |

**Results.** The Fermi satellite sees more gamma rays of a few GeV around the Galactic centre than models of ordinary sources predict. Annihilation could explain them, and so could a population of faint millisecond pulsars, or errors in the model of the diffuse emission. In the dwarf galaxies, $14$ years of Fermi data (2023) show no significant signal, though there are slight local excesses. The limits reach the thermal value for masses up to some tens of GeV, depending on the products and on the assumed $J$, and are in tension with some interpretations of the Galactic centre excess.

## Colliders: what is missing

A $\chi$ made in a proton collision leaves the detector unseen. The momentum transverse to the beams is practically zero before the collision, so if the visible particles do not balance, something invisible has gone. At least one visible particle, such as a jet of hadrons, is needed to notice it. Neutrinos produce the same pattern, and their contribution has to be predicted and subtracted.

If $\chi$ is lighter than half the Higgs boson mass, the Higgs boson could decay to it. ATLAS found in 2023 that at most $10.7\%$ of Higgs decays are invisible ($95\%$ confidence).

A collider can study a new particle in detail, but it cannot show that the particle lives longer than the age of the universe, or that it makes up the halo. Collider limits also depend on the model used to relate production to scattering.

## Checks

- **Dimensions.** $N_T\rho\sigma_Nv/m$ is $\mathrm{kg^{-1}\,m^{-3}\,m^2\,m/s} = \mathrm{kg^{-1}\,s^{-1}}$. $\langle\sigma v\rangle J/m^2$, with masses as energies, is $\mathrm{cm^3\,s^{-1}\,GeV^2\,cm^{-5}\,GeV^{-2}} = \mathrm{cm^{-2}\,s^{-1}}$.
- **Light particle.** For $m \ll m_N$, $\mu \to m$ and $E_R \to 2m^2v^2/m_N$: it vanishes as $m^2$.
- **Heavy particle.** For $m \gg m_N$, $E_R \to 2m_Nv^2$, independent of $m$. A recoil spectrum then says little about the mass.

## Common mistakes

- **"Nothing found, so there is no dark matter."** The limits exclude particular interactions. The gravitational evidence does not depend on them.
- **Reading a limit without its assumptions.** It supposes a local density, a speed distribution, a type of interaction, and usually that $\chi$ is all of the dark matter.
- **Counting standard deviations from many searches as proof.** With many experiments and many bins some excesses of two or three standard deviations are expected.
- **Expecting one method to be enough.** A convincing discovery would need the same mass and coupling from different targets or methods.

## Connections

The masses and couplings searched for come from [dark matter candidates](dark-matter-candidates.md), and the need for dark matter from [evidence for dark matter](dark-matter-evidence.md). Freeze-out, which gives the thermal $\langle\sigma v\rangle$, is on the page *dark matter* of particle physics.
