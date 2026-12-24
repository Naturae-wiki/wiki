---
id: physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms
title: "Elementary reactions and mechanisms"
summary: "Elementary steps and molecularity, how a sequence of steps gives an overall reaction, intermediates, and the rate-determining step."
prerequisites: [physical-chemistry/chemical-kinetics/rate-laws-and-reaction-order]
tags: [chemical-kinetics, reaction-mechanism, elementary-reaction, molecularity, rate-determining-step]
aliases: ["Meccanismo di reazione", "Reazioni elementari e molecolarità", "Stadio cineticamente determinante"]
references:
  - title: "Chemistry 2e, Reaction Mechanisms"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68794/index.cnxml"
    license: "CC-BY-4.0"
    note: "Molecularity and rate laws of elementary steps, intermediates, slow step; rate laws of NO2 + CO above and below 225 °C with the NO3 mechanism."
  - title: "Chemistry 2e, Catalysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68795/index.cnxml"
    license: "CC-BY-4.0"
    note: "Chlorine atoms as catalysts of the decomposition of ozone, with the ClO steps."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The equation $\mathrm{5\,Br^- + BrO_3^- + 6\,H^+ \rightarrow 3\,Br_2 + 3\,H_2O}$ cannot be a description of a single event: twelve ions would have to meet at one point at one instant. A balanced equation is an account of what went in and what came out. What the molecules actually do is a series of simple encounters, in each of which one, two or rarely three particles take part.

These simple events are **elementary reactions**, and the sequence of them that turns reactants into products is the **mechanism** of the reaction. The mechanism explains what the balanced equation cannot: why the orders in a rate law have the values they do, why a reactant may have no influence on the rate, and why substances absent from the equation can control it.

## Elementary reactions and molecularity

An elementary reaction happens in one step, exactly as it is written. Its **molecularity** is the number of particles (molecules, atoms, ions) that enter it as reactants.

- **Unimolecular** ($\mathrm{A\rightarrow products}$): one energetic particle rearranges or falls apart. In a sample every molecule of A has the same chance of reacting per unit time, so the number that react each second is proportional to the number present: $v = k[\mathrm{A}]$.
- **Bimolecular** ($\mathrm{A+B\rightarrow products}$ or $\mathrm{2\,A\rightarrow products}$): two particles must meet. The encounters of a given A are proportional to $[\mathrm{B}]$, and the number of A particles to $[\mathrm{A}]$, so $v = k[\mathrm{A}][\mathrm{B}]$. For two identical particles $v = k[\mathrm{A}]^2$.
- **Termolecular**: three particles must be together at the same moment, $v = k[\mathrm{A}][\mathrm{B}][\mathrm{C}]$. This is much rarer than a two-body encounter. It is important mostly when two small particles combine in a gas, and a third body has to carry away the energy released, without which the new molecule would break up again.

So for an elementary reaction, and in general only for it, the exponents of the rate law are the coefficients. This is the *law of mass action* applied to rates. The rule cannot be reversed: a reaction whose orders equal its coefficients may still have several steps.

Two words should be kept apart. **Order** is an experimental exponent, and may be fractional, zero or negative; it belongs to any reaction that has a power-law rate. **Molecularity** is a count of particles, always a positive integer, and is defined for a single step only.

## From the steps to the overall reaction

A proposed mechanism must pass two tests: its steps must add up to the balanced equation, and the rate law it implies must agree with the measured one.

The reaction $\mathrm{NO_2 + CO \rightarrow NO + CO_2}$ in the gas phase shows both. Below about $225\,^\circ\mathrm{C}$ its rate law is found to be $v = k[\mathrm{NO_2}]^2$, without CO. A single collision between the two reactants would give $k[\mathrm{NO_2}][\mathrm{CO}]$ and is therefore excluded in these conditions. The accepted proposal has two bimolecular steps:

$$
\begin{aligned}
(1)\quad &\mathrm{NO_2 + NO_2 \rightarrow NO_3 + NO} &&\text{slow}\\
(2)\quad &\mathrm{NO_3 + CO \rightarrow NO_2 + CO_2} &&\text{fast}
\end{aligned}
$$

