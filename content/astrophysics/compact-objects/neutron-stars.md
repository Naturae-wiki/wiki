---
id: astrophysics/compact-objects/neutron-stars
title: Neutron stars
summary: Ultra-dense stellar remnants supported by neutron degeneracy pressure and nuclear forces.
prerequisites: [astrophysics/compact-objects/white-dwarfs]
tags: [astrophysics, compact-objects, degeneracy-pressure, nuclear-matter, general-relativity, maximum-mass]
aliases: [stelle di neutroni, stella di neutroni, limite di Tolman-Oppenheimer-Volkoff]
references:
  - title: Neutron star
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Neutron_star
    license: CC-BY-SA-4.0
    note: Checked masses, NICER radii, density and field ranges, the TOV limit and its first 0.7 solar mass estimate, heaviest pulsars, fastest spin, cooling, and the history (1933, 1967, 2017).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take more mass than the Sun has and pack it into a ball the size of a city. That is a **neutron star**: the crushed core of a massive star, left behind by a supernova. Its matter is as dense as an atomic nucleus, and in a sense it is one enormous nucleus, of some $10^{57}$ particles, held together by gravity and not by the nuclear force. It stands to [white dwarfs](white-dwarfs.md) as they stand to ordinary stars. The electrons have lost the contest with gravity, and neutrons have taken over the job of holding the star up. But there are two new ingredients. Neutrons repel each other strongly when squeezed, and gravity is so intense that Newton's law is no longer good enough.

## How neutrons come to dominate

When a massive star has built an iron core, fusion can give no more energy. The core is supported by degenerate electrons, just like a white dwarf, and as it grows towards the Chandrasekhar limit it contracts and its electrons become very energetic. Then a new reaction opens:

$$
e^-+p\to n+\nu_e .
$$

The neutron is heavier than the proton by $1.293\unit{MeV}$ in energy units, and the electron brings $0.511\unit{MeV}$ of rest energy, so a free proton can capture an electron only if the electron has at least $1.293-0.511 = 0.782\unit{MeV}$ of kinetic energy. In a degenerate gas the Fermi momentum $p_\text F = \hbar(3\pi^2n)^{1/3}$ grows with the number density $n$, and this energy is reached at about $10^{10}\unit{kg/m^3}$. Protons bound in iron need more. Each capture removes an electron and its pressure, so the core shrinks further, and more captures follow. The core falls inwards in a fraction of a second, until the neutrons touch.

**Why do the neutrons not decay?** A free neutron turns into a proton, an electron and an antineutrino in about 15 minutes. In dense matter the electron has nowhere to go: all states up to the Fermi energy are taken, and the decay does not give enough energy to reach an empty one. Matter settles where neither reaction gains energy, that is, where the energies needed to add one particle (the *chemical potentials*, including rest energy) balance:

$$
\mu_n = \mu_p+\mu_e .
$$

For ideal gases with equal numbers of protons and electrons, at $0.16$ nucleons per cubic femtometre (the density inside ordinary nuclei), solving this equation gives a proton fraction of only $0.5$ percent. Nuclear forces raise it to several percent, but the star remains mostly neutrons.

## Size from the degenerate neutron gas

Repeat the white dwarf argument with neutrons. For slow degenerate particles of mass $m$, one per mass $\mu m_\text u$ of matter, hydrostatic equilibrium gave

$$
R\propto\frac{\hbar^2}{G\,m\,(\mu m_\text u)^{5/3}M^{1/3}} .
$$

In a white dwarf $m = m_e$ and $\mu = 2$. Now the particles that supply the pressure also supply the mass, so $m = m_n$ and $\mu\approx1$. The radius shrinks by

$$
\frac{m_e}{m_n}\,2^{5/3} = \frac1{1839}\times3.17 \approx \frac1{580}.
$$

With its exact numerical factor, the formula gives $R = 13.5\unit{km}$ for $M = 1.4\,M_\odot$. Measured radii are about $12\unit{km}$.

