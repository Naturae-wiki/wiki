---
id: physical-chemistry/chemical-kinetics/rate-of-reaction
title: "Rate of reaction"
summary: "The rate of a reaction defined from the change of concentrations and the stoichiometric numbers, average and instantaneous rates, and how they are measured."
prerequisites: [general-chemistry/chemical-reactions/chemical-equations, general-chemistry/chemical-reactions/concentration-and-dilution]
tags: [chemical-kinetics, reaction-rate, extent-of-reaction, stoichiometric-number]
aliases: ["Velocità di reazione", "Velocità istantanea di reazione"]
references:
  - title: "Chemistry 2e, Chemical Reaction Rates"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68786/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average, instantaneous and initial rates, division by the coefficients, and pressure, light absorption and conductivity as measured properties."
  - title: "Reaction rate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reaction_rate"
    license: "CC-BY-SA-4.0"
    note: "Conditions of the IUPAC definition (closed system, constant volume, no build-up of intermediates), rate of conversion when the volume varies, units."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A balanced equation says how much of each substance reacts, but nothing about how long it takes. A mixture of hydrogen and oxygen can stand at room temperature without visible change as long as nothing ignites it, while an acid and a base in water neutralise each other faster than they can be stirred together. **Chemical kinetics** studies this second question, and its basic quantity is the **rate of reaction**: how much reaction happens per unit time in each unit of volume.

The picture to keep in mind is a graph of concentration against time. Reactants fall, products rise, and the steepness of the curves at any moment tells how fast the reaction is going then. The only subtlety is that different substances give curves of different steepness, because the equation consumes and produces them in different proportions. The definition of the rate removes that difference, so that one reaction has one rate.

## Counting reaction events: the extent of reaction

Take the decomposition of dinitrogen pentoxide in the gas phase,

$$
\mathrm{2\,N_2O_5(g) \rightarrow 4\,NO_2(g) + O_2(g)}
$$

Each time the reaction occurs as written, two molecules of $\mathrm{N_2O_5}$ disappear, four of $\mathrm{NO_2}$ appear and one of $\mathrm{O_2}$ appears. Give every substance $i$ a **stoichiometric number** $\nu_i$: its coefficient in the balanced equation, taken as positive for products and negative for reactants. Here

$$
\nu(\mathrm{N_2O_5}) = -2, \qquad \nu(\mathrm{NO_2}) = +4, \qquad \nu(\mathrm{O_2}) = +1
$$

If the reaction has occurred $\xi$ moles of times since the start, the amount of each substance is

$$
n_i = n_{i,0} + \nu_i\,\xi
$$

where $n_{i,0}$ is the initial amount. The quantity $\xi$ (the Greek letter xi) is the **extent of reaction**, measured in moles. It is shared by all the substances, so it is the natural measure of progress. Differentiating with respect to time $t$,

$$
\frac{\dd \xi}{\dd t} = \frac{1}{\nu_i}\frac{\dd n_i}{\dd t}
$$

and the right-hand side has the same value whichever substance is used. This derivative, in $\mathrm{mol/s}$, is called the **rate of conversion**. It is proportional to the size of the vessel: two identical flasks side by side convert twice as much as one.

## Definition of the rate

To obtain a quantity that describes the mixture and not the size of the flask, divide by the volume $V$:

$$
v = \frac{1}{V}\frac{\dd \xi}{\dd t} = \frac{1}{\nu_i V}\frac{\dd n_i}{\dd t}
$$

If the volume is constant it can be taken inside the derivative, and $n_i/V$ is the molar concentration $[i]$. The **rate of reaction** is then

$$
v = \frac{1}{\nu_i}\frac{\dd [i]}{\dd t}
$$

For the example,

$$
v = -\frac12\frac{\dd[\mathrm{N_2O_5}]}{\dd t} = \frac14\frac{\dd[\mathrm{NO_2}]}{\dd t} = \frac{\dd[\mathrm{O_2}]}{\dd t}
$$

For a reactant both $\nu_i$ and the derivative are negative, so $v$ is positive while the reaction runs forward. Its dimension is concentration over time, and the usual unit is $\mathrm{mol\,L^{-1}\,s^{-1}}$; minutes, hours, or partial pressures in place of concentrations are also met. For gases it is useful that $1\unit{mol\,L^{-1}\,s^{-1}} = 1000\unit{mol\,m^{-3}\,s^{-1}}$.

