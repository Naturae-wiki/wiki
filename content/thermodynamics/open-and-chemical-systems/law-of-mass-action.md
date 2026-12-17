---
id: thermodynamics/open-and-chemical-systems/law-of-mass-action
title: "Law of mass action"
summary: "Equilibrium constants for gas reactions and van 't Hoff's equation."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-equilibrium]
tags: [thermodynamics, chemistry, equilibrium]
aliases: [legge di azione di massa, "legge dell'azione di massa"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For reactions between ideal gases (or in ideal dilute solutions), the equilibrium condition $\sum\nu_i\mu_i = 0$ becomes the **law of mass action**: a particular ratio of partial pressures (or concentrations) is a constant that depends only on temperature.

## Derivation

For ideal gases, $\mu_i = \mu_i^\circ(T) + RT\ln(p_i/p^\circ)$ ([chemical potential](chemical-potential.md)). Substituting into $\sum_i\nu_i\mu_i = 0$:

$$
\sum_i\nu_i\mu_i^\circ + RT\sum_i\nu_i\ln\frac{p_i}{p^\circ} = 0
$$

Defining the **standard reaction Gibbs energy** $\Delta_rG^\circ = \sum_i\nu_i\mu_i^\circ$,

$$
K(T) = \prod_i\left(\frac{p_i}{p^\circ}\right)^{\nu_i} = \exp\left(-\frac{\Delta_rG^\circ}{RT}\right)
$$

$K$ is the **equilibrium constant**. For $\mathrm{N_2} + 3\mathrm{H_2} \rightleftharpoons 2\mathrm{NH_3}$:

$$
K = \frac{(p_{\mathrm{NH_3}}/p^\circ)^2}{(p_{\mathrm{N_2}}/p^\circ)(p_{\mathrm{H_2}}/p^\circ)^3}
$$

## Reading K

- $\Delta_rG^\circ < 0$: $K > 1$, products favoured.
- $\Delta_rG^\circ > 0$: $K < 1$, reactants favoured.
- Each $5.7\unit{kJ/mol}$ in $\Delta_rG^\circ$ changes $K$ by a factor of 10 at room temperature ($RT\ln10 \approx 5.7\unit{kJ/mol}$).

## Temperature dependence: van 't Hoff equation

Using $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ and the Gibbs–Helmholtz relation,

$$
\frac{\dd\ln K}{\dd T} = \frac{\Delta_rH^\circ}{RT^2}
$$

Exothermic reactions ($\Delta_rH^\circ < 0$) have $K$ decreasing with temperature, endothermic ones increasing. The equation has the same form as the [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md).

![$\ln K$ versus $1/T$ for an exothermic and an endothermic reaction: straight lines with slope $-\Delta_rH^\circ/R$.](../../../figures/thermodynamics/open-and-chemical-systems/van-t-hoff.svg)

**Example: ammonia synthesis.** $\Delta_rH^\circ \approx -92\unit{kJ/mol}$ and $K \approx 6\times10^5$ at $298\unit{K}$, but the reaction is far too slow there. At the $700\unit{K}$ needed for a fast rate with an iron catalyst, van 't Hoff gives $K$ smaller by roughly $e^{-(92000/8.314)(1/298 - 1/700)} \approx e^{-21}$, i.e. $K \sim 10^{-4}$. Haber and Bosch compensated by working at about $200\unit{bar}$: high pressure shifts the equilibrium towards ammonia (fewer moles of gas), Le Chatelier's principle in action.

## In solution

For dilute solutes, partial pressures are replaced by concentrations relative to a standard $c^\circ = 1\unit{mol/L}$. The same law governs acid dissociation ($K_a$), solubility products and biochemical equilibria.
