---
id: thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem
title: "Euler relation and Gibbs-Duhem equation"
summary: "Extensivity gives U = TS - pV + mu N and the Gibbs-Duhem relation among intensive variables."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, extensivity, chemical-potential]
aliases: [relazione di Eulero ed equazione di Gibbs-Duhem, equazione di Gibbs-Duhem]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Because the internal energy is extensive, it can be written explicitly in terms of its natural variables. This **Euler relation**, combined with the fundamental relation, gives the **Gibbs–Duhem equation**, which links the changes of the intensive variables.

## Euler relation

Doubling a system doubles $S$, $V$, $N$ and $U$: $U$ is a homogeneous function of degree one, $U(\lambda S, \lambda V, \lambda N) = \lambda U(S, V, N)$. Differentiating with respect to $\lambda$ at $\lambda = 1$ (Euler's theorem on homogeneous functions):

$$
U = TS - pV + \sum_i\mu_iN_i
$$

Consequences for the other potentials:

$$
G = U - TS + pV = \sum_i\mu_iN_i, \qquad \Omega = F - \sum_i\mu_iN_i = -pV
$$

where $\Omega$ is the [grand potential](grand-potential.md).

## Gibbs–Duhem equation

Differentiating the Euler relation, $\dd U = T\,\dd S + S\,\dd T - p\,\dd V - V\,\dd p + \sum(\mu_i\,\dd N_i + N_i\,\dd\mu_i)$. Subtracting the fundamental relation $\dd U = T\,\dd S - p\,\dd V + \sum\mu_i\,\dd N_i$:

$$
S\,\dd T - V\,\dd p + \sum_iN_i\,\dd\mu_i = 0
$$

The intensive variables $T$, $p$, $\mu_1, \dots, \mu_c$ are not independent: for a system of $c$ components only $c + 1$ of them can be varied freely.

## Uses

- **One component:** $\dd\mu = -s\,\dd T + v\,\dd p$ (molar quantities). This is the relation used to derive the [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md).
- **Binary mixtures at fixed $T$, $p$:** $x_A\,\dd\mu_A + x_B\,\dd\mu_B = 0$. Measuring how one component's chemical potential (for example its vapour pressure) depends on composition determines the other's. This checks the consistency of experimental data on mixtures.
- **Counting degrees of freedom** in the [Gibbs phase rule](../thermodynamic-phase-transitions/gibbs-phase-rule.md): each phase has its own Gibbs–Duhem relation.
