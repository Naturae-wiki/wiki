---
id: particle-physics/beyond-the-standard-model/dark-matter
title: "Dark matter"
summary: "Non-luminous matter inferred from gravitational effects, with particle candidates such as WIMPs."
prerequisites: [particle-physics/overview/particles-and-interactions]
tags: [particle-physics, dark-matter, wimp, freeze-out, direct-detection]
aliases: [materia oscura, particelle di materia oscura, WIMP]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: "Dark matter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dark_matter"
    license: "CC-BY-SA-4.0"
    note: "Share of dark matter, cold/warm/hot classification, candidate list, axion proposal (1978) and mass scale, direct, indirect and collider searches, ADMX."
  - title: "Weakly interacting massive particle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Weakly_interacting_massive_particle"
    license: "CC-BY-SA-4.0"
    note: "Definition of a WIMP, required annihilation cross-section of about 3e-26 cm^3/s, freeze-out, detection techniques, LZ 2023 limit, neutrino floor, DAMA."
  - title: "Lambda-CDM model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lambda-CDM_model"
    license: "CC-BY-SA-4.0"
    note: "Planck 2018 values of the cold dark matter and total matter densities."
  - title: "Milky Way"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Milky_Way"
    license: "CC-BY-SA-4.0"
    note: "Local dark matter density of about 0.35 GeV per cubic centimetre and the rotation speed of about 220 km/s."
---

About five-sixths of the matter in the universe is not made of any particle listed in [particles and interactions](../overview/particles-and-interactions.md). It is called **dark matter** because it neither emits nor absorbs light; it is known only through its gravity, which holds galaxies and clusters of galaxies together and shaped the growth of all cosmic structure. For particle physics this is one of the clearest signs that the Standard Model is incomplete: something exists, in large amounts, that the model does not contain. This page asks what kind of particle it could be, explains the best-studied idea, a heavy particle left over from the hot early universe (a **WIMP**), and shows how such a particle is searched for. The astronomical observations themselves are the subject of *evidence for dark matter*.

Two numbers from those observations are needed here. Measurements of the cosmic microwave background give the density of dark matter averaged over the universe, expressed as a fraction of a reference density and written $\Omega_c h^2 = 0.120 \pm 0.001$ ($84\%$ of all matter). And models of the mass distribution of our Galaxy give its density near the Sun: about $0.35\unit{GeV}$ of mass-energy per cubic centimetre, a third of a proton mass.

## Why no known particle will do

The observations require a particle that is electrically neutral (or it would interact with light), free of the strong interaction (or it would bind to nuclei and collide like gas), stable over the age of the universe, and **cold**: moving slowly when galaxies began to form, since fast particles stream out of small clumps and erase them. Run through the Standard Model list: quarks, charged leptons and the $W$ are charged; gluons and quarks feel the strong force; the $Z$, the Higgs boson and all heavy particles decay in a tiny fraction of a second; photons are massless. Only neutrinos remain: neutral, stable, weakly interacting. They fail on two counts.

**Too little.** The thermal history of the universe leaves about $112$ neutrinos per cubic centimetre of each of the three kinds. The reference (critical) density is $\rho_c = 1.054\times10^{4}\,h^2\unit{eV/cm^3}$, so neutrinos with masses $m_i$ contribute

$$
\Omega_\nu h^2 = \frac{112\unit{cm^{-3}} \times \sum_i m_i}{1.054\times10^{4}\unit{eV\,cm^{-3}}} = \frac{\sum_i m_i}{94\unit{eV}} .
$$

With each mass below about $1\unit{eV}$, $\Omega_\nu h^2 < 3/94 = 0.03$, about a quarter of what is needed at most.

**Too fast.** Such light particles moved at nearly the speed of light when structures started to grow; they are **hot** dark matter and would have smoothed out everything smaller than superclusters of galaxies.

Dark matter therefore calls for at least one new particle.

## A relic of the early universe: freeze-out

Suppose a new stable particle $\chi$ of mass $m$ exists and can annihilate in pairs into ordinary particles, $\chi\chi \to$ Standard Model, with the reverse reaction also possible. In the hot early universe, at temperature $T$ with $kT \gg mc^2$, both directions are fast and $\chi$ is about as abundant as photons. Three things then happen as the universe expands and cools.

1. When $kT$ drops below $mc^2$, ordinary particles no longer have the energy to create $\chi$ pairs, but annihilation continues. The number density $n$ falls steeply, following the equilibrium law $n_\text{eq} \propto (mT)^{3/2} e^{-mc^2/kT}$.
2. Annihilation needs two $\chi$ to meet. The rate per particle is $\Gamma = n\langle\sigma v\rangle$, where $\sigma$ is the annihilation cross-section, $v$ the relative speed and the brackets a thermal average. As $n$ collapses, $\Gamma$ falls below the expansion rate $H$ of the universe: a particle then no longer finds a partner within the age of the universe.
3. From that moment, **freeze-out**, the number of $\chi$ in a volume expanding with the universe stays fixed. They are still here.

