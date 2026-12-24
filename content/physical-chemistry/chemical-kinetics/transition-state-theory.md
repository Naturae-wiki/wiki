---
id: physical-chemistry/chemical-kinetics/transition-state-theory
title: "Transition state theory"
summary: "The activated complex in quasi-equilibrium with the reactants, the Eyring equation, and enthalpy and entropy of activation."
prerequisites: [physical-chemistry/chemical-kinetics/arrhenius-equation, physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms, general-chemistry/thermochemistry/gibbs-energy-of-reaction]
tags: [chemical-kinetics, transition-state, eyring-equation, activation-parameters, gibbs-energy]
aliases: [teoria dello stato di transizione, teoria del complesso attivato, equazione di Eyring]
references:
  - title: "Eyring equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eyring_equation"
    license: "CC-BY-SA-4.0"
    note: "Eyring, Evans and Polanyi 1935, meaning of the transmission coefficient, plot of ln(k/T) against 1/T for the enthalpy and entropy of activation."
  - title: "Chemistry 2e, Collision Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68793/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rate constant at 325 °C and activation energy of the decomposition of cyclobutane; k(T) of 2HI = H2 + I2, fitted here; activated complex as a short-lived species."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
On the way from reactants to products the atoms must pass through arrangements of high energy, with some bonds half broken and others half formed. The easiest route has a highest point, like a mountain pass between two valleys. The arrangement of atoms at the pass is the **transition state**, and a system of atoms caught there is called an **activated complex**.

Transition state theory, developed in 1935 by Henry Eyring and by Meredith Gwynne Evans and Michael Polanyi, turns this picture into a rate constant. Its idea is to count the travellers instead of following each one. If we know how many systems are at the pass at a given moment, and how fast they walk over it, we know the rate. The number at the pass is found by treating the activated complexes as if they were in equilibrium with the reactants, so the methods of thermodynamics apply to a kinetic problem.

## The assumptions

For an [elementary step](elementary-reactions-and-mechanisms.md) $\mathrm{A + B \rightarrow products}$ the theory writes

$$
\mathrm{A + B} \rightleftharpoons \mathrm{AB^\ddagger} \longrightarrow \mathrm{products}
$$

The double dagger $\ddagger$ marks quantities of the transition state. Three assumptions are made.

1. **Quasi-equilibrium.** Complexes moving towards the products are as numerous as they would be if reactants and complexes were in equilibrium.
2. **No return.** A system that crosses the pass towards the products does not turn back.
3. **Classical motion along the path.** The motion over the top is ordinary motion, not quantum tunnelling.

The first is unusual, because the complexes are not a substance: they are not collected in a well, and last about as long as a molecular vibration. The assumption is about how many there are, not about their being stable.

## Derivation of the Eyring equation

**Number at the pass.** Let $K^\ddagger$ be the dimensionless equilibrium constant for forming the complex:

$$
K^\ddagger = \frac{[\mathrm{AB^\ddagger}]/c^\circ}{([\mathrm{A}]/c^\circ)([\mathrm{B}]/c^\circ)} \quad\Rightarrow\quad [\mathrm{AB^\ddagger}] = \frac{K^\ddagger}{c^\circ}[\mathrm{A}][\mathrm{B}], \qquad c^\circ = 1\unit{mol/L}
$$

**Speed over the pass.** Consider a short segment of the path, of length $\delta$ in metres, at the top. There the energy is flat, and the motion along the path is that of a free particle with some effective mass $m$. In thermal equilibrium its velocity $v$ has a Gaussian distribution, and the average of $v$ over the forward-moving part, with the others counted as zero, is

$$
\int_0^\infty v\sqrt{\frac{m}{2\pi k_\text{B}T}}\;e^{-mv^2/2k_\text{B}T}\,\dd v = \sqrt{\frac{k_\text{B}T}{2\pi m}}
$$

Dividing by $\delta$ gives the number of forward crossings per complex per second.

**Dependence on the segment.** The number of complexes also depends on $\delta$: a longer segment contains more. Statistical mechanics says that $K^\ddagger$ is proportional to the *partition function* of the complex, a count of its accessible states. The factor for free motion on a length $\delta$ is $\sqrt{2\pi mk_\text{B}T}\,\delta/h$, with $h$ the Planck constant. Take this factor out by writing $K^\ddagger = (\sqrt{2\pi mk_\text{B}T}\,\delta/h)\,\bar K^\ddagger$, where $\bar K^\ddagger$ refers to all the other motions.

