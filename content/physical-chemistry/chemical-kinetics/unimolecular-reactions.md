---
id: physical-chemistry/chemical-kinetics/unimolecular-reactions
title: "Unimolecular reactions"
summary: "How isolated molecules gain the energy to react by collisions, the Lindemann-Hinshelwood mechanism and the fall-off of the rate constant at low pressure."
prerequisites: [physical-chemistry/chemical-kinetics/steady-state-approximation]
tags: [chemical-kinetics, unimolecular-reactions, lindemann-mechanism, gas-phase-reactions, fall-off]
aliases: [reazioni unimolecolari, meccanismo di Lindemann-Hinshelwood]
references:
  - title: "Lindemann mechanism"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lindemann_mechanism"
    license: "CC-BY-SA-4.0"
    note: "Lindemann and Christiansen 1921, the three steps, orders at low and high pressure, curved reciprocal plots, multistep decomposition of N2O5, Hinshelwood's extension."
  - title: "Chemistry 2e, Collision Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68793/index.cnxml"
    license: "CC-BY-4.0"
    note: "Activation energy of the decomposition of cyclobutane, 261 kJ/mol."
  - title: "Chemistry 2e, Integrated Rate Laws"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68791/index.cnxml"
    license: "CC-BY-4.0"
    note: "First-order rate constant of the decomposition of cyclobutane at 500 °C, 9.2e-3 per second."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Heat cyclobutane and each molecule breaks into two molecules of ethene, $\mathrm{C_4H_8 \rightarrow 2C_2H_4}$. The rate is proportional to the concentration of cyclobutane, as if every molecule decided by itself when to react. But breaking a ring takes energy, and an isolated molecule cannot create it. If the energy comes from collisions with other molecules, and collisions need two partners, why is the reaction not second order?

The answer is a delay. A collision loads a molecule with energy, but the molecule does not react at once: the energy is spread over many vibrations, and it takes time before enough of it gathers in the right place. In a dense gas, other collisions arrive first and take most of the energised molecules back. Their number is then set by an equilibrium, whatever the frequency of collisions, and the reaction looks as if it were a private affair of single molecules. In a very dilute gas there is no time to be taken back, and every loading collision counts. The order changes from one to two, and the way the rate constant drops with pressure tells how energy moves inside molecules.

## The Lindemann mechanism

Frederick Lindemann and Jens Anton Christiansen proposed the scheme independently in 1921. Let $\mathrm{A}$ be the reactant, $\mathrm{A^*}$ a molecule of $\mathrm{A}$ with enough internal energy to react, and $\mathrm{M}$ any molecule of the gas: another $\mathrm{A}$, a product, or an added inert gas.

$$
\mathrm{A + M} \overset{k_1}{\longrightarrow} \mathrm{A^* + M}, \qquad
\mathrm{A^* + M} \overset{k_{-1}}{\longrightarrow} \mathrm{A + M}, \qquad
\mathrm{A^*} \overset{k_2}{\longrightarrow} \mathrm{products}
$$

The steps are activation, deactivation and reaction. Concentrations are in $\mathrm{mol/L}$; $k_1$ and $k_{-1}$ are second-order constants, in $\mathrm{L\,mol^{-1}\,s^{-1}}$, and $k_2$ is first order, in $\mathrm{s^{-1}}$. Only the last step is unimolecular in the strict sense.

$\mathrm{A^*}$ is a scarce intermediate, so the [steady-state approximation](steady-state-approximation.md) applies. Formation equals consumption:

$$
k_1[\mathrm{A}][\mathrm{M}] = k_{-1}[\mathrm{A^*}][\mathrm{M}] + k_2[\mathrm{A^*}]
\quad\Rightarrow\quad
[\mathrm{A^*}] = \frac{k_1[\mathrm{A}][\mathrm{M}]}{k_{-1}[\mathrm{M}]+k_2}
$$

The rate is $v = k_2[\mathrm{A^*}]$. Written as $v = k_\text{uni}[\mathrm{A}]$, it defines an effective constant that depends on pressure through $[\mathrm{M}]$:

$$
k_\text{uni} = \frac{k_1k_2[\mathrm{M}]}{k_{-1}[\mathrm{M}]+k_2}
$$

In an ideal gas $[\mathrm{M}] = p/RT$ is the total concentration. In a reaction such as this one, where one molecule becomes two, it grows during a run at constant volume; adding a large excess of inert gas keeps it nearly fixed.

## The two limits and the fall-off

