---
id: thermodynamics/thermodynamic-phase-transitions/maxwell-construction
title: "Maxwell construction"
summary: "The equal-area rule that replaces the unstable part of van der Waals isotherms."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation, thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermodynamics, phase-transitions, van-der-waals]
aliases: [costruzione di Maxwell, regola delle aree di Maxwell]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The van der Waals equation makes a strange prediction. Below the critical temperature its isotherms have a wiggle, where the pressure *rises* as the fluid expands. No real fluid does that: it keeps a constant pressure while it condenses. In 1875 James Clerk Maxwell showed how to repair the model from within. Replace the wiggle by a horizontal line, placed so that it cuts off **equal areas** above and below. The picture to keep in mind is levelling a bumpy road: the bump and the hollow must have the same size, so that one fills the other. This page shows why the areas must be equal, works out a case with numbers and explains what the discarded parts of the curve mean.

## The problem

Let $v$ be the molar volume, in $\mathrm{m^3/mol}$, and $p(v)$ the pressure along an isotherm of the [van der Waals equation](van-der-waals-equation.md), in pascals. For $T < T_c$ the curve has a minimum and a maximum. Between them $(\partial p/\partial v)_T > 0$, which violates the [stability conditions](../thermodynamic-potentials/stability-conditions.md). A horizontal line at a pressure in the right range meets the curve three times: at a small volume $v_l$ (liquid), at a large one $v_g$ (vapour), and at an unstable state in between. Many such lines can be drawn. The construction picks the one whose ends can coexist, and its height is the **vapour pressure** $p_\text{v}$ at that temperature.

![Maxwell construction: the coexistence pressure is the horizontal line that cuts the van der Waals loop into two equal areas.](../../../figures/thermodynamics/thermodynamic-phase-transitions/maxwell-construction.svg)

## The equal-area rule

Liquid and vapour coexist when temperature, pressure and [chemical potential](conditions-for-phase-equilibrium.md) are equal. The first two are guaranteed by using one isotherm and one horizontal line. The third is the new information: $\mu_l = \mu_g$. For a pure substance $\mu$ is the molar [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md), with $\dd\mu = -s\,\dd T + v\,\dd p$, where $s$ is the molar entropy. Along an isotherm $\dd T = 0$, so

$$
\mu_g - \mu_l = \int_l^g v\,\dd p = 0 ,
$$

with the integral taken along the model curve. Since $\dd(pv) = p\,\dd v + v\,\dd p$, and the pressure is $p_\text{v}$ at both ends,

$$
\int_l^g v\,\dd p = p_\text{v}(v_g - v_l) - \int_{v_l}^{v_g}p(v)\,\dd v .
$$

Setting this to zero gives the **Maxwell rule**

$$
\int_{v_l}^{v_g}p(v)\,\dd v = p_\text{v}\,(v_g - v_l) , \qquad\text{or}\qquad \int_{v_l}^{v_g}\left[p(v) - p_\text{v}\right]\dd v = 0 .
$$

The area under the curve equals the area under the line. The part where the curve runs below the line and the part where it runs above therefore cancel. Both sides are in $\mathrm{Pa\cdot m^3/mol} = \mathrm{J/mol}$.

**Is it legitimate to integrate through unstable states?** The van der Waals free energy is one smooth function of $v$ and $T$. The difference between its values at $v_l$ and $v_g$ does not depend on the path, so the same answer follows from a path that goes around the critical point through stable states. Going through the loop is a shortcut in calculation, not a process that the fluid performs.

## Worked example: the isotherm at 0.9 of the critical temperature

In the reduced variables of the [law of corresponding states](law-of-corresponding-states.md), $p_r = p/p_c$, $v_r = v/v_c$, $T_r = T/T_c$, the pressure is

$$
p_r = \frac{8T_r}{3v_r - 1} - \frac{3}{v_r^2} ,
$$

and its integral, by elementary antiderivatives, gives the condition

$$
\frac{8T_r}{3}\ln\frac{3v_g - 1}{3v_l - 1} + \frac3{v_g} - \frac3{v_l} = p_\text{v}\,(v_g - v_l) ,
$$

where all volumes and pressures are reduced. Together with $p_r(v_l) = p_r(v_g) = p_\text{v}$ there are three equations for three unknowns. Solving them numerically for $T_r = 0.9$ gives

$$
p_\text{v} = 0.6470, \qquad v_l = 0.6034, \qquad v_g = 2.3488 .
$$

*Check.* On the left, the logarithm is $\ln(6.0465/0.8102) = 2.0100$, which times $2.4$ is $4.824$; the other two terms add $1.277 - 4.972 = -3.695$, for a total of $1.129$. On the right, $0.6470\times1.7454 = 1.129$. The two shaded areas are $0.0618$ each.

