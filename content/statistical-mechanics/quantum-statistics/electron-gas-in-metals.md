---
id: statistical-mechanics/quantum-statistics/electron-gas-in-metals
title: Electron gas in metals
summary: Free-electron model of conduction electrons as a degenerate Fermi gas, explaining specific heat and Pauli paramagnetism.
prerequisites:
  - statistical-mechanics/quantum-statistics/degenerate-fermi-gas
tags: [statistical-mechanics, metals, heat-capacity, pauli-paramagnetism, density-of-states]
aliases: [gas di elettroni nei metalli, paramagnetismo di Pauli, modello di Sommerfeld]
references:
  - title: Electronic specific heat
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electronic_specific_heat
    license: CC-BY-SA-4.0
    note: Source of the measured Sommerfeld coefficients in the table; checked the free-electron values and the reasons for the thermal effective mass.
  - title: Paramagnetism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Paramagnetism
    license: CC-BY-SA-4.0
    note: Checked that Pauli's susceptibility does not depend on temperature, its assumptions, the 1927 date and the Landau ratio of minus one third.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If conduction electrons were a classical gas, they would show it in two ways. They would add $\frac32k_\text{B}$ each to the heat capacity of a metal, and they would make every metal a strong paramagnet whose magnetism grows on cooling. Neither is seen. Both effects are there, but tens to hundreds of times weaker than expected at room temperature, and both have the wrong temperature dependence for a classical gas. Treating the electrons as a degenerate Fermi gas removes the two puzzles with one idea, and ties the two small numbers to each other.

## The idea in words

At room temperature the electrons of a metal are far below their Fermi temperature $T_\text{F}$, which is tens of thousands of kelvins. Almost all of them are locked in a filled ball of states. Only those within about $k_\text{B}T$ of the Fermi energy $\varepsilon_\text{F}$ find empty states nearby.

Heating and magnetizing probe the same electrons. To absorb heat an electron must move to an empty state slightly higher in energy. To align its magnetic moment with a field it must move to an empty state of the opposite spin. In both cases what matters is how many states there are per unit energy at the Fermi level, the density of states $g(\varepsilon_\text{F})$. The heat capacity measures it by shaking the electrons with temperature, the magnetic susceptibility by pulling on their spins.

## Precise statement

Let $n$ be the number of conduction electrons per unit volume, $m_\text{e}$ the electron mass and $g(\varepsilon)$ the number of states per unit energy and volume, both spins included. The page on the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) derives

$$
\varepsilon_\text{F} = \frac{\hbar^2}{2m_\text{e}}(3\pi^2n)^{2/3},\qquad g(\varepsilon) = \frac{3n}{2\varepsilon_\text{F}}\sqrt{\frac{\varepsilon}{\varepsilon_\text{F}}}
$$

For $T\ll T_\text{F}$, the electronic heat capacity per unit volume $c_\text{el}$ and the spin susceptibility $\chi_\text{P}$ are

$$
c_\text{el} = \frac{\pi^2}{3}k_\text{B}^2\,g(\varepsilon_\text{F})\,T,\qquad
\chi_\text{P} = \mu_0\mu_\text{B}^2\,g(\varepsilon_\text{F}) = \frac{3n\mu_0\mu_\text{B}^2}{2k_\text{B}T_\text{F}}
$$

Here $\mu_0$ is the vacuum permeability, $\mu_\text{B} = e\hbar/2m_\text{e} = 9.27\times10^{-24}\unit{J/T}$ the Bohr magneton, which is the size of the electron's magnetic moment, and $\chi = \mu_0M/B$ for a small response, with $M$ the magnetization in $\mathrm{A/m}$ and $B$ the field in teslas. The susceptibility is a pure number. The effect is called **Pauli paramagnetism**. For one mole of metal the heat capacity is written $\gamma T$, where $\gamma$ is the **Sommerfeld coefficient**. (The symbols $\mu_0$ and $\mu_\text{B}$ are not chemical potentials; that is $\mu$.)

## Deriving the two responses

**Heat capacity.** Let $H(\varepsilon)$ be any smooth function of energy, $H'$ its derivative and $f$ the Fermi-Dirac distribution. The Sommerfeld expansion, derived in [Degenerate Fermi gas](degenerate-fermi-gas.md), states

