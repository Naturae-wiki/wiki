---
id: physical-chemistry/chemical-kinetics/steady-state-approximation
title: "Steady-state and pre-equilibrium approximations"
summary: "Two ways to derive the rate law of a mechanism with reactive intermediates, with their conditions of validity."
prerequisites: [physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms, physical-chemistry/chemical-kinetics/integrated-rate-laws]
tags: [chemical-kinetics, reaction-mechanisms, rate-laws, reactive-intermediates, approximations]
aliases: [approssimazione dello stato stazionario, approssimazione del pre-equilibrio]
references:
  - title: "Chemistry 2e, Reaction Mechanisms"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68794/index.cnxml"
    license: "CC-BY-4.0"
    note: "Two-step ozone mechanism, dimerisation of NO as a fast equilibrium, third-order rate law of 2NO + O2, use of a fast first equilibrium to eliminate an intermediate."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A mechanism is a list of elementary steps, and each step has a simple rate. The trouble is that those rates contain the concentrations of intermediates, which nobody put in the flask and which are often too small to measure. A useful rate law contains reactants, products and catalysts, not intermediates. The two approximations on this page are the standard ways of getting rid of them.

Think of a sink with the tap open and the drain open. If the drain is wide, the water stays shallow, and its level settles at once where outflow balances inflow: that is a **steady state**. Now think of two tanks joined by a wide pipe, one of them with a small leak. The levels in the tanks equalise quickly and stay equalised while both slowly drop: that is a **pre-equilibrium**. In both pictures something fast adjusts itself to something slow, and the fast part no longer needs its own differential equation.

## The model mechanism

Take the simplest scheme that shows both cases, in which $\mathrm{A}$ turns reversibly into an intermediate $\mathrm{I}$, which goes on to the product $\mathrm{P}$:

$$
\mathrm{A} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{I} \overset{k_2}{\longrightarrow} \mathrm{P}
$$

All three rate constants are first order, in $\mathrm{s^{-1}}$. Square brackets are concentrations in $\mathrm{mol/L}$. As explained in [elementary reactions and mechanisms](elementary-reactions-and-mechanisms.md), each step contributes a term proportional to the concentration of what reacts:

$$
\frac{\dd[\mathrm{A}]}{\dd t} = -k_1[\mathrm{A}] + k_{-1}[\mathrm{I}], \qquad
\frac{\dd[\mathrm{I}]}{\dd t} = k_1[\mathrm{A}] - (k_{-1}+k_2)[\mathrm{I}], \qquad
\frac{\dd[\mathrm{P}]}{\dd t} = k_2[\mathrm{I}]
$$

The rate of formation of the product is known as soon as $[\mathrm{I}]$ is expressed through $[\mathrm{A}]$.

## The steady-state approximation

Suppose an intermediate, once formed, reacts much more readily than $\mathrm{A}$ does, so that $k_{-1}+k_2 \gg k_1$. Then $[\mathrm{I}]$ stays small, and after a short **induction period**, of duration about $1/(k_{-1}+k_2)$, its net rate of change is negligible compared with the rates at which it is formed and destroyed. The approximation sets

$$
\frac{\dd[\mathrm{I}]}{\dd t} \approx 0 \quad\Rightarrow\quad k_1[\mathrm{A}] \approx (k_{-1}+k_2)[\mathrm{I}] \quad\Rightarrow\quad [\mathrm{I}] \approx \frac{k_1}{k_{-1}+k_2}[\mathrm{A}]
$$

A differential equation has become an algebraic one. Substituting in the rate of the last step,

$$
\frac{\dd[\mathrm{P}]}{\dd t} = k_2[\mathrm{I}] \approx \frac{k_1k_2}{k_{-1}+k_2}[\mathrm{A}]
$$

The fraction $k_2/(k_{-1}+k_2)$ is the share of the intermediates that go forward instead of back, so the result reads: rate of forming $\mathrm{I}$, times the probability that it goes on. If $k_2 \gg k_{-1}$ the share is one and the rate is $k_1[\mathrm{A}]$: the first step is rate-determining.

The recipe for any mechanism is the same. Write the rate of the product, or of a reactant; for every reactive intermediate set formation equal to consumption; solve the algebraic equations; substitute.

## The pre-equilibrium approximation

Suppose instead that the intermediate returns to $\mathrm{A}$ many times before it goes on, $k_{-1} \gg k_2$. The first step then runs forward and backward at nearly equal rates, and the slow leak towards $\mathrm{P}$ hardly disturbs its balance:

$$
k_1[\mathrm{A}] \approx k_{-1}[\mathrm{I}] \quad\Rightarrow\quad [\mathrm{I}] \approx K_1[\mathrm{A}], \qquad K_1 = \frac{k_1}{k_{-1}}
$$

$$
\frac{\dd[\mathrm{P}]}{\dd t} \approx k_2K_1[\mathrm{A}]
$$

Nothing here requires $[\mathrm{I}]$ to be small. If it is not, much of the starting material sits as $\mathrm{I}$, and it is better to use the total $c = [\mathrm{A}]+[\mathrm{I}] = (1+K_1)[\mathrm{A}]$, which decays only through the second step:

$$
-\frac{\dd c}{\dd t} = \frac{k_2K_1}{1+K_1}\,c
$$

![Concentrations against time for A in equilibrium with I, which gives P, from the exact solution. Left: with fast consumption the intermediate (drawn 25 times larger) stays tiny and follows the dashed steady-state value after a very short rise. Right: with a fast reversible first step the intermediate is abundant and follows the dashed pre-equilibrium value.](../../../figures/physical-chemistry/chemical-kinetics/steady-state-and-pre-equilibrium-regimes.svg)

## When each one holds: the exact solution

The three equations are linear, so the approximations can be tested. Look for solutions in which $[\mathrm{A}]$ and $[\mathrm{I}]$ both vary as $e^{-\lambda t}$. The first two equations become

$$
(k_1-\lambda)[\mathrm{A}] = k_{-1}[\mathrm{I}], \qquad (k_{-1}+k_2-\lambda)[\mathrm{I}] = k_1[\mathrm{A}]
$$

Multiplying them and cancelling $[\mathrm{A}][\mathrm{I}]$ gives $(k_1-\lambda)(k_{-1}+k_2-\lambda) = k_1k_{-1}$, that is

$$
\lambda^2 - (k_1+k_{-1}+k_2)\lambda + k_1k_2 = 0
$$

The two roots satisfy $\lambda_1+\lambda_2 = k_1+k_{-1}+k_2$ and $\lambda_1\lambda_2 = k_1k_2$. The larger, $\lambda_2$, governs the induction period; the smaller, $\lambda_1$, governs the slow reaction that is observed. When they are far apart, $\lambda_2$ is almost the whole sum, and

$$
\lambda_1 \approx \frac{k_1k_2}{k_1+k_{-1}+k_2}
$$

Both approximations are simplifications of this formula. Dropping $k_1$ from the denominator gives the steady-state result; dropping $k_2$ gives $k_1k_2/(k_1+k_{-1}) = k_2K_1/(1+K_1)$, the pre-equilibrium result. So the conditions are:

| approximation | condition | observed rate constant |
|---|---|---|
| steady state | $k_1 \ll k_{-1}+k_2$ | $k_1k_2/(k_{-1}+k_2)$ |
| pre-equilibrium | $k_2 \ll k_1 + k_{-1}$ | $k_1k_2/(k_1+k_{-1})$ |
| both | $k_1, k_2 \ll k_{-1}$ | $k_1k_2/k_{-1}$ |

They are not rivals: when $k_{-1}$ dominates, both hold and agree.

**Numbers for the figure.** On the left, $k_1 = 1$, $k_{-1} = 10$, $k_2 = 40\unit{s^{-1}}$. The exact small root is $\lambda_1 = 0.797\unit{s^{-1}}$ and the steady-state value is $1\times40/50 = 0.800\unit{s^{-1}}$, an error of $0.4\%$; the induction period lasts about $1/50 = 0.02\unit{s}$. On the right, $k_1 = 10$, $k_{-1} = 20$, $k_2 = 1\unit{s^{-1}}$. The exact root is $0.326\unit{s^{-1}}$, the pre-equilibrium value $10/30 = 0.333\unit{s^{-1}}$ ($2\%$ too large), while the steady-state formula would give $10/21 = 0.476\unit{s^{-1}}$, wrong by $46\%$. If all three constants are equal, both formulas give $0.5\,k$ instead of the exact $0.382\,k$: neither can be used.

## Worked example: decomposition of ozone

The reaction $\mathrm{2O_3 \rightarrow 3O_2}$ in the gas phase is described by two steps:

$$
\mathrm{O_3} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{O_2 + O}, \qquad \mathrm{O + O_3} \overset{k_2}{\longrightarrow} \mathrm{2O_2}
$$

(The first step needs collisions with other molecules in both directions; at fixed total pressure their concentration can be absorbed in $k_1$ and $k_{-1}$.) Oxygen atoms are very reactive, so they are treated with the steady state:

$$
k_1[\mathrm{O_3}] = k_{-1}[\mathrm{O_2}][\mathrm{O}] + k_2[\mathrm{O}][\mathrm{O_3}] \quad\Rightarrow\quad [\mathrm{O}] = \frac{k_1[\mathrm{O_3}]}{k_{-1}[\mathrm{O_2}]+k_2[\mathrm{O_3}]}
$$

The overall reaction happens once each time the second step does, so its rate is

$$
v = k_2[\mathrm{O}][\mathrm{O_3}] = \frac{k_1k_2[\mathrm{O_3}]^2}{k_{-1}[\mathrm{O_2}]+k_2[\mathrm{O_3}]}
$$

and ozone disappears at the rate $2v$. The law has no single order, and its limits are instructive.

- **Much oxygen**, $k_{-1}[\mathrm{O_2}] \gg k_2[\mathrm{O_3}]$: $v \approx (k_1k_2/k_{-1})[\mathrm{O_3}]^2/[\mathrm{O_2}]$. This is the pre-equilibrium result. The reaction has order $-1$ in its own product, which slows it by pushing the first step back.
- **Little oxygen**: $v \approx k_1[\mathrm{O_3}]$, first order. Every atom formed finds an ozone molecule.

How good is the first limit? Suppose that at some moment $k_{-1}[\mathrm{O_2}]$ is $50$ times $k_2[\mathrm{O_3}]$. The full denominator is $51$ units and the simplified one $50$, so the pre-equilibrium formula overestimates the rate by $2\%$. As ozone runs out and oxygen builds up, the ratio grows and the approximation improves.

**Units.** $k_1$ is in $\mathrm{s^{-1}}$, $k_{-1}$ and $k_2$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$. The numerator has units $\mathrm{L\,mol^{-1}\,s^{-2}\,(mol/L)^2 = mol\,L^{-1}\,s^{-2}}$, the denominator $\mathrm{s^{-1}}$, and the rate comes out in $\mathrm{mol\,L^{-1}\,s^{-1}}$ as it must.

## A pre-equilibrium and its temperature dependence

The oxidation $\mathrm{2NO + O_2 \rightarrow 2NO_2}$ follows $v = k[\mathrm{NO}]^2[\mathrm{O_2}]$. A mechanism consistent with this has a fast equilibrium $\mathrm{2NO \rightleftharpoons N_2O_2}$, with $K_1 = k_1/k_{-1}$, followed by a slow step $\mathrm{N_2O_2 + O_2 \rightarrow 2NO_2}$. Then $[\mathrm{N_2O_2}] \approx K_1[\mathrm{NO}]^2$ and

$$
v \approx k_2K_1[\mathrm{NO}]^2[\mathrm{O_2}], \qquad k = \frac{k_1k_2}{k_{-1}}
$$

If each rate constant follows the *Arrhenius equation*, taking the logarithm shows that the activation energies combine in the same way, $E_a = E_1 + E_2 - E_{-1}$. An observed activation energy is therefore not necessarily the height of any one barrier. When the first step is exothermic enough that $E_{-1} > E_1+E_2$, it is even negative, and the reaction slows down on heating: less of the intermediate survives.

The example also carries a warning. A single collision of three molecules would give the same third-order law. Agreement with the observed rate law makes a mechanism possible; it does not prove it.

## Common mistakes

- **Reading $\dd[\mathrm{I}]/\dd t \approx 0$ as "[I] is constant".** It follows the reactant down. The derivative is small compared with the two large terms whose difference it is.
- **Setting the rate of the product to zero as well**, or applying the steady state to a reactant. It applies to species that are consumed fast.
- **Forgetting a term.** Every step that makes or destroys the intermediate counts, with its stoichiometric number: a step $\mathrm{2I \rightarrow P}$ removes $2k[\mathrm{I}]^2$ per unit time if $k[\mathrm{I}]^2$ is the rate of the step.
- **Using the results during the induction period**, when the intermediate is still building up and product appears more slowly than the formulas say.
- **Calling the first step an equilibrium because it is written with a double arrow.** It is close to equilibrium only if the next step is slow compared with the relaxation of the first, $k_2 \ll k_1 + k_{-1}$ in the model above.

## Connections

This page combines [elementary reactions and mechanisms](elementary-reactions-and-mechanisms.md) with the exponential decays of the [integrated rate laws](integrated-rate-laws.md). The steady state is the working tool of the pages that follow: *unimolecular reactions*, where the intermediate is an energised molecule; *chain reactions*, where it is a radical; and *enzyme kinetics*, where it is a complex between enzyme and substrate. *Oscillating reactions* show what can happen when intermediates do not settle to a steady state.
