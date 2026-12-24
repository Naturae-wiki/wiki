---
id: physical-chemistry/mixtures-and-interfaces/adsorption-isotherms
title: "Adsorption isotherms"
summary: "Physical and chemical adsorption on solid surfaces, the Langmuir isotherm derived from kinetics, and the BET model for surface areas."
prerequisites: [physical-chemistry/chemical-kinetics/rate-laws-and-reaction-order, general-chemistry/chemical-bonding/intermolecular-forces]
tags: [adsorption, surface-chemistry, langmuir-isotherm, bet-theory, porous-solids]
aliases: [isoterme di adsorbimento, isoterma di Langmuir, isoterma BET]
references:
  - title: "BET theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/BET_theory"
    license: "CC-BY-SA-4.0"
    note: "Assumptions of the model, meaning of the constant c, range 0.05 to 0.35, nitrogen at 77 K, cross-section 0.162 nm2, overestimate for microporous carbon. Formulas were not readable."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An atom inside a crystal has neighbours on every side; an atom at the surface lacks some of them. It has attraction to spare, and molecules of a gas or of a solution that arrive at the surface can be held there. This is **adsorption**. The solid is the **adsorbent**, the substance held on it the **adsorbate**. It differs from *absorption*, in which the substance enters the bulk of the other phase, as water enters a sponge-like gel.

One gram of a finely divided or porous solid can have hundreds of square metres of surface, so the amounts are not small. They matter for gas purification, chromatography, water treatment and, above all, for catalysts. The basic question is: at a given temperature, how much is adsorbed at each pressure? The curve that answers it is an **adsorption isotherm**.

## Physical and chemical adsorption

Two kinds of adsorption are distinguished by the force that holds the molecule.

- **Physisorption** is due to [intermolecular forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md), chiefly dispersion. The molecule stays intact. The heat released is of the order of that of condensation, from a few to a few tens of $\mathrm{kJ/mol}$. There is usually no activation barrier, it is noticeable mainly at low temperature or for easily condensed gases, and further layers can form on top of the first.
- **Chemisorption** is the formation of chemical bonds with atoms of the surface. The heat released is often above $100\unit{kJ/mol}$. It is specific to the pair of substances, stops at one layer because it needs free surface atoms, may have an activation barrier, and often breaks the molecule. Hydrogen on nickel is held as separate atoms.

The boundary is not sharp, and one molecule may be physisorbed first and chemisorbed later.

Adsorption normally releases heat. The molecule loses freedom of motion, so its entropy falls, and $\Delta_\text{ads}G=\Delta_\text{ads}H-T\Delta_\text{ads}S$ can then be negative only if $\Delta_\text{ads}H$ is negative too. As a consequence, at a given pressure less is adsorbed when the temperature rises.

## The Langmuir isotherm from kinetics

The simplest model makes four assumptions:

1. the surface has a fixed number of equal sites;
2. each site holds one molecule at most, so there is a single layer;
3. the energy of a molecule on a site does not depend on whether the neighbouring sites are filled;
4. molecules are exchanged between gas and surface until a dynamic equilibrium is reached.

Let $\theta$ be the **coverage**, the fraction of occupied sites, a pure number from 0 to 1. A molecule can land only on an empty site, so adsorption has a [rate](../chemical-kinetics/rate-laws-and-reaction-order.md) proportional to the pressure $p$ and to $1-\theta$. Desorption has a rate proportional to $\theta$:

$$
\frac{\dd\theta}{\dd t}=k_\text{a}\,p\,(1-\theta)-k_\text{d}\,\theta
$$

With $p$ in $\mathrm{bar}$, $k_\text{a}$ is in $\mathrm{bar^{-1}\,s^{-1}}$ and $k_\text{d}$ in $\mathrm{s^{-1}}$. At equilibrium the two rates are equal. Collecting $\theta$ gives $k_\text{a}p=(k_\text{a}p+k_\text{d})\,\theta$, and dividing by $k_\text{d}$,

$$
\theta=\frac{Kp}{1+Kp},\qquad K=\frac{k_\text{a}}{k_\text{d}}
$$