**Estimate.** Use natural units ($\hbar = c = k = 1$, energies in GeV). In the early universe $H = 1.66\sqrt{g_*}\,T^2/M_\text{Pl}$, with $M_\text{Pl} = 1.22\times10^{19}\unit{GeV}$ the Planck mass and $g_*$ the number of relativistic particle states (about $90$ at temperatures of a few GeV). The quantity that stays constant after freeze-out is the ratio $Y = n/s$ of the number density to the entropy density $s = (2\pi^2/45)\,g_* T^3$, because both dilute in the same way. Setting $n\langle\sigma v\rangle = H$ at the freeze-out temperature $T_f = m/x_f$:

$$
Y = \frac{H(T_f)}{\langle\sigma v\rangle\, s(T_f)} = \frac{1.66\sqrt{g_*}\,T_f^2/M_\text{Pl}}{\langle\sigma v\rangle\,(2\pi^2/45)\,g_* T_f^3} = \frac{3.78\; x_f}{\sqrt{g_*}\; M_\text{Pl}\; m\; \langle\sigma v\rangle} .
$$

Today the entropy density is $s_0 = 2890\unit{cm^{-3}}$, so the mass density is $m Y s_0$ and

$$
\Omega_\chi h^2 = \frac{m\,Y s_0}{\rho_c/h^2} = \frac{3.78\; x_f\; s_0}{\sqrt{g_*}\; M_\text{Pl}\; \langle\sigma v\rangle\; (\rho_c/h^2)} .
$$

The mass has cancelled, apart from a weak dependence through $x_f$: because of the exponential in $n_\text{eq}$, the condition $n_\text{eq}\langle\sigma v\rangle = H$ gives $x_f \approx 20$ to $30$ for a wide range of masses. The relic density is **inversely proportional to the annihilation cross-section**: particles that annihilate more efficiently survive in smaller numbers.

**Worked example.** Take $m = 100\unit{GeV}$ and $\langle\sigma v\rangle = 3\times10^{-26}\unit{cm^3/s}$. Converting with $\hbar c = 1.973\times10^{-14}\unit{GeV\,cm}$ and $c = 3.00\times10^{10}\unit{cm/s}$, $\langle\sigma v\rangle = 3\times10^{-26} / [(1.973\times10^{-14})^2 \times 3.00\times10^{10}] = 2.57\times10^{-9}\unit{GeV^{-2}}$. Solving the freeze-out condition numerically gives $x_f = 25.6$, that is $T_f \approx 3.9\unit{GeV}$. Then

$$
Y = \frac{3.78 \times 25.6}{\sqrt{90} \times 1.22\times10^{19} \times 100 \times 2.57\times10^{-9}} = 3.3\times10^{-12},
\qquad
\Omega_\chi h^2 = \frac{100\unit{GeV} \times 3.3\times10^{-12} \times 2890\unit{cm^{-3}}}{1.054\times10^{-5}\unit{GeV\,cm^{-3}}} = 0.09 .
$$

A full numerical solution of the rate equation, shown in the figure, gives $0.08$. Both are close to the observed $0.120$: a cross-section of about $3\times10^{-26}\unit{cm^3/s}$ is what a thermal relic needs.

![Freeze-out of a particle of mass 100 GeV. The abundance $Y = n/s$ follows the falling equilibrium curve (dashed) until annihilations become slower than the expansion, then stays constant. Curves for three annihilation cross-sections; the band marks the abundance that gives the observed dark matter density.](../../../figures/particle-physics/beyond-the-standard-model/wimp-freeze-out.svg)

In the figure time runs to the right. The three curves leave equilibrium at nearly the same $x$, but a cross-section ten times larger leaves an abundance about nine times smaller (not quite ten, because it freezes out slightly later).

**Checks.** Dimensions, in natural units: $Y$ is a pure number, since $x_f$ and $g_*$ are numbers and $M_\text{Pl}\, m\,\langle\sigma v\rangle$ has dimensions of energy $\times$ energy $\times$ energy$^{-2}$. Limits: for $\langle\sigma v\rangle \to 0$ the particles never annihilate and far too many survive; for a very large cross-section almost none are left.

**The WIMP coincidence.** On dimensional grounds a particle of mass $m$ interacting with a coupling strength $\alpha$ has $\langle\sigma v\rangle \sim \alpha^2/m^2$. Setting this equal to $2.57\times10^{-9}\unit{GeV^{-2}}$ with $\alpha \approx 0.03$, typical of the weak interaction, gives $m \approx 600\unit{GeV}$: the mass scale of the $W$, $Z$ and Higgs bosons, within an order of magnitude. A stable particle with weak-scale mass and weak-scale interactions, a **weakly interacting massive particle** or WIMP, would thus be produced in about the right amount with no further assumption. Theories that extend the Standard Model near that scale, such as supersymmetry, often contain such a particle.

