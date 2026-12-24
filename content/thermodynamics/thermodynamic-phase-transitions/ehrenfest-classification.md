---
id: thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification
title: "Ehrenfest classification"
summary: "First- and second-order phase transitions from discontinuities in derivatives of G."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium]
tags: [thermodynamics, phase-transitions, critical-phenomena]
references:
  - title: "Phase transition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Phase_transition"
    license: "CC-BY-SA-4.0"
    note: "Ehrenfest classification and its limits; heat-capacity exponents of the helium lambda transition and of the uniaxial (Ising) class; order parameter."
aliases: [classificazione di Ehrenfest]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Ice melting in a glass and a metal turning superconducting are both phase transitions, but they behave very differently. Melting ice stays at one temperature while it absorbs a large amount of heat, and ice and water sit side by side. The metal switches with no latent heat and no mixture of old and new phase: just below the transition it is almost the same as just above. In 1933 Paul Ehrenfest proposed a way to sort such cases: look at the Gibbs free energy, and ask how many times it must be differentiated before a jump appears. The picture to keep in mind is a road. At a first-order transition the road has a sharp corner. At a second-order one its direction is continuous, but its curvature changes suddenly.

## The classification

Let $G(T, p)$ be the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md) of a fixed amount of substance, in joules, as a function of the absolute temperature $T$ and the pressure $p$. $G$ itself is always continuous, since at the transition the two phases have equal free energy per mole. **A transition is of order $n$ if the lowest derivatives of $G$ that are discontinuous there are the $n$-th ones.**

The first derivatives are the entropy $S$ and the volume $V$:

$$
S = -\left(\frac{\partial G}{\partial T}\right)_p, \qquad V = \left(\frac{\partial G}{\partial p}\right)_T .
$$

The second derivatives are the [response functions](../thermodynamic-potentials/response-functions.md), namely the heat capacity $C_p$ in $\mathrm{J/K}$, the compressibility $\kappa_T$ in $\mathrm{Pa^{-1}}$ and the expansion coefficient $\beta$ in $\mathrm{K^{-1}}$:

$$
C_p = -T\,\frac{\partial^2G}{\partial T^2}, \qquad V\kappa_T = -\frac{\partial^2G}{\partial p^2}, \qquad V\beta = \frac{\partial^2G}{\partial T\,\partial p} .
$$

- **First order:** $S$ or $V$ jumps, usually both. A jump $\Delta S$ means a [latent heat](../temperature-and-heat/latent-heat.md) $L = T\Delta S$, and a jump $\Delta V$ a change of density. Melting, boiling and sublimation belong here. The two phases can coexist.
- **Second order:** $S$ and $V$ are continuous, while $C_p$, $\kappa_T$ or $\beta$ jumps. There is no latent heat.

![Gibbs free energy, entropy and heat capacity near a first-order transition (kink in $G$, jump in $S$) and near a second-order transition (jump in $C_p$).](../../../figures/thermodynamics/thermodynamic-phase-transitions/ehrenfest.svg)

In the upper row of the figure the heat capacity has a spike at the transition: heat is absorbed at constant temperature, so $C_p$ is infinite at that single point.

## The slope of a second-order line

For a first-order transition the slope of the line in the $p$–$T$ plane is given by the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md), $\dd p/\dd T = \Delta S/\Delta V$. At a second-order transition this reads $0/0$ and says nothing. Ehrenfest found the replacement.

Call the two phases 1 and 2, and let $\Delta X = X_2 - X_1$. All along the line the entropies are equal, $S_1 = S_2$. Move a step $(\dd T, \dd p)$ along it. The entropies are equal at the new point too, so $\dd S_1 = \dd S_2$. For each phase, using the [Maxwell relation](../thermodynamic-potentials/maxwell-relations.md) $(\partial S/\partial p)_T = -(\partial V/\partial T)_p = -V\beta$,

$$
\dd S = \frac{C_p}{T}\,\dd T - V\beta\,\dd p .
$$

Subtracting the two phases gives $0 = \Delta C_p\,\dd T/T - V\Delta\beta\,\dd p$. The volumes are equal along the line as well, and $\dd V = V\beta\,\dd T - V\kappa_T\,\dd p$ gives $0 = \Delta\beta\,\dd T - \Delta\kappa_T\,\dd p$. Therefore

$$
\frac{\dd p}{\dd T} = \frac{\Delta C_p}{TV\,\Delta\beta}, \qquad \frac{\dd p}{\dd T} = \frac{\Delta\beta}{\Delta\kappa_T} .
$$

These are the **Ehrenfest equations**. Both must give the same slope, so the three jumps are not independent: $\Delta C_p\,\Delta\kappa_T = TV(\Delta\beta)^2$.

**Dimensional check.** In the first, $\mathrm{(J/K)/(K\cdot m^3\cdot K^{-1})} = \mathrm{J/(m^3\,K)} = \mathrm{Pa/K}$. In the second, $\mathrm{K^{-1}/Pa^{-1}} = \mathrm{Pa/K}$.

## Worked example: a superconductor

