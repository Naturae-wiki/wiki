---
id: physical-chemistry/mixtures-and-interfaces/liquid-vapour-diagrams-and-distillation
title: "Liquid-vapour diagrams and distillation"
summary: "Pressure- and temperature-composition diagrams of binary mixtures, the lever rule, fractional distillation and azeotropes."
prerequisites: [thermodynamics/open-and-chemical-systems/solutions, thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule]
tags: [phase-diagrams, distillation, azeotropes, lever-rule, binary-mixtures]
aliases: [diagrammi liquido-vapore, distillazione frazionata, regola della leva, azeotropi]
references:
  - title: "Azeotrope"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Azeotrope"
    license: "CC-BY-SA-4.0"
    note: "Composition and boiling points of the ethanol-water and HCl-water azeotropes, sign of the deviations, shift with pressure, ways to go past an azeotrope."
  - title: "Chemistry 2e, Colligative Properties"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68783/index.cnxml"
    license: "CC-BY-4.0"
    note: "Vapour enriched in the more volatile component, principle of laboratory and industrial distillation, boiling point of benzene."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Heat a mixture of two liquids and it does not boil like either of them. The vapour that comes off has a composition different from the liquid, the liquid left behind changes as it boils, and the temperature climbs while this goes on. All of this can be read from one drawing, in which each point is a temperature (or a pressure) and a composition.

The picture to keep in mind is a map with two borders. Below one border everything is liquid, above the other everything is vapour. Between them lies a strip where a single homogeneous mixture cannot exist at equilibrium: the system splits into a liquid on one border and a vapour on the other. Distillation is a walk across that strip, repeated many times.

## What the diagram shows

Take two components, A and B, with A the more volatile. Let $x$ be the mole fraction of A in the liquid, $y$ its mole fraction in the vapour, and $z$ the overall mole fraction, counting both phases together. All three are pure numbers between 0 and 1.

The [Gibbs phase rule](../../thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule.md) with $C=2$ gives $F=4-P$ degrees of freedom. One phase has three: temperature, pressure and composition. A flat drawing needs one of them fixed.

- A **pressure-composition diagram** is drawn at constant $T$.
- A **temperature-composition diagram**, or boiling-point diagram, is drawn at constant $p$.

Once one variable is fixed, two coexisting phases have a single degree of freedom left. So at a chosen pressure and temperature both $x$ and $y$ are determined, whatever the overall composition. The points $(x,T)$ form the **bubble line**, where a heated liquid gives its first bubble. The points $(y,T)$ form the **dew line**, where a cooled vapour gives its first drop. A horizontal segment joining a liquid to the vapour in equilibrium with it is a **tie line**.

## The two lines for an ideal mixture

For an [ideal solution](../../thermodynamics/open-and-chemical-systems/solutions.md) under an ideal vapour, Raoult's law gives the partial pressures $p_\text{A}=x\,p_\text{A}^*$ and $p_\text{B}=(1-x)\,p_\text{B}^*$, where $p_\text{A}^*$ and $p_\text{B}^*$ are the vapour pressures of the pure liquids at the temperature considered. Their sum is the bubble line at constant temperature, a straight line:

$$
p = p_\text{B}^* + (p_\text{A}^*-p_\text{B}^*)\,x
$$

The vapour has $y=p_\text{A}/p$. Then $x=yp/p_\text{A}^*$ and $1-x=(1-y)p/p_\text{B}^*$. Adding these two equations gives $1=p\,[\,y/p_\text{A}^*+(1-y)/p_\text{B}^*]$, so the dew line is

$$
p=\frac{p_\text{A}^*\,p_\text{B}^*}{p_\text{A}^*+(p_\text{B}^*-p_\text{A}^*)\,y}
$$

This is a curve that lies below the straight one and meets it at the two pure components.

At constant pressure one instead solves the first equation for $x$ at each temperature between the two boiling points:

$$
x=\frac{p-p_\text{B}^*(T)}{p_\text{A}^*(T)-p_\text{B}^*(T)},\qquad y=\frac{x\,p_\text{A}^*(T)}{p}
$$

