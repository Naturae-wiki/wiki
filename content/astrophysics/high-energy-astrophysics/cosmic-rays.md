---
id: astrophysics/high-energy-astrophysics/cosmic-rays
title: "Cosmic rays"
summary: "High-energy charged particles arriving from space, with their energy spectrum, composition and acceleration mechanisms."
prerequisites: []
tags: [astrophysics, high-energy-astrophysics, astroparticle-physics, cosmic-rays, particle-acceleration, power-law]
aliases: [raggi cosmici, radiazione cosmica]
references:
  - title: "Cosmic ray"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cosmic_ray"
    license: "CC-BY-SA-4.0"
    note: "Composition, flux table from 1 GeV to 1e20 eV, peak near 300 MeV, Hess 1912 at 5300 m, Kolhorster, Millikan, Clay 1927, solar modulation, muon rate."
  - title: "Ultra-high-energy cosmic ray"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ultra-high-energy_cosmic_ray"
    license: "CC-BY-SA-4.0"
    note: "Threshold 1 EeV, Oh-My-God particle 3.2e20 eV (15 October 1991, Fly's Eye), 1 per km2 per century above 1e20 eV, Auger area 3000 km2."
  - title: "PeVatron"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/PeVatron"
    license: "CC-BY-SA-4.0"
    note: "Knee near 4 PeV and its two candidate explanations; diffusive shock acceleration; candidate source classes."
  - title: "Greisen-Zatsepin-Kuzmin limit"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greisen%E2%80%93Zatsepin%E2%80%93Kuzmin_limit"
    license: "CC-BY-SA-4.0"
    note: "Limit 5e19 eV from pion production on CMB photons, computed in 1966; observed suppression, cause debated."
  - title: "Fermi acceleration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fermi_acceleration"
    license: "CC-BY-SA-4.0"
    note: "First-order gain per crossing of order v/c, second-order of order (v/c) squared; power-law index set by the compression ratio."
  - title: "Galactic magnetic fields"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Galactic_magnetic_fields"
    license: "CC-BY-SA-4.0"
    note: "Typical field of spiral galaxies about 10 microgauss (1 nT); Milky Way about a kiloparsec thick."
  - title: "Pierre Auger Observatory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pierre_Auger_Observatory"
    license: "CC-BY-SA-4.0"
    note: "1600 water Cherenkov detectors, 24 fluorescence telescopes; anisotropy above 8e18 eV pointing to extragalactic sources."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Every second, about ten thousand particles with energies above a gigaelectronvolt hit each square metre at the top of the Earth's atmosphere. They are **cosmic rays**: atomic nuclei and electrons, travelling at nearly the speed of light, that have been accelerated somewhere in the Galaxy or beyond. The name is a historical accident from the time when they were thought to be gamma rays; they are charged particles. What makes them fascinating is their range. The same flux that brings us protons of a few GeV, each carrying a modest energy, also brings, very rarely, single nuclei with the kinetic energy of a fast-thrown ball. Understanding where they come from means asking what in the Universe can act as a particle accelerator millions of times more powerful than any built on Earth.

## Discovery and what arrives

In the early twentieth century, instruments that measured the ionisation of air kept discharging even when shielded. In 1912 Victor Hess carried one in a balloon to $5300\unit{m}$ and found the ionisation about twice the ground-level rate: the cause came from above. He flew during a solar eclipse as well and saw no drop, ruling out the Sun as the main source. Werner Kolhörster confirmed the result in flights up to about $9\unit{km}$, and Hess shared the Nobel Prize in 1936. Robert Millikan coined the term *cosmic rays* in the 1920s, believing them to be photons. In 1927 Jacob Clay found that the intensity depends on geomagnetic latitude, which only charged particles, deflected by the Earth's field, can explain.

The **primary** cosmic rays, those arriving at the top of the atmosphere, are about $99\,\%$ atomic nuclei and $1\,\%$ electrons. Of the nuclei, about $90\,\%$ are protons, $9\,\%$ helium nuclei (alpha particles) and $1\,\%$ heavier nuclei. These are bare nuclei: their electrons have been stripped away. When a primary hits a nucleus in the air, it starts a cascade of **secondary** particles, pions, muons, electrons and photons, called an air shower. At ground level the secondaries dominate: about one muon a second passes through a volume the size of a human head.

## The energy spectrum

The number of cosmic rays falls steeply with energy. Below about a GeV the flux is reduced by the solar wind, which pushes low-energy particles out of the inner Solar System and does so more strongly at solar maximum; the distribution peaks near $300\unit{MeV}$. Above a few GeV the flux follows, to a good approximation, a **power law**. Write $J(>E)$ for the number of particles with energy above $E$ crossing unit area per unit time, counted over the whole sky. A power law means

