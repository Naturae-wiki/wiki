---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/grand-canonical-ensemble
title: Grand canonical ensemble
summary: The ensemble of a system exchanging energy and particles with a reservoir, with fixed temperature and chemical potential.
prerequisites: [statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function]
tags: [statistical-mechanics, grand-canonical-ensemble, chemical-potential, grand-potential, adsorption]
aliases: [insieme gran canonico, insieme grancanonico]
references:
  - title: Grand canonical ensemble
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Grand_canonical_ensemble
    license: CC-BY-SA-4.0
    note: Checked the exponential weight, the role of the grand potential, independent orbitals, the N! correction, Gibbs 1902 and the limits for small closed systems.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many systems do not have a fixed number of particles. Gas atoms stick to a surface and leave it again, molecules wander in and out of a small region of a liquid, and electrons pass between a metal and the circuit it is wired to. The grand canonical ensemble describes such an open system: its surroundings fix the temperature and the chemical potential, while both its energy and its particle number fluctuate. It is also a calculating device, because dropping the constraint of fixed particle number often turns a hard sum into a product of simple ones.

## The idea in words

In the [canonical ensemble](partition-function.md) a system pays for each joule it takes from the reservoir: the reservoir loses entropy, and the probability of the state falls exponentially. If particles can also be exchanged, the reservoir loses entropy, or gains it, for each particle handed over too. The **chemical potential** $\mu$ expresses that price as an energy per particle.

The picture to keep in mind is a small open box inside a large one. The large box charges the small one $E$ for the energy and gives a credit $\mu$ for every particle taken. A state is likely when its net cost $E - \mu N$ is low compared with $k_\text{B}T$. Raising $\mu$ makes particles cheaper and fills the box. Just as heat flows until temperatures are equal, particles flow from high to low [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) until the two values agree.

## Precise statement

Consider a system of fixed volume $V$, weakly coupled to a reservoir at temperature $T$ and chemical potential $\mu$ (in joules per particle). A microstate $i$ now specifies the number of particles $N_i$ as well as the energy $E_i$. Its equilibrium probability is

$$
P_i = \frac{e^{-\beta(E_i-\mu N_i)}}{\Xi},\qquad \Xi(T,V,\mu) = \sum_i e^{-\beta(E_i-\mu N_i)},\qquad \beta = \frac{1}{k_\text{B}T}
$$

The dimensionless sum $\Xi$ is the **grand partition function**, also written $\mathcal Z$. Grouping the states by particle number expresses it through the canonical partition functions $Z_N$ of the system with exactly $N$ particles:

$$
\Xi = \sum_{N=0}^{\infty} z^N Z_N(T,V),\qquad z = e^{\beta\mu}
$$

where $z$ is the **fugacity** and $Z_0 = 1$ for the empty system. The thermodynamic function obtained from it is the [grand potential](../../thermodynamics/open-and-chemical-systems/grand-potential.md)

$$
\Omega(T,V,\mu) = -k_\text{B}T\ln\Xi = U - TS - \mu\langle N\rangle
$$

with $U = \langle E\rangle$ the mean energy and $S$ the entropy. For a large homogeneous system $\Omega = -pV$, with $p$ the pressure. The letter is traditional: this $\Omega$ is an energy and must not be confused with the number of microstates $\Omega$ of the [microcanonical ensemble](../foundations/microcanonical-ensemble.md).

## Derivation

**The probabilities.** Let the system and the reservoir together be isolated, with total energy $E_\text{tot}$ and total particle number $N_\text{tot}$. When the system is in microstate $i$, the number of compatible reservoir states is $e^{S_\text{R}/k_\text{B}}$, with $S_\text{R}$ evaluated at $E_\text{tot}-E_i$ and $N_\text{tot}-N_i$. The [fundamental relation](../../thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation.md) $\dd E = T\,\dd S - p\,\dd V + \mu\,\dd N$ gives

$$
\left(\frac{\partial S_\text{R}}{\partial E}\right)_{V,N} = \frac1T,\qquad \left(\frac{\partial S_\text{R}}{\partial N}\right)_{E,V} = -\frac{\mu}{T}
$$

