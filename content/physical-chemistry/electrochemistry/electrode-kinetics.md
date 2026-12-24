---
id: physical-chemistry/electrochemistry/electrode-kinetics
title: "Electrode kinetics and overpotential"
summary: "The current through an electrode as a function of overpotential, exchange current density, and the Butler-Volmer and Tafel equations."
prerequisites: [physical-chemistry/electrochemistry/nernst-equation, physical-chemistry/chemical-kinetics/transition-state-theory]
tags: [physical-chemistry, electrochemistry, overpotential, butler-volmer, tafel, kinetics]
aliases: [cinetica elettrodica, sovratensione, equazione di Butler-Volmer]
references:
  - title: "Butler–Volmer equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Butler%E2%80%93Volmer_equation"
    license: "CC-BY-SA-4.0"
    note: "Overpotential, transfer coefficients, positive anodic current, limits at low and high overpotential, mass transfer form. Formulas not readable, derived here."
  - title: "Exchange current density"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Exchange_current_density"
    license: "CC-BY-SA-4.0"
    note: "Definition, and values for proton reduction in 1 mol/kg sulfuric acid on platinum, nickel and lead, used in the example and the figure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The Nernst equation tells which voltage an electrode has when nothing flows. It says nothing about how much current can be drawn. Platinum and lead electrodes in the same acid, under the same hydrogen pressure, have the same equilibrium potential for the hydrogen electrode, but at a slightly more negative potential platinum evolves hydrogen briskly and lead does practically nothing. The difference is one of rate.

An electrode reaction is a chemical reaction in which one of the reactants is an electron held by the metal. We can change the energy of that electron at will, by turning a knob on a power supply. This gives electrochemistry something ordinary kinetics lacks: a direct control over the height of the activation barrier. The current then measures the rate.

## Current is a rate

Consider a one-electron reaction at an electrode of area $A$,

$$
\mathrm{O + e^- \rightleftharpoons R}
$$

where O is the oxidised and R the reduced form, both in solution. If the reaction converts $v$ moles per second and square metre, the **current density** is

$$
j = \frac{I}{A} = Fv
$$

with $I$ the current in amperes and $F = 96485\unit{C/mol}$ the Faraday constant; $j$ is in $\mathrm{A/m^2}$. By convention an oxidation current (*anodic*) is positive and a reduction current (*cathodic*) negative.

The **overpotential** is the deviation of the electrode potential $E$ from its equilibrium value:

$$
\eta = E - E_\text{eq}
$$

With $\eta>0$ the electrode takes electrons away from the solution, and oxidation prevails; with $\eta<0$ reduction prevails.

## How the potential moves the barrier

Making the electrode more positive by $\Delta E$ lowers the Gibbs energy of the electrons in the metal by $F\Delta E$ per mole. The initial state of the reduction, $\mathrm{O+e^-}$, sinks by this amount relative to R. The transition state lies between the two, and only part of the change reaches it. If the barrier for reduction rises by $\alpha F\Delta E$, that for oxidation must fall by the rest:

$$
\Delta^\ddagger G_\text{red} \to \Delta^\ddagger G_\text{red}+\alpha F\Delta E, \qquad \Delta^\ddagger G_\text{ox}\to\Delta^\ddagger G_\text{ox}-(1-\alpha)F\Delta E
$$

The number $\alpha$, between 0 and 1, is the **transfer coefficient**, often near $0.5$. The two changes must differ by exactly $F\Delta E$, since the difference of the barriers is the reaction Gibbs energy.

[Transition state theory](../chemical-kinetics/transition-state-theory.md) makes the rate constants exponential in the barriers. Measuring $E$ from the standard potential $E^\circ$, where the two constants have a common value $k^\circ$ in $\mathrm{m/s}$,

$$
k_\text{red} = k^\circ e^{-\alpha F(E-E^\circ)/RT}, \qquad k_\text{ox} = k^\circ e^{(1-\alpha)F(E-E^\circ)/RT}
$$

## The Butler-Volmer equation

With $c_\mathrm O$ and $c_\mathrm R$ the concentrations at the surface, in $\mathrm{mol/m^3}$, the net current density is oxidation minus reduction:

$$
j = F\left(k_\text{ox}\,c_\mathrm R-k_\text{red}\,c_\mathrm O\right)
$$

**At equilibrium** the two terms are equal, so $e^{F(E_\text{eq}-E^\circ)/RT} = c_\mathrm O/c_\mathrm R$. This is the [Nernst equation](nernst-equation.md): kinetics gives back thermodynamics, for any value of $\alpha$. But the terms are not zero. Each has the magnitude

$$
j_0 = Fk^\circ c_\mathrm R\left(\frac{c_\mathrm O}{c_\mathrm R}\right)^{1-\alpha} = Fk^\circ c_\mathrm O^{\,1-\alpha}c_\mathrm R^{\,\alpha}
$$

called the **exchange current density**. It is the traffic across the interface, equal in both directions, when no net current flows.

**Away from equilibrium**, write $E = E_\text{eq}+\eta$. If the current is small enough to leave the surface concentrations equal to those of the bulk, each term is $j_0$ times its own exponential in $\eta$:

$$
j = j_0\left[e^{(1-\alpha)F\eta/RT}-e^{-\alpha F\eta/RT}\right]
$$

This is the **Butler-Volmer equation**, named after John Alfred Valentine Butler and Max Volmer. At $25\,^\circ\mathrm C$, $RT/F = 25.7\unit{mV}$ sets the scale of $\eta$.