$$
J(>E) = J_0\left(\frac{E}{E_0}\right)^{-\Gamma},
$$

with a constant integral index $\Gamma$. The differential spectrum, the number per unit energy, is then $\dd N/\dd E \propto E^{-(\Gamma + 1)}$, one power steeper. On a log–log plot a power law is a straight line of slope $-\Gamma$, because $\log J = \text{const} - \Gamma\log E$.

The observed spectrum is not one power law but a few joined ones. Near $4\unit{PeV}$ ($4\times10^{15}\unit{eV}$) it steepens at a feature called the **knee**. Two explanations are discussed: the knee may be the highest energy that galactic accelerators can reach, or the energy above which the Galaxy's magnetic field can no longer hold the particles in. Particles above $10^{18}\unit{eV}$ are called ultra-high-energy cosmic rays. The most energetic one recorded, observed by the Fly's Eye detector in Utah on 15 October 1991, had about $3.2\times10^{20}\unit{eV}$, around $50\unit{J}$.

![Order-of-magnitude flux of cosmic rays above a given energy, from 1 GeV to $10^{20}\unit{eV}$, on log–log axes. The slope of each segment is computed from the four points; dotted lines mark one particle per square metre per year and one per square kilometre per century, and the dashed line marks the knee.](../../../figures/astrophysics/high-energy-astrophysics/cosmic-ray-flux.svg)

**Worked example: reading off the spectral index.** Rounded values of the flux above $E$ are $10^{4}\unit{m^{-2}\,s^{-1}}$ at $1\unit{GeV}$, $1\unit{m^{-2}\,s^{-1}}$ at $1\unit{TeV}$, $10^{-7}\unit{m^{-2}\,s^{-1}}$ at $10\unit{PeV}$ and $10^{-15}\unit{m^{-2}\,s^{-1}}$ at $10^{20}\unit{eV}$. Between two points the integral index is

$$
\Gamma = -\frac{\log_{10}(J_2/J_1)}{\log_{10}(E_2/E_1)}.
$$

From $1\unit{GeV}$ to $1\unit{TeV}$: $\Gamma = 4/3 = 1.33$. From $1\unit{TeV}$ to $10\unit{PeV}$: $\Gamma = 7/4 = 1.75$. From $10\unit{PeV}$ to $10^{20}\unit{eV}$: $\Gamma = 8/4 = 2.0$. The spectrum gets steeper with energy, as the figure shows; the differential indices are about $2.3$, $2.75$ and $3$. These rounded points are too sparse to pin the knee down, and the lowest segment is flattened by solar modulation, but the trend is real. To feel what the numbers mean, convert them: $10^{-7}\unit{m^{-2}\,s^{-1}}\times3.16\times10^{7}\unit{s/yr} \approx 3$ particles per square metre per year above $10\unit{PeV}$, and $10^{-15}\unit{m^{-2}\,s^{-1}}$ is about $3$ per square kilometre per century. This is why the highest energies are studied with enormous arrays: the Pierre Auger Observatory in Argentina spreads $1600$ water tanks over $3000\unit{km^2}$, with $24$ fluorescence telescopes watching the air above them.

## Magnetic confinement

A charged particle of momentum $p$ and charge $Ze$ in a magnetic field $B$ moves on a helix of radius (the gyroradius, or Larmor radius) $r_L = p_\perp/(ZeB)$, where $p_\perp$ is the momentum across the field; *Single-particle motion in fields* derives it. For an ultra-relativistic particle $p \approx E/c$, so with $E$ in electronvolts

$$
r_L \approx \frac{E}{Z\,c\,B}\qquad (E \text{ in eV},\ B \text{ in T},\ r_L \text{ in m}).
$$

Dimensional check: $e\cdot\mathrm{V}/(e\cdot\mathrm{m\,s^{-1}}\cdot\mathrm{T}) = \mathrm{V\,s\,m^{-1}\,T^{-1}} = \mathrm{m}$, since $1\unit{T} = 1\unit{V\,s/m^2}$.