**Product.** Crossings per second times number of complexes:

$$
\frac1\delta\sqrt{\frac{k_\text{B}T}{2\pi m}}\times\frac{\sqrt{2\pi mk_\text{B}T}\,\delta}{h}\,\bar K^\ddagger = \frac{k_\text{B}T}{h}\,\bar K^\ddagger
$$

The arbitrary length and the unknown mass both cancel. What remains is a universal frequency, $k_\text{B}T/h = 6.21\times10^{12}\unit{s^{-1}}$ at $298\unit{K}$, the same for every reaction. (Units: $\mathrm{J/(J\,s)} = \mathrm{s^{-1}}$.)

Finally write $\bar K^\ddagger$ through a standard [Gibbs energy](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md), $\bar K^\ddagger = e^{-\Delta^\ddagger G^\circ/RT}$. The **Eyring equation** for a step of molecularity $n$ is

$$
k = \kappa\,\frac{k_\text{B}T}{h}\,(c^\circ)^{1-n}\,e^{-\Delta^\ddagger G^\circ/RT}
$$

Here $\Delta^\ddagger G^\circ$, in $\mathrm{J/mol}$, is the **Gibbs energy of activation**. The factor $(c^\circ)^{1-n}$ gives $\mathrm{s^{-1}}$ for $n = 1$ and $\mathrm{L\,mol^{-1}\,s^{-1}}$ for $n = 2$. The **transmission coefficient** $\kappa$ corrects the second and third assumptions: recrossing makes it smaller than one, and tunnelling is often included as a factor larger than one. Without better information it is set to $1$.

![Left: Gibbs energy along the path of one elementary step, with the Gibbs energies of activation of the forward and reverse reactions and the reaction Gibbs energy, which is their difference. Right: half-life of a first-order reaction against the Gibbs energy of activation at 298 K (solid) and 373 K (dashed), on a logarithmic time scale.](../../../figures/physical-chemistry/chemical-kinetics/activation-gibbs-energy-and-half-life.svg)

The right panel shows how sharply times depend on the barrier. At $298\unit{K}$ each extra $5.7\unit{kJ/mol}$, which is $RT\ln10$, makes a reaction ten times slower. A barrier of $80\unit{kJ/mol}$ gives a half-life of $12\unit{s}$; $94\unit{kJ/mol}$ gives an hour; $120\unit{kJ/mol}$ gives almost four years, but only an hour and a half at $373\unit{K}$.

## Enthalpy and entropy of activation

Since $\Delta^\ddagger G^\circ = \Delta^\ddagger H^\circ-T\Delta^\ddagger S^\circ$, the exponential splits:

$$
k = \kappa\,\frac{k_\text{B}T}{h}\,(c^\circ)^{1-n}\,e^{\Delta^\ddagger S^\circ/R}\,e^{-\Delta^\ddagger H^\circ/RT}
$$

The **enthalpy of activation** measures the energetic cost of reaching the pass. The **entropy of activation** measures how wide the pass is. If the complex is more ordered than the reactants, for example because two free molecules must join, $\Delta^\ddagger S^\circ$ is negative and the reaction is slower. If the complex is looser than the reactant, it is positive.

To measure them, divide by $T$ and take the logarithm. For a first-order constant, with $\kappa = 1$,

$$
\ln\frac kT = \ln\frac{k_\text{B}}h+\frac{\Delta^\ddagger S^\circ}{R}-\frac{\Delta^\ddagger H^\circ}{R}\,\frac1T
$$

A plot against $1/T$ (an *Eyring plot*) has slope $-\Delta^\ddagger H^\circ/R$, and its intercept gives the entropy.

**Link with Arrhenius.** The measured activation energy is $E_a = RT^2\,\dd\ln k/\dd T$, as defined for the [Arrhenius equation](arrhenius-equation.md). If $\Delta^\ddagger H^\circ$ and $\Delta^\ddagger S^\circ$ do not change with temperature, differentiating $\ln k = \ln T-\Delta^\ddagger H^\circ/RT+\text{const}$ gives

$$
E_a = \Delta^\ddagger H^\circ+RT, \qquad A = \kappa\,\frac{e\,k_\text{B}T}{h}\,(c^\circ)^{1-n}\,e^{\Delta^\ddagger S^\circ/R}
$$

