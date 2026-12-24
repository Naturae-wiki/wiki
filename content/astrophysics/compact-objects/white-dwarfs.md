---
id: astrophysics/compact-objects/white-dwarfs
title: White dwarfs
summary: Stellar remnants supported by electron degeneracy pressure, with a maximum mass given by the Chandrasekhar limit.
prerequisites: []
tags: [astrophysics, compact-objects, degeneracy-pressure, chandrasekhar-limit, stellar-remnants]
aliases: [nane bianche, nana bianca, limite di Chandrasekhar]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: White dwarf
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/White_dwarf
    license: CC-BY-SA-4.0
    note: "Typical masses, radii and surface temperatures, composition, progenitor masses, R proportional to M^(-1/3), history (Clark 1862, Fowler 1926), black dwarfs."
  - title: Chandrasekhar limit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chandrasekhar_limit
    license: CC-BY-SA-4.0
    note: "Form of the limit and the constant 2.018236, the two equations of state, Anderson, Stoner and Chandrasekhar, what happens above the limit, Type Ia supernovae."
  - title: Sirius
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sirius
    license: CC-BY-SA-4.0
    note: "Mass, radius and temperature of Sirius B used in the worked example and in the figure; distance of the system."
---

A **white dwarf** is what is left of a star like the Sun when it has run out of nuclear fuel: an object with roughly the mass of the Sun squeezed into roughly the volume of the Earth. No fusion goes on inside it, so it cannot hold itself up the way an ordinary star does, by the thermal pressure of a hot gas that is kept hot by its own energy source. What resists gravity is instead a purely quantum effect, the **degeneracy pressure** of its electrons, which would be there even at zero temperature. This support has two striking consequences, derived below: a more massive white dwarf is *smaller*, and above a certain mass, the **Chandrasekhar limit**, no white dwarf can exist at all.

## What a white dwarf is

Stars with initial masses up to about $8$ to $10$ solar masses, which is more than $97$ per cent of the stars in the Milky Way, end as white dwarfs. Late in its life such a star sheds its outer layers and exposes its core, most often a mixture of carbon and oxygen (oxygen and neon for the heaviest progenitors) that never became hot enough to burn further. The remnant only cools: it shines by radiating its stored heat, from surface temperatures above $10^5\unit{K}$ down to a few thousand kelvin over billions of years. Most observed white dwarfs lie between $8000$ and $40\,000\unit{K}$.

Measured masses cluster between $0.5$ and $0.7\,M_\odot$ (the solar mass is $M_\odot = 1.988\times10^{30}\unit{kg}$) and radii are about $1$ to $2$ per cent of the Sun's $R_\odot = 6.957\times10^{8}\unit{m}$. The nearest one is Sirius B, the faint companion of Sirius at $8.6$ light-years, first seen by Alvan Clark in 1862. That a star could be white-hot yet so faint, hence tiny and enormously dense, was a puzzle until R. H. Fowler applied the new quantum statistics of electrons to it in 1926.

## Degeneracy pressure

At white-dwarf densities atoms are crushed together and fully ionized: the nuclei carry almost all the mass, and the electrons form a gas that fills the whole star. Electrons obey the **Pauli exclusion principle**: no two of them can occupy the same quantum state. In a volume $V$ the number of states with momentum of magnitude between $p$ and $p+\dd p$ is $V p^2\,\dd p/(\pi^2\hbar^3)$, counting both spin directions ($\hbar = 1.055\times10^{-34}\unit{J\,s}$ is the reduced Planck constant). A cold gas fills the lowest states first, up to the **Fermi momentum** $p_\text{F}$ fixed by the electron number density $n$:

$$
n = \int_0^{p_\text{F}} \frac{p^2\,\dd p}{\pi^2\hbar^3} = \frac{p_\text{F}^3}{3\pi^2\hbar^3}
\quad\Longrightarrow\quad p_\text{F} = \hbar\,(3\pi^2 n)^{1/3}.
$$

Squeezing the gas raises $n$ and forces electrons into states of higher momentum, whatever the temperature. Their motion exerts a pressure given by the same kinetic argument as for an ordinary gas, [momentum transfer to a wall](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md): $P = \tfrac13 \int p\,v\,\dd n$, with $v$ the speed of an electron of momentum $p$.

**Slow electrons** ($p_\text{F} \ll m_e c$, with $m_e = 9.109\times10^{-31}\unit{kg}$): $v = p/m_e$, so

$$
P = \frac{1}{3}\int_0^{p_\text{F}} \frac{p^2}{m_e}\,\frac{p^2\,\dd p}{\pi^2\hbar^3}
= \frac{p_\text{F}^5}{15\pi^2 m_e\hbar^3}
= \frac{(3\pi^2)^{2/3}}{5}\,\frac{\hbar^2}{m_e}\,n^{5/3} \equiv K_1\, n^{5/3}.
$$