To first order in $E_i$ and $N_i$, which is exact in the limit of an infinite reservoir,

$$
S_\text{R}(E_\text{tot}-E_i,N_\text{tot}-N_i) = S_\text{R}(E_\text{tot},N_\text{tot}) - \frac{E_i}{T} + \frac{\mu N_i}{T}
$$

All joint microstates are equally likely, so $P_i\propto e^{-(E_i-\mu N_i)/k_\text{B}T}$, and normalization supplies $1/\Xi$.

**The grand potential.** Insert $\ln P_i = -\beta E_i + \beta\mu N_i - \ln\Xi$ into the Gibbs entropy $S = -k_\text{B}\sum_iP_i\ln P_i$:

$$
S = \frac{U}{T} - \frac{\mu\langle N\rangle}{T} + k_\text{B}\ln\Xi
$$

Multiplying by $T$ and rearranging gives $-k_\text{B}T\ln\Xi = U - TS - \mu\langle N\rangle$, as stated.

**The averages.** Differentiating $\ln\Xi$ with respect to $\mu$ at fixed $T$ and $V$ brings down a factor $\beta N_i$ in each term, so

$$
\langle N\rangle = k_\text{B}T\left(\frac{\partial\ln\Xi}{\partial\mu}\right)_{T,V} = -\left(\frac{\partial\Omega}{\partial\mu}\right)_{T,V}
$$

Differentiating with respect to $\beta$ at fixed $\mu$ gives $-\partial\ln\Xi/\partial\beta = U - \mu\langle N\rangle$. The remaining quantities are $S = -(\partial\Omega/\partial T)_{V,\mu}$ and $p = -(\partial\Omega/\partial V)_{T,\mu}$.

**Factorization.** Suppose the system consists of independent sites or single-particle states labelled by $s$, with occupation numbers $n_s$, so that $E = \sum_s n_s\varepsilon_s$ and $N = \sum_s n_s$. Because the total $N$ is unrestricted, each $n_s$ is summed freely and

$$
\Xi = \prod_s \Xi_s,\qquad \Xi_s = \sum_{n_s} e^{-\beta(\varepsilon_s-\mu)n_s}
$$

At fixed $N$ the constraint $\sum_s n_s = N$ would couple all the sums. This factorization is the main practical advantage of the ensemble.

## Worked example: atoms on a surface

A surface offers $M$ separate sites, each of which can hold at most one atom, bound with energy $\varepsilon = -0.12\unit{eV}$ relative to an atom at rest in the gas. We neglect interactions between adsorbed atoms and any internal or vibrational states. The surrounding gas is the reservoir. One site has two states, empty and occupied, so $\Xi_s = 1 + e^{-\beta(\varepsilon-\mu)}$ and its mean occupation is

$$
\theta = \frac{e^{-\beta(\varepsilon-\mu)}}{1+e^{-\beta(\varepsilon-\mu)}} = \frac{1}{e^{\beta(\varepsilon-\mu)}+1}
$$

**Chemical potential of the gas.** For one atom of mass $m$ in a volume $V$, integrating the Boltzmann factor over momentum gives $Z_1 = V(2\pi mk_\text{B}T)^{3/2}/h^3 = V/\lambda^3$, where $\lambda = h/\sqrt{2\pi mk_\text{B}T}$ is the **thermal wavelength**. For a dilute gas of identical atoms $Z_N = Z_1^N/N!$, and the sum over $N$ is an exponential series:

$$
\Xi = \sum_N\frac{1}{N!}\left(\frac{zV}{\lambda^3}\right)^N = e^{zV/\lambda^3}
$$

Hence $\langle N\rangle = zV/\lambda^3$. Since $\Omega = -pV$ gives $pV = k_\text{B}T\ln\Xi = \langle N\rangle k_\text{B}T$, we find $\mu = k_\text{B}T\ln(p\lambda^3/k_\text{B}T)$. Substituting,

$$
\theta = \frac{p}{p+p_0},\qquad p_0(T) = \frac{k_\text{B}T}{\lambda^3}\,e^{\varepsilon/k_\text{B}T}
$$