In zero magnetic field the [superconducting transition](../../condensed-matter-physics/superconductivity/superconductivity-phenomenology.md) is a good second-order case. In the simple two-fluid model, the electronic heat capacities of the superconducting and normal states are

$$
C_s = 3\gamma\,\frac{T^3}{T_c^2}, \qquad C_n = \gamma T ,
$$

with $\gamma$ a constant of the metal and $T_c$ the transition temperature.

*Is there a latent heat?* Integrating $C/T$ from zero gives $S_s = \gamma T^3/T_c^2$ and $S_n = \gamma T$. At $T_c$ both equal $\gamma T_c$, so $\Delta S = 0$ and there is none. *Does the heat capacity jump?* At $T_c$ it falls from $3\gamma T_c$ to $\gamma T_c$ on warming, a jump of $2\gamma T_c$. This is the left panel of the figure below.

*What do the Ehrenfest equations add?* For lead $T_c = 7.19\unit{K}$, and the jump per unit volume, found from measurements of the critical field, is about $3.1\times10^3\unit{J/(m^3\,K)}$, higher in the superconducting state. Pressure lowers $T_c$ by roughly $0.38\unit{K}$ per gigapascal, so the line has slope $\dd p/\dd T \approx -2.6\times10^9\unit{Pa/K}$. The first equation then predicts

$$
\Delta\beta = \frac{\Delta C_p/V}{T_c\,\dd p/\dd T} \approx \frac{3.1\times10^3}{7.19\times(-2.6\times10^9)} \approx -1.7\times10^{-7}\unit{K^{-1}} .
$$

The expansion coefficient drops on entering the superconducting state, by an amount several hundred times smaller than the expansion coefficient of lead at room temperature, $8.7\times10^{-5}\unit{K^{-1}}$.

## Where a jump comes from

A jump appears naturally if the new phase is described by an **order parameter** $\phi$ that is zero above $T_c$ and grows continuously below it. Suppose that near $T_c$ the free energy can be expanded as

$$
G(T, \phi) = G_0(T) + \tfrac12a(T - T_c)\,\phi^2 + \tfrac14b\,\phi^4, \qquad a, b > 0 .
$$

Equilibrium minimizes $G$: $\partial G/\partial\phi = \phi\,[a(T - T_c) + b\phi^2] = 0$. Above $T_c$ the only real solution is $\phi = 0$. Below it the minimum is at $\phi^2 = a(T_c - T)/b$, and inserting this gives $G = G_0 - a^2(T_c - T)^2/(4b)$. The extra term and its first derivative vanish at $T_c$, but $-T\,\partial^2G/\partial T^2$ gains $a^2T_c/(2b)$: exactly Ehrenfest's second order. This is *Landau's theory*. It treats $\phi$ as uniform and ignores its fluctuations.

## Limits of the classification

Many continuous transitions do not show a simple jump, because fluctuations of the order parameter become large near $T_c$. The singular part of the heat capacity then varies as $|t|^{-\alpha}$, with $t = (T - T_c)/T_c$ and $\alpha$ a **critical exponent**.

![Left: heat capacity of a superconductor in the two-fluid model, which falls from 3 to 1 in units of γTc at the transition: a finite jump. Right: growth of the singular part of the heat capacity, (|t|^−α − 1)/α, with each power of ten of approach to the transition. For the liquid–gas critical point (solid) it diverges; for helium (dashed) it follows the logarithm (dotted) closely but eventually saturates; a finite jump does not grow.](../../../figures/thermodynamics/thermodynamic-phase-transitions/jump-against-divergence.svg)

- At the **liquid–gas critical point** $\alpha \approx 0.110$: the heat capacity at constant volume diverges, though slowly. A million times closer to $T_c$ the factor $|t|^{-\alpha}$ has grown by only $10^{0.66} = 4.6$.
- At the **lambda transition of helium** $\alpha \approx -0.013$, slightly negative. The heat capacity therefore has a very sharp but *finite* peak. It long looked like a logarithmic divergence, and the right panel shows why the two are hard to tell apart.

Modern usage therefore keeps two classes: **first-order** transitions, with a jump in a first derivative of $G$, and **continuous** transitions, without one. "Second order" is often used as a synonym for the latter, whether or not anything jumps.

## Common mistakes

- **"Second-order means a weaker first-order transition."** With a small latent heat a transition is still first order. A continuous one has none.
- **"Supercooling is possible at any transition."** In the Landau example $\phi = 0$ is a maximum of $G$ below $T_c$, so the old phase is unstable there, not metastable.
- **Fixing the order once and for all.** One substance can show both. Boiling is first order all along the vaporization curve, but the transition at its end, the critical point, is continuous. A type-I superconductor in a magnetic field has a latent heat, and in zero field it does not.

## Connections

The page builds on the [conditions for phase equilibrium](conditions-for-phase-equilibrium.md). The coexistence curves of [phase diagrams](phase-diagrams.md) are lines of first-order transitions, and the [Maxwell construction](maxwell-construction.md) shows how one arises in a model fluid. The theory of critical exponents belongs to statistical mechanics.