**Ultra-relativistic electrons** ($p_\text{F} \gg m_e c$): $v \approx c$, so

$$
P = \frac{1}{3}\int_0^{p_\text{F}} p\,c\,\frac{p^2\,\dd p}{\pi^2\hbar^3}
= \frac{c\,p_\text{F}^4}{12\pi^2\hbar^3}
= \frac{(3\pi^2)^{1/3}}{4}\,\hbar c\; n^{4/3} \equiv K_2\, n^{4/3}.
$$

Numerically $K_1 = 2.34\times10^{-38}\unit{Pa\,m^5}$ and $K_2 = 2.45\times10^{-26}\unit{Pa\,m^4}$. Neither expression contains the temperature, unlike the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) $P = n k_\text{B} T$: this is why a white dwarf can cool without shrinking. The mass density follows from $n$ through the number of nucleons per electron, $\mu_e$: $\rho = \mu_e m_u n$, with $m_u = 1.661\times10^{-27}\unit{kg}$ the atomic mass unit and $\mu_e = 2$ for helium, carbon and oxygen. The two regimes meet where $K_1 n^{5/3} = K_2 n^{4/3}$, at $p_\text{F} = 1.25\,m_e c$, which for $\mu_e = 2$ is $\rho \approx 4\times10^{9}\unit{kg/m^3}$.

## Mass, radius and the Chandrasekhar limit

A star of mass $M$ and radius $R$ is in **hydrostatic equilibrium** when the pressure at each depth carries the weight of the layers above. As an estimate, the central pressure must support a column of height $R$, mean density $\bar\rho \sim M/R^3$ and gravitational acceleration $g \sim GM/R^2$, where $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$:

$$
P_\text{c} \sim \bar\rho\, g\, R \sim \frac{G M^2}{R^4}.
$$

With slow electrons, $P \sim K_1\,(M/\mu_e m_u R^3)^{5/3}$. Setting this equal to $GM^2/R^4$, the left side scales as $R^{-5}$ and the right as $R^{-4}$, so a balance always exists:

$$
R \sim \frac{K_1}{G\,(\mu_e m_u)^{5/3}\,M^{1/3}} .
$$

The radius *decreases* as $M^{-1/3}$: adding mass needs more pressure, which only a higher density can supply. With ultra-relativistic electrons, $P \sim K_2\,(M/\mu_e m_u R^3)^{4/3}$ scales as $R^{-4}$, exactly like gravity. The radius cancels, and balance is possible for one mass only:

$$
M \sim \left(\frac{K_2}{G}\right)^{3/2}\frac{1}{(\mu_e m_u)^2}
\;\propto\; \left(\frac{\hbar c}{G}\right)^{3/2}\frac{1}{(\mu_e m_u)^2}.
$$

Solving the equilibrium equations exactly for $P = K_2 n^{4/3}$ fixes the numerical factor and gives the **Chandrasekhar limit**

$$
M_\text{Ch} = \frac{\omega\sqrt{3\pi}}{2}\left(\frac{\hbar c}{G}\right)^{3/2}\frac{1}{(\mu_e m_u)^2}
\approx 1.46\left(\frac{2}{\mu_e}\right)^2 M_\odot ,
$$

where $\omega \approx 2.018$ is a pure number from the density profile. (Some texts put the mass of the hydrogen atom in place of $m_u$, which gives $1.43\,M_\odot$; the value usually quoted is about $1.44\,M_\odot$.) As $M$ approaches $M_\text{Ch}$ the star shrinks, its electrons become ever more relativistic, and the radius tends to zero: beyond it, electron degeneracy pressure loses to gravity at every radius. The figure shows the exact relation, obtained by integrating hydrostatic equilibrium with the pressure of a degenerate gas valid at all speeds: it follows the $M^{-1/3}$ law at low mass, bends below it as the electrons speed up, and drops to zero at the limit.

![Mass-radius relation of cold white dwarfs with two nucleons per electron. Solid: exact degenerate electron gas. Dashed: slow electrons only, $R \propto M^{-1/3}$. Dash-dotted vertical line: the Chandrasekhar limit. Square: measured mass and radius of Sirius B. Dotted: the radius of the Earth.](../../../figures/astrophysics/compact-objects/white-dwarf-mass-radius.svg)

**Dimensional check.** $K_1 \propto \hbar^2/m_e$ has units $\mathrm{kg\,m^4\,s^{-2}}$ and $G\,m_u^{5/3}M^{1/3}$ has units $\mathrm{m^3\,kg\,s^{-2}}$, so their ratio is a length. In the limit, $\hbar c/G$ has units of $\mathrm{kg^2}$, so $(\hbar c/G)^{3/2}/m_u^2$ is a mass; its value is $1.88\,M_\odot$. A star's mass scale is set by fundamental constants alone.

