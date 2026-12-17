---
id: thermodynamics/first-law/polytropic-process
title: "Polytropic process"
summary: "Processes with p V^n = const, which include the four classical cases."
prerequisites: [thermodynamics/first-law/adiabatic-process, thermodynamics/first-law/isothermal-process]
tags: [thermodynamics, processes]
aliases: [trasformazione politropica, processo politropico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **polytropic process** is one in which

$$
pV^k = \text{const}
$$

for some constant **polytropic index** $k$. It describes real compressions and expansions that are neither isothermal nor adiabatic, and includes the four basic processes as special cases.

## Special cases

| $k$ | process |
|---|---|
| $0$ | isobaric ($p$ const) |
| $1$ | isothermal (ideal gas) |
| $\gamma$ | reversible adiabatic (ideal gas) |
| $\infty$ | isochoric ($V$ const) |

![Polytropic curves through the same point for several values of the index $k$: from horizontal ($k = 0$) to vertical ($k \to \infty$).](../../../figures/thermodynamics/first-law/polytropes.svg)

## Work and heat

For $k \neq 1$,

$$
W = \int p\,\dd V = \frac{p_1V_1 - p_2V_2}{k - 1} = \frac{nR(T_1 - T_2)}{k - 1}
$$

and, for an ideal gas, the first law gives the heat

$$
Q = nC_V(T_2 - T_1) + W = n\left(C_V - \frac{R}{k - 1}\right)(T_2 - T_1)
$$

The process therefore has an effective molar heat capacity $C_k = C_V - R/(k - 1) = C_V\,\frac{\gamma - k}{1 - k}$. For $1 < k < \gamma$, $C_k$ is **negative**: the gas absorbs heat while its temperature falls, because it does more work than the heat it receives.

## Uses

- **Real compressors and engines.** Compression in a real cylinder, with some heat loss through the walls, follows a polytrope with $1 < k < \gamma$, typically $k \approx 1.3$ for air.
- **Stellar structure.** In astrophysics, a star whose pressure and density obey $p \propto \rho^{1 + 1/n}$ is a polytrope of index $n$; such models, solving the Lane–Emden equation, describe white dwarfs and the interiors of main-sequence stars.
- **Atmospheres.** The temperature of the troposphere falls roughly linearly with height, which corresponds to a polytropic atmosphere with $k \approx 1.2$.