This closeness is partly luck. The model leaves out two large effects of opposite sign, as the figure shows. Einstein's gravity is stronger and shrinks the star. Nuclear repulsion stiffens the matter and swells it.

## Gravity beyond Newton and the maximum mass

General relativity replaces the hydrostatic equation of a non-rotating star with the **Tolman–Oppenheimer–Volkoff** (TOV) equation:

$$
\frac{\dd P}{\dd r} = -\frac{G\left(\rho+P/c^2\right)\left(m+4\pi r^3P/c^2\right)}{r^2\left(1-2Gm/rc^2\right)},
\qquad \frac{\dd m}{\dd r} = 4\pi r^2\rho .
$$

Here $P$ is the pressure, $\rho$ the energy density divided by $c^2$, and $m(r)$ the mass inside radius $r$. We take the equation as given; its three corrections can be read directly. Pressure adds to the inertia being held up, pressure adds to the source of gravity, and curved space strengthens the pull. All three make $|\dd P/\dd r|$ larger. For $c\to\infty$ they vanish and Newton's $-Gm\rho/r^2$ returns.

The first two are decisive for a heavy star. In Newtonian theory more pressure always helps. Here pressure itself attracts, so beyond some mass any increase in central density makes the pull grow more than the support. There is a maximum mass, whatever the matter is made of.

Its value does depend on the matter. For a gas of free neutrons, integrating the equation numerically, as J. R. Oppenheimer and George Volkoff did in 1939, gives only $0.71\,M_\odot$. That is less than the mass of nearly every neutron star measured. Neutron stars therefore *cannot* be held up by degeneracy pressure alone. The repulsion between neutrons closer than about $1\unit{fm}$ is essential. With one widely used model of nuclear matter the figure's solid curve peaks at $2.05\,M_\odot$. It is not the last word: at $2\,M_\odot$ its radius is somewhat below the observed one.

![Mass against radius for non-rotating neutron stars. Dotted: free neutrons with Newtonian gravity. Dashed: free neutrons with the TOV equation, which cannot exceed 0.71 solar masses. Solid: one model with nuclear forces, which reaches 2.05 solar masses. The parts to the left of each maximum are unstable. Squares with bars: radii deduced from X-ray observations. In the shaded corner the star would lie inside its own Schwarzschild radius](../../../figures/astrophysics/compact-objects/neutron-star-mass-radius.svg)

Nobody can compute the pressure of matter at several times nuclear density with certainty, so the true maximum is found by observation. The pulsar PSR J0348+0432 has $2.01\pm0.04\,M_\odot$, which rules out every model whose maximum is lower, and PSR J0952−0607 may reach $2.35\pm0.17$. The neutron star merger seen in gravitational waves in 2017 suggests a limit near $2.2\,M_\odot$ without rotation. Current estimates run from $2.2$ to $2.9\,M_\odot$. A heavier remnant becomes a *black hole*.

## Worked example: a typical neutron star

Take $M = 1.4\,M_\odot = 2.78\times10^{30}\unit{kg}$ and $R = 12\unit{km}$.

