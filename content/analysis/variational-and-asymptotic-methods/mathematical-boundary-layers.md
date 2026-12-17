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

A boundary layer is a narrow region, whose width tends to zero with a small parameter $\varepsilon$, in which the solution of a differential equation varies rapidly. Outside it, the solution is smooth and given by a reduced equation. The two descriptions are joined by matching, the central technique of [singular perturbation theory](singular-perturbation-theory.md).

## Why layers appear

In $\varepsilon y''+y'=1$ the small parameter multiplies the highest derivative. Setting $\varepsilon=0$ gives the first-order equation $y'=1$, which can satisfy only one of the two boundary conditions. The solution adjusts to the other condition in a thin layer where $y''$ is large enough that $\varepsilon y''$ is no longer negligible. The layer may be at either end of the interval, depending on the sign of the coefficient of $y'$.

## Method on a worked example

Solve $\varepsilon y''+y'=1$ on $0<x<1$ with $y(0)=0$ and $y(1)=2$.

**Outer solution.** For $x=O(1)$, drop $\varepsilon y''$: $y'=1$, so $y_o=x+C$. Assume the layer is at $x=0$, so $y_o$ must satisfy the condition at $x=1$: $C=1$, giving $y_o=x+1$.

**Inner solution.** Rescale $X=x/\varepsilon$, so that $\dd/\dd x=\varepsilon^{-1}\dd/\dd X$ and the equation becomes $\ddot y+\dot y=\varepsilon$ with dots for $\dd/\dd X$. At leading order $y_i=A\,(1-e^{-X})$ using $y_i(0)=0$.

**Matching.** As $X\to\infty$ the inner solution tends to $A$, and as $x\to0$ the outer tends to $1$. Equating, $A=1$. The uniform approximation, valid everywhere, is the sum of the two minus their common value:

$$
y_u(x)=x+1-e^{-x/\varepsilon}.
$$

In this case the exact solution is $y=x+(1-e^{-x/\varepsilon})/(1-e^{-1/\varepsilon})$, which agrees with $y_u$ up to terms of order $e^{-1/\varepsilon}$. Numerical check at $\varepsilon=0.01$, $x=0.05$: $y_u=1.05-e^{-5}=1.0433$, and the outer solution alone gives $1.05$. At $x=0.01$, inside the layer, $y_u=1.01-e^{-1}=0.642$, whereas the outer solution gives $1.01$ and fails.

## Thickness and physical examples

The layer thickness is $\delta\sim\varepsilon$ (here $4.6\,\varepsilon$ contains $99\%$ of the jump). For other equations the thickness may scale as a different power, $\delta\sim\varepsilon^\alpha$; one introduces $X=x/\varepsilon^\alpha$ and chooses $\alpha$ so that the highest derivative balances another term in the inner equation. If the sign of the coefficient of $y'$ were reversed, the layer would sit at $x=1$.

In fluid mechanics the Prandtl boundary layer is the thin region next to a wall where viscosity matters; its thickness scales as $\delta/L\sim\mathrm{Re}^{-1/2}$ with $\mathrm{Re}$ the Reynolds number. Skin depth in conductors, the Debye layer in plasmas and electrolytes, and the shock structure in compressible flow are further examples. In quantum mechanics, the turning-point region of the [WKB approximation](wkb-approximation.md) plays the role of an inner region.
