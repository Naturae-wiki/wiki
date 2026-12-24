---
id: statistical-mechanics/quantum-statistics/degenerate-fermi-gas
title: Degenerate Fermi gas
summary: A fermion gas at low temperature, filling states up to the Fermi energy.
prerequisites:
  - statistical-mechanics/quantum-statistics/fermi-dirac-statistics
tags: [statistical-mechanics, quantum-statistics, fermions, fermi-energy, degeneracy-pressure]
aliases: [gas di Fermi degenere, gas di fermioni degenere]
references:
  - title: Fermi gas
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi_gas
    license: CC-BY-SA-4.0
    note: Checked the definitions of the Fermi energy, Fermi temperature and degeneracy pressure, and the examples of metals, nuclei and white dwarfs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cool a gas of fermions enough, or squeeze it enough, and it stops behaving like a gas in the everyday sense. Its energy and pressure hardly depend on temperature any more, because they are fixed by the exclusion principle and by the density. Such a gas is called *degenerate*. Electrons in a metal, liquid helium-3, the neutrons and protons of a heavy nucleus and the electrons inside a white dwarf all come close to this state, at temperatures that differ by more than ten powers of ten.

## The idea in words

At zero temperature the [Fermi-Dirac distribution](fermi-dirac-statistics.md) is a step: the particles fill the single-particle states from the bottom, one per state, up to the **Fermi energy**. The more particles share the same volume, the higher the filling must go. A cold dense gas therefore contains fast particles, and fast particles push on the walls. This **degeneracy pressure** exists at zero temperature.

At a small positive temperature only particles near the edge of the filled region can move to empty states. If the edge is at energy $\varepsilon_\text{F}$ and the thermal energy is $k_\text{B}T$, a fraction of order $k_\text{B}T/\varepsilon_\text{F}$ of the particles is active, and the rest is frozen. "Low temperature" thus means low compared with $T_\text{F} = \varepsilon_\text{F}/k_\text{B}$. For a dense enough system that can be a million kelvins.

The page on the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) applies this picture to electrons in a metal. Here we treat any ideal Fermi gas, and derive the temperature corrections that the other page only quotes.

## Precise statement

Take $N$ non-interacting fermions of mass $m$ in a volume $V$, with number density $n = N/V$. Let $g_s$ be the number of spin states of each particle, equal to $2$ for spin one-half. A particle of momentum $p$ has energy $\varepsilon = p^2/2m$. The particles fill a ball in momentum space whose radius is the **Fermi momentum** $p_\text{F} = \hbar k_\text{F}$, with

$$
k_\text{F} = \left(\frac{6\pi^2n}{g_s}\right)^{1/3},\qquad \varepsilon_\text{F} = \frac{\hbar^2k_\text{F}^2}{2m}
$$

where $k_\text{F}$ is in $\mathrm{m^{-1}}$ and $\varepsilon_\text{F}$ in joules. The gas is **degenerate** when $T\ll T_\text{F}$. Its chemical potential $\mu$, internal energy $U$, heat capacity at constant volume $C_V$ and pressure $P$ are then

$$
\mu\approx\varepsilon_\text{F}\left[1-\frac{\pi^2}{12}\left(\frac{T}{T_\text{F}}\right)^2\right],\qquad
U\approx\frac35N\varepsilon_\text{F}\left[1+\frac{5\pi^2}{12}\left(\frac{T}{T_\text{F}}\right)^2\right]
$$

$$
C_V\approx\frac{\pi^2}{2}Nk_\text{B}\frac{T}{T_\text{F}},\qquad P = \frac{2U}{3V}\approx\frac25n\varepsilon_\text{F}
$$

The relation $P = 2U/3V$ is exact at every temperature. The other expressions are the first terms of an expansion in $(T/T_\text{F})^2$.

## Derivation at zero temperature

**Filling the ball.** With periodic boundary conditions in a cube, each allowed wave vector occupies a volume $8\pi^3/V$ of $k$-space. The ball of radius $k$ contains $\frac{4\pi k^3/3}{8\pi^3/V}$ of them, and each stands for $g_s$ states, so the number of states below $k$ is $g_sVk^3/6\pi^2$. Setting this equal to $N$ gives $k_\text{F}$.

**Density of states.** Since $k\propto\varepsilon^{1/2}$, the number of states below $\varepsilon$ is proportional to $\varepsilon^{3/2}$ and equals $N$ at $\varepsilon_\text{F}$. It is therefore $N(\varepsilon/\varepsilon_\text{F})^{3/2}$, and its derivative is the density of states of the whole gas:

$$
D(\varepsilon) = A\sqrt\varepsilon,\qquad A = \frac{3N}{2\varepsilon_\text{F}^{3/2}}
$$

The energy is $U_0 = \int_0^{\varepsilon_\text{F}}\varepsilon D(\varepsilon)\,\dd\varepsilon = \frac25A\varepsilon_\text{F}^{5/2} = \frac35N\varepsilon_\text{F}$.

**Pressure.** Every momentum scales as $1/L$ with the side $L$ of the box, so every energy level scales as $L^{-2} = V^{-2/3}$. If the box expands slowly the occupations do not change, and the energy lost is the work done:

$$
P = -\frac{\dd U}{\dd V} = \frac{2U}{3V}
$$

At $T = 0$ this is $\frac25n\varepsilon_\text{F}$, proportional to $n^{5/3}$.

## Derivation of the thermal corrections

At $T>0$ we need integrals of the form $I = \int_0^\infty H(\varepsilon)f(\varepsilon)\,\dd\varepsilon$, where $f$ is the Fermi-Dirac distribution and $H$ a smooth function. The method is the **Sommerfeld expansion**.

**Step 1.** Let $K(\varepsilon) = \int_0^\varepsilon H(\varepsilon')\,\dd\varepsilon'$. Integrate by parts. The boundary term vanishes because $K(0) = 0$ and $f\to0$ at infinity, so $I = \int_0^\infty K(\varepsilon)\left(-\frac{\dd f}{\dd\varepsilon}\right)\dd\varepsilon$. The function $-\dd f/\dd\varepsilon$ is a peak of unit area centred on $\mu$, a few $k_\text{B}T$ wide.

**Step 2.** Expand $K$ around $\mu$ to second order. With $x = (\varepsilon-\mu)/k_\text{B}T$, extend the lower limit to $-\infty$, an error of order $e^{-\mu/k_\text{B}T}$. The linear term drops out because the peak is even in $x$:

$$
I\approx K(\mu)+\frac12K''(\mu)(k_\text{B}T)^2\int_{-\infty}^{\infty}\frac{x^2e^x}{(e^x+1)^2}\,\dd x
$$

**Step 3.** For $x>0$ write $\frac{e^x}{(e^x+1)^2} = \sum_{j=1}^\infty(-1)^{j+1}j\,e^{-jx}$. Since $\int_0^\infty x^2e^{-jx}\,\dd x = 2/j^3$, the integral over both sides is $4\sum_j(-1)^{j+1}/j^2 = 4\cdot\frac{\pi^2}{12} = \frac{\pi^2}{3}$. With $K'' = H'$,

$$
\int_0^\infty Hf\,\dd\varepsilon\approx\int_0^\mu H\,\dd\varepsilon+\frac{\pi^2}{6}(k_\text{B}T)^2H'(\mu)
$$

**Step 4: the chemical potential.** Take $H = D$. The integral must equal $N = \frac23A\varepsilon_\text{F}^{3/2}$:

$$
\frac23A\mu^{3/2}+\frac{\pi^2}{12}(k_\text{B}T)^2A\mu^{-1/2} = \frac23A\varepsilon_\text{F}^{3/2}
$$

Dividing by $\frac23A\varepsilon_\text{F}^{3/2}$, and replacing $\mu$ by $\varepsilon_\text{F}$ in the small term, $(\mu/\varepsilon_\text{F})^{3/2} = 1-\frac{\pi^2}{8}(T/T_\text{F})^2$. Raising to the power $2/3$ gives the stated $\mu$.

**Step 5: the energy.** Take $H = \varepsilon D = A\varepsilon^{3/2}$:

$$
U\approx\frac25A\mu^{5/2}+\frac{\pi^2}{4}(k_\text{B}T)^2A\mu^{1/2}
= \frac35N\varepsilon_\text{F}\left[\left(\frac{\mu}{\varepsilon_\text{F}}\right)^{5/2}+\frac{5\pi^2}{8}\left(\frac{T}{T_\text{F}}\right)^2\right]
$$

to this order. The first term is $1-\frac{5\pi^2}{24}(T/T_\text{F})^2$, and $\frac58-\frac5{24} = \frac5{12}$. Differentiating with respect to $T$ gives $C_V$. Because $C_V$ is linear in $T$, the entropy $S = \int_0^T C_V\,\dd T'/T'$ equals $C_V$. It vanishes at $T = 0$, as the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md) requires.