This is the **Langmuir isotherm**. The adsorption constant $K$, here in $\mathrm{bar^{-1}}$, measures how strongly the molecule is held. (Multiplied by $p^\circ=1\unit{bar}$ it becomes a dimensionless equilibrium constant.) If $n$ is the amount adsorbed per gram and $n_\text{m}$ the amount that fills the layer, $\theta=n/n_\text{m}$.

**Limits.** At low pressure, $Kp\ll1$ and $\theta\approx Kp$: twice the pressure, twice the amount. At high pressure $\theta\to1$ and pressure no longer matters. Half of the sites are filled at $p=1/K$.

**Straight-line form.** Dividing $p$ by $n=n_\text{m}Kp/(1+Kp)$ gives

$$
\frac pn=\frac1{n_\text{m}K}+\frac p{n_\text{m}}
$$

A plot of $p/n$ against $p$ is a line with slope $1/n_\text{m}$. If the points curve, one of the four assumptions fails.

**Example.** A gas has $K=2.0\unit{bar^{-1}}$ at $300\unit{K}$. At $0.10$, $1.0$ and $5.0\unit{bar}$ the coverage is $0.17$, $0.67$ and $0.91$. Fifty times more pressure gives only about five times more adsorbate.

![Left: Langmuir isotherms at three temperatures, for an adsorption constant of 2.0 per bar at 300 K and an enthalpy of adsorption of minus 40 kJ/mol. Right: the BET model for strong binding of the first layer, c equal to 110, and for weak binding, c equal to 2; the dotted Langmuir curve starts like the first but stops at one layer. The shaded band is the range used to measure surface areas.](../../../figures/physical-chemistry/mixtures-and-interfaces/langmuir-and-bet-isotherms.svg)

## Temperature and the heat of adsorption

$K$ varies with temperature as an equilibrium constant does. If the molar enthalpy of adsorption $\Delta_\text{ads}H$ is constant,

$$
\ln\frac{K(T_2)}{K(T_1)}=-\frac{\Delta_\text{ads}H}{R}\left(\frac1{T_2}-\frac1{T_1}\right)
$$

With $\Delta_\text{ads}H=-40\unit{kJ/mol}$ the constant of the example falls from $2.0$ at $300\unit{K}$ to $0.73\unit{bar^{-1}}$ at $320\unit{K}$. To keep half the sites filled the pressure must rise from $0.50$ to $1.36\unit{bar}$. Read backwards, this is how the heat of adsorption is measured: find at two temperatures the pressures that give the *same* coverage. In the Langmuir model the same $\theta$ means the same $Kp$, so $\ln(p_2/p_1)=-\ln(K_2/K_1)$. Real surfaces often show a heat that decreases as the coverage grows, since the best sites are filled first and the adsorbed molecules may repel each other.

## Two gases, and molecules that split

**Competition.** If A and B compete for the same sites, the fraction of empty sites is $\theta_*=1-\theta_\text{A}-\theta_\text{B}$. Balance for each gas gives $\theta_\text{A}=K_\text{A}p_\text{A}\theta_*$ and $\theta_\text{B}=K_\text{B}p_\text{B}\theta_*$. Adding these to $\theta_*$ must give 1, so

$$
\theta_\text{A}=\frac{K_\text{A}p_\text{A}}{1+K_\text{A}p_\text{A}+K_\text{B}p_\text{B}}
$$

A strongly held gas can therefore keep another away from the surface, even at low pressure.

**Dissociation.** If a molecule $\mathrm{A_2}$ lands as two atoms, it needs two empty sites, and two atoms must meet to leave. The balance becomes $k_\text{a}p\,(1-\theta)^2=k_\text{d}\theta^2$. Taking the square root,

$$
\theta=\frac{\sqrt{Kp}}{1+\sqrt{Kp}}
$$

At low pressure the coverage grows as $\sqrt p$ and not as $p$, a sign that the molecule has come apart.

## Many layers: the BET model

Nitrogen near its boiling point does not stop at one layer. Brunauer, Emmett and Teller extended Langmuir's argument by letting every adsorbed molecule serve as a site for one more. Let $s_0$ be the fraction of sites that are bare, $s_i$ the fraction that carry a stack of exactly $i$ molecules, and $x=p/p^*$ the **relative pressure**, with $p^*$ the vapour pressure of the liquid adsorbate at that temperature.