*For carbon dioxide*, with $T_c = 304.1\unit{K}$ and $p_c = 7.38\unit{MPa}$, this isotherm is at $273.7\unit{K}$ and the predicted vapour pressure is $4.8\unit{MPa}$. The measured one is about $3.5\unit{MPa}$. The construction itself is exact thermodynamics; the discrepancy belongs to the van der Waals equation that is fed into it.

## The same rule seen from the free energy

![Van der Waals fluid at 0.9 of the critical temperature. Left: chemical potential along the isotherm against pressure. The thick vapour and liquid branches cross at the coexistence pressure, 0.647 of the critical one; dashed parts are metastable and the dotted part is unstable. Right: molar free energy f + pv against volume at three pressures, shifted to agree at the middle. At the coexistence pressure (solid) the two minima are level; at 0.70 (dashed) the liquid minimum is lower, at 0.60 (dotted) the vapour minimum.](../../../figures/thermodynamics/thermodynamic-phase-transitions/maxwell-gibbs-loop.svg)

**Crossing curves.** In the left panel $\mu$ is drawn against $p$ along the isotherm. The wiggle becomes a closed loop with two sharp tips. At each pressure the fluid chooses the lowest $\mu$. It follows the vapour branch up to the crossing, then the liquid branch. Its slope $\dd\mu/\dd p = v$ jumps there from $v_g$ to $v_l$: a first-order transition in the [Ehrenfest classification](ehrenfest-classification.md).

**Common tangent.** Let $f(v)$ be the molar [Helmholtz free energy](../thermodynamic-potentials/helmholtz-free-energy.md), with $p = -\dd f/\dd v$ and $\mu = f + pv$. Equal pressures mean that $f$ has the same slope $-p_\text{v}$ at $v_l$ and $v_g$. Equal chemical potentials mean $f(v_l) - f(v_g) = p_\text{v}(v_g - v_l)$. Together they say that one straight line touches $f$ at both points. Between them the line lies below the curve, so a mixture of the two phases has less free energy than the uniform fluid. In other words, the construction replaces $f$ by its *convex envelope*. This form of the rule carries over to other mean-field theories with a loop, such as those of mixtures that separate.

## Metastable and unstable states

- **Between $v_l$ and the minimum, and between the maximum and $v_g$**, the slope $\dd p/\dd v$ is still negative. Small disturbances die out, but a mixture of phases would have a lower free energy. These are **metastable** states: superheated liquid and supersaturated vapour. They can persist until a large enough bubble or droplet forms, and they are used in the bubble chamber and the cloud chamber to make the tracks of charged particles visible.
- **Between the minimum and the maximum** the slope is positive and small differences of density grow. The two extrema are the **spinodal** points. At $T_r = 0.9$ they lie at $v_r = 0.719$ and $1.529$.

Below $T_r = 27/32 \approx 0.84$ the minimum of the loop lies at *negative* pressure. This describes a liquid under tension, which has been observed.

## The coexistence dome

Repeating the construction at every temperature gives the vapour-pressure curve $p_\text{v}(T)$ and the two volumes, which trace the dome of the [phase diagram](phase-diagrams.md).

| $T_r$ | $p_\text{v}$ | $v_l$ | $v_g$ |
|---|---|---|---|
| $0.80$ | $0.383$ | $0.517$ | $4.172$ |
| $0.90$ | $0.647$ | $0.603$ | $2.349$ |
| $0.95$ | $0.812$ | $0.684$ | $1.727$ |
| $0.99$ | $0.960$ | $0.831$ | $1.243$ |

**Check (limit).** As $T_r \to 1$ both volumes tend to $1$. Expanding the equation around the critical point gives $v_g - v_l \approx 4\sqrt{1 - T_r}$, which is $0.400$ at $T_r = 0.99$; the table gives $0.412$.

**Check (Clausius–Clapeyron).** The slope of $p_\text{v}(T)$ must equal $\Delta s/\Delta v$. In reduced units $\Delta s = \frac83\ln\frac{3v_g - 1}{3v_l - 1}$, so at $T_r = 0.9$ it should be $\frac83\times2.0100/1.7454 = 3.071$. Differentiating the numerical solution gives $3.071$ as well.

Inside the dome, a sample of average molar volume $v$ has a fraction $x_l = (v_g - v)/(v_g - v_l)$ of its molecules in the liquid.

## Common mistakes

- **Placing the line midway between minimum and maximum.** At $T_r = 0.9$ that would give $0.572$ instead of $0.647$.
- **Drawing equal areas on a $p$–$\ln v$ plot.** The rule holds for areas in the $p$–$v$ plane.
- **Believing that the fluid follows the loop.** In equilibrium it follows the horizontal line.
- **Expecting the critical region to be right.** The law $v_g - v_l \propto (T_c - T)^{1/2}$ belongs to mean-field theories. In real fluids the exponent is about $0.33$.

## Connections

The page combines the [van der Waals equation](van-der-waals-equation.md) with the [conditions for phase equilibrium](conditions-for-phase-equilibrium.md). Its result, a vapour pressure as a function of temperature, is a model of the curve described by the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md).