![Left: Butler-Volmer curve for a one-electron reaction with transfer coefficient 0.5 and exchange current density 10 A per square metre. At zero overpotential the anodic and cathodic parts are plus and minus 10 and cancel; at larger overpotentials one of them takes over. Right: logarithm of the hydrogen evolution current on platinum, nickel and lead. The straight parts are parallel; extended to zero overpotential they meet the axis at the exchange current densities, marked by dots.](../../../figures/physical-chemistry/electrochemistry/butler-volmer-and-tafel.svg)

## Small and large overpotentials

**Small.** For $|\eta|\ll RT/F$, expand both exponentials to first order. The $\alpha$ terms combine and disappear:

$$
j \approx j_0\,\frac{F\eta}{RT}
$$

The electrode behaves as a resistor. The product of resistance and area is $R_\text{ct} = RT/(Fj_0)$, the *charge-transfer resistance*. For $j_0 = 10\unit{A/m^2}$ it is $2.6\times10^{-3}\unit{\Omega\,m^2}$, and an overpotential of $5\unit{mV}$ gives $1.95\unit{A/m^2}$. A large $j_0$ means that current flows with hardly any deviation from equilibrium, as a reference electrode requires.

**Large.** When $\eta$ is strongly negative, only the reduction term is left, $|j| = j_0e^{-\alpha F\eta/RT}$. Solved for the overpotential it is the **Tafel equation**:

$$
|\eta| = b\,\log_{10}\frac{|j|}{j_0}, \qquad b = \frac{2.303\,RT}{\alpha F}
$$

For an anodic current $1-\alpha$ replaces $\alpha$. With $\alpha = 0.5$ at $25\,^\circ\mathrm C$ the **Tafel slope** $b$ is $118\unit{mV}$ per tenfold increase of the current. The neglected term is below 1% of the other when $e^{-F|\eta|/RT}<0.01$, that is for $|\eta|>118\unit{mV}$, whatever $\alpha$.

## Worked examples

**Reading a Tafel plot.** Suppose that a one-electron oxidation gives $j = 2.0\unit{A/m^2}$ at $\eta = 0.150\unit{V}$ and $14.0\unit{A/m^2}$ at $0.250\unit{V}$.

1. Slope: $b = 0.100/\log_{10}(14.0/2.0) = 0.100/0.845 = 0.118\unit{V}$.
2. Transfer coefficient: $1-\alpha = 0.0592/0.118 = 0.50$.
3. Exchange current density: $j_0 = 2.0\times10^{-0.150/0.1183} = 0.108\unit{A/m^2}$.
4. Check: both overpotentials exceed $118\unit{mV}$, so dropping the reverse current was justified.

**Why the metal matters.** For hydrogen evolution in sulfuric acid of $1\unit{mol/kg}$, tabulated exchange current densities are about $8\unit{A/m^2}$ on platinum, $0.06\unit{A/m^2}$ on nickel and $1\times10^{-8}\unit{A/m^2}$ on lead. Taking $\alpha = 0.5$ for all, a current density of $100\unit{A/m^2}$ needs

$$
|\eta| = 0.13\unit{V}\ \text{(Pt)}, \qquad 0.38\unit{V}\ \text{(Ni)}, \qquad 1.18\unit{V}\ \text{(Pb)}
$$

The equilibrium potential is the same in all three cases. The metal takes part in the reaction, because hydrogen atoms bind to its surface on the way to $\mathrm{H_2}$; it is a catalyst, and $j_0$ measures its activity. A low $j_0$ can also be welcome: a lead-acid battery can be charged because hydrogen evolution on lead is so slow. The three numbers are estimates. Real Tafel slopes vary with the metal, and that of platinum in acid is smaller than $118\unit{mV}$ at low overpotential.

## When supply sets the limit

The exponential cannot go on for ever. A fast reaction empties the layer of solution near the electrode, and then the current depends on how quickly fresh reactant arrives. If it diffuses with coefficient $D$ through a layer of thickness $\delta$, the flux is greatest when the surface concentration is zero, and the **limiting current density** is

$$
j_\text{lim} = \frac{FDc}{\delta}
$$

for one electron. With $D = 1.0\times10^{-9}\unit{m^2/s}$, $\delta = 0.10\unit{mm}$ and $c = 10\unit{mol/m^3}$ (that is $0.010\unit{mol/L}$), $j_\text{lim} = 9.6\unit{A/m^2}$. A more negative potential does not raise it; stirring, which thins the layer, does.

The total overpotential thus has an *activation* part, treated above, and a *concentration* part. In a working cell the resistance of the solution takes away a further $IR$, which is not a property of the electrode reaction.

## Common mistakes and limits

- **Reading rates from standard potentials.** $E^\circ$ and $E_\text{eq}$ say what can happen. A reaction allowed by thermodynamics may be too slow to notice.
- **Thinking that nothing happens at equilibrium.** Oxidation and reduction go on at the rate $j_0/F$; only the net current is zero.
- **Using the Tafel equation near $\eta = 0$.** There the logarithm fails; the linear form applies.
- **Forgetting that $j_0$ has conditions.** It depends on the electrode material, the state of its surface, concentrations and temperature.
- **Inserting $n$ electrons in the exponent.** Reactions with several electrons proceed in steps. The equation is then used with empirical coefficients $\alpha_a$ and $\alpha_c$, which need not add to 1.
- **Extending the law without end.** A constant $\alpha$ is an approximation. *Marcus theory of electron transfer* shows how the barrier really depends on the driving force.

## Connections

The page joins the equilibrium of the [Nernst equation](nernst-equation.md) to the barrier of [transition state theory](../chemical-kinetics/transition-state-theory.md). The potential difference that acts on the barrier falls across the *electrical double layer*. Overpotentials explain why *electrolysis* needs more than the equilibrium voltage and why *fuel cells* give less; in *corrosion* an anodic and a cathodic reaction with different $j_0$ share one surface, and *voltammetry* records $j$ while $E$ is varied.
