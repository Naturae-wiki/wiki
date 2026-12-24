---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/fluctuations
title: Fluctuations
summary: Statistical deviations of energy and particle number from their means, linked to response functions.
prerequisites: [statistical-mechanics/canonical-and-grand-canonical-ensembles/grand-canonical-ensemble]
tags: [statistical-mechanics, fluctuations, response-functions, compressibility, heat-capacity]
aliases: [fluttuazioni statistiche, fluttuazioni termodinamiche]
references:
  - title: Critical opalescence
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Critical_opalescence
    license: CC-BY-SA-4.0
    note: Checked the role of density fluctuations, the comparison of their size with the wavelength of light, and the dates 1908 (Smoluchowski) and 1910 (Einstein).
  - title: Canonical ensemble
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Canonical_ensemble
    license: CC-BY-SA-4.0
    note: Checked that energy is uncertain at fixed temperature and that ensembles are equivalent for large systems with short-range forces.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Thermodynamics speaks of *the* energy of a body at a given temperature and *the* number of molecules in a given volume. Statistical mechanics gives only probability distributions for these quantities. This page computes the width of those distributions. Two results stand out: the widths are negligible for ordinary bodies, which is why thermodynamics works, and they are fixed by quantities measured in quite different experiments, the heat capacity and the compressibility.

## The idea in words

A system in contact with a reservoir constantly gains and loses energy, and an open system also gains and loses particles. The averages are steady, but the instantaneous values jitter around them.

How large is the jitter? Think of the system as held near its mean by a restoring tendency. A system that responds strongly to a small push, for instance one that absorbs a lot of energy when the temperature rises slightly, is held weakly, so its spontaneous excursions are large as well. A stiff system responds little and fluctuates little. Fluctuation and response are two aspects of the same property.

Size matters too. A large body behaves like many nearly independent parts whose deviations mostly cancel. With $N$ parts the total grows as $N$ but its spread only as $\sqrt N$, so the relative spread falls as $1/\sqrt N$.

## Precise statement

For a random quantity $X$ with mean $\langle X\rangle$, write $\Delta X = X - \langle X\rangle$. The **variance** is $\langle(\Delta X)^2\rangle = \langle X^2\rangle - \langle X\rangle^2$, its square root $\sigma_X$ is the **root-mean-square fluctuation**, and $\sigma_X/\langle X\rangle$ is the relative fluctuation.

**Energy.** In the [canonical ensemble](partition-function.md) at temperature $T$, with fixed volume $V$ and particle number $N$,

$$
\langle(\Delta E)^2\rangle = k_\text{B}T^2C_V,\qquad C_V = \left(\frac{\partial U}{\partial T}\right)_{V,N}
$$

where $U = \langle E\rangle$, $C_V$ is the [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md) of the whole system in $\mathrm{J/K}$, and $k_\text{B}$ is the Boltzmann constant.

**Particle number.** In the [grand canonical ensemble](grand-canonical-ensemble.md), with fixed $V$, $T$ and chemical potential $\mu$,

$$
\langle(\Delta N)^2\rangle = k_\text{B}T\left(\frac{\partial\langle N\rangle}{\partial\mu}\right)_{T,V} = \langle N\rangle\,n k_\text{B}T\,\kappa_T
$$

where $n = \langle N\rangle/V$ is the number density and $\kappa_T = -\frac1V(\partial V/\partial p)_{T,N}$ is the isothermal compressibility in $\mathrm{Pa^{-1}}$, one of the [response functions](../../thermodynamics/thermodynamic-potentials/response-functions.md). The first equality is exact; the second assumes a homogeneous system large enough for thermodynamics to apply.

## Derivation for the energy

With $\beta = 1/k_\text{B}T$, the canonical partition function $Z = \sum_ie^{-\beta E_i}$ satisfies $U = -\partial\ln Z/\partial\beta$. Differentiate once more at fixed $V$ and $N$:

$$
\frac{\partial^2\ln Z}{\partial\beta^2} = \frac1Z\frac{\partial^2Z}{\partial\beta^2} - \left(\frac1Z\frac{\partial Z}{\partial\beta}\right)^2 = \langle E^2\rangle - \langle E\rangle^2
$$

The left side is also $-\partial U/\partial\beta$. Since $\dd\beta/\dd T = -1/(k_\text{B}T^2)$, we have $-\partial U/\partial\beta = k_\text{B}T^2\,\partial U/\partial T = k_\text{B}T^2C_V$, which proves the result.

Because a variance cannot be negative, $C_V\ge0$ in the canonical ensemble. This is one of the thermodynamic [stability conditions](../../thermodynamics/thermodynamic-potentials/stability-conditions.md), obtained here from probability alone.

## Derivation for the particle number

The grand partition function is $\mathcal Z = \sum_ie^{-\beta(E_i-\mu N_i)}$. Each derivative with respect to $\mu$ brings down $\beta N_i$, so by the same algebra

$$
\langle(\Delta N)^2\rangle = \frac{1}{\beta^2}\frac{\partial^2\ln\mathcal Z}{\partial\mu^2} = k_\text{B}T\left(\frac{\partial\langle N\rangle}{\partial\mu}\right)_{T,V}
$$

where the last step uses $\langle N\rangle = k_\text{B}T\,\partial\ln\mathcal Z/\partial\mu$.

To bring in the compressibility, use the [Gibbs-Duhem relation](../../thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem.md). At constant temperature it reads $\dd p = n\,\dd\mu$. Therefore

$$
\left(\frac{\partial n}{\partial\mu}\right)_T = \left(\frac{\partial n}{\partial p}\right)_T\left(\frac{\partial p}{\partial\mu}\right)_T = n\left(\frac{\partial n}{\partial p}\right)_T
$$

At fixed particle number $n\propto1/V$, so $\kappa_T = \frac1n(\partial n/\partial p)_T$ and $(\partial n/\partial\mu)_T = n^2\kappa_T$. Multiplying by $V$ gives $\partial\langle N\rangle/\partial\mu = Vn^2\kappa_T = \langle N\rangle n\kappa_T$, and the stated formula follows.

## Why macroscopic bodies look steady

$C_V$ and $U$ are both proportional to the size of the system, so $\sigma_E/U = \sqrt{k_\text{B}T^2C_V}/U$ falls as $1/\sqrt N$. The same holds for the particle number, since $\sigma_N/\langle N\rangle = \sqrt{nk_\text{B}T\kappa_T/\langle N\rangle}$. When a system is made of many weakly correlated parts, the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) also makes the distribution close to a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) near its mean.

This is why the microcanonical, canonical and grand canonical ensembles predict the same thermodynamics for large systems. An ensemble that allows $E$ to vary in principle hardly lets it vary in practice.

![Left: canonical energy distributions of a monatomic ideal gas, scaled to equal height, for 10 atoms (dotted), 100 (dashed) and 1000 (solid), narrowing around the mean energy U. Right: relative fluctuation of the number of molecules in a cube of side L for a gas at 300 K and 1 atm (dashed) and for liquid water at 25 °C (solid), both falling as the cube grows](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/energy-and-number-fluctuations.svg)

## Worked examples

**Energy of a mole of gas.** A monatomic ideal gas has $U = \tfrac32Nk_\text{B}T$ and $C_V = \tfrac32Nk_\text{B}$, so $\sigma_E/U = \sqrt{2/(3N)}$. For ten atoms this is $26\%$. For one mole at $300\unit K$, $U = 3742\unit J$ and $\sigma_E = 3.9\times10^{-9}\unit J$, a relative fluctuation of $1.1\times10^{-12}$.