Neither line is straight now, because vapour pressures grow steeply with temperature. The diagram is also turned over with respect to the first one: the liquid is stable at high pressure but at low temperature.

Dividing $p_\text{A}/p=y$ by $p_\text{B}/p=1-y$ shows how strongly one evaporation enriches the vapour:

$$
\frac{y}{1-y}=\alpha\,\frac{x}{1-x},\qquad \alpha=\frac{p_\text{A}^*}{p_\text{B}^*}
$$

The number $\alpha$ is the **relative volatility**. If $\alpha=1$ the vapour and liquid have the same composition and distillation does nothing.

**Example.** Benzene boils at $80.1\unit{^\circ C}$ and toluene at $110.6\unit{^\circ C}$, both at $1\unit{atm}=101.3\unit{kPa}$. At $95\unit{^\circ C}$ their vapour pressures are $156.9$ and $63.6\unit{kPa}$. So $x=(101.3-63.6)/(156.9-63.6)=0.404$ and $y=0.404\times156.9/101.3=0.626$. These are the points L and V in the figure.

![Boiling-point diagrams at 1 atmosphere, with solid bubble lines and dashed dew lines. Left: benzene and toluene, calculated from Raoult's law. The tie line joins liquid L and vapour V at 95 degrees Celsius for an overall mixture M; the staircase shows three ideal stages of distillation. Right: ethanol and water, calculated with a model of non-ideal solutions; the two lines touch at the azeotrope.](../../../figures/physical-chemistry/mixtures-and-interfaces/boiling-diagrams-ideal-and-azeotropic.svg)

## The lever rule

A tie line gives the composition of each phase; its two parts give the amounts. Let $n_\text{L}$ and $n_\text{V}$ be the amounts of liquid and vapour, in moles. The balance of component A is

$$
z\,(n_\text{L}+n_\text{V})=x\,n_\text{L}+y\,n_\text{V}
$$

and collecting terms,

$$
n_\text{L}\,(z-x)=n_\text{V}\,(y-z)
$$

This is the **lever rule**: the two phases balance like weights on a beam with its pivot at $z$, and the phase whose end is closer to the pivot is the more abundant one. The fraction of vapour is $n_\text{V}/(n_\text{L}+n_\text{V})=(z-x)/(y-x)$.

For an equimolar mixture of benzene and toluene at $95\unit{^\circ C}$ (point M), the fraction of vapour is $(0.500-0.404)/(0.626-0.404)=0.43$. As a limiting check, when $z=x$ the fraction is zero: the first bubble. The derivation used only conservation of matter, so the rule holds for any two phases, ideal or not. With mole fractions it gives amounts; with mass fractions it gives masses.

## Boiling a mixture and distilling it

Heat the equimolar mixture at $1\unit{atm}$ in a closed container that can expand. The first bubble appears at $92.1\unit{^\circ C}$ and contains $71\%$ benzene. As the temperature rises the liquid moves up the bubble line and the vapour up the dew line. The last drop disappears at $98.8\unit{^\circ C}$; it contains only $29\%$ benzene. A mixture thus boils over a range of temperature, here $6.7\unit{K}$ wide, and not at a point.

If the vapour is instead led away and condensed, the liquid left behind becomes poorer in A and its boiling point drifts upward. This is **simple distillation**. It works well when the boiling points are far apart, as for a salt solution, but for benzene and toluene one evaporation brings the benzene only from $50$ to $71\%$.

**Fractional distillation** repeats the operation. Condense that first vapour and boil it again: the new liquid, with $x=0.714$, boils at $86.4\unit{^\circ C}$ and gives a vapour with $y=0.864$. The next step gives $0.942$, and the following ones $0.977$, $0.991$ and $0.997$. On the diagram this is a staircase between the two lines.

In a column the steps take place without separate vessels. Vapour rises, and part of the condensed product, the **reflux**, runs down against it over plates or packing. Where they meet, vapour condenses a little of the less volatile component and the heat released evaporates a little of the more volatile one. The bottom is hot and rich in B, the top cool and rich in A. A length of column that does the work of one step is called a **theoretical plate**.

The number of steps can be estimated. Each multiplies the ratio $x/(1-x)$ by $\alpha$, so $N$ steps multiply it by about $\alpha^N$, if $\alpha$ is nearly constant. To go from $0.50$ to $0.99$ the ratio must grow from $1$ to $99$. With $\alpha\approx2.5$, $N=\ln99/\ln2.5=5.0$, in agreement with the sequence above. This is the smallest number possible, reached when all the condensate is returned as reflux; a column that delivers product needs more.

## Azeotropes

In real mixtures the partial pressures are $p_i=\gamma_ix_ip_i^*$, with activity coefficients $\gamma_i$, and the relative volatility becomes $\gamma_\text{A}p_\text{A}^*/(\gamma_\text{B}p_\text{B}^*)$, which varies with composition. It may pass through 1. There $x=y$, and the mixture boils without changing composition: it is an **azeotrope**.

An azeotrope always sits at a maximum or a minimum of the lines. To see it, apply the [Gibbs-Duhem relation](../../thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem.md) to the liquid at constant temperature, neglecting the small effect of pressure on it: $x\,\dd\mu_\text{A}+(1-x)\,\dd\mu_\text{B}=0$. In equilibrium with an ideal vapour, $\dd\mu_i=RT\,\dd\ln p_i$, with $p_\text{A}=yp$ and $p_\text{B}=(1-y)p$. Substituting,

$$
\dd\ln p+\frac{x}{y}\,\dd y-\frac{1-x}{1-y}\,\dd y=0
\quad\Rightarrow\quad
\frac{\dd\ln p}{\dd y}=\frac{y-x}{y\,(1-y)}
$$

The slope vanishes exactly where $y=x$. The equation also says that the vapour is richer than the liquid in the component whose addition raises the pressure.

- **Positive deviations** ($\gamma_i>1$, unlike molecules attract each other less strongly) can give a maximum of vapour pressure, hence a *minimum* of boiling point. Ethanol and water form an azeotrope with $95.6\%$ ethanol by mass, a mole fraction of $0.895$. It boils at $78.2\unit{^\circ C}$, slightly below pure ethanol at $78.4\unit{^\circ C}$.
- **Negative deviations** ($\gamma_i<1$) can give a *maximum* of boiling point. Hydrogen chloride and water do so at about $20\%$ of $\mathrm{HCl}$ by mass, near $110\unit{^\circ C}$, above both pure components.

A column fed with dilute ethanol can approach the azeotrope at its top but cannot pass it, however many plates it has. An azeotrope is still a mixture, not a compound: its composition changes with pressure. This suggests one way round it where the shift is large enough, distilling at two pressures (for ethanol and water it is too small to be practical); others are a third component that alters the volatilities, or a different method, such as a membrane or a solid that takes up the water.

## Common mistakes and limits

- **Reading both phases on one line.** At a given temperature the liquid is on the bubble line and the vapour on the dew line. The point M between them is not a phase.
- **Confusing the tie line with the path.** On heating a closed system, the overall composition stays on a vertical line, while the compositions of the phases move along the curves.
- **Expecting a constant boiling point.** Pure liquids and azeotropes have one at fixed pressure; other mixtures do not.
- **Thinking that every non-ideal mixture has an azeotrope.** With boiling points far apart, even clear deviations may not bring the relative volatility to 1.
- **Forgetting the assumptions.** The formulas assume an ideal vapour, which fails at high pressure, and a single liquid phase. Liquids that separate into two layers need a more complex diagram.

## Connections

This page draws the consequences of [Raoult's law](../../thermodynamics/open-and-chemical-systems/solutions.md) and of the phase rule. The same reading of tie lines and the same lever rule are used in *solid-liquid phase diagrams*, where the liquid faces one or two solids. *Regular solutions* gives a simple model for the activity coefficients that produce azeotropes and layers. The idea of a theoretical plate returns in *chromatography*.
