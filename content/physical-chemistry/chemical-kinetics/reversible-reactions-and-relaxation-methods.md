---
id: physical-chemistry/chemical-kinetics/reversible-reactions-and-relaxation-methods
title: "Reversible reactions and relaxation methods"
summary: "The approach to equilibrium of opposing reactions, detailed balance between rate and equilibrium constants, and temperature-jump measurements of fast reactions."
prerequisites: [physical-chemistry/chemical-kinetics/integrated-rate-laws, general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition]
tags: [chemical-kinetics, chemical-equilibrium, detailed-balance, relaxation-time, fast-reactions]
aliases: [reazioni reversibili, metodi di rilassamento, salto di temperatura]
references:
  - title: "Temperature jump"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Temperature_jump"
    license: "CC-BY-SA-4.0"
    note: "Principle, heating by capacitor discharge or laser and their time scales, 1/tau as the sum of the rate constants for first-order steps, Manfred Eigen in the 1950s."
  - title: "Self-ionization of water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Self-ionization_of_water"
    license: "CC-BY-SA-4.0"
    note: "Recombination rate constant 1.3e11 L/(mol s) at room temperature, ionisation of a given molecule about once every 10 hours, ion product at 25 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The simplest rate laws describe reactions that run one way until the reactant is gone. Many reactions do not: the product turns back into reactant, and the mixture settles at a composition where both are present. At that point nothing seems to happen, but the two opposing reactions are still running, at equal rates. Equilibrium is a balance of traffic, not a stop.

This picture has two consequences, and they are the subject of this page. First, the rate constants of the two directions and the equilibrium constant cannot be independent. Second, a system pushed slightly off balance returns to it at a speed that reveals the rate constants. That return is called **relaxation**, and it makes it possible to time reactions that are over long before two solutions could be mixed.

## Approach to equilibrium of a first-order pair

Take an isomerisation $\mathrm{A \rightleftharpoons B}$, with forward and reverse rate constants $k_f$ and $k_r$, both in $\mathrm{s^{-1}}$. The concentration of $\mathrm{A}$ falls through the forward reaction and rises through the reverse one:

$$
\frac{\dd[\mathrm{A}]}{\dd t} = -k_f[\mathrm{A}] + k_r[\mathrm{B}]
$$

The total $c = [\mathrm{A}]+[\mathrm{B}]$ is constant, so $[\mathrm{B}] = c-[\mathrm{A}]$ and

$$
\frac{\dd[\mathrm{A}]}{\dd t} = k_rc - (k_f+k_r)[\mathrm{A}]
$$

At equilibrium the left side is zero, which gives $[\mathrm{A}]_\text{eq} = k_rc/(k_f+k_r)$. Call the distance from equilibrium $x = [\mathrm{A}]-[\mathrm{A}]_\text{eq}$. Replacing $k_rc$ by $(k_f+k_r)[\mathrm{A}]_\text{eq}$ turns the equation into

$$
\frac{\dd x}{\dd t} = -(k_f+k_r)\,x \quad\Rightarrow\quad x(t) = x(0)\,e^{-t/\tau}, \qquad \frac1\tau = k_f+k_r
$$

This is the exponential decay found among the [integrated rate laws](integrated-rate-laws.md), but what decays is the *distance from equilibrium*, not the concentration. The time $\tau$, in seconds, is the **relaxation time**: after one $\tau$ the distance has fallen to $1/e = 37\%$ of its initial value.

The rate constants *add*, although the reactions oppose each other. The reverse reaction does not delay the arrival; it moves the destination closer. In the limit $k_r\to0$ the destination is $[\mathrm{A}]_\text{eq} = 0$ and the ordinary first-order law returns.

**Example.** Let $k_f = 0.030$ and $k_r = 0.010\unit{min^{-1}}$. At equilibrium a fraction $0.030/0.040 = 0.75$ is $\mathrm{B}$. The relaxation time is $1/0.040 = 25\unit{min}$, and half of the distance is covered in $25\ln2 = 17.3\unit{min}$. Someone who ignored the reverse reaction and plotted $\ln[\mathrm{A}]$ would find a curve instead of a line. Someone who took the time to reach half of the *final* change as the half-life of the forward step would get $0.040\unit{min^{-1}}$ for $k_f$, a third too large.