Two conditions are hidden in the last formula.

- **Constant volume.** In general $n_i = [i]\,V$, and the product rule gives

$$
\frac1V\frac{\dd n_i}{\dd t} = \frac{\dd[i]}{\dd t} + \frac{[i]}{V}\frac{\dd V}{\dd t}
$$

  The second term is the dilution caused by expansion. In a gas reacting at constant pressure, or in a reactor being filled, it must be kept. In dilute solutions it is normally negligible.
- **A single equation holds at all times.** If an intermediate product builds up, the reactants disappear before the final products appear, and the expressions above no longer agree. One then speaks separately of the *rate of consumption* of each reactant and the *rate of formation* of each product, $-\dd[\mathrm{A}]/\dd t$ and $\dd[\mathrm{P}]/\dd t$, which are always well defined.

## Average and instantaneous rates

An experiment gives concentrations at separate times. Between $t_1$ and $t_2$ it yields the **average rate**

$$
v_\text{avg} = \frac{1}{\nu_i}\,\frac{[i]_2 - [i]_1}{t_2 - t_1}
$$

which is the slope of a chord of the curve, divided by $\nu_i$. As $t_2$ approaches $t_1$ the chord becomes the tangent, and the average rate becomes the **instantaneous rate** $v$ defined above. The instantaneous rate at $t = 0$ is the **initial rate**, important because at that moment the composition is exactly the one that was prepared and the products cannot yet interfere.

![Concentrations in the decomposition of dinitrogen pentoxide, computed for a model in which its concentration starts at 20.0 mmol/L and halves every 500 s. Black segments are tangents at 500 s: their slopes are in the ratio −2 : 4 : 1 of the stoichiometric numbers. The thin dotted line is the chord of the pentoxide curve from 0 to 1000 s, whose slope gives an average rate.](../../../figures/physical-chemistry/chemical-kinetics/concentration-curves-and-tangents.svg)

## Worked example: rates from concentrations

The curves in the figure come from a model with round numbers, chosen for illustration: $[\mathrm{N_2O_5}]$ is $20.0\unit{mmol/L}$ at the start, $10.0\unit{mmol/L}$ at $500\unit{s}$ and $5.00\unit{mmol/L}$ at $1000\unit{s}$.

The average rate over the first $1000\unit{s}$ is

$$
v_\text{avg} = -\frac12\,\frac{(5.00-20.0)\times10^{-3}\unit{mol/L}}{1000\unit{s}} = 7.50\times10^{-6}\unit{mol\,L^{-1}\,s^{-1}}
$$

For the instantaneous rate at $500\unit{s}$, use two points close to it on either side. The model gives $11.487\unit{mmol/L}$ at $400\unit{s}$ and $8.706\unit{mmol/L}$ at $600\unit{s}$, so

$$
v(500\unit{s}) \approx -\frac12\,\frac{(8.706-11.487)\times10^{-3}\unit{mol/L}}{200\unit{s}} = 6.95\times10^{-6}\unit{mol\,L^{-1}\,s^{-1}}
$$

The exact slope of the curve gives $6.93\times10^{-6}\unit{mol\,L^{-1}\,s^{-1}}$, so a symmetric interval of this width is already good to $0.3\%$. The initial rate is $1.39\times10^{-5}\unit{mol\,L^{-1}\,s^{-1}}$, twice as large: the reaction slows as its reactant runs out.

At $500\unit{s}$ the separate substances change at these rates:

- $\mathrm{N_2O_5}$ is consumed at $2v = 1.39\times10^{-5}\unit{mol\,L^{-1}\,s^{-1}}$;
- $\mathrm{NO_2}$ forms at $4v = 2.77\times10^{-5}\unit{mol\,L^{-1}\,s^{-1}}$;
- $\mathrm{O_2}$ forms at $v = 6.93\times10^{-6}\unit{mol\,L^{-1}\,s^{-1}}$.

A mass check: nitrogen atoms leave the pentoxide at $2\times 2v = 4v$ and enter $\mathrm{NO_2}$ at $4v$; oxygen atoms leave at $5\times2v = 10v$ and appear at $2\times4v + 2\times v = 10v$.

