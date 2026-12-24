---
id: statistical-mechanics/quantum-statistics/compact-stars
title: Compact stars
summary: White dwarfs and neutron stars supported against gravity by degeneracy pressure.
prerequisites:
  - statistical-mechanics/quantum-statistics/degenerate-fermi-gas
tags: [statistical-mechanics, astrophysics, white-dwarfs, neutron-stars, degeneracy-pressure]
aliases: [stelle compatte, nane bianche e stelle di neutroni, limite di Chandrasekhar]
references:
  - title: Chandrasekhar limit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chandrasekhar_limit
    license: CC-BY-SA-4.0
    note: Checked the value for two nucleons per electron, the Lane-Emden constant 2.018, the 5/3 and 4/3 pressure laws, the neglected Coulomb effects and the 1926-1935 history.
  - title: Tolman–Oppenheimer–Volkoff limit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/TOV_limit
    license: CC-BY-SA-4.0
    note: Checked the 1939 value of about 0.7 solar masses for an ideal neutron gas and that neutron stars of about two solar masses and more are observed.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An ordinary star is held up by the pressure of hot gas, and it stays hot because nuclear reactions replace the heat it radiates. When the fuel is gone the star cools, and thermal pressure cannot support it for ever. What remains can still stand if its particles are fermions squeezed so tightly that the exclusion principle keeps them moving at any temperature. A white dwarf is supported in this way by its electrons, a neutron star partly by its neutrons. The same argument that explains these stars also sets a largest mass for them.

## The idea in words

Two energies compete. Gravity lowers its energy when the star shrinks. The fermions raise theirs, because a smaller volume forces them into states of higher momentum. If the second grows faster than the first during contraction, there is a radius where the total is a minimum, and the star settles there.

For slow particles the kinetic energy grows as $1/R^2$ when the radius $R$ decreases, faster than the $1/R$ of gravity, and a balance always exists. A more massive star, however, is denser and its fermions are faster. Once they move at nearly the speed of light their energy grows only as $1/R$, exactly like gravity. Then neither wins by shrinking: one of the two dominates at every radius, and above a critical mass it is gravity.

In a white dwarf the two roles belong to different particles. Electrons, being light, supply almost all the pressure; nuclei, being heavy, supply almost all the mass.

## Precise statement

Consider a cold star of mass $M$ whose pressure comes from fermions of mass $m_\text{f}$, and let $m_\text{b}$ be the stellar mass that accompanies each fermion. In a white dwarf of helium, carbon or oxygen the fermions are electrons, $m_\text{f} = m_\text{e}$, and there are two nucleons for each, so $m_\text{b} = 2m_\text{u}$ with $m_\text{u} = 1.661\times10^{-27}\unit{kg}$ the atomic mass unit. In a star of pure neutrons $m_\text{f} = m_\text{b} = m_\text{n}$, the neutron mass.

If the fermions are non-relativistic, the radius is

$$
R = b\left(\frac{9\pi}{4}\right)^{2/3}\frac{\hbar^2}{G\,m_\text{f}\,m_\text{b}^{5/3}}\,M^{-1/3}
$$

with $G$ the gravitational constant. The number $b$ depends on how the density varies inside: $b = 1$ in the uniform model below and $b = 1.225$ when the pressure balance is solved at every depth. More massive stars are *smaller*. Including relativity, no equilibrium exists above the **Chandrasekhar mass**

$$
M_\text{Ch} = a\left(\frac{\hbar c}{G}\right)^{3/2}\frac{1}{m_\text{b}^2}
$$

with $a = 3.72$ for the uniform model and $a = 3.10$ for the full solution. With $m_\text{b} = 2m_\text{u}$ the full value is $1.46\,M_\odot$, where $M_\odot = 1.988\times10^{30}\unit{kg}$ is the mass of the Sun.

## Derivation with a uniform star