**First test.** Adding the two steps gives $\mathrm{2\,NO_2+NO_3+CO\rightarrow NO_3+NO+NO_2+CO_2}$. One $\mathrm{NO_3}$ cancels, and one of the two $\mathrm{NO_2}$, leaving the overall equation.

The species $\mathrm{NO_3}$ is an **intermediate**: it is produced in one step and consumed in a later one. An intermediate is a real substance, with a lifetime, and sometimes it can be detected. It must not be confused with the *transition state*, the arrangement at the top of the energy barrier of a single step, which is passed through and cannot be collected.

**Second test.** Let $v_1$ and $v_2$ be the rates of the two steps. As each step is elementary, $v_1 = k_1[\mathrm{NO_2}]^2$ and $v_2 = k_2[\mathrm{NO_3}][\mathrm{CO}]$. Every species changes according to the steps in which it appears:

$$
\frac{\dd[\mathrm{NO_3}]}{\dd t} = v_1 - v_2, \qquad
\frac{\dd[\mathrm{CO_2}]}{\dd t} = v_2, \qquad
\frac{\dd[\mathrm{NO_2}]}{\dd t} = -2v_1 + v_2
$$

Because step 2 is fast, $\mathrm{NO_3}$ is used practically as soon as it forms. Hardly any accumulates, so $v_2\approx v_1$, and

$$
\frac{\dd[\mathrm{CO_2}]}{\dd t} \approx v_1 = k_1[\mathrm{NO_2}]^2, \qquad
-\frac{\dd[\mathrm{NO_2}]}{\dd t} \approx 2v_1 - v_1 = v_1
$$

The overall rate law is that of step 1, as observed. CO does not appear because it enters after the slow step: with more CO each $\mathrm{NO_3}$ waits an even shorter time, but no more $\mathrm{NO_3}$ is produced.

**With numbers.** Suppose $k_1 = 0.50\unit{L\,mol^{-1}\,s^{-1}}$ (a value chosen for illustration) and $[\mathrm{NO_2}] = [\mathrm{CO}] = 0.010\unit{mol/L}$. Then $v = 0.50\times(0.010)^2 = 5.0\times10^{-5}\unit{mol\,L^{-1}\,s^{-1}}$. Step 1 destroys $\mathrm{NO_2}$ at twice this rate, $1.0\times10^{-4}$, and step 2 gives half of it back, so the net consumption is $5.0\times10^{-5}\unit{mol\,L^{-1}\,s^{-1}}$, the same as that of CO, as the overall equation requires. Doubling $[\mathrm{NO_2}]$ raises the rate four times; doubling $[\mathrm{CO}]$ leaves it unchanged.

Above $225\,^\circ\mathrm{C}$ the measured law becomes $k[\mathrm{NO_2}][\mathrm{CO}]$, consistent with a direct one-step reaction. Two paths compete, and temperature decides which one prevails.

## The rate-determining step

When one step is much slower than the others, it limits the whole sequence and is called the **rate-determining step**. The simplest model that shows its effect is

$$
\mathrm{A}\xrightarrow{\;k_1\;}\mathrm{I}\xrightarrow{\;k_2\;}\mathrm{P}
$$

with two first-order steps, so that

$$
\frac{\dd[\mathrm{A}]}{\dd t} = -k_1[\mathrm{A}],\qquad
\frac{\dd[\mathrm{I}]}{\dd t} = k_1[\mathrm{A}]-k_2[\mathrm{I}],\qquad
\frac{\dd[\mathrm{P}]}{\dd t} = k_2[\mathrm{I}]
$$

The three derivatives add to zero, so $[\mathrm{A}]+[\mathrm{I}]+[\mathrm{P}]$ is constant. The figure shows the numerical solution for two opposite cases.