![Ideal Fermi gas against T divided by the Fermi temperature. Left: the exact chemical potential (solid) starts at the Fermi energy, follows the Sommerfeld formula (dashed) at low temperature and crosses zero at 0.99 of the Fermi temperature. Right: the exact heat capacity per particle leaves the linear law (dashed) and approaches the classical value 3/2 from below](../../../figures/statistical-mechanics/quantum-statistics/degenerate-fermi-gas-temperature.svg)

## Worked example: liquid helium-3

Helium-3 atoms are fermions of spin one-half and mass $m = 5.01\times10^{-27}\unit{kg}$. At low temperature and pressure one mole of the liquid occupies about $36.8\unit{cm^3}$, so $n = 1.64\times10^{28}\unit{m^{-3}}$. Treat it, boldly, as an ideal gas:

$$
k_\text{F} = (3\pi^2n)^{1/3} = 7.85\times10^9\unit{m^{-1}},\qquad
\varepsilon_\text{F} = 6.85\times10^{-23}\unit{J} = 0.428\unit{meV},\qquad T_\text{F} = 4.96\unit{K}
$$

The Fermi velocity $\hbar k_\text{F}/m$ is $165\unit{m/s}$ and the degeneracy pressure $\frac25n\varepsilon_\text{F}$ is $4.5\times10^5\unit{Pa}$. At $T = 0.05\,T_\text{F} = 0.25\unit{K}$ the linear law gives $C_V = 0.247\,Nk_\text{B}$, and the exact integral $0.245\,Nk_\text{B}$.

Compare the same mass with the electron. Copper has a density of electrons only five times larger, but $T_\text{F}\approx8.2\times10^4\unit{K}$, because $\varepsilon_\text{F}\propto1/m$. The atoms of the liquid also interact strongly. Well below $0.1\unit{K}$ the measured heat capacity is indeed linear in $T$, but about $2.8$ times larger than the ideal value. The linear law survives with a larger *effective mass*, which is the starting point of Landau's Fermi-liquid theory.

## Checks and limits

**Dimensions.** $\hbar^2k_\text{F}^2/m$ has units $\mathrm{(J\,s)^2\,m^{-2}\,kg^{-1}} = \mathrm{J}$, and $n\varepsilon_\text{F}$ is $\mathrm{J/m^3} = \mathrm{Pa}$.

**How good is the expansion?** At $T = 0.1\,T_\text{F}$ the exact values are $\mu = 0.9916\,\varepsilon_\text{F}$ and $C_V = 0.477\,Nk_\text{B}$, against $0.9918$ and $0.493$. At $T = 0.5\,T_\text{F}$ the linear law gives $2.47$ where the true value is $1.26$: it is useless there.

**High temperature.** For $T\gg T_\text{F}$ all occupations are small, $\mu$ becomes large and negative, $U\to\frac32Nk_\text{B}T$ and $P = 2U/3V$ becomes the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md).

**Relativistic particles.** If $p_\text{F}\gg mc$, then $\varepsilon\approx pc$. The ball is the same, so $k_\text{F}$ is unchanged, but $\varepsilon_\text{F} = \hbar ck_\text{F}$, the mean energy is $\frac34\varepsilon_\text{F}$ and levels scale as $V^{-1/3}$. Then $P = U/3V = \frac14n\varepsilon_\text{F}$, proportional to $n^{4/3}$ instead of $n^{5/3}$. This softer growth is what limits the mass of a white dwarf.

## Common mistakes

- **Reading "degenerate" as "several states with the same energy".** Here the word means that quantum statistics dominates.
- **Attributing the pressure to a repulsive force.** The particles do not interact. The pressure is ordinary momentum transfer by particles that must be fast.
- **Calling a gas cold by everyday standards.** Only $T/T_\text{F}$ matters.
- **Forgetting $\mu(T)$.** Using $\mu = \varepsilon_\text{F}$ in Step 5 would give $\frac{5\pi^2}{8}$ instead of $\frac{5\pi^2}{12}$, a heat capacity too large by one half.
- **Using $g_s = 2$ always.** In a spin-polarized atomic gas $g_s = 1$, and $\varepsilon_\text{F}$ is $2^{2/3}$ times larger at equal density.

## Connections

The page builds on [Fermi-Dirac statistics](fermi-dirac-statistics.md). *Electron gas in metals* uses the Sommerfeld expansion for the heat capacity and the spin susceptibility, and *Compact stars* balances the two forms of degeneracy pressure against gravity. The counterpart for bosons, where cooling fills one single state instead of a ball, is *Bose-Einstein condensation*.