Take a sphere of uniform density. It contains $N = M/m_\text{b}$ fermions of spin one-half in a volume $\frac43\pi R^3$. From [Degenerate Fermi gas](degenerate-fermi-gas.md), the Fermi wave vector is

$$
k_\text{F} = \left(3\pi^2\,\frac{3N}{4\pi R^3}\right)^{1/3} = \left(\frac{9\pi N}{4}\right)^{1/3}\frac1R
$$

**Gravitational energy.** Build the sphere shell by shell. When its radius is $r$ its mass is $Mr^3/R^3$, and adding a shell of mass $3Mr^2\,\dd r/R^3$ releases $G$ times the product of the masses over $r$. Hence

$$
E_\text{g} = -\int_0^R\frac{G}{r}\,\frac{Mr^3}{R^3}\,\frac{3Mr^2}{R^3}\,\dd r = -\frac35\frac{GM^2}{R}
$$

**Non-relativistic fermions.** The mean kinetic energy is $\frac35\varepsilon_\text{F}$, so the total energy is

$$
E(R) = \frac35N\,\frac{\hbar^2}{2m_\text{f}}\left(\frac{9\pi N}{4}\right)^{2/3}\frac{1}{R^2}-\frac35\frac{GM^2}{R}
$$

Setting $\dd E/\dd R = 0$ gives $R = \frac{\hbar^2}{m_\text{f}GM^2}N\left(\frac{9\pi N}{4}\right)^{2/3}$, and with $N = M/m_\text{b}$ this is the stated radius with $b = 1$.

**Ultra-relativistic fermions.** When $\hbar k_\text{F}\gg m_\text{f}c$ the mean energy is $\frac34\hbar ck_\text{F}$, and both terms are proportional to $1/R$:

$$
E(R) = \frac1R\left[\frac34\hbar cN\left(\frac{9\pi N}{4}\right)^{1/3}-\frac35GM^2\right]
$$

The first term grows as $M^{4/3}$, the second as $M^2$. For small $M$ the bracket is positive and the star expands until its fermions are no longer ultra-relativistic, where it finds a stable radius. For large $M$ the bracket is negative and contraction lowers the energy without end. The boundary is where the bracket vanishes: $M^{2/3} = \frac54\left(\frac{9\pi}{4}\right)^{1/3}\frac{\hbar c}{G}m_\text{b}^{-4/3}$, that is

$$
M_\text{crit} = \left(\frac54\right)^{3/2}\left(\frac{9\pi}{4}\right)^{1/2}\left(\frac{\hbar c}{G}\right)^{3/2}\frac{1}{m_\text{b}^2}
$$

The numerical factor is $3.72$. The mass $m_\text{f}$ has dropped out: at the limit the fermions behave as if massless.

**Beyond uniform density.** The exact treatment requires [hydrostatic equilibrium](../../astrophysics/stars/stellar-structure.md) at each depth, $\dd P/\dd r = -Gm(r)\rho/r^2$, where $P$ is the degeneracy pressure at the local density $\rho$ and $m(r)$ is the mass inside radius $r$. Numerical integration for electrons of any speed gives the solid curve on the right of the figure and the coefficients quoted above.

![Left: energy per electron of a uniform white dwarf against its radius; stars of 0.6 and 1.2 solar masses have a minimum (dots), one of 2.0 solar masses, above the 1.75 limit of this model, has none and collapses. Right: radius against mass from the full pressure balance; the solid curve leaves the non-relativistic law (dashed) and falls to zero at 1.46 solar masses](../../../figures/statistical-mechanics/quantum-statistics/white-dwarf-energy-and-radius.svg)

## Worked example: a white dwarf of 0.6 solar masses

Take $M = 0.6\,M_\odot = 1.19\times10^{30}\unit{kg}$, a typical value, and $m_\text{b} = 2m_\text{u}$.

**Radius.** The uniform non-relativistic formula gives $R = 8.6\times10^6\unit{m}$, or $8600\unit{km}$, a little more than the Earth's $6371\unit{km}$. The full numerical solution gives $8840\unit{km}$. The agreement is partly luck: the true density profile raises the radius by $22.5\%$, and relativity lowers it by $16\%$.