## Other candidates

- **Axions.** Very light bosons, proposed in 1978 for a reason unrelated to dark matter (a puzzle about the symmetries of the strong interaction). With masses around a millionth of an electronvolt or somewhat above they could be all of the dark matter. Although light, they would be cold: they are not thermal relics but are produced essentially at rest, as a coherent field. They are searched for through their conversion into microwave photons in a strong magnetic field; see *axions*.
- **Sterile neutrinos.** Neutral fermions without even the weak interaction, heavier than the known neutrinos; depending on their mass they would be warm dark matter.
- **Primordial black holes**, formed in the early universe, are a non-particle alternative; whether they can supply all of the dark matter is still debated.

## How WIMPs are searched for

The interaction that sets the relic density implies three ways to look, corresponding to three directions of the same reaction.

**Direct detection: $\chi$ scatters off a nucleus.** The halo of our Galaxy is a gas of $\chi$ particles through which the Earth moves at about $v = 220\unit{km/s}$, the Sun's orbital speed. For $m = 100\unit{GeV}$ the local density $0.35\unit{GeV/cm^3}$ means $3.5$ particles per litre and a flux $n v = 3.5\times10^{-3}\unit{cm^{-3}} \times 2.2\times10^{7}\unit{cm/s} \approx 8\times10^{4}$ per square centimetre per second. Very rarely one should strike a nucleus, which recoils. In a head-on [elastic collision](../../mechanics/newtonian-dynamics/elastic-collisions.md) with a nucleus of mass $m_N$ at rest, the nucleus leaves with speed $2mv/(m + m_N)$, so the largest recoil energy is

$$
E_\text{max} = \frac12 m_N \left(\frac{2mv}{m+m_N}\right)^2 = \frac{2\mu^2 v^2}{m_N}, \qquad \mu = \frac{m\, m_N}{m + m_N}.
$$

For xenon ($m_N = 122\unit{GeV}$) and $m = 100\unit{GeV}$: $\mu = 55.0\unit{GeV}$, $v/c = 7.3\times10^{-4}$, and $E_\text{max} = 2 \times 55.0^2 \times (7.3\times10^{-4})^2 / 122\unit{GeV} = 2.7\times10^{-5}\unit{GeV} = 27\unit{keV}$. **Check:** when the masses are nearly equal, a head-on collision hands over almost all the kinetic energy, and indeed $\tfrac12 m v^2 = 27\unit{keV}$. For $m = 10\unit{GeV}$ the same formula gives only $0.75\unit{keV}$: light WIMPs are hard to see with heavy targets. Detectors must therefore register recoils of a few keV in tonnes of material, deep underground to escape cosmic rays. The most sensitive use liquid xenon. None has found a signal: in 2023 the LZ experiment excluded, for $m = 36\unit{GeV}$, cross-sections on a single nucleon above $9.2\times10^{-48}\unit{cm^2}$. For comparison, at that limit a tonne of xenon would record only a few collisions per year. Experiments are now approaching the level at which neutrinos from the Sun and the atmosphere produce the same kind of recoil.

**Indirect detection: $\chi\chi$ annihilate.** Where dark matter is dense, such as the centre of the Galaxy, annihilations would still occur and yield gamma rays, neutrinos or antiparticles, which telescopes look for above the astrophysical backgrounds.

**Production: ordinary particles make $\chi\chi$.** At the Large Hadron Collider a pair of $\chi$ would leave the detector unseen, like neutrinos, and show up as momentum missing from the balance transverse to the beams.

## Common mistakes

- **"Dark matter is dark like dust or black holes made from stars."** It is not ordinary matter at all: the amount of ordinary matter is measured separately and is too small.
- **"WIMPs interact only through gravity."** A WIMP by definition also has a weak-strength interaction; that is what makes freeze-out and the searches possible. Dark matter in general, however, need not have one.
- **"A larger cross-section gives more dark matter."** The opposite: $\Omega_\chi \propto 1/\langle\sigma v\rangle$.
- **"No WIMP has been found, so dark matter does not exist."** The null results exclude ranges of mass and cross-section for one class of candidates. The gravitational evidence does not depend on them.
- **"Cold means low temperature today."** It means non-relativistic when structure formed. Axions are extremely light and still cold.

## Connections

This page builds on the list of particles and forces in [particles and interactions](../overview/particles-and-interactions.md), and uses [elastic collisions](../../mechanics/newtonian-dynamics/elastic-collisions.md) for the recoil energy. The astronomical case is made in *evidence for dark matter*, and the wider range of proposals is surveyed in *dark matter candidates*. The page *axions* develops the main alternative to WIMPs introduced above.