![Left: the fraction present as B when A and B interconvert, starting from pure A (solid) and from pure B (dashed); both curves reach 0.75 with the same relaxation time of 25 min. Right: after a sudden rise in temperature the concentration of the associated species C decays to its new equilibrium value, and the relaxation time is read where 37 per cent of the change is left.](../../../figures/physical-chemistry/chemical-kinetics/approach-to-equilibrium-and-temperature-jump.svg)

## Detailed balance

At equilibrium the forward and reverse rates are equal: $k_f[\mathrm{A}]_\text{eq} = k_r[\mathrm{B}]_\text{eq}$. Hence

$$
\frac{k_f}{k_r} = \frac{[\mathrm{B}]_\text{eq}}{[\mathrm{A}]_\text{eq}} = K
$$

For an elementary step with other molecularities the argument is the same, with one point of units. For $\mathrm{A + B \rightleftharpoons C}$, $k_f$ is in $\mathrm{L\,mol^{-1}\,s^{-1}}$ and $k_r$ in $\mathrm{s^{-1}}$, while the [equilibrium constant](../../general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md) $K$ is dimensionless because each concentration is divided by $c^\circ = 1\unit{mol/L}$. In an ideal solution

$$
\frac{k_f}{k_r} = \frac{[\mathrm{C}]_\text{eq}}{[\mathrm{A}]_\text{eq}[\mathrm{B}]_\text{eq}} = \frac{K}{c^\circ}
$$

In a mechanism with several steps the stronger statement is that **every elementary step is separately balanced by its own reverse**. This is the principle of **detailed balance**. It is more than zero net change: three isomers could keep constant concentrations while molecules circulated $\mathrm{A\to B\to C\to A}$, and detailed balance says that at equilibrium this does not happen. Writing it for each side of the triangle and multiplying the three equations, the concentrations cancel and leave

$$
k_\mathrm{AB}\,k_\mathrm{BC}\,k_\mathrm{CA} = k_\mathrm{BA}\,k_\mathrm{CB}\,k_\mathrm{AC}
$$

Of the six rate constants at most five can be chosen freely. The principle rests on the fact that the microscopic equations of motion work equally well with time reversed, so that each path is travelled as often in one direction as in the other. A circulating steady state needs an outside supply of energy, such as light, or a flow of matter.

## Relaxation after a small disturbance

For a second-order step the approach to equilibrium is not exponential in general, but close to equilibrium it is. Take $\mathrm{A + B \rightleftharpoons C}$ and let $x$ be the small excess of $\mathrm{C}$ over its equilibrium value, so that $[\mathrm{C}] = [\mathrm{C}]_\text{eq}+x$, $[\mathrm{A}] = [\mathrm{A}]_\text{eq}-x$, $[\mathrm{B}] = [\mathrm{B}]_\text{eq}-x$. Then

$$
\frac{\dd x}{\dd t} = k_f([\mathrm{A}]_\text{eq}-x)([\mathrm{B}]_\text{eq}-x) - k_r([\mathrm{C}]_\text{eq}+x)
$$

Expanding, the terms without $x$ cancel because the rates balance at equilibrium. What is left is

$$
\frac{\dd x}{\dd t} = -\left\{k_f([\mathrm{A}]_\text{eq}+[\mathrm{B}]_\text{eq})+k_r\right\}x + k_fx^2
$$

If $|x|$ is much smaller than $[\mathrm{A}]_\text{eq}+[\mathrm{B}]_\text{eq}$, the last term is negligible and the decay is exponential, with

$$
\frac1\tau = k_f([\mathrm{A}]_\text{eq}+[\mathrm{B}]_\text{eq}) + k_r
$$

A plot of $1/\tau$ against $[\mathrm{A}]_\text{eq}+[\mathrm{B}]_\text{eq}$, from solutions of different concentration, is a straight line with slope $k_f$ and intercept $k_r$. Both constants come from the same experiment, and their ratio can be compared with an independently measured $K$.

**Example with made-up data.** Two solutions have $[\mathrm{A}]_\text{eq}+[\mathrm{B}]_\text{eq}$ equal to $2.0\times10^{-5}$ and $1.0\times10^{-4}\unit{mol/L}$, and relaxation times $33.3$ and $14.3\unit{\mu s}$. Then $1/\tau$ is $3.0\times10^4$ and $7.0\times10^4\unit{s^{-1}}$, so

