---
id: mechanics/nonlinear-dynamics-and-chaos/poincare-sections
title: "Poincare sections"
summary: "Reducing a continuous flow to a discrete map by recording crossings of a surface."
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/phase-space]
tags: [chaos, phase-space, maps]
aliases: [sezioni di Poincaré, mappa di Poincaré]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **Poincaré section** replaces a continuous flow in phase space by a discrete map: instead of following the whole trajectory, one records only the points where it crosses a chosen surface. It reduces the dimension by one and makes the structure of the motion visible.

## Construction

For a flow in an $n$-dimensional [phase space](phase-space.md), choose an $(n-1)$-dimensional surface $\Sigma$ that trajectories cross transversally. Each crossing point $x_k$ (in one direction) determines the next one: the **Poincaré map** $x_{k+1} = P(x_k)$.

For a periodically driven system with period $T$, the natural choice is a **stroboscopic** section: record the state at times $t = kT$.

## Reading a Poincaré section

| Motion | Section |
|---|---|
| periodic orbit | a finite set of points (a fixed point of $P$ or of $P^m$) |
| quasi-periodic orbit on a torus | points filling a closed curve |
| chaotic orbit | points scattered over a region, or on a fractal set |

For a Hamiltonian system with two degrees of freedom, the energy surface is 3-dimensional and the section is 2-dimensional: regular orbits appear as smooth curves (cuts through invariant tori), chaotic orbits as scattered clouds. Hénon and Heiles (1964) used such sections to show how chaos grows with energy in a model of a star moving in a galaxy.

![Stroboscopic Poincaré section of a driven damped pendulum: a periodic motion gives a single point, a chaotic one a fractal set of points.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/poincare-section.svg)

## Properties of the map

- Fixed points of $P$ correspond to periodic orbits of the flow; their stability follows from the eigenvalues of the linearized map (the Floquet multipliers).
- For Hamiltonian systems, $P$ preserves area: the [standard map](standard-map.md) is a model of such a map.
- For dissipative systems, $P$ contracts area and its attractors are those of the flow: the [strange attractors](strange-attractors.md) appear as fractal sets.

## Why it helps

A section turns a curve tangled in three or more dimensions into a set of points in a plane, where different kinds of motion are easy to distinguish. It also turns differential equations into maps, which are easier to study and to iterate numerically, as in the [logistic map](logistic-map.md).