**Density and Fermi energy.** The mean density at $8600\unit{km}$ is $4.5\times10^8\unit{kg/m^3}$, about half a tonne per cubic centimetre, and the electron density is $n = 1.35\times10^{35}\unit{m^{-3}}$. The Fermi momentum is $\hbar k_\text{F} = 0.61\,m_\text{e}c$, so the electrons are already moderately relativistic. Their Fermi energy, without the rest energy, is $\left(\sqrt{1+0.61^2}-1\right)m_\text{e}c^2\approx88\unit{keV}$.

**Is it cold?** This Fermi energy corresponds to $T_\text{F}\approx1.0\times10^9\unit{K}$. The interior of a white dwarf is at around $10^7\unit{K}$, a hundred times lower. By the standard that matters it is a cold star.

**A neutron star.** Replace the electrons by neutrons. The radius formula scales as $1/(m_\text{f}m_\text{b}^{5/3})$ and gives, for $1.4\,M_\odot$, $R = 11\unit{km}$ in the uniform model. At a radius of $12\unit{km}$ the mean density is $3.8\times10^{17}\unit{kg/m^3}$, more than that of an atomic nucleus.

## Checks and limits

**Dimensions.** $\hbar c/G$ has units $\mathrm{(J\,m)/(J\,m\,kg^{-2})} = \mathrm{kg^2}$, so $(\hbar c/G)^{3/2}/m_\text{b}^2$ is a mass. The square root of $\hbar c/G$ is the Planck mass, $2.18\times10^{-8}\unit{kg}$. A stellar mass thus arises from constants of microscopic physics.

**Low mass.** The formula makes $R$ grow without limit as $M\to0$, which cannot be right. In light bodies the electric attraction between electrons and nuclei, ignored here, holds matter together, and planets become larger with mass.

**Neutron stars need more than this.** The ratio $2GM/Rc^2$ for $1.4\,M_\odot$ and $12\unit{km}$ is $0.34$, so Newtonian gravity is not adequate. With general relativity, and neutrons treated as an ideal gas, the largest mass is only $0.71\,M_\odot$, a result found by Robert Oppenheimer and George Volkoff in 1939. Observed neutron stars reach $2\,M_\odot$ and more. The strong repulsion between neutrons at short distance must therefore supply much of the pressure.

**Other corrections.** For white dwarfs, electrostatic interactions, electron capture by nuclei and general relativity lower the limit slightly. The commonly quoted value is about $1.4\,M_\odot$.

## Common mistakes

- **Using $m_\text{e}$ for the weight or nucleons for the pressure.** At equal density of particles the Fermi energy goes as $1/m$, so slow nucleons contribute thousands of times less pressure than electrons.
- **Expecting a heavier white dwarf to be bigger.** It is smaller, and correspondingly denser.
- **Thinking that a white dwarf must stay hot to stand.** Degeneracy pressure hardly depends on temperature, so the star cools at almost constant size.
- **Saying that relativity weakens the pressure to nothing.** The pressure keeps rising with density, but only as $n^{4/3}$, which is not enough to outrun gravity.
- **Taking the limit as the mass of a normal star.** It applies to the cold remnant; massive stars live above it on thermal pressure.

## Connections

Ralph Fowler described white dwarfs as degenerate electron gases in 1926. Wilhelm Anderson in 1929 and Edmund Stoner in 1930 found that relativity implies a maximum mass, and Subrahmanyan Chandrasekhar developed the full theory between 1931 and 1935. The physics rests on the [Degenerate Fermi gas](degenerate-fermi-gas.md), and the mechanical balance on [stellar structure](../../astrophysics/stars/stellar-structure.md). The astrophysics pages *White dwarfs* and *Neutron stars* treat how these objects form, cool and are observed; the *electron gas in metals* is the same gas at laboratory density.
