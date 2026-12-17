---
id: mechanics/hamiltonian-mechanics/poincare-recurrence-theorem
title: "Poincare recurrence theorem"
summary: "A bounded Hamiltonian system returns arbitrarily close to its initial state."
prerequisites: [mechanics/hamiltonian-mechanics/liouvilles-theorem]
tags: [hamiltonian-mechanics, phase-space, ergodic-theory]
aliases: [teorema di ricorrenza di Poincaré]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A Hamiltonian system confined to a bounded region of phase space returns, after a sufficiently long time, arbitrarily close to its initial state, and does so infinitely many times. This is the **Poincaré recurrence theorem** (1890).

## Statement

Let the flow of a Hamiltonian system preserve phase-space volume ([Liouville's theorem](liouvilles-theorem.md)) and keep a region $\Omega$ of finite volume invariant, for example the set of states with energy below some value when that set is bounded. Then for any subset $A\subset\Omega$ of positive volume, almost every point of $A$ returns to $A$ infinitely often.

## Proof

Let $\phi$ be the map that advances the system by a fixed time $\tau$, and consider the images $A, \phi(A), \phi^2(A), \dots$ They all have the same volume as $A$, by Liouville's theorem, and all lie in $\Omega$. If they were pairwise disjoint, their total volume would be infinite, which is impossible in a finite $\Omega$. So two images overlap: $\phi^j(A)\cap\phi^k(A) \neq \emptyset$ for some $j < k$. Applying $\phi^{-j}$, $A\cap\phi^{k-j}(A) \neq \emptyset$: some points of $A$ return to $A$. A refinement of the argument shows that the set of points of $A$ that never return has zero volume.

## Recurrence and the second law

Zermelo (1896) used the theorem against Boltzmann: if a gas in a box must eventually return close to any initial state, including one with all molecules in one corner, entropy cannot increase forever. Boltzmann's answer was that the recurrence times are absurdly long. For a macroscopic system they exceed the age of the universe by a number with more digits than there are atoms in it. Irreversibility is a statistical statement about overwhelmingly probable behaviour, not a strict theorem of the dynamics.

**Estimate.** For $N$ particles, the fraction of phase space corresponding to a macroscopically unusual state is of order $e^{-N}$ or smaller; the time to return there scales roughly inversely with it. For $N \sim 10^{23}$ the recurrence time is of order $e^{10^{23}}$ times a microscopic time, effectively infinite.

## Where recurrences are seen

In small systems recurrences are observable: in systems with a few degrees of freedom, in the revivals of quantum wave packets, and in spin-echo experiments, where reversing the dynamics brings an apparently disordered state back to order.