- **High pressure**, $k_{-1}[\mathrm{M}] \gg k_2$: $k_\text{uni} \to k_\infty = k_1k_2/k_{-1}$. The first two steps are balanced, $[\mathrm{A^*}] = (k_1/k_{-1})[\mathrm{A}]$, and the reaction is first order. The slow step is the reaction of $\mathrm{A^*}$.
- **Low pressure**, $k_{-1}[\mathrm{M}] \ll k_2$: $k_\text{uni} \to k_1[\mathrm{M}]$. Nearly every energised molecule reacts, activation is the slow step, and the reaction is second order overall.

The decrease of $k_\text{uni}$ between the two is called the **fall-off**. Dividing numerator and denominator by $k_{-1}[\mathrm{M}]$ gives a compact form,

$$
k_\text{uni} = \frac{k_\infty}{1+[\mathrm{M}]_{1/2}/[\mathrm{M}]}, \qquad [\mathrm{M}]_{1/2} = \frac{k_2}{k_{-1}} = \frac{k_\infty}{k_1}
$$

where $[\mathrm{M}]_{1/2}$ is the concentration at which the rate constant is half its limit. There deactivation and reaction are equally likely. Taking reciprocals gives a straight line to test:

$$
\frac1{k_\text{uni}} = \frac1{k_\infty}+\frac1{k_1}\,\frac1{[\mathrm{M}]}
$$

**Units.** $k_2/k_{-1}$ is $\mathrm{s^{-1}/(L\,mol^{-1}\,s^{-1})} = \mathrm{mol/L}$, a concentration as required, and $k_1[\mathrm{M}]$ is in $\mathrm{s^{-1}}$.

## Hinshelwood: many vibrations can store the energy

The simplest estimate of $k_1$ counts collisions energetic enough to cross a threshold $E_0$ (per mole): $k_1 = Z\,e^{-E_0/RT}$, where $Z$ is the collision frequency constant, in $\mathrm{L\,mol^{-1}\,s^{-1}}$. The example below shows that this fails by many orders of magnitude. Cyril Hinshelwood saw why: a molecule can store the energy in any of its vibrations, so there are many more ways to be energised.

Treat the molecule as $s$ classical oscillators. Each has two quadratic energy terms, kinetic and potential, and in thermal equilibrium its energy has the distribution $e^{-E/RT}/RT$. For $s$ independent oscillators the total energy is distributed as

$$
P(E)\,\dd E = \frac{1}{(s-1)!}\left(\frac{E}{RT}\right)^{s-1}e^{-E/RT}\,\frac{\dd E}{RT}
$$

The power of $E$ counts the ways of sharing the energy. The fraction of molecules above $E_0$ follows by integrating by parts $s-1$ times:

$$
f = \int_{E_0}^{\infty}P(E)\,\dd E = e^{-E_0/RT}\sum_{j=0}^{s-1}\frac{1}{j!}\left(\frac{E_0}{RT}\right)^{j}
$$

For $E_0 \gg sRT$ the last term dominates. If every collision of $\mathrm{A^*}$ removes enough energy to deactivate it, the *strong-collision* assumption, then $k_{-1} = Z$. At equilibrium $k_1/k_{-1} = f$, so $k_1 = Zf$. With $s = 1$ the simple estimate returns.

## Worked example: where does cyclobutane fall off?

At $500\,^\circ\mathrm{C}$ ($773.15\unit{K}$) the measured constant is $k_\infty = 9.2\times10^{-3}\unit{s^{-1}}$ and the activation energy is $261\unit{kJ/mol}$, which we use for $E_0$.

1. $E_0/RT = 261\,000/(8.314\times773.15) = 40.6$, and $e^{-40.6} = 2.3\times10^{-18}$.
2. For molecules of mass $56.1\unit{u}$ and an assumed collision diameter of $0.5\unit{nm}$, the mean relative speed is $764\unit{m/s}$ and the *kinetic theory of gases* gives $Z = 3.6\times10^{11}\unit{L\,mol^{-1}\,s^{-1}}$.
3. The low- and high-pressure limits cross at $[\mathrm{M}]_{1/2} = k_\infty/(Zf)$, which $p = [\mathrm{M}]RT$ converts to a pressure.

| $s$ | $f\,e^{E_0/RT}$ | $k_1$ / ($\mathrm{L\,mol^{-1}\,s^{-1}}$) | crossing pressure / bar |
|---|---|---|---|
| 1 | $1$ | $8.4\times10^{-7}$ | $7\times10^{5}$ |
| 5 | $1.3\times10^{5}$ | $0.11$ | $5.6$ |
| 10 | $1.1\times10^{9}$ | $8.9\times10^{2}$ | $6.7\times10^{-4}$ |
| 15 | $5.7\times10^{11}$ | $4.8\times10^{5}$ | $1.2\times10^{-6}$ |

