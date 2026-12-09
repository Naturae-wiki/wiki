---
id: thermodynamics/thermodynamic-phase-transitions/law-of-corresponding-states
title: "Law of corresponding states"
summary: "Reduced variables and the near-universal behaviour of real gases."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation]
tags: [thermodynamics, real-gases, critical-point]
aliases: [legge degli stati corrispondenti, principio degli stati corrispondenti]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Measured in units of their critical constants, different fluids behave almost identically. This is the **law of corresponding states**.

## Reduced variables

Define

$$
p_r = \frac{p}{p_c}, \qquad T_r = \frac{T}{T_c}, \qquad v_r = \frac{v}{v_c}
$$

For the [van der Waals equation](van-der-waals-equation.md), substituting $p_c$, $T_c$, $v_c$ eliminates $a$ and $b$ entirely:

$$
\left(p_r + \frac{3}{v_r^2}\right)(3v_r - 1) = 8T_r
$$

The same equation for every gas: in reduced variables the van der Waals model has no free parameters.

## Experimental status

Van der Waals' equation is only approximate, but the law of corresponding states holds well beyond it, especially for simple, nearly spherical molecules. Guggenheim (1945) showed that the reduced coexistence curves of Ne, Ar, Kr, Xe, N₂, O₂, CO and CH₄ fall on a single curve. The compressibility factor $Z(p_r, T_r)$ is nearly universal, and engineering charts of $Z$ versus $p_r$ at various $T_r$ are used to estimate the behaviour of gases for which detailed data are lacking.

## Why it works

If the intermolecular potential of different substances has the same shape, $u(r) = \varepsilon\,\phi(r/\sigma)$, with only a different energy scale $\varepsilon$ and size $\sigma$, then classical statistical mechanics shows that all thermodynamic properties, expressed in units of $\varepsilon$ and $\sigma$, are the same functions. Critical constants scale as $T_c \propto \varepsilon/k_\text{B}$ and $v_c \propto \sigma^3$, so reduced variables remove the differences.

## Deviations

- Polar molecules (water, ammonia), elongated molecules and hydrogen-bonded fluids deviate. Pitzer introduced a third parameter, the **acentric factor**, to correct for molecular shape.
- Light gases (helium, hydrogen) deviate because of quantum effects, which add another energy scale.
- Close to the critical point, real fluids follow universal laws with non-classical exponents, a stronger form of universality explained by renormalization-group theory.