**Limiting cases.** For $\hbar \to 0$ both $K_1$ and $M_\text{Ch}$ vanish: without quantum mechanics a cold star has no support. For $c \to \infty$ the limit disappears, $M_\text{Ch}\to\infty$: the maximum mass exists because electrons cannot move faster than light.

**History.** W. Anderson (1929) and E. C. Stoner (1930) found that relativity implies a maximum mass; S. Chandrasekhar, starting in 1930, derived the limit with the full equilibrium equations in papers published from 1931 to 1935.

## Worked example: Sirius B

Sirius B has $M = 1.018\,M_\odot = 2.02\times10^{30}\unit{kg}$ and a measured radius $R = 5634\unit{km}$, smaller than the Earth's $6371\unit{km}$.

- **Mean density:** $\bar\rho = M/(\tfrac43\pi R^3) = 2.02\times10^{30}/7.49\times10^{20} = 2.7\times10^{9}\unit{kg/m^3}$, about $2.7$ tonnes per cubic centimetre.
- **Surface gravity:** $g = GM/R^2 = 4.3\times10^{6}\unit{m/s^2}$, over $400\,000$ times the Earth's.
- **Electrons:** $n = \bar\rho/(2m_u) = 8.1\times10^{35}\unit{m^{-3}}$, so $p_\text{F} = \hbar(3\pi^2 n)^{1/3} = 1.1\,m_e c$. The electrons are neither slow nor ultra-relativistic, and their kinetic energy at the Fermi momentum, $m_e c^2\big(\sqrt{1+1.1^2}-1\big) \approx 250\unit{keV}$, dwarfs the thermal energy $k_\text{B}T \approx 0.9\unit{keV}$ of even a $10^{7}\unit{K}$ interior. The gas is degenerate, and treating it as cold is justified.
- **Radius from the theory:** the slow-electron law gives $8830\unit{km}$ for this mass, too large by more than half. The exact relation of the figure gives $5580\unit{km}$, within $1$ per cent of the measured value.

For a typical $0.6\,M_\odot$ white dwarf the same model gives $R = 8840\unit{km} = 0.0127\,R_\odot$, a mean density of $4\times10^{8}\unit{kg/m^3}$ and $p_\text{F} \approx 0.6\,m_e c$ at that density.

## Common mistakes

- **"It is held up by heat."** The pressure is almost independent of temperature. Cooling a $0.6\,M_\odot$ white dwarf from $16\,000\unit{K}$ to $8000\unit{K}$ halves its temperature but shrinks it by only about $5$ per cent.
- **"More mass, bigger star."** The opposite holds for degenerate objects: $R \propto M^{-1/3}$ at low mass, and steeper near the limit.
- **Trusting the scaling estimates for numbers.** Dropping the numerical factors gives $R \sim 4500\unit{km}$ instead of $10\,500\unit{km}$ for $0.6\,M_\odot$ with slow electrons, and $M \sim 0.3\,M_\odot$ instead of $1.46\,M_\odot$ for the limit. The scalings are right; the factors come only from solving the equilibrium equations.
- **Treating the limit as exact for real stars.** $M_\text{Ch}$ depends on composition through $\mu_e^{-2}$, and the model ignores temperature, rotation and the electric interaction between electrons and nuclei.
- **"White" as a colour.** The name is historical. White dwarfs range from blue-white when young to red when old; one that has cooled until it no longer shines would be a *black dwarf*, and the universe is thought to be too young to contain any.

## Connections

The pressure calculation is the kinetic theory of [pressure from molecular motion](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md) with the momentum distribution dictated by the exclusion principle instead of by temperature, and the weight to be supported follows from [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md).

What happens above the limit leads to the rest of this section. A carbon-oxygen white dwarf that gains mass from a companion star and approaches $M_\text{Ch}$ ignites its carbon and is destroyed in a *Type Ia supernova*. A stellar core that exceeds the limit collapses until electrons are absorbed by protons and the matter becomes mostly neutrons. Neutrons obey the exclusion principle too, and the argument of this page can be repeated with $m_e \to m_n$ and $\mu_e \to 1$: the slow-particle radius shrinks by the factor $(m_e/m_n)\,2^{5/3} \approx 1/580$, from about $7900\unit{km}$ to about $14\unit{km}$ for $1.4\,M_\odot$. This crude estimate, which ignores nuclear forces and general relativity, already gives the right size for *neutron stars*, which have a maximum mass of their own; above it the collapse continues to a *black hole*.