**Worked example.** Spiral galaxies have typical fields of about $1\unit{nT}$ ($10\unit{\mu G}$). A $1\unit{PeV}$ proton then has $r_L = 10^{15}/(3.0\times10^8\times10^{-9}) = 3.3\times10^{15}\unit{m}$, about $0.1$ parsec. That is tiny compared with the Galaxy, which is about a kiloparsec thick, so such a proton is scrambled by the field into a random walk and arrives from all directions: its path does not point back to its source. A $10^{20}\unit{eV}$ proton, in contrast, has $r_L \approx 3.3\times10^{20}\unit{m} \approx 11\unit{kpc}$, larger than the thickness of the disk. The Galaxy cannot hold it, and it is hard to see how a galactic source could have accelerated it. The highest-energy cosmic rays are therefore thought to be extragalactic, and the Auger Observatory has found a large-scale anisotropy in arrival directions above $8\times10^{18}\unit{eV}$ that supports this. The same estimate, read the other way, sets a ceiling on any accelerator: to keep a particle inside while it gains energy, the region must be larger than $r_L$, so $E_\text{max} \sim ZecBL$ for a region of size $L$ and field $B$.

## How cosmic rays are accelerated

Particles cannot be accelerated by a static magnetic field, which does no work. Enrico Fermi's idea was that they gain energy by bouncing off moving magnetic structures. If the scatterers are clouds moving randomly with speed $v$, head-on collisions are slightly more frequent than overtaking ones, and the average fractional gain per bounce is of order $(v/c)^2$: slow, because $v/c$ is small. This is **second-order Fermi acceleration**. Far more efficient is a **shock wave**, for instance the blast wave of a supernova remnant. Magnetic irregularities on both sides scatter particles back and forth across the shock front, and because the fluid on each side approaches the other, every round trip is a head-on collision. The gain per crossing is then of order $v/c$, first order.

The power law comes out of a simple counting argument. Suppose each round trip multiplies a particle's energy by $\beta = 1 + \varepsilon$, and the particle stays for another trip with probability $P$, escaping otherwise. After $k$ trips a particle has energy $E = E_0\beta^k$, and a fraction $P^k$ of the particles are still there. Eliminating $k$, the number with energy above $E$ is

$$
N(>E) = N_0\,P^k = N_0\left(\frac{E}{E_0}\right)^{\ln P/\ln\beta}.
$$

A power law appears whatever the details, with integral index $\Gamma = -\ln P/\ln\beta \approx (1 - P)/\varepsilon$ when both $\varepsilon$ and $1 - P$ are small. For a shock in which the gas flows in at speed $u_1$ and out at $u_2$, kinetic theory gives $\varepsilon \approx \tfrac43(u_1 - u_2)/c$ and an escape probability $1 - P \approx 4u_2/c$ per trip, so

$$
\Gamma \approx \frac{3u_2}{u_1 - u_2} = \frac{3}{r - 1},\qquad r = \frac{u_1}{u_2},
$$

which depends only on the compression ratio $r$, not on the shock speed or the particle. For a strong shock in a monatomic gas, $r = (\gamma + 1)/(\gamma - 1) = 4$ with $\gamma = 5/3$, so $\Gamma = 1$ and the differential spectrum at the source goes as $E^{-2}$. The observed spectrum is steeper, which is usually attributed to the higher-energy particles leaking out of the Galaxy faster. Supernova remnants are the leading candidates for galactic cosmic rays, and other candidates include pulsars, star-forming regions and the supermassive black hole at the Galactic Centre.

## Checks, limits and common mistakes

- **Limit of the shock result.** As $r \to 1$ (no shock) the index $\Gamma = 3/(r - 1) \to \infty$: no particles are accelerated. A larger compression gives a harder spectrum.
- **The GZK limit.** Above about $5\times10^{19}\unit{eV}$ protons can make pions on photons of the cosmic microwave background, losing energy over distances of order $160$ million light-years. This was predicted in 1966; a suppression of the flux is observed near that energy, but whether it is this effect or the accelerators running out is still debated.
- **"Cosmic rays are rays."** They are massive charged particles; high-energy gamma rays and neutrinos from space are studied too, but separately.
- **"They come from the direction they arrive from."** Except at the very highest energies, magnetic fields have scrambled the directions almost completely (only anisotropies of about one part in a thousand survive at TeV energies).
- **Confusing primaries with what reaches the ground.** Detectors at sea level see mostly muons and other secondaries; the primaries are absorbed high in the atmosphere.

## Connections

The particles involved are introduced in [particles and interactions](../../particle-physics/overview/particles-and-interactions.md), and the shocks that accelerate them propagate in an ionised gas, the [plasma state](../../plasma-physics/basic-concepts/plasma-state.md). The gyration that confines cosmic rays is treated in *Single-particle motion in fields*, and the way secondaries lose energy as they cross matter, which is how detectors see them, in *Energy loss and the Bethe-Bloch formula*. The Earth's own field, described in *Geomagnetism*, deflects the low-energy part of the flux and explains the latitude effect that first showed cosmic rays are charged.