$$
\int_0^\infty H(\varepsilon)f(\varepsilon)\,\dd\varepsilon\approx\int_0^\mu H\,\dd\varepsilon+\frac{\pi^2}{6}(k_\text{B}T)^2H'(\mu)
$$

Let $u$ be the energy per unit volume. Applying the expansion to $H = (\varepsilon-\varepsilon_\text{F})g$ gives $u-\varepsilon_\text{F}n$. The first integral differs from its zero-temperature value only by a term of order $(\mu-\varepsilon_\text{F})^2$, that is $T^4$. The second term is $\frac{\pi^2}{6}(k_\text{B}T)^2g(\varepsilon_\text{F})$, since $H'(\varepsilon_\text{F}) = g(\varepsilon_\text{F})$. As $n$ is fixed, the derivative with respect to $T$ is $c_\text{el}$. The square-root form of $g$ was never used, so the result holds for any smooth density of states.

**Spin susceptibility.** In a field $B$ an electron whose moment points along $\vec B$ has its energy lowered by $\mu_\text{B}B$, and one with the opposite moment has it raised by the same amount. Each spin direction has half the states, $\frac12g$, shifted by $\mp\mu_\text{B}B$, and both are filled up to a common $\mu$. The densities of the two populations are

$$
n_\pm = \int_0^\infty\frac12g(\varepsilon)\,f(\varepsilon\mp\mu_\text{B}B)\,\dd\varepsilon
$$

where $\varepsilon$ is now the kinetic energy and the upper sign means a moment along the field. Since $\mu_\text{B}B$ is minute compared with $\varepsilon_\text{F}$, expand to first order: $f(\varepsilon\mp\mu_\text{B}B)\approx f(\varepsilon)\mp\mu_\text{B}B\,f'(\varepsilon)$. The magnetization is

$$
M = \mu_\text{B}(n_+-n_-) = \mu_\text{B}^2B\int_0^\infty g(\varepsilon)\left(-\frac{\dd f}{\dd\varepsilon}\right)\dd\varepsilon
$$

At $T\ll T_\text{F}$ the factor $-\dd f/\dd\varepsilon$ is a narrow peak of unit area at $\varepsilon_\text{F}$, so the integral is $g(\varepsilon_\text{F})$ and $\chi_\text{P}$ follows. Corrections shift it by a relative $-\frac{\pi^2}{12}(T/T_\text{F})^2$, of order $10^{-4}$ at room temperature.

The picture is direct: electrons in a layer of width $\mu_\text{B}B$ flip, there are $\frac12g\,\mu_\text{B}B$ of them, and each flip changes the moment by $2\mu_\text{B}$.

![Left: C/T against T² for copper below 5 K, computed with a Debye temperature of 343 K; the lattice alone gives a line through the origin (dotted), and the electrons lift it by γ, 0.50 for free electrons (dashed) and 0.695 as measured (solid). Right: in a magnetic field the states of the two spin directions shift by twice the magnetic energy (greatly exaggerated) and fill to the same level, so more moments point along the field](../../../figures/statistical-mechanics/quantum-statistics/metal-heat-capacity-and-spin-shift.svg)

## Worked example: sodium

Sodium has mass density $968\unit{kg/m^3}$, molar mass $22.99\unit{g/mol}$ and one conduction electron per atom, so $n = 2.54\times10^{28}\unit{m^{-3}}$. Then $\varepsilon_\text{F} = 3.15\unit{eV}$ and $T_\text{F} = 3.65\times10^4\unit{K}$.

**Heat.** For one mole of electrons $\gamma = \frac{\pi^2}{2}R/T_\text{F}$, with $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$ the gas constant. This is $1.12\unit{mJ\,mol^{-1}\,K^{-2}}$.

**Spin.** In a field of $1\unit{T}$, $\mu_\text{B}B/\varepsilon_\text{F} = 1.84\times10^{-5}$. The excess of aligned moments is $\frac32$ of this, about three electrons in $10^5$. The magnetization is $6.5\unit{A/m}$ and $\chi_\text{P} = 8.15\times10^{-6}$. If the spins were independent classical moments, Curie's law would give $\chi = n\mu_0\mu_\text{B}^2/k_\text{B}T = 6.6\times10^{-4}$ at $300\unit{K}$, eighty times more.

