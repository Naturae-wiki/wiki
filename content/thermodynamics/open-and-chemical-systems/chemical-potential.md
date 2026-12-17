---
id: thermodynamics/open-and-chemical-systems/chemical-potential
title: "Chemical potential"
summary: "The energy cost of adding particles, mu = (dG/dN)_{T,p}, for open systems."
prerequisites: [thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermodynamics, chemical-potential, open-systems]
aliases: [potenziale chimico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a system can exchange particles with its surroundings, a new intensive variable governs the exchange: the **chemical potential** $\mu$. Particles flow from regions of high $\mu$ to regions of low $\mu$, as heat flows from high to low temperature.

## Definition

For an open system the [fundamental relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md) gains a term:

$$
\dd U = T\,\dd S - p\,\dd V + \mu\,\dd N
$$

so

$$
\mu = \left(\frac{\partial U}{\partial N}\right)_{S,V} = \left(\frac{\partial F}{\partial N}\right)_{T,V} = \left(\frac{\partial G}{\partial N}\right)_{T,p}
$$

It is the change in energy (or free energy) when one particle is added under the stated conditions. With $N$ counted in moles, $\mu$ is in $\mathrm{J/mol}$.

## μ as Gibbs free energy per particle

For a single component, $G(T, p, N)$ is extensive and $T$, $p$ are intensive, so $G = N\,g(T, p)$ and

$$
\mu = \frac{G}{N}
$$

For a mixture, $G = \sum_i\mu_iN_i$ ([Euler relation](euler-relation-and-gibbs-duhem.md)).

## Ideal gas

From $\dd\mu = -s\,\dd T + v\,\dd p$ at constant $T$ with $v = RT/p$ (per mole),

$$
\mu(T, p) = \mu^\circ(T) + RT\ln\frac{p}{p^\circ}
$$

where $\mu^\circ$ is the value at a standard pressure $p^\circ$ (usually $1\unit{bar}$). In a mixture, $p$ is replaced by the partial pressure $p_i$. The logarithmic dependence on pressure (or concentration) is the origin of the law of mass action and of the Nernst equation in electrochemistry.

## Where it appears

- **Phase equilibrium:** coexisting phases have equal $\mu$ ([conditions for phase equilibrium](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md)).
- **Chemical equilibrium:** $\sum_i\nu_i\mu_i = 0$ ([chemical equilibrium](chemical-equilibrium.md)).
- **Diffusion and osmosis:** particles move down gradients of $\mu$, not necessarily down gradients of concentration.
- **Gravity:** in an isothermal atmosphere, equilibrium requires $\mu + mgh$ to be uniform, which gives the barometric formula $p(h) = p_0e^{-mgh/(k_\text{B}T)}$.
- **Semiconductors:** the chemical potential of the electrons is the Fermi level; a battery's voltage is the difference of electrochemical potentials divided by the charge.

**Example: barometric formula.** For nitrogen at $290\unit{K}$, $k_\text{B}T/(mg) \approx 8.8\unit{km}$: the pressure falls by a factor $e$ every $8.8\unit{km}$ of altitude (in an isothermal model).