This is the **Langmuir isotherm**. At the pressure $p_0$ half of the sites are full.

**Numbers for argon.** With $m = 39.95\unit u$ at $T = 100\unit K$, $\lambda = 0.02762\unit{nm}$ and $k_\text{B}T/\lambda^3 = 6.55\times10^{10}\unit{Pa}$. The exponent is $\varepsilon/k_\text{B}T = -0.12\unit{eV}/8.617\unit{meV} = -13.93$, so $p_0 = 5.87\times10^4\unit{Pa}$. At a gas pressure of $10\unit{kPa}$ the chemical potential is $\mu = -0.135\unit{eV}$ and $\theta = 10/(10+58.7) = 0.146$. Cooling to $80\unit K$ lowers $p_0$ to $1.03\unit{kPa}$ and raises the occupation at the same pressure to $0.906$. The curves in the figure treat the gas as ideal at every pressure; real argon would condense before reaching the high-pressure end of the two colder curves.

![Mean occupation of a surface site against gas pressure on a logarithmic scale at 80 K (solid), 100 K (dashed) and 120 K (dotted), for argon atoms bound by 0.12 eV; markers show the pressures at which half of the sites are filled, which rise steeply with temperature](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/langmuir-isotherms.svg)

## Checks

**Dimensions.** $\mu$ and $\varepsilon$ are energies, so every exponent is a pure number. $k_\text{B}T/\lambda^3$ is an energy per volume, which is a pressure.

**Limits.** For $p\ll p_0$ the occupation is $\theta\approx p/p_0$, proportional to pressure, as expected for atoms that do not compete for sites. For $p\gg p_0$ it saturates at $1$.

**Distribution of $N$.** In the ideal gas the probability of finding $N$ atoms in $V$ is $z^NZ_N/\Xi = e^{-\langle N\rangle}\langle N\rangle^N/N!$, a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). This is what one expects from many atoms placed independently. In a cube of side $5\unit{nm}$ in a gas at $300\unit K$ and $1\unit{atm}$, $\langle N\rangle = 3.06$ and the cube is empty $4.7\%$ of the time.

**Agreement with the canonical ensemble.** For large systems with short-range forces the relative spread of $N$ is negligible away from phase transitions, and both ensembles give the same equation of state, as $pV = \langle N\rangle k_\text{B}T$ shows here.

## Common mistakes

- **Expecting $\mu$ to be positive.** In the example it is $-0.135\unit{eV}$. For a dilute gas $p\lambda^3\ll k_\text{B}T$, so the logarithm is negative. The value also depends on the zero chosen for energy; the adsorbed atom and the gas must share the same zero.
- **Confusing $N$ with $\langle N\rangle$.** $N$ is a random variable that takes integer values. $\langle N\rangle$ is set by $\mu$, $T$ and $V$ and need not be an integer.
- **Treating $\mu$ and $N$ as both controlled.** One fixes either the particle number or the chemical potential. When $N$ is given, $\mu$ is found by solving $\langle N\rangle(\mu) = N$.
- **Omitting the $N!$ in $Z_N$ for a gas.** Without it the sum over $N$ is a geometric series that diverges for $zV/\lambda^3\ge1$ and does not describe a gas.
- **Applying it to small closed systems.** An atomic nucleus or a small molecule has a definite number of particles, and the spread in $N$ introduced by the ensemble is then an artefact.

## Connections

This page extends the [canonical ensemble](partition-function.md) and gives the microscopic meaning of the [grand potential](../../thermodynamics/open-and-chemical-systems/grand-potential.md). The spread of $N$ and its link with compressibility are treated in *Fluctuations*. The factorization over single-particle states is the starting point of quantum statistics. Allowing $n_s = 0,1$ gives *Fermi-Dirac statistics*, whose occupation has the same form as $\theta$ above, and allowing every $n_s = 0,1,2,\dots$ gives *Bose-Einstein statistics*. Equality of chemical potentials also governs [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md) and [phase equilibrium](../../thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md).
