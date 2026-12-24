---
id: analysis/variational-and-asymptotic-methods/mathematical-boundary-layers
title: "Mathematical boundary layers"
summary: "Thin regions where a solution changes rapidly, matched to the outer solution."
prerequisites: [analysis/variational-and-asymptotic-methods/singular-perturbation-theory]
tags: [boundary-layers, matched-asymptotics, singular-perturbation]
aliases: [strati limite]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Air flowing past a wing behaves almost as if it had no viscosity, yet the air touching the metal does not move at all. Between the two lies a film about a millimetre thick in which the speed climbs from zero to its full value. Mathematics meets the same situation whenever a small number $\varepsilon$ multiplies the highest derivative of a differential equation: the solution is smooth almost everywhere, except in a **boundary layer**, a region whose width shrinks to zero with $\varepsilon$ and in which the solution changes by a finite amount. The strategy is to solve two easy problems, one outside the layer and one inside under a magnifying glass, and then to join them. The joining is called **matched asymptotic expansions**, one of the main tools of [singular perturbation theory](singular-perturbation-theory.md).

## Why a layer must appear

Consider on $0<x<1$ the equation

$$
\varepsilon y''+a(x)\,y'+b(x)\,y=0,\qquad y(0)=\alpha,\quad y(1)=\beta,
$$

with $x$ and $\varepsilon$ dimensionless, $0<\varepsilon\ll1$, and $a$, $b$ smooth functions. Setting $\varepsilon=0$ leaves $a\,y'+b\,y=0$, a [first-order equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md) with one free constant. It cannot in general satisfy two conditions. The true solution satisfies both, so somewhere the neglected term $\varepsilon y''$ must matter. As $\varepsilon$ is small, $y''$ must be large there: the solution bends sharply.

## How thick is it, and on which side?

Magnify the neighbourhood of $x=0$ with $x=\delta X$, where $\delta$ is the unknown width and $X$ is of order one. Each derivative brings a factor $1/\delta$:

$$
\frac{\varepsilon}{\delta^2}\frac{\dd^2y}{\dd X^2}+\frac{a(0)}{\delta}\frac{\dd y}{\dd X}+b(0)\,y\approx0 .
$$

For the first term to be balanced by the second, $\varepsilon/\delta^2\sim1/\delta$, so $\delta=\varepsilon$. The third term is then smaller than the others by a factor $\varepsilon$ and drops out at leading order, leaving

$$
Y''+a(0)\,Y'=0,\qquad Y=A+B\,e^{-a(0)X}.
$$

This settles the position. The layer must fade as one leaves the wall, $X\to\infty$, which needs $a(0)>0$. At the other end the distance from the wall is $1-x=\varepsilon X$; the first derivative changes sign, the exponential becomes $e^{+a(1)X}$, and it fades only if $a(1)<0$. So if $a$ keeps one sign, **the layer sits at the left end for $a>0$ and at the right end for $a<0$**.

If $a=0$ the balance is different. In $\varepsilon y''-y=0$ the first term must match the last, so $\varepsilon/\delta^2\sim1$ and $\delta=\sqrt\varepsilon$, with solutions $e^{\pm x/\sqrt\varepsilon}$. Such layers are thicker, and there can be one at each end.

## Worked example, step by step

Solve

$$
\varepsilon y''+(1+x)\,y'+y=0,\qquad y(0)=1,\quad y(1)=1 .
$$

Here $a=1+x>0$, so the layer is at $x=0$.

**1. Outer solution.** Drop $\varepsilon y''$. Since $(1+x)y'+y=\big[(1+x)y\big]'$, the reduced equation says that $(1+x)\,y$ is constant. There is no layer at $x=1$, so the outer solution must satisfy the condition there:

$$
y_\text{out}(x)=\frac2{1+x}.
$$

At $x=0$ it equals $2$, not the required $1$. The layer has to bridge the gap.

**2. Inner solution.** With $X=x/\varepsilon$ and $a(0)=1$, $Y=A+Be^{-X}$. The condition at the wall, $Y(0)=1$, gives $B=1-A$.

**3. Matching.** There is an overlap region where $x$ is small but $X=x/\varepsilon$ is large, for example $x\sim\sqrt\varepsilon$. There both descriptions hold, so they must agree. The outer solution tends to $2$ and the inner one to $A$:

$$
\lim_{X\to\infty}Y(X)=\lim_{x\to0}y_\text{out}(x)\quad\Rightarrow\quad A=2,\qquad Y=2-e^{-X}.
$$

**4. Composite.** Add the two pieces and subtract the part they share, here $2$, which would otherwise be counted twice. The left panel of the figure shows all the pieces:

$$
y_\text{c}(x)=y_\text{out}+Y-2=\frac2{1+x}-e^{-x/\varepsilon}.
$$

![Left: the pieces for ε = 0.05. The outer solution (dashed) misses the condition at x = 0, the inner one (dotted) levels off at 2, and the composite (circles) follows the exact solution (solid) everywhere to within about 0.06. The shaded band is three ε wide. Right: exact solutions for three values of ε. As ε shrinks the curve hugs the outer solution up to a thinner and thinner layer.](../../../figures/analysis/variational-and-asymptotic-methods/boundary-layer-matching.svg)