for reactions in solution and for unimolecular gas reactions. For a *bimolecular gas* reaction the standard concentration $c^\circ$ corresponds to a pressure that rises with $T$. This adds a second $RT$, so $E_a = \Delta^\ddagger H^\circ+2RT$, and $e$ becomes $e^2$ in $A$.

## Worked example: opening of cyclobutane

The gas reaction $\mathrm{C_4H_8 \rightarrow 2C_2H_4}$ has $k = 6.1\times10^{-8}\unit{s^{-1}}$ at $325\,^\circ\mathrm{C}$ ($598.15\unit{K}$) and $E_a = 261\unit{kJ/mol}$.

1. $k_\text{B}T/h = 1.246\times10^{13}\unit{s^{-1}}$ and $RT = 4.973\unit{kJ/mol}$.
2. $\Delta^\ddagger G^\circ = -RT\ln\dfrac{kh}{k_\text{B}T} = -4.973\times\ln(4.894\times10^{-21}) = 232.6\unit{kJ/mol}$.
3. $\Delta^\ddagger H^\circ = 261-5.0 = 256.0\unit{kJ/mol}$.
4. $\Delta^\ddagger S^\circ = \dfrac{256.0-232.6}{598.15}\unit{kJ\,mol^{-1}\,K^{-1}} = +39\unit{J\,mol^{-1}\,K^{-1}}$.

The entropy is positive: the complex is floppier than the closed ring, as expected if a ring bond is largely broken at the pass. It speeds the reaction by $e^{\Delta^\ddagger S^\circ/R}\approx110$.

**A bimolecular contrast.** A fit of published rate constants for $\mathrm{2HI \rightarrow H_2 + I_2}$ near $640\unit{K}$, taken as one step, gives $A = 8.8\times10^{10}\unit{L\,mol^{-1}\,s^{-1}}$. From $A = e^2(k_\text{B}T/hc^\circ)\,e^{\Delta^\ddagger S^\circ/R}$ the entropy of activation is $-58\unit{J\,mol^{-1}\,K^{-1}}$. It is negative because two molecules lose independent motion when they become one complex. This is how the theory expresses what collision theory puts into a steric factor. The value belongs to the standard concentration $1\unit{mol/L}$; for $n = 2$ another standard state gives another number.

## A check with thermodynamics

Apply the equation to a step and to its reverse, which cross the same pass in opposite directions, so $\kappa$ is the same. The prefactors $k_\text{B}T/h$ cancel in the ratio:

$$
\frac{k_f}{k_r}\,(c^\circ)^{n_\text{f}-n_\text{r}} = e^{-(\Delta^\ddagger G^\circ_\text{f}-\Delta^\ddagger G^\circ_\text{r})/RT} = e^{-\Delta_rG^\circ/RT} = K
$$

The ratio of the rate constants is the equilibrium constant, as it must be, whatever the height of the pass. Another limit: for $\Delta^\ddagger G^\circ\to0$ a unimolecular rate constant tends to $k_\text{B}T/h$. The theory sees no faster unimolecular process, because there is no barrier left to treat.

## Limits and common mistakes

- **The transition state is not an intermediate.** An intermediate sits in a valley of the energy and has a lifetime; a transition state is a maximum along the path. A mechanism with two steps has two transition states and one intermediate between them.
- **$E_a$, $\Delta^\ddagger H^\circ$ and $\Delta^\ddagger G^\circ$ are different quantities.** The first two differ by one or two $RT$; the third contains the entropy and depends on temperature much more.
- **A single $k$ does not give an entropy.** One temperature gives $\Delta^\ddagger G^\circ$; separating the two parts needs a range of temperatures. The intercept is a long extrapolation, so $\Delta^\ddagger S^\circ$ carries a large error.
- **The assumptions can fail**: light atoms such as hydrogen tunnel through barriers at low temperature; in viscous solvents systems recross the top; when reaction is faster than the collisions that restore thermal equilibrium, the reactants are no longer in equilibrium among themselves.
- **The equation describes one elementary step.** An overall rate constant put into it gives an apparent barrier, which may not belong to any one transition state.

## Connections

The theory gives a thermodynamic meaning to the parameters of the [Arrhenius equation](arrhenius-equation.md) using the [Gibbs energy of reaction](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md). It is the starting point of *catalysis* (a different pass, lower), of the *kinetic isotope effect* (a different zero-point energy), of *electrode kinetics* (a barrier moved by a voltage) and of *Marcus theory of electron transfer*. How the pass itself is located is the subject of *potential energy surfaces and reaction coordinates*.