**Comparing with experiment.** The table lists free-electron and measured values of $\gamma$ in $\mathrm{mJ\,mol^{-1}\,K^{-2}}$.

| metal | electrons per atom | $T_\text{F}$ ($10^4\unit{K}$) | free $\gamma$ | measured $\gamma$ | ratio |
|---|---|---|---|---|---|
| sodium | 1 | 3.65 | 1.12 | 1.38 | 1.23 |
| potassium | 1 | 2.37 | 1.73 | 2.08 | 1.20 |
| copper | 1 | 8.17 | 0.50 | 0.695 | 1.38 |
| silver | 1 | 6.38 | 0.64 | 0.646 | 1.00 |
| aluminium | 3 | 13.53 | 0.91 | 1.35 | 1.48 |
| lead | 4 | 10.96 | 1.50 | 2.98 | 1.99 |

The free values use densities at room temperature.

A model with no adjustable parameter gets the right size for these metals. It does worse for some others: the measured $\gamma$ of beryllium is a third of the free-electron value. The ratio is often expressed as a **thermal effective mass** $m^*/m_\text{e}$, because $g(\varepsilon_\text{F})\propto m_\text{e}$ at fixed $n$. It collects the effects the model omits: the periodic potential of the ions, the interaction of electrons with lattice vibrations and that of electrons with each other.

**How $\gamma$ is measured.** At low temperature the lattice contributes $AT^3$, so $C/T = \gamma+AT^2$. Plotted against $T^2$ this is a straight line whose intercept is $\gamma$, as in the figure. For copper, with $A = 0.048\unit{mJ\,mol^{-1}\,K^{-4}}$, the two contributions are equal at $\sqrt{\gamma/A} = 3.8\unit{K}$.

## Checks and limits

**Dimensions.** $\mu_0\mu_\text{B}^2g$ has units $\mathrm{(T\,m/A)(J/T)^2(J^{-1}\,m^{-3})} = \mathrm{J\,A^{-1}\,T^{-1}\,m^{-2}}$, and since $1\unit{J/T} = 1\unit{A\,m^2}$ it is a pure number.

**The ratio of the two.** The density of states cancels in

$$
\frac{\pi^2k_\text{B}^2}{3\mu_0\mu_\text{B}^2}\,\frac{\chi_\text{P}\,T}{c_\text{el}} = 1
$$

This is the **Wilson ratio**. It equals $1$ for any non-interacting electrons, whatever $g$ is, so a measured departure from $1$ is a sign of interactions.

**High temperature.** For $T\gg T_\text{F}$ the distribution is a Boltzmann factor, $-\dd f/\dd\varepsilon = f/k_\text{B}T$, and the integral for $M$ becomes $n/k_\text{B}T$: Curie's law returns.

**Limits of the model.** The field also bends the orbits of the electrons. This gives a [diamagnetic](../../condensed-matter-physics/magnetism/diamagnetism.md) response, equal to $-\frac13\chi_\text{P}$ for free electrons, and the ion cores are diamagnetic too. The measured total can even be negative, as in copper. Exchange interactions enhance the spin part, and in iron they are strong enough to produce ferromagnetism. In transition metals the narrow $d$ bands make $g(\varepsilon_\text{F})$ much larger than in the free-electron model.

## Common mistakes

- **Expecting $\chi$ to follow Curie's law.** The $1/T$ dependence needs moments free to flip. In a metal the number that can flip grows as $T$ and cancels it.
- **Counting only one spin in $g$.** Here $g$ includes both. With the density per spin the formulas for $c_\text{el}$ and $\chi_\text{P}$ acquire a factor $2$.
- **Concluding that few electrons conduct or that few exist.** All of them are present and make up the ball; only the response to small disturbances is confined to its surface.
- **Neglecting the lattice.** At room temperature it dominates the [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md); $\gamma$ is visible only at a few kelvins.

## Connections

Wolfgang Pauli explained the weak paramagnetism of metals with Fermi statistics in 1927, and Arnold Sommerfeld extended the idea to the other properties of metals soon after. The page applies [Degenerate Fermi gas](degenerate-fermi-gas.md) and complements the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md), which works out copper. The lattice term comes from *Einstein and Debye solids*. *Compact stars* uses the same gas at densities a million times higher, and *BCS theory* describes how the electrons near the Fermi surface can pair.