$$
k_f = \frac{(7.0-3.0)\times10^4\unit{s^{-1}}}{(10-2.0)\times10^{-5}\unit{mol/L}} = 5.0\times10^8\unit{L\,mol^{-1}\,s^{-1}}
$$

and $k_r = 3.0\times10^4 - 5.0\times10^8\times2.0\times10^{-5} = 2.0\times10^4\unit{s^{-1}}$, which gives $K = 2.5\times10^4$.

## The temperature-jump experiment

How can an equilibrium be disturbed faster than it responds? Mixing takes too long for the fastest reactions, so nothing is mixed. The solution is already at equilibrium when its temperature is raised suddenly by a few kelvin, either by discharging a capacitor through it, if it conducts, or by an infrared laser pulse. Discharge heating takes microseconds, and laser heating can be faster. The equilibrium constant changes with temperature, so the old composition is no longer the equilibrium one, and the mixture relaxes. An absorption or fluorescence signal records the decay, as in the right panel of the figure. Manfred Eigen pioneered this approach in the 1950s.

The size of the signal depends on the standard reaction enthalpy $\Delta_rH^\circ$ through the van 't Hoff equation (see [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md)). For $|\Delta_rH^\circ| = 50\unit{kJ/mol}$, going from $298$ to $303\unit{K}$ changes $K$ by a factor

$$
\exp\left\{\frac{5.0\times10^4}{8.314}\left(\frac1{298.15}-\frac1{303.15}\right)\right\} = 1.39
$$

upwards for an endothermic reaction and downwards for an exothermic one, which is easy to detect. If the reaction enthalpy is close to zero a temperature jump shows nothing, and a sudden change of pressure or of electric field may be used. The rate constants obtained are those at the *final* temperature.

## A check: the ionisation of water

The reaction $\mathrm{H_3O^+ + OH^- \rightarrow 2H_2O}$ has a rate constant of about $1.3\times10^{11}\unit{L\,mol^{-1}\,s^{-1}}$ at room temperature. In pure water at $25\,^\circ\mathrm{C}$ each ion is at $1.0\times10^{-7}\unit{mol/L}$. With water in large excess its ionisation is a step of constant rate, which a small $x$ does not change, so only the recombination term appears in the relaxation time:

$$
\frac1\tau \approx 1.3\times10^{11}\times2.0\times10^{-7} = 2.6\times10^4\unit{s^{-1}}, \qquad \tau \approx 38\unit{\mu s}
$$

A diffusion-fast reaction becomes measurable because the ions are so dilute. Detailed balance now gives the reverse constant. With $[\mathrm{H_2O}] = 55.3\unit{mol/L}$, the first-order constant for the ionisation of a water molecule is

$$
k = \frac{1.3\times10^{11}\times(1.0\times10^{-7})^2}{55.3} = 2.35\times10^{-5}\unit{s^{-1}}
$$

A given molecule therefore waits on average $1/k \approx 12$ hours before it ionises, in agreement with the figure of about ten hours usually quoted.

## Common mistakes

- **Reading $1/\tau$ as $k_f$.** It always contains the reverse reaction as well.
- **Using $K = k_f/k_r$ for an overall reaction with several steps.** The relation holds for each elementary step; $K$ of the overall reaction is the product of the step ratios, each raised to the number of times the step occurs.
- **Taking a large $K$ as a sign of a fast reaction.** $K$ fixes the ratio of the two rate constants, not their size.
- **Applying the linearised formula to large disturbances.** The $x^2$ term then matters and the decay is not a single exponential.
- **Expecting one exponential from many steps.** A mechanism with several independent steps has several relaxation times, and none of them needs to belong to one step alone.

## Connections

The page joins the [integrated rate laws](integrated-rate-laws.md) to the [equilibrium composition](../../general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md): thermodynamics gives the ratio of the rate constants, kinetics their sum. Detailed balance returns in *catalysis*, where it explains why a catalyst speeds up both directions equally, and the very large rate constant of the water reaction is explained by the theory of *diffusion-controlled reactions*.