**Molecules in a small cube of gas.** For an ideal gas $p = nk_\text{B}T$, so $\kappa_T = 1/p$ and $nk_\text{B}T\kappa_T = 1$. The variance equals the mean, as for a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). At $300\unit K$ and $1\unit{atm}$, $n = 2.446\times10^{25}\unit{m^{-3}}$. A cube of side $100\unit{nm}$ holds $2.45\times10^4$ molecules on average, with $\sigma_N = 156$, that is $0.64\%$. In one cubic centimetre the relative fluctuation is only $2.0\times10^{-10}$.

**The same cube in liquid water.** At $25\,^\circ\mathrm C$, $n = 3.33\times10^{28}\unit{m^{-3}}$ and $\kappa_T\approx4.5\times10^{-10}\unit{Pa^{-1}}$, which gives $nk_\text{B}T\kappa_T\approx0.062$. The cube holds $3.33\times10^7$ molecules with $\sigma_N\approx1.4\times10^3$, about a quarter of the $5.8\times10^3$ expected for independent molecules. Molecules in a liquid repel at close range and cannot crowd together at random, so the liquid is more uniform than a gas of the same density would be.

## Checks

**Dimensions.** $k_\text{B}T^2C_V$ has units $(\mathrm{J/K})\,\mathrm K^2\,(\mathrm{J/K}) = \mathrm{J^2}$. The product $nk_\text{B}T\kappa_T$ is a pressure times an inverse pressure, a pure number.

**Low temperature.** For a system with an energy gap above its ground state, $C_V$ vanishes exponentially as $T\to0$. The energy fluctuations disappear, as they must when only the ground level is occupied.

**Near a critical point.** At the liquid-gas critical point $\kappa_T$ diverges, and so does the predicted variance. In the [van der Waals](../../thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md) model at the critical density, differentiating the equation of state gives

$$
\frac{\langle(\Delta N)^2\rangle}{\langle N\rangle} = \frac49\,\frac{T}{T-T_\text{c}}\qquad(T>T_\text{c})
$$

where $T_\text{c}$ is the critical temperature. One percent above $T_\text{c}$ the variance is already 45 times that of an ideal gas. Real fluids diverge with a different power, but the conclusion is the same: density fluctuations become large and extend over distances comparable with the wavelength of light, so the fluid scatters light strongly and turns milky. This is **critical opalescence**, attributed to density fluctuations by Smoluchowski in 1908 and treated quantitatively by Einstein in 1910.

## Common mistakes

- **Saying that large systems fluctuate less.** Their *relative* fluctuations are smaller. The absolute ones grow as $\sqrt N$.
- **Using the specific heat instead of the heat capacity.** $C_V$ in the formula belongs to the whole system. A value per mole or per kilogram must first be multiplied by the amount.
- **Applying the canonical formula to an open system.** When $N$ also varies, it carries energy with it and the variance of $E$ is larger. For a monatomic ideal gas it is $\tfrac{15}{4}\langle N\rangle(k_\text{B}T)^2$ at fixed $\mu$, against $\tfrac32N(k_\text{B}T)^2$ at fixed $N$.
- **Speaking of fluctuations without saying what is fixed.** The total energy of an isolated system does not fluctuate at all, although the energy of any part of it does.
- **Extending the formulas to coexisting phases.** When liquid and vapour coexist, $N$ in a fixed volume can range between two very different values, and the $1/\sqrt N$ rule fails.

## Connections

The results come from second derivatives of $\ln Z$ and $\ln\mathcal Z$, introduced in the [canonical](partition-function.md) and [grand canonical](grand-canonical-ensemble.md) ensembles. The variances computed here say how far quantities stray at one instant, but not how fast. Time dependence enters with *Brownian motion*, *linear response* and the *fluctuation-dissipation theorem*, which extends the link between spontaneous fluctuations and response to changing perturbations. The spatial structure of density fluctuations is described by the *pair correlation function*, and their growth near a transition by *critical exponents*.
