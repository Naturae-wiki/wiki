---
id: thermodynamics/irreversible-thermodynamics/fluxes-and-forces
title: "Thermodynamic fluxes and forces"
summary: "Entropy production as a sum of fluxes times forces, and linear phenomenological laws."
prerequisites: [thermodynamics/irreversible-thermodynamics/entropy-production]
tags: [thermodynamics, non-equilibrium, transport]
aliases: [flussi e forze termodinamiche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Heat flows down a temperature gradient, dissolved sugar spreads down a concentration gradient, and charge moves along an electric field. The laws of Fourier, Fick and Ohm describe different phenomena, yet they look alike: something flows, in proportion to something that pushes. Irreversible thermodynamics explains the likeness and corrects it. It names the flows **fluxes** and the pushes **forces**, tells us which push belongs to which flow, and adds what the separate laws miss: a push can also drive flows *other than its own*. The picture is a set of water wheels joined by gears. Turn one, and the others may turn too.

## The bilinear form

The local balance of entropy, derived in [entropy production](entropy-production.md), gives the entropy created per unit volume and time as a sum of products:

$$
\sigma = \sum_kJ_kX_k \ge 0 .
$$

Here $\sigma$ is in $\mathrm{W/(m^3\,K)}$. The **fluxes** $J_k$ are the rates of the irreversible processes, such as heat, particle or charge flux, or the rate of a reaction. The **thermodynamic forces** $X_k$ are what drives them: gradients of $1/T$ and of $-\mu/T$, a field $\vec E/T$, an affinity $\mathcal A/T$. For vectors the product is a scalar product.

A force is thus not a push in newtons. It is *whatever multiplies the flux* in $\sigma$, and its units follow: with $\vec q$ in $\mathrm{W/m^2}$, the force $\nabla(1/T)$ is in $\mathrm{K^{-1}\,m^{-1}}$, and the product is in $\mathrm{W/(m^3\,K)}$. A flux and its partner are called **conjugate**. In equilibrium all forces vanish, and with them all fluxes.

The choice is not unique. If the fluxes are recombined as $J' = AJ$, with $A$ an invertible matrix, and the forces as $X' = (A^{-1})^{T}X$, then $\sigma$ keeps its value and its form. One may use the energy flux or the heat flux, as long as the force is changed to match.

## Linear laws

Suppose that the fluxes at a point depend on the forces at that point. Near equilibrium the forces are small, so expand in a Taylor series. The constant term is zero, because without forces nothing flows. Keep the first-order terms:

$$
J_k = \sum_lL_{kl}X_l .
$$

The **phenomenological coefficients** $L_{kl}$ depend on the local state (temperature, composition) but not on the forces. The *diagonal* ones contain the familiar laws.

**Fourier.** With only a temperature gradient, $\vec q = L_{qq}\nabla(1/T) = -(L_{qq}/T^2)\nabla T$. So the thermal conductivity is $k = L_{qq}/T^2$.

**Ohm.** At uniform $T$, $\vec j = L_{ee}\vec E/T$. So the electrical conductivity is $L_{ee}/T$.

**Fick.** At uniform $T$, $\vec J = -(L_{nn}/T)\nabla\mu$. For a dilute solute of molar concentration $c$, $\mu = \mu_0 + RT\ln c$ per mole, so $\nabla\mu = RT\,\nabla c/c$ and

$$
\vec J = -\frac{RL_{nn}}{c}\,\nabla c = -D\,\nabla c, \qquad D = \frac{RL_{nn}}{c} .
$$

**Numbers for copper.** At $300\unit{K}$, $k = 400\unit{W/(m\,K)}$ gives $L_{qq} = kT^2 = 3.6\times10^7\unit{W\,K/m}$. A gradient of $2500\unit{K/m}$ is a force of magnitude $2500/300^2 = 0.0278\unit{K^{-1}\,m^{-1}}$. Their product, $1.0\times10^6\unit{W/m^2}$, is the flux that Fourier's law gives directly, $400\times2500$.

## Coupled effects

The *off-diagonal* coefficients describe cross effects, which come in pairs.

| Force | Direct flux | Cross flux |
|---|---|---|
| temperature gradient | heat | charge (Seebeck effect), matter (Soret effect) |
| electric field | charge | heat (Peltier effect) |
| concentration gradient | matter | heat (Dufour effect) |

**Worked example: a solution heated from one side.** In a dilute solution with a temperature gradient the solute flux is usually written as

$$
\vec J = -D\,(\nabla c + c\,S_T\,\nabla T),
$$

where $S_T$, in $\mathrm{K^{-1}}$, is the *Soret coefficient*, positive if the solute drifts to the cold side. In a closed vessel the solute piles up until $\vec J = 0$, that is

$$
\frac{\nabla c}{c} = -S_T\nabla T \quad\Rightarrow\quad \ln\frac{c_\text{cold}}{c_\text{hot}} = S_T\,(T_h - T_c) .
$$

With $S_T = 1\times10^{-3}\unit{K^{-1}}$, a typical size for a dilute salt in water, and a difference of $10\unit{K}$, the logarithm is $0.010$: the cold side ends up about $1\,\%$ more concentrated. The effect is small, but it is a gradient of concentration made by heat alone.

## What the coefficients must obey

**The second law.** Take two scalar processes. Then

$$
\sigma = L_{11}X_1^2 + (L_{12} + L_{21})X_1X_2 + L_{22}X_2^2
$$

must be non-negative for *all* values of the forces. Setting $X_2 = 0$ shows that $L_{11} \ge 0$, and likewise $L_{22} \ge 0$: conductivities cannot be negative. For $L_{11} > 0$, complete the square:

$$
\sigma = L_{11}\left(X_1 + \frac{L_{12} + L_{21}}{2L_{11}}X_2\right)^2 + \left(L_{22} - \frac{(L_{12} + L_{21})^2}{4L_{11}}\right)X_2^2 .
$$

The bracket multiplying $X_2^2$ must not be negative, or we could choose $X_1$ to cancel the square and get $\sigma < 0$. Hence

$$
(L_{12} + L_{21})^2 \le 4L_{11}L_{22} .
$$

The cross effects may have either sign, but the direct ones limit their size. In general the symmetric part of the matrix must be a positive semi-definite [quadratic form](../../algebra/linear-algebra/quadratic-forms.md). The right-hand graph below shows what goes wrong otherwise.

![Left: net rate of a chemical reaction, in units of its forward rate, against its affinity divided by RT. The linear law (dashed) is the tangent at equilibrium and soon departs from the actual rate (solid). Right: entropy production for two unit forces mixed at an angle θ, with direct coefficients equal to 1 and both cross coefficients equal to r. For r = 1.3 some mixtures would destroy entropy.](../../../figures/thermodynamics/irreversible-thermodynamics/linear-law-and-positivity.svg)

**Microscopic reversibility.** Without magnetic fields or rotation, and for the usual fluxes, the matrix is symmetric, $L_{kl} = L_{lk}$. This is the content of the [Onsager reciprocal relations](onsager-relations.md).

**Spatial symmetry** (*Curie's principle*). In an isotropic medium a scalar force cannot drive a vector flux: the flux would have to point somewhere, and no direction is preferred. So a uniform chemical reaction does not by itself push heat to the left or right. In a biological membrane, whose two faces differ, it can drive a flow across, which is how cells pump ions.

## How far the linear regime reaches

For heat and charge in ordinary matter the linear laws are superb. The change of $T$ over a mean free path is tiny, the condition of [local equilibrium](local-equilibrium.md). Chemical reactions are different. For an elementary reaction in an ideal mixture, the ratio of backward to forward rate is $e^{-\mathcal A/RT}$, with $\mathcal A$ the affinity in $\mathrm{J/mol}$. The net rate is

$$
w = w_f\left(1 - e^{-\mathcal A/RT}\right) \approx w_f\,\frac{\mathcal A}{RT} \quad\text{for } \mathcal A \ll RT ,
$$

where $w_f$ is the forward rate. At $300\unit{K}$, $RT = 2.5\unit{kJ/mol}$. At $\mathcal A = 0.1\,RT$ the linear law is $5\,\%$ too high; at $\mathcal A = RT$, $58\,\%$ too high, as the left-hand graph shows. Most reactions in a laboratory start with affinities of tens of $\mathrm{kJ/mol}$ or more, far outside the linear regime.

## Common mistakes

- **Taking $\nabla T$ as the conjugate force of heat.** It is $\nabla(1/T)$. The coefficients relating $\vec q$ to $\nabla T$ and $\vec j$ to $\vec E$ do not form a symmetric matrix.
- **"Linear means that $k$ is constant."** Linear in the *forces*. The coefficients may still vary with temperature, so the resulting field equations can be nonlinear.
- **"Each term $J_kX_k$ is positive."** Only the sum is. A coupled flux may run against its own force, as when the Soret effect pushes solute towards higher concentration, paid for by the flow of heat.

## Connections

The page builds on [entropy production](entropy-production.md) and generalizes Fourier's law from [thermal conduction](../temperature-and-heat/thermal-conduction.md). The symmetry of the coefficients is proved in [Onsager relations](onsager-relations.md). The richest example of coupling, heat with charge, is worked out in [thermoelectric effects](thermoelectric-effects.md).