For the second and higher layers the molecule sits on its own kind, so binding is taken to be the same as in the liquid. The liquid is in equilibrium with its vapour at $p=p^*$, so the adsorption constant of these layers is $1/p^*$, and the balance between stacks gives $s_i=x\,s_{i-1}$. The first layer is held differently, with $s_1=c\,x\,s_0$. Hence $s_i=c\,x^i s_0$ for $i\ge1$. Two sums follow from the geometric series, for $x<1$:

$$
\sum_{i\ge1}x^i=\frac{x}{1-x},\qquad \sum_{i\ge1}i\,x^i=\frac{x}{(1-x)^2}
$$

All fractions add up to 1, so $s_0\left[1+cx/(1-x)\right]=1$. The amount adsorbed over that of a full layer is the mean height of the stacks:

$$
\frac{n}{n_\text{m}}=\sum_{i\ge1}i\,s_i=\frac{c\,x\,s_0}{(1-x)^2}=\frac{c\,x}{(1-x)\left[1+(c-1)\,x\right]}
$$

This is the **BET isotherm**. The constant $c$ compares the binding of the first layer with that of the liquid, approximately $c\approx e^{(q_1-q_\text{L})/RT}$, where $q_1$ and $q_\text{L}$ are the molar heats released in the first layer and in condensation.

**Checks.** For small $x$ and large $c$ the result is $cx/(1+cx)$, Langmuir's form. For $x\to1$ it grows without limit: the gas condenses. With large $c$ the first layer is nearly complete before the second becomes important, and the curve has a knee; with $c$ near 1 there is no knee.

## Measuring a surface area

Rearranging the isotherm gives a straight line in $x$:

$$
\frac{x}{n\,(1-x)}=\frac{1}{n_\text{m}c}+\frac{c-1}{n_\text{m}c}\,x
$$

The sum of slope and intercept is $1/n_\text{m}$. The line is generally used between about $x=0.05$ and $0.3$.

**Example.** Suppose that one gram of a powder adsorbs $2.06$, $2.56$ and $3.20\unit{mmol}$ of nitrogen at $77\unit{K}$ for $x=0.05$, $0.15$ and $0.30$. The left-hand sides are $0.02555$, $0.06893$ and $0.13393\unit{g/mmol}$, which lie on a line of slope $0.4335$ and intercept $0.0039$. Then $n_\text{m}=1/0.4374=2.29\unit{mmol/g}$. An adsorbed nitrogen molecule covers about $\sigma=0.162\unit{nm^2}$, so the area per gram is

$$
S=n_\text{m}N_\text{A}\sigma=2.29\times10^{-3}\times6.022\times10^{23}\times0.162\times10^{-18}\unit{m^2/g}\approx2.2\times10^2\unit{m^2/g}
$$

This is somewhat less than the area of a tennis court, in one gram. Solid spheres of density $2.2\unit{g/cm^3}$ would need a diameter of only $12\unit{nm}$ to have it, since a sphere of diameter $d$ and density $\rho$ has area per mass $6/(\rho d)$. The constant is $c=1+0.4335/0.0039\approx110$, which means that the first layer is held about $RT\ln c\approx3\unit{kJ/mol}$ more strongly than the liquid.

## Common mistakes and limits

- **Taking a good fit as proof of the mechanism.** Isotherms of different origin can have similar shapes over a short range of pressure.
- **Using BET at any pressure.** At low $x$ the unequal sites show up; at high $x$ vapour condenses in the pores between grains.
- **Trusting the area of a solid with very narrow pores.** Pores a molecule or two wide are filled, not coated, and the "area" calculated for some activated carbons is too large.
- **Measuring chemically active sites by BET.** Physisorbed nitrogen covers everything. To count the metal atoms of a catalyst one uses a gas that is chemisorbed on the metal.
- **Confusing coverage with rate.** $K$ says how much is adsorbed at equilibrium, not how fast equilibrium is reached.

## Connections

The page combines the [rate laws](../chemical-kinetics/rate-laws-and-reaction-order.md) of two opposed steps with the [forces between molecules](../../general-chemistry/chemical-bonding/intermolecular-forces.md). The coverage found here is what enters the rate laws of *heterogeneous catalysis*, where competition and dissociation both appear. *Zeolites and porous materials* have surfaces that lie almost entirely inside narrow pores, and *chromatography* separates substances by their different tendency to be adsorbed.
