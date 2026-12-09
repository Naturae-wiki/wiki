---
id: thermodynamics/thermodynamic-potentials/maxwell-relations
title: "Maxwell relations"
summary: "The four Maxwell relations from the equality of mixed second derivatives."
prerequisites: [thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermodynamics, potentials, partial-derivatives]
aliases: [relazioni di Maxwell]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Maxwell relations** are identities between partial derivatives of state variables. They follow from the fact that mixed second derivatives of a thermodynamic potential do not depend on the order of differentiation.

## The four relations

From the differentials of the four potentials,

| Potential | Differential | Maxwell relation |
|---|---|---|
| $U(S, V)$ | $\dd U = T\,\dd S - p\,\dd V$ | $\left(\dfrac{\partial T}{\partial V}\right)_S = -\left(\dfrac{\partial p}{\partial S}\right)_V$ |
| $H(S, p)$ | $\dd H = T\,\dd S + V\,\dd p$ | $\left(\dfrac{\partial T}{\partial p}\right)_S = \left(\dfrac{\partial V}{\partial S}\right)_p$ |
| $F(T, V)$ | $\dd F = -S\,\dd T - p\,\dd V$ | $\left(\dfrac{\partial S}{\partial V}\right)_T = \left(\dfrac{\partial p}{\partial T}\right)_V$ |
| $G(T, p)$ | $\dd G = -S\,\dd T + V\,\dd p$ | $\left(\dfrac{\partial S}{\partial p}\right)_T = -\left(\dfrac{\partial V}{\partial T}\right)_p$ |

**Derivation of the third.** $S = -\partial F/\partial T$ and $p = -\partial F/\partial V$; then $\partial S/\partial V = -\partial^2F/\partial V\partial T = -\partial^2F/\partial T\partial V = \partial p/\partial T$.

## Why they are useful

Entropy cannot be measured directly, but $p$, $V$ and $T$ can. The relations of $F$ and $G$ express how entropy changes with volume or pressure in terms of the equation of state:

$$
\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial p}{\partial T}\right)_V, \qquad \left(\frac{\partial S}{\partial p}\right)_T = -V\beta
$$

with $\beta$ the expansion coefficient. They lead to the [energy equation](energy-equation.md), the general formula for $C_p - C_V$ ([response functions](response-functions.md)), and the [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md).

**Example.** For an ideal gas, $(\partial p/\partial T)_V = nR/V$, so $(\partial S/\partial V)_T = nR/V$ and $\Delta S = nR\ln(V_2/V_1)$ at constant $T$, as found directly in [entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md).

**Example: rubber band.** For a band under tension $f$, $\dd G = -S\,\dd T - L\,\dd f$ gives $(\partial S/\partial f)_T = (\partial L/\partial T)_f$. Stretched rubber contracts when heated ($\partial L/\partial T < 0$), so stretching it lowers its entropy, consistent with polymer chains becoming more aligned.

## Mnemonic

The variables appear in conjugate pairs $(T, S)$ and $(p, V)$. In each relation, the two sides share the "cross" variables, and the sign is easy to get wrong; the safest method is to write down the differential of the relevant potential and differentiate it twice.
