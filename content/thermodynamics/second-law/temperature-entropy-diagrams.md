---
id: thermodynamics/second-law/temperature-entropy-diagrams
title: "Temperature-entropy diagrams"
summary: "T-S diagrams, heat as area, and the Carnot cycle as a rectangle."
prerequisites: [thermodynamics/second-law/entropy, thermodynamics/second-law/carnot-cycle]
tags: [thermodynamics, entropy, diagrams]
aliases: [diagrammi temperatura-entropia, diagramma T-S]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **temperature–entropy diagram** plots a process with $S$ on the horizontal axis and $T$ on the vertical one. It is to heat what the $p$–$V$ diagram is to work.

## Heat as area

For a reversible process $\delta Q = T\,\dd S$, so the heat absorbed is the area under the curve:

$$
Q = \int T\,\dd S
$$

Moving to the right (entropy increasing) means heat is absorbed; moving to the left, heat is rejected.

## Basic processes

- **Isotherm:** horizontal line.
- **Reversible adiabat** (isentropic): vertical line.
- **Isochore and isobar** of an ideal gas: exponential curves, $T \propto e^{S/(nC_V)}$ and $T \propto e^{S/(nC_p)}$; the isochore is steeper, since $C_V < C_p$.

## Cycles

For a reversible cycle the net heat absorbed, equal to the net work, is the area enclosed by the cycle in the $T$–$S$ plane (traversed clockwise for an engine).

The [Carnot cycle](carnot-cycle.md) is a rectangle: two isotherms and two isentropes. Its efficiency is read off immediately: the heat absorbed is $T_h\Delta S$, the work is $(T_h - T_c)\Delta S$, so $\eta = 1 - T_c/T_h$.

![The Carnot cycle (rectangle) and the Otto cycle on the $T$–$S$ diagram: the area enclosed is the net work, the area under the top curve the heat absorbed.](../../../figures/thermodynamics/second-law/ts-diagram.svg)

## Why it is useful

The diagram shows at a glance why any cycle between $T_h$ and $T_c$ is less efficient than Carnot: a non-rectangular cycle inscribed between the two temperatures always absorbs part of its heat below $T_h$ or rejects part above $T_c$. Engineers use $T$–$S$ diagrams (and the related enthalpy–entropy, or Mollier, diagrams) to design steam turbines and refrigeration cycles, where phase changes appear as horizontal segments.
