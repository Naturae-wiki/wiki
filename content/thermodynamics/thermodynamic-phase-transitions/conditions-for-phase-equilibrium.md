---
id: thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium
title: "Conditions for phase equilibrium"
summary: "Equal temperature, pressure and chemical potential between coexisting phases."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/phase-diagrams, thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, phases, chemical-potential]
aliases: [condizioni di equilibrio tra fasi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Close a bottle half full of water and wait. At first some water evaporates, then the level stops changing. The molecules have not stopped moving: every second huge numbers leave the liquid and equally many return. What has been reached is a balance, and thermodynamics can state its terms exactly. Two bodies in contact stop exchanging energy when their temperatures are equal, and stop exchanging volume when their pressures are equal. Two phases can also exchange *molecules*, so a third quantity must be equal, the **chemical potential**. The picture to keep in mind is of three open channels between the phases, each with its own "level" that has to match before the flow stops.

## Statement

Let phases 1 and 2 of a pure substance be in contact through a flat interface that lets energy, volume and matter pass. They are in equilibrium only if

$$
T_1 = T_2, \qquad p_1 = p_2, \qquad \mu_1 = \mu_2 .
$$

Here $T$ is the absolute temperature in kelvins, $p$ the pressure in pascals, and $\mu$ the [chemical potential](../open-and-chemical-systems/chemical-potential.md), in $\mathrm{J/mol}$ when the amount of substance $N$ is counted in moles. The three equalities are called thermal, mechanical and chemical (or diffusive) equilibrium.

## Derivation from maximum entropy

Put the two phases in a rigid, insulated, closed container. The totals of internal energy $U$, volume $V$ and amount $N$ are fixed, so whatever one phase gains the other loses:

$$
\dd U_2 = -\dd U_1, \qquad \dd V_2 = -\dd V_1, \qquad \dd N_2 = -\dd N_1 .
$$

![Left: a liquid and its vapour in an isolated container, exchanging energy, volume and matter through the interface while the totals stay fixed. Right: chemical potential of liquid water (solid) and of its vapour (dashed) at 100 °C against pressure, measured from the common value at the vapour pressure. The lower curve is the stable phase: matter evaporates below the vapour pressure and condenses above it.](../../../figures/thermodynamics/thermodynamic-phase-transitions/chemical-potential-exchange.svg)

By the [second law](../second-law/principle-of-increase-of-entropy.md), an isolated system is in equilibrium when its entropy $S = S_1 + S_2$ is at a maximum. For each phase, the [fundamental relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md) $\dd U = T\,\dd S - p\,\dd V + \mu\,\dd N$, solved for $\dd S$, is

$$
\dd S = \frac1T\,\dd U + \frac pT\,\dd V - \frac\mu T\,\dd N .
$$

Write this for both phases, add, and use the three constraints to eliminate the changes in phase 2:

$$
\dd S = \left(\frac1{T_1} - \frac1{T_2}\right)\dd U_1 + \left(\frac{p_1}{T_1} - \frac{p_2}{T_2}\right)\dd V_1 - \left(\frac{\mu_1}{T_1} - \frac{\mu_2}{T_2}\right)\dd N_1 .
$$

At a maximum $\dd S = 0$ for every small exchange. The three changes can be chosen independently, so each bracket must vanish by itself. The first gives $T_1 = T_2$. With equal temperatures the second gives $p_1 = p_2$, and the third $\mu_1 = \mu_2$.

**Dimensional check.** $\mu\,\dd N/T$ is $\mathrm{(J/mol)\cdot mol/K} = \mathrm{J/K}$, an entropy, as are $\dd U/T$ and $p\,\dd V/T$.

The derivation also shows what happens when a channel is closed. If the wall between the parts is rigid, $\dd V_1 = 0$ and the pressures may differ. If it does not let molecules through, $\dd N_1 = 0$ and the chemical potentials may differ. Each equality belongs to an exchange that is allowed.

## Which way matter flows

Before equilibrium, suppose $T$ and $p$ are already equal but $\mu_1 > \mu_2$. Then

$$
\dd S = -\frac{\mu_1 - \mu_2}{T}\,\dd N_1 ,
$$

and an increase of entropy needs $\dd N_1 < 0$: matter leaves phase 1. Molecules pass from **higher to lower chemical potential**, as heat passes from higher to lower temperature.

At fixed $T$ and $p$ the same result follows from the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md), since then $\dd G = \mu_1\,\dd N_1 + \mu_2\,\dd N_2 = (\mu_1 - \mu_2)\,\dd N_1$, which must be negative. If one phase has the lower $\mu$ everywhere, all the matter ends up there and the other phase disappears. Coexistence is the special case of a tie.