![Computed amounts in the sequence A to I to P. Left: the first step is 20 times slower; the intermediate I never exceeds 5 per cent of the initial A, and P appears as A disappears. Right: the second step is 20 times slower; A is converted quickly, I rises to 85 per cent and then decays slowly into P.](../../../figures/physical-chemistry/chemical-kinetics/consecutive-steps-rate-determining.svg)

- **First step slow** ($k_2 = 20\,k_1$). After a short initial period I is removed as fast as it is formed, and the product grows at the rate $k_1[\mathrm{A}]$. The value of $k_2$ hardly matters.
- **Second step slow** ($k_1 = 20\,k_2$). A turns into I almost at once, and the product then forms at the rate $k_2[\mathrm{I}]$. Now $k_1$ hardly matters. An intermediate that accumulates like this can be isolated, and is a sign that the slow step comes after it.

The curve of P is the same in the two panels, when time is measured in units of the slow step. Watching the product alone cannot tell which of the two steps is the slow one; the intermediate must be observed.

What decides here is the size of the rate *constants*. The *rates* of the two steps on the left are nearly equal after the initial period, although one is called slow and the other fast. "Slow" means difficult: a step that would be slow even if its reactants were abundant. And if neither constant is much smaller than the other, there is no single rate-determining step.

If the slow step comes after a fast reversible one, its rate law contains the concentration of an intermediate, which must be expressed through the reactants. Doing this correctly is the subject of the *steady-state and pre-equilibrium approximations*, and it is the usual origin of fractional and negative orders.

## Intermediates and catalysts

Chlorine atoms in the stratosphere take part in the pair of steps

$$
\begin{aligned}
&\mathrm{Cl + O_3 \rightarrow ClO + O_2}\\
&\mathrm{ClO + O \rightarrow Cl + O_2}
\end{aligned}
$$

whose sum is $\mathrm{O_3 + O \rightarrow 2\,O_2}$. Both $\mathrm{Cl}$ and $\mathrm{ClO}$ cancel, but in opposite order. $\mathrm{ClO}$ is first produced and then consumed: it is an intermediate. $\mathrm{Cl}$ is first consumed and then regenerated: it is a **catalyst**. One chlorine atom can go round the cycle many times. The rate law of a catalysed reaction can contain the concentration of the catalyst, although the overall equation does not mention it.

## What a rate law can prove

A mechanism whose rate law disagrees with experiment is wrong. One that agrees is only *possible*, because different mechanisms can lead to the same law. For $\mathrm{2\,NO+O_2\rightarrow2\,NO_2}$ the measured law is $k[\mathrm{NO}]^2[\mathrm{O_2}]$. A single termolecular step explains it; so does a fast reversible pairing of two NO into $\mathrm{N_2O_2}$, followed by slow attack of $\mathrm{O_2}$. Other evidence is needed to choose: detection of the intermediate, isotopic labels that show which atoms go where, the stereochemistry of the product, or the effect of temperature.

## Common mistakes

- **Writing the rate law from the overall equation.** This is allowed for a single elementary step only.
- **Leaving an intermediate in the final rate law.** Its concentration is not something the experimenter sets; it has to be eliminated.
- **Multiplying a step without thinking.** An elementary step is a real event: $\mathrm{NO_2+NO_2\rightarrow NO_3+NO}$ cannot be halved to $\mathrm{NO_2\rightarrow\frac12NO_3+\frac12NO}$. Overall equations can be scaled, elementary ones cannot. If a step occurs twice for each overall event, it is counted twice in the sum.
- **Expecting steps after the slow one to affect the rate.** As long as they are fast, reactants that enter there have order zero.
- **Thinking of the steps as taking turns.** In a flask they all go on at the same time, in different molecules.

## Connections

This page explains the empirical orders of [rate laws](rate-laws-and-reaction-order.md) through single encounters. *Collision theory* and *transition state theory* calculate the rate constant of an elementary step; *unimolecular reactions* examine where an isolated molecule gets its energy. *Chain reactions* and *oscillating reactions* are mechanisms in which intermediates generate further intermediates, and organic chemistry uses the same ideas to tell apart, for example, substitutions that occur in one step from those that occur in two.
