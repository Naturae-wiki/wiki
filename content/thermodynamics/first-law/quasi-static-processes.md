---
id: thermodynamics/first-law/quasi-static-processes
title: "Quasi-static processes"
summary: "Processes made of a succession of equilibrium states, and reversible versus irreversible processes."
prerequisites: [thermodynamics/temperature-and-heat/thermodynamic-systems-and-states]
tags: [thermodynamics, processes, reversibility]
aliases: [trasformazioni quasistatiche, processi quasistatici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Thermodynamic variables such as $p$ and $T$ are defined only in equilibrium. To describe a process with them at every instant, it must pass through a continuous sequence of equilibrium states: it must be **quasi-static**.

## Quasi-static processes

A process is quasi-static if it is carried out so slowly that the system is always arbitrarily close to equilibrium. Compressing a gas by adding grains of sand one at a time on a piston is quasi-static; pushing the piston in suddenly is not, because pressure waves and eddies form and the pressure is not uniform. Only a quasi-static process can be drawn as a continuous curve on a $p$–$V$ diagram.

"Slow" is relative to the internal relaxation times of the system. For a gas these are microseconds to milliseconds (the time for sound to cross the container), so even the compression stroke of a car engine is approximately quasi-static.

## Reversible and irreversible processes

A process is **reversible** if it can be run backwards, returning both the system and its surroundings to their initial states, by an infinitesimal change in the conditions. A reversible process must be quasi-static **and** free of dissipation: no friction, no heat flow across a finite temperature difference, no unrestrained expansion, no mixing.

Examples of irreversible processes:

- [free expansion](free-expansion.md) of a gas into vacuum;
- heat flowing from a hot to a cold body;
- friction converting work into heat;
- mixing of two different gases.

All real processes are irreversible to some degree. Reversible processes are idealized limits, but they are essential: they give the maximum work obtainable, define [entropy](../second-law/entropy.md), and set the efficiency limits of engines.

## Quasi-static but irreversible

A process can be quasi-static but irreversible: slowly pushing a piston with friction, or slowly heating a body through a wall with a finite temperature drop. The system passes through equilibrium states, but the surroundings are left changed.

## Diagram

![A quasi-static process is a continuous curve of equilibrium states on the $p$–$V$ plane; a sudden, non-equilibrium process has well-defined end states but no curve in between.](../../../figures/thermodynamics/first-law/quasi-static.svg)