## Worked example: water and its vapour

The right panel of the figure applies this to water at $100^\circ\mathrm{C}$. At constant temperature $\dd\mu = v\,\dd p$, with $v$ the molar volume. Measure both chemical potentials from their common value at the vapour pressure $p_s = 101.3\unit{kPa}$.

- *Vapour*, treated as an ideal gas with $v = RT/p$: $\mu_g = RT\ln(p/p_s)$. At $p = 0.80\,p_s$ this is $8.314\times373.15\times\ln 0.80 = -692\unit{J/mol}$.
- *Liquid*, nearly incompressible with $v = 1.88\times10^{-5}\unit{m^3/mol}$: $\mu_l = v\,(p - p_s) = -0.38\unit{J/mol}$, practically zero.

So at $0.80\,p_s$ the vapour lies $692\unit{J/mol}$ lower, and the liquid evaporates completely if that pressure is maintained. Above $p_s$ the order is reversed and the vapour condenses.

The same calculation explains drying. At $25^\circ\mathrm{C}$ and a relative humidity of $50\%$, the vapour in the air has half the pressure it would have in equilibrium with water. Its chemical potential is lower than the liquid's by $RT\ln 2 = 8.314\times298.15\times0.693 = 1.72\unit{kJ/mol}$, and the washing dries although the air is far below the boiling point.

**Check (limit).** At $p = p_s$ both expressions give zero, so the two phases coexist, in any proportion. The condition fixes $T$ and $p$ but says nothing about *how much* of each phase there is.

## Coexistence curves and triple points

For a pure substance $\mu$ is the Gibbs free energy per mole, a function $\mu(T, p)$ for each phase. The condition

$$
\mu_1(T, p) = \mu_2(T, p)
$$

is one equation in two unknowns, so its solutions form a **curve**: the coexistence curve of the [phase diagram](phase-diagrams.md). Three phases together require $\mu_1 = \mu_2 = \mu_3$, two equations in two unknowns, which leaves isolated **points**, the triple points. Four phases would need three equations for two unknowns, which in general have no solution. The [Gibbs phase rule](gibbs-phase-rule.md) extends this count to any number of components.

## Mixtures

With several components the argument is repeated for each of them. The entropy of each phase contains a term $-\mu_i\,\dd N_i/T$ for every species $i$, and each $\dd N_i$ is independent, so

$$
\mu_i^{(1)} = \mu_i^{(2)}
$$

for every species that can pass between the phases. The compositions generally *differ*: the vapour above a dilute solution of ethanol in water is richer in ethanol than the liquid, although each substance has the same chemical potential in both phases. If a membrane stops one species, its condition is dropped and a pressure difference can remain, which is [osmotic pressure](../open-and-chemical-systems/osmotic-pressure.md).

## Common mistakes and limits

- **"Equal chemical potential means equal concentration."** Liquid water at $25^\circ\mathrm{C}$ is over $40\,000$ times denser than its saturated vapour, yet they coexist.
- **"Equilibrium means nothing happens."** Molecules cross the interface all the time; only the net flow is zero.
- **"The free energies $G_1$ and $G_2$ must be equal."** It is $G$ *per mole* that must match. The totals depend on how much of each phase is present.
- **Curved interfaces.** Surface tension $\gamma$ makes the pressure inside a drop of radius $r$ larger by $2\gamma/r$, because moving the interface now changes its area too. Temperatures and chemical potentials are still equal. The vapour pressure of a water drop rises by only $0.1\%$ at $r = 1\unit{\mu m}$, but by $11\%$ at $10\unit{nm}$.
- **Tall columns.** In a gravitational field the pressure varies with height, and $\mu$ plus the potential energy per mole is uniform instead of $\mu$.

## Connections

The page rests on the [chemical potential](../open-and-chemical-systems/chemical-potential.md) and on entropy maximization. Following the equality $\mu_1 = \mu_2$ along a coexistence curve gives the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md); applying it to a model fluid gives the [Maxwell construction](maxwell-construction.md); replacing phases by reacting species leads to [chemical equilibrium](../open-and-chemical-systems/chemical-equilibrium.md).