- **Density.** $\bar\rho = M/(\tfrac43\pi R^3) = 3.8\times10^{17}\unit{kg/m^3}$, some $1.7$ times the density of nuclei, $2.3\times10^{17}\unit{kg/m^3}$. Five millilitres would have a mass of two billion tonnes.
- **Degeneracy.** The number density is $n = \bar\rho/m_n = 2.3\times10^{44}\unit{m^{-3}}$, so $p_\text F = 0.40\,m_nc$ and the Fermi energy is $p_\text F^2/2m_n\approx74\unit{MeV}$, equivalent to $9\times10^{11}\unit K$. The interior is born at $10^{11}$ to $10^{12}\unit K$ and drops within years to much less than this, so the star is *cold* in the quantum sense while its surface still emits X-rays.
- **Compactness.** The Schwarzschild radius is $R_\text S = 2GM/c^2 = 4.1\unit{km}$ and $R_\text S/R = 0.34$. For the Sun this ratio is $4\times10^{-6}$. The escape velocity is $c\sqrt{0.34} = 0.59\,c$.
- **Time and light.** A clock on the surface runs slow, for a distant observer, by the factor $\sqrt{1-R_\text S/R} = 0.81$. Light leaving the surface is redshifted by $z = 1/0.81-1 = 0.24$.
- **Surface gravity.** $g = GM/(R^2\sqrt{1-R_\text S/R}) = 1.6\times10^{12}\unit{m/s^2}$, against Newton's $1.3\times10^{12}$.
- **Energy of formation.** As a rough Newtonian estimate for uniform density, $\tfrac35GM^2/R = 2.6\times10^{46}\unit J$, about 10 percent of $Mc^2$. The Sun would need two thousand billion years to radiate as much. Nearly all of it leaves as neutrinos within some tens of seconds, which is why supernovae are neutrino sources.

## Inside, outside and spinning

From the surface inwards models find an atmosphere only centimetres thick, a solid **crust** of nuclei and electrons, about a kilometre deep, and the **core**. As the density in the crust rises, the nuclei become richer in neutrons. Beyond roughly $4\times10^{14}\unit{kg/m^3}$ (the *neutron drip*) neutrons leak out of them and fill the space between. The core is a liquid of neutrons, probably superfluid, with a few protons and electrons. Whether the innermost part holds something more exotic, such as free quarks, is not known.

**Rotation.** In the collapse, a core that keeps its angular momentum $\propto MR^2\Omega$ spins up in the ratio of the radii squared. Shrinking from $1500$ to $12\unit{km}$ multiplies the spin rate by $15\,600$: a period of 1000 seconds becomes $0.06\unit s$. There is a limit. Matter at the equator stays bound only if the centripetal acceleration does not exceed gravity, $4\pi^2R/P^2\le GM/R^2$, so

$$
P_\text{min}\approx2\pi\sqrt{\frac{R^3}{GM}} = 0.6\unit{ms}
$$

for our example (Newtonian, and neglecting the bulge of the equator, which lengthens it). The fastest known neutron star turns 716 times a second, with $P = 1.4\unit{ms}$. White dwarfs are far too large to rotate so fast, and this was a decisive clue to what pulsars are.

**Magnetic field.** If the field is carried with the gas, its flux $\propto BR^2$ is conserved, and $B$ too grows by about $10^4$. Observed fields are from $10^4$ to $10^{11}\unit T$.

**History.** Walter Baade and Fritz Zwicky proposed neutron stars, and their birth in supernovae, in December 1933, less than two years after the neutron was discovered. The first was recognised after Jocelyn Bell and Antony Hewish found a *pulsar* in 1967.

## Common mistakes and limits

- **"Held up by neutron degeneracy, like a white dwarf with neutrons."** Only partly: the free-neutron limit of $0.71\,M_\odot$ shows that nuclear repulsion is indispensable.
- **Using the Chandrasekhar limit.** The formula with $\mu = 1$ would give about $5.8\,M_\odot$ for neutrons, much too large, because it ignores relativity in gravity.
- **"Made only of neutrons."** The few percent of protons and electrons matter: they carry the currents that support the magnetic field.
- **Expecting $R\propto M^{-1/3}$.** In models with nuclear forces, like the solid curve, the radius changes little over most of the mass range.
- **Assumptions of the curves.** Zero temperature and no rotation. Fast rotation can raise the maximum mass by up to about a fifth.

## Connections

The page repeats the reasoning of [white dwarfs](white-dwarfs.md) one step deeper. *Pulsars* are neutron stars seen through their rotating beams, *astrophysical black holes* lie beyond the maximum mass, and *accretion* onto a neutron star turns about a fifth of the infalling rest energy into radiation, since $1-0.81 = 0.19$.
