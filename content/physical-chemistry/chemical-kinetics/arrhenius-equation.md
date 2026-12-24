---
id: physical-chemistry/chemical-kinetics/arrhenius-equation
title: "Arrhenius equation"
summary: "The exponential dependence of rate constants on temperature, activation energy and pre-exponential factor, and how they are found from data."
prerequisites: [physical-chemistry/chemical-kinetics/rate-laws-and-reaction-order]
tags: [chemical-kinetics, arrhenius-equation, activation-energy, pre-exponential-factor, temperature-dependence]
aliases: ["Equazione di Arrhenius", "Energia di attivazione", "Fattore preesponenziale"]
references:
  - title: "Chemistry 2e, Collision Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68793/index.cnxml"
    license: "CC-BY-4.0"
    note: "Arrhenius equation and its linear form; rate constants of HI at five temperatures and of cyclobutane at 325 °C with its activation energy."
  - title: "Chemistry 2e, Integrated Rate Laws"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68791/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rate constant of the decomposition of cyclobutane at 500 °C."
  - title: "Arrhenius equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arrhenius_equation"
    license: "CC-BY-SA-4.0"
    note: "History (van 't Hoff 1884, Arrhenius 1889), units of A, modified form with a power of T, and the warning that Ea is not simply a threshold energy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Food keeps for days in a refrigerator and spoils in hours on a warm table. A change of twenty degrees is only about $7\%$ of the absolute temperature, yet the reactions involved become several times faster. The rate law describes this through its rate constant $k$, which does not depend on concentrations but rises steeply with temperature. The **Arrhenius equation** says how steeply, with two parameters for each reaction.

The picture behind it is a barrier. To change into products, molecules must pass through arrangements of higher energy, with old bonds partly broken and new ones only partly formed. At any temperature few of them carry enough energy, and that small fraction grows exponentially as the temperature rises. The height of the barrier decides how sensitive a reaction is to temperature.

## The equation and its two parameters

$$
k = A\,e^{-E_a/(RT)}
$$

- $k$ is the rate constant, in the units fixed by the [overall order](rate-laws-and-reaction-order.md);
- $T$ is the absolute temperature, in kelvin;
- $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$ is the gas constant;
- $E_a$ is the **activation energy**, usually quoted in $\mathrm{kJ/mol}$;
- $A$ is the **pre-exponential factor** (or frequency factor), with the same units as $k$, because the exponential is a pure number.

The product $RT$ is the scale of thermal energy per mole: $2.48\unit{kJ/mol}$ at $298\unit{K}$. For $E_a = 50\unit{kJ/mol}$ the ratio $E_a/(RT)$ is about 20 and the exponential about $2\times10^{-9}$. Reactions that are neither instantaneous nor imperceptible at ordinary temperatures owe this to such small factors.

The value $A$ is the limit of $k$ when $E_a/(RT)\to0$: the rate constant if no barrier had to be overcome. For a first-order reaction it is expressed in $\mathrm{s^{-1}}$ and can be read as the number of attempts per second. For a reaction between two molecules it reflects how often they collide and how often they are suitably oriented.

## Where the exponential comes from

Van 't Hoff noticed in 1884 that the temperature dependence of equilibrium constants suggests a similar law for rate constants, and Arrhenius proposed the equation in 1889. The argument goes as follows.