## Checking the numbers

This equation can be integrated once, $\varepsilon y'+(1+x)y=\text{const}$, and the remaining first-order equation solved by numerical quadrature. For $\varepsilon=0.05$:

| $x$ | exact | outer | inner | composite |
|---|---|---|---|---|
| 0 | 1.000 | 2.000 | 1.000 | 1.000 |
| 0.05 | 1.589 | 1.905 | 1.632 | 1.537 |
| 0.1 | 1.747 | 1.818 | 1.865 | 1.683 |
| 0.2 | 1.696 | 1.667 | 1.982 | 1.648 |
| 0.5 | 1.348 | 1.333 | 2.000 | 1.333 |

The inner solution is good only near the wall, the outer one only away from it, and the composite is acceptable everywhere. Its largest error is $0.108$, $0.064$ and $0.015$ for $\varepsilon=0.1$, $0.05$ and $0.01$, shrinking roughly in proportion to $\varepsilon$, as a leading-order result should; the right panel of the figure shows the layer narrowing at the same time. The boundary conditions are met too: exactly at $x=0$, and up to $e^{-1/\varepsilon}=2\times10^{-9}$ at $x=1$.

A case with a closed form confirms the method. For $\varepsilon y''+y'=1$ with $y(0)=0$, $y(1)=2$, the outer solution is $x+1$, the inner one $1-e^{-X}$ and the composite $x+1-e^{-x/\varepsilon}$. The exact solution is $x+(1-e^{-x/\varepsilon})/(1-e^{-1/\varepsilon})$, which differs only by terms of order $e^{-1/\varepsilon}$.

## Layers with units: flow against diffusion

A solute is carried along a channel of length $L=1.0\unit{cm}$ at speed $u=1.0\times10^{-5}\unit{m/s}$ and diffuses with coefficient $D=1.0\times10^{-9}\unit{m^2/s}$, a typical value for a small ion in water. The inlet is held at concentration $c_0$ and the outlet at zero. In a steady state $D\,c''=u\,c'$, with derivatives in $\mathrm{m^{-1}}$. Measuring length in units of $L$,

$$
\varepsilon c''-c'=0,\qquad \varepsilon=\frac{D}{uL}=0.010 .
$$

The units cancel: $\mathrm{m^2/s}$ over $\mathrm{(m/s)\,m}$. Now $a=-1$, so the layer is at the outlet, and $c\approx c_0\big(1-e^{-(1-x)/\varepsilon}\big)$. The concentration stays at $c_0$ almost to the end and falls to zero within a few times $\varepsilon L=D/u=0.10\unit{mm}$. The solute is carried downstream faster than it can diffuse back, so the region further upstream hardly feels the outlet.

In a viscous flow the layer runs along the wall instead. A fluid of kinematic viscosity $\nu$ passes a plate of length $L$ at speed $U$. Inertia, of size $U^2/L$, balances friction across the layer, of size $\nu U/\delta^2$, which gives

$$
\delta\sim\sqrt{\frac{\nu L}{U}},\qquad \frac\delta L\sim\mathrm{Re}^{-1/2},\qquad \mathrm{Re}=\frac{UL}\nu .
$$

For air, $\nu=1.5\times10^{-5}\unit{m^2/s}$, with $U=5.0\unit{m/s}$ and $L=1.0\unit{m}$, $\mathrm{Re}=3.3\times10^5$ and $\delta\sim1.7\unit{mm}$. This is a scale, not an edge: the speed reaches $99\,\%$ of $U$ at several times this distance. Ludwig Prandtl introduced this idea in 1904.

## Common mistakes and limits

- **Putting the layer at the wrong end.** The inner solution then grows exponentially away from the wall and cannot be matched. Check the sign of $a$ first.
- **Forgetting to subtract the common part.** Without it the composite of the example would tend to $4$ instead of $2$ in the overlap.
- **Assuming the width is always $\varepsilon$.** It follows from the balance: $\varepsilon$, $\sqrt\varepsilon$ and other powers all occur.
- **Assuming that layers lie on boundaries.** If $a(x)$ vanishes inside the interval, or the equation is nonlinear, a sharp layer can sit in the middle. A weakly viscous shock wave is one; its limit of zero width appears in the [method of characteristics](../../differential-equations/partial-differential-equations/method-of-characteristics.md).
- **A coarse numerical grid.** A uniform grid with spacing larger than $\varepsilon$ misses the layer, and standard schemes can then produce false oscillations.

## Connections

The method rests on [singular perturbation theory](singular-perturbation-theory.md) and its dominant balance. Near a charged surface in a plasma or a salt solution the potential falls within a layer whose width is the [Debye length](../../plasma-physics/basic-concepts/debye-length.md), an example of the $\sqrt\varepsilon$ type. In the [WKB approximation](wkb-approximation.md) the neighbourhood of a turning point is an inner region, solved by an [Airy function](../../differential-equations/special-functions/airy-functions.md) and matched on both sides.