With one oscillator the reaction would be second order at every pressure a laboratory can reach, against experience. Ten oscillators, a third of the $3\times12-6 = 30$ vibrations of the molecule, bring the crossing below a millibar. The estimate is extremely sensitive to $s$, which in this theory is a number to be fitted, not predicted.

## Why the measured fall-off is broader

Measured reciprocal plots are generally curved. The mechanism lumps all energised molecules into one species with one constant $k_2$, whereas a molecule with much excess energy should react faster than one just above the threshold. The theory of Rice, Ramsperger and Kassel (**RRK**) asks for the chance that, out of a total energy $E$ moving freely among $s$ oscillators, at least $E_0$ is found in the critical one. For classical oscillators this chance is $(1-E_0/E)^{s-1}$, so

$$
k_2(E) = A\left(1-\frac{E_0}{E}\right)^{s-1}\qquad (E > E_0)
$$

with $A$, in $\mathrm{s^{-1}}$, the rate at which the energy is redistributed. At the threshold it vanishes for $s>1$; for $E \gg E_0$ it tends to $A$. Each energy now has its own steady state, and the contributions add:

$$
k_\text{uni} = \int_{E_0}^\infty \frac{k_2(E)\,P(E)}{1+k_2(E)/(Z[\mathrm{M}])}\,\dd E
$$

**Check at high pressure.** The denominator becomes $1$. With $x = (E-E_0)/RT$, the powers of $E$ in $k_2$ and $P$ cancel, leaving

$$
k_\infty = A\,e^{-E_0/RT}\int_0^\infty\frac{x^{s-1}e^{-x}}{(s-1)!}\,\dd x = A\,e^{-E_0/RT}
$$

This is the *Arrhenius equation*, with $E_a = E_0$: the reason for the choice made in the example. At finite pressure, molecules with high energy react before they are deactivated and are depleted first, while those near the threshold are still at equilibrium. The transition is spread over a wide range of pressures.

![Fall-off curves with the pressure scaled so that both models reach half the limiting rate constant at the same point. Left: on logarithmic axes the RRK curve for ten oscillators (solid) bends more gradually than the Lindemann curve (dashed). Right: the reciprocal plot is a straight line for Lindemann and a curve for RRK.](../../../figures/physical-chemistry/chemical-kinetics/fall-off-of-unimolecular-rate-constant.svg)

For cyclobutane with $s = 10$ the integral gives half the limiting constant at about $0.24\unit{bar}$, some $350$ times the crossing pressure of the table. At a tenth of the half pressure the RRK value is still $0.22\,k_\infty$, against $0.09\,k_\infty$ for Lindemann; at ten times the half pressure it is only $0.79\,k_\infty$, against $0.91\,k_\infty$.

The modern version, **RRKM** theory, replaces the $s$ classical oscillators by the real quantised vibrations and rotations of the molecule and of its transition state. Then $s$ is no longer an adjustable number.

## Common mistakes and limits

- **"First order means unimolecular."** The decomposition of $\mathrm{N_2O_5}$ is first order and was long taken as a unimolecular step, but it has several steps and radical intermediates. Order is measured; molecularity belongs to one elementary step.
- **Confusing $\mathrm{A^*}$ with the transition state.** $\mathrm{A^*}$ is an energised molecule with roughly the structure of $\mathrm{A}$ and lives through many vibrations. The transition state is the arrangement it must pass through.
- **Counting only collisions between reactant molecules.** Any partner works, although not equally well: small atoms such as helium take away less energy per collision than large molecules, so real collisions are weaker than assumed here.
- **Using a tabulated constant at any pressure.** Tables often give $k_\infty$. In the upper atmosphere and in low-pressure flames the actual constant can be far smaller, especially for small molecules, which have few vibrations.
- **Assuming free flow of energy.** RRK and RRKM suppose that energy spreads through the molecule faster than it reacts. This usually works for thermal reactions, but it is an assumption.

The mechanism also runs backwards. Two radicals that combine form an energised molecule, which falls apart again unless a third body $\mathrm{M}$ removes the excess energy. Recombination therefore shows the same fall-off, from second order at high pressure to third order at low pressure.

## Connections

This page is an application of the [steady-state approximation](steady-state-approximation.md) to an intermediate that differs from the reactant by its energy alone. The value of $Z$ comes from the [distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md) and is derived in *collision theory of reaction rates*. *Transition state theory* gives the high-pressure constant directly, because it assumes that energised molecules are at equilibrium. The need for a third body in recombination returns in *chain reactions*, where it decides one of the explosion limits.