Consider a reaction that can run in both directions, each direction being a single step with constants $k_f$ and $k_r$. At equilibrium the two rates are equal, so the equilibrium constant is, apart from the standard concentrations, the ratio $k_f/k_r$. For a reaction in solution the [van 't Hoff equation](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md) then gives

$$
\frac{\dd\ln k_f}{\dd T} - \frac{\dd\ln k_r}{\dd T} = \frac{\dd\ln K}{\dd T} = \frac{\Delta_rH^\circ}{RT^2}
$$

This is satisfied if each rate constant obeys an equation of the same form,

$$
\frac{\dd\ln k}{\dd T} = \frac{E_a}{RT^2}
$$

with $E_{a,f} - E_{a,r} = \Delta_rH^\circ$. The argument makes the form plausible; it does not prove it, since the same temperature-dependent term could be added to both sides. Experiment has to decide. If $E_a$ does not depend on temperature, separating the variables and integrating gives

$$
\ln k = \int\frac{E_a}{RT^2}\,\dd T = -\frac{E_a}{RT} + \ln A
$$

where $\ln A$ is the constant of integration. Its exponential is the Arrhenius equation.

The factor $e^{-E_a/(RT)}$ has the form of a Boltzmann factor, which measures how rare states of high energy are at temperature $T$. This is the basis of the usual interpretation: $E_a$ is the energy that must be collected to reach the top of the barrier. The interpretation is useful but approximate. What is measured is the temperature dependence of an average over a great many molecular encounters, and the lowest energy at which one encounter can react is a different, though related, quantity.

## How sensitive is a reaction to temperature?

For a small change of temperature, the differential form gives the relative change of $k$ directly:

$$
\frac{\Delta k}{k}\approx\frac{E_a}{RT}\,\frac{\Delta T}{T}
$$

The relative change in temperature is amplified by the factor $E_a/(RT)$. With $E_a = 50\unit{kJ/mol}$ at $298\unit{K}$ this factor is 20, so one degree more ($0.34\%$) raises $k$ by about $7\%$. Kinetic measurements need good thermostats for this reason.

For larger changes, write $\ln k$ at two temperatures and subtract, which eliminates $A$:

$$
\ln\frac{k_2}{k_1} = \frac{E_a}{R}\left(\frac1{T_1}-\frac1{T_2}\right)
$$

A popular rule says that a rate doubles for every ten degrees. From $298$ to $308\unit{K}$ the formula gives factors of $1.4$, $1.9$ and $3.7$ for $E_a = 25$, $50$ and $100\unit{kJ/mol}$. The rule is right near room temperature for $E_a\approx53\unit{kJ/mol}$, and only a rough guide otherwise.

![Left: rate constant relative to its value at 298 K for activation energies of 25, 50 and 100 kJ/mol; the higher the barrier, the steeper the rise. Right: Arrhenius plots from measured rate constants. Circles: decomposition of cyclobutane, 262 kJ/mol. Squares: decomposition of hydrogen iodide, 185 kJ/mol. The steeper line belongs to the larger activation energy.](../../../figures/physical-chemistry/chemical-kinetics/arrhenius-curve-and-plot.svg)

## Finding the parameters from data

Written as

$$
\ln k = \ln A - \frac{E_a}{R}\,\frac1T
$$

the equation is that of a straight line. An **Arrhenius plot** shows $\ln k$ against $1/T$: the slope is $-E_a/R$, in kelvin, and the intercept at $1/T = 0$ is $\ln A$. (Strictly, the logarithm is of $k$ divided by its unit.) Temperature increases towards the left.

**Worked example: cyclobutane.** The ring opens to give two molecules of ethene, $\mathrm{C_4H_8\rightarrow2\,C_2H_4}$, a first-order reaction. Measured values are $k_1 = 6.1\times10^{-8}\unit{s^{-1}}$ at $325\,^\circ\mathrm{C}$ and $k_2 = 9.2\times10^{-3}\unit{s^{-1}}$ at $500\,^\circ\mathrm{C}$. In kelvin, $T_1 = 598.15$ and $T_2 = 773.15$. Then

$$
\ln\frac{k_2}{k_1} = 11.92, \qquad \frac1{T_1}-\frac1{T_2} = 3.784\times10^{-4}\unit{K^{-1}}
$$

$$
E_a = \frac{8.314\times11.92}{3.784\times10^{-4}}\unit{J/mol} = 262\unit{kJ/mol}
$$

The pre-exponential factor follows from either point:

$$
\ln A = \ln(9.2\times10^{-3}) + \frac{262.0\times10^3}{8.314\times773.15} = 36.07,
\qquad A\approx4.6\times10^{15}\unit{s^{-1}}
$$

With both parameters, $k$ can be calculated at any temperature in between. At $400\,^\circ\mathrm{C}$ ($673.15\unit{K}$) it is $2.2\times10^{-5}\unit{s^{-1}}$. The time needed to consume half of the gas, $\ln2/k$ for a first-order reaction, is about $130$ days at $325\,^\circ\mathrm{C}$, $9$ hours at $400\,^\circ\mathrm{C}$ and $75\unit{s}$ at $500\,^\circ\mathrm{C}$.

**Check.** The source of the first value also quotes an activation energy of $261\unit{kJ/mol}$, in agreement with ours. An error of only $1\unit{kJ/mol}$ in $E_a$ changes $A$ by about $17\%$ here, since $A$ is an extrapolation to infinite temperature. This is why $A$ is normally known less precisely than $E_a$.

**More than two points.** Two temperatures always give a perfect line, so they cannot test the equation. For hydrogen iodide, $\mathrm{2\,HI(g)\rightarrow H_2(g)+I_2(g)}$, a least-squares fit to the five measured constants between $555$ and $781\unit{K}$ in the figure gives $E_a = 185\unit{kJ/mol}$ and $A = 9\times10^{10}\unit{L\,mol^{-1}\,s^{-1}}$. The points lie on the line within about $13\%$ while $k$ changes by a factor of $10^5$.

The temperature range matters as much as the number of points. If each $k$ is uncertain by $5\%$, two measurements $10\unit{K}$ apart near room temperature give $E_a$ to within about $5\unit{kJ/mol}$; with $50\unit{K}$ between them the uncertainty drops to about $1\unit{kJ/mol}$.

## Limits of the equation

- **$E_a$ may vary with temperature.** The general definition is the differential one, $E_a = RT^2\,\dd\ln k/\dd T$. If the data follow the modified law $k = B\,T^m e^{-E_0/(RT)}$, then $\ln k = \ln B + m\ln T - E_0/(RT)$ and differentiation gives $E_a = E_0 + mRT$. For $m=\frac12$ at $298\unit{K}$ the extra term is $1.2\unit{kJ/mol}$, usually hidden by experimental error, but over a range of a thousand kelvin the plot is visibly curved.
- **Reactions in several steps.** The measured $k$ may combine constants of different steps. Its $E_a$ is then an effective value, not the height of one barrier, and can even be negative: such a reaction slows down on heating.
- **Change of mechanism.** If another path takes over at high temperature, the plot shows a bend between two straight parts. An extrapolation across it is wrong.
- **Loss of the active species.** Enzymes lose their structure when heated, so their rates rise and then collapse.
- **Tunnelling.** At low temperature light particles, hydrogen above all, can pass through the barrier, and $k$ falls less than the equation predicts.

## Common mistakes

- **Using degrees Celsius.** Only the absolute temperature may be used in $1/T$.
- **Mixing joules and kilojoules.** With $R$ in $\mathrm{J\,mol^{-1}\,K^{-1}}$, $E_a$ must be in $\mathrm{J/mol}$.
- **Saying that heating lowers the barrier.** In this model $E_a$ stays the same; more molecules are able to pass it.
- **Taking the smaller $E_a$ as proof of the faster reaction.** Rates depend on $A$ and on the concentrations too. $E_a$ alone tells the sensitivity to temperature.
- **Confusing $E_a$ with the energy of reaction.** A strongly exothermic reaction can have a high barrier, as hydrogen and oxygen show: their mixture does not react perceptibly at room temperature until a spark or a catalyst starts it.

## Connections

The equation completes the [rate law](rate-laws-and-reaction-order.md), which holds at one temperature. Two theories explain its parameters: *collision theory* calculates $A$ for gases from the number of collisions, using the [distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md), and *transition state theory* replaces $E_a$ and $A$ with an enthalpy and an entropy of activation. *Potential energy surfaces* give the barrier a geometrical meaning, and *catalysis* is the art of offering the reaction a lower one.
