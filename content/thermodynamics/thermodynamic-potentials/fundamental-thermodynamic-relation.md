---
id: thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation
title: "Fundamental thermodynamic relation"
summary: "dU = T dS - p dV, with U(S, V) as a fundamental relation."
prerequisites: [thermodynamics/second-law/entropy, thermodynamics/first-law/first-law-of-thermodynamics]
tags: [thermodynamics, entropy, state-functions]
aliases: [relazione fondamentale della termodinamica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Combining the first and second laws gives a relation among state functions only, valid for any change between neighbouring equilibrium states:

$$
\dd U = T\,\dd S - p\,\dd V
$$

## Derivation

For a reversible process of a simple fluid, $\delta Q = T\,\dd S$ ([entropy](../second-law/entropy.md)) and $\delta W = p\,\dd V$. The [first law](../first-law/first-law-of-thermodynamics.md) $\dd U = \delta Q - \delta W$ gives the relation. Since it involves only differentials of state functions, it holds between any two neighbouring equilibrium states, whether the actual process connecting them is reversible or not. For irreversible processes, however, $T\,\dd S \neq \delta Q$ and $p\,\dd V \neq \delta W$ separately.

## U as a fundamental relation

The relation says that $U$ is naturally a function of $S$ and $V$, with

$$
T = \left(\frac{\partial U}{\partial S}\right)_V, \qquad p = -\left(\frac{\partial U}{\partial V}\right)_S
$$

Knowing $U(S, V)$ for a substance gives **all** its equilibrium properties: temperature, pressure, equation of state and heat capacities follow by differentiation. It is a **fundamental relation**, more informative than an equation of state.

Equivalently, solving for $S$:

$$
\dd S = \frac{1}{T}\dd U + \frac{p}{T}\dd V, \qquad \frac1T = \left(\frac{\partial S}{\partial U}\right)_V
$$

This form is the bridge to statistical mechanics, where $S(U, V) = k_\text{B}\ln\Omega$ and temperature is defined by $1/T = \partial S/\partial U$.

## Open systems and other work

With a variable number of particles $N$ and other forms of work,

$$
\dd U = T\,\dd S - p\,\dd V + \mu\,\dd N + \sum_i Y_i\,\dd X_i
$$

where $\mu$ is the [chemical potential](../open-and-chemical-systems/chemical-potential.md) and the $Y_i\,\dd X_i$ are generalized work terms (surface tension times area, magnetic field times magnetization, …).

## Changing variables

$S$ and $V$ are inconvenient to control experimentally. Legendre transforms of $U$ give potentials that are natural functions of more convenient variables: [enthalpy](enthalpy.md) $H(S, p)$, [Helmholtz free energy](helmholtz-free-energy.md) $F(T, V)$ and [Gibbs free energy](gibbs-free-energy.md) $G(T, p)$.

**Example: ideal gas.** For $n$ moles of monatomic ideal gas, inverting the [entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md) gives $U(S, V) \propto V^{-2/3}e^{2S/(3nR)}$. Then $T = \partial U/\partial S = 2U/(3nR)$, i.e. $U = \frac32nRT$, and $p = -\partial U/\partial V = 2U/(3V)$, i.e. $pV = nRT$: both the energy and the equation of state follow from one function.