## How rates are measured

Any property that depends on composition in a known way can follow a reaction, provided it is read quickly compared with the change.

- **Sampling.** Portions are withdrawn at known times, the reaction in them is stopped (*quenched*) by cooling, dilution or removal of a reactant, and they are analysed. This suits reactions lasting minutes or longer.
- **Light absorption.** If one substance is coloured, or absorbs in the ultraviolet or infrared, the absorbance of the mixture follows its concentration continuously. Nitrogen dioxide is brown, so the example reaction can be followed in this way.
- **Conductivity.** It changes when ions are produced, consumed, or replaced by ions of different mobility.
- **Pressure or volume of gas**, when the number of gas molecules changes.

For reactions that finish within seconds the mixing itself is the obstacle. *Flow methods* drive two solutions rapidly through a small mixer and observe them just after it. Faster reactions are started without any mixing, by a flash of light or a sudden change of temperature.

**Pressure as a clock.** In a rigid vessel at constant temperature, the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) gives $p = RT\sum_i [i]$ for the total pressure $p$, with $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$ and $T$ the absolute temperature. Since $\dd[i]/\dd t = \nu_i v$ for every gas,

$$
\frac{\dd p}{\dd t} = RT\,v\sum_i\nu_i
\qquad\Rightarrow\qquad
v = \frac{1}{RT\sum_i\nu_i}\,\frac{\dd p}{\dd t}
$$

For the pentoxide $\sum_i\nu_i = -2+4+1 = 3$. If the pressure is seen to rise by $55.0\unit{Pa}$ each second at $320\unit{K}$, then

$$
v = \frac{55.0\unit{Pa/s}}{3\times 8.314\unit{J\,mol^{-1}\,K^{-1}}\times 320\unit{K}} = 6.89\times10^{-3}\unit{mol\,m^{-3}\,s^{-1}} = 6.89\times10^{-6}\unit{mol\,L^{-1}\,s^{-1}}
$$

The units agree because $1\unit{J} = 1\unit{Pa\,m^3}$. The formula also shows when the method fails: if $\sum_i\nu_i = 0$, as in $\mathrm{H_2(g) + I_2(g) \rightarrow 2\,HI(g)}$, the pressure stays constant however fast the reaction runs. A second caution concerns the example itself: some $\mathrm{NO_2}$ pairs up into $\mathrm{N_2O_4}$, which lowers the pressure, so accurate work has to correct for it.

## Common mistakes and limits

- **Forgetting the stoichiometric number.** "The rate is $2\times10^{-5}\unit{mol\,L^{-1}\,s^{-1}}$" is ambiguous unless it says whether it is $v$ or the rate of consumption of one substance.
- **Quoting $v$ without the equation.** If the example is written $\mathrm{N_2O_5 \rightarrow 2\,NO_2 + \frac12\,O_2}$, the stoichiometric numbers are halved and $v$ doubles, although nothing in the flask has changed. The rates of change of the concentrations do not depend on how the equation is written.
- **Taking an average rate for an instantaneous one.** In the example the average over $1000\unit{s}$ is $8\%$ above the value at the midpoint and little more than half the initial rate.
- **Confusing rate with yield.** A fast reaction can stop at a small conversion, and a slow one can go almost to completion. How far a reaction goes is a matter of equilibrium.
- **Reactions at surfaces.** When the reaction takes place on a solid, it scales with the area and not with the volume, and the rate is better given per unit area.

Close to equilibrium the reverse reaction also matters: $v$ is the *net* rate, forward minus backward, and it goes to zero at equilibrium although both processes continue.

## Connections

The stoichiometric numbers come from [balancing the chemical equation](../../general-chemistry/chemical-reactions/chemical-equations.md), and [molar concentration](../../general-chemistry/chemical-reactions/concentration-and-dilution.md) supplies the quantity that is differentiated. The extent of reaction is the same variable used to locate [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md), where it has no reference to time.

This page only defines and measures $v$. The next step, *rate laws and reaction order*, asks how $v$ depends on the concentrations, starting from measured initial rates. In photochemistry the same $v$, compared with the rate at which photons are absorbed, defines the *quantum yield*.
