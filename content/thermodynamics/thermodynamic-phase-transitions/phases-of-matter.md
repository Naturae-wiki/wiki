---
id: thermodynamics/thermodynamic-phase-transitions/phases-of-matter
title: "Phases of matter"
summary: "Solids, liquids and gases as phases, and phase coexistence."
prerequisites: [thermodynamics/temperature-and-heat/latent-heat]
tags: [thermodynamics, phases, phase-transitions]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.3 \"Phase Change and Latent Heat\": phases and phase changes."
aliases: [stati della materia, stati di aggregazione della materia]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **phase** is a region of matter that is uniform in its chemical composition and physical state. Ice, liquid water and water vapour are three phases of the same substance; oil and water in a bottle are two liquid phases of different substances.

## The common phases

| Phase | Shape | Volume | Molecular picture |
|---|---|---|---|
| solid | fixed | fixed | molecules vibrate about fixed positions, often in a crystal lattice |
| liquid | takes the container's shape | nearly fixed | molecules close together but free to move past each other |
| gas | fills the container | variable | molecules far apart, moving freely between collisions |

Many other phases exist: several crystal structures of the same solid (ice has more than a dozen), liquid crystals, superfluid helium, superconducting metals, magnetically ordered phases, plasmas.

## Phase transitions

A **phase transition** occurs when changing a variable such as temperature or pressure makes one phase give way to another: melting, freezing, boiling, condensation, sublimation, deposition. At a given pressure, a pure substance melts and boils at definite temperatures.

In the most common transitions (**first-order**), the two phases coexist at the transition point, and a [latent heat](../temperature-and-heat/latent-heat.md) is absorbed or released: the entropy and the density jump. In **continuous** transitions, such as the loss of magnetism of iron at the Curie point, there is no latent heat; instead some response functions diverge ([Ehrenfest classification](ehrenfest-classification.md)).

## Why phases change

At fixed temperature and pressure, the stable phase is the one with the lowest [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md) $G = H - TS$. Solids have low enthalpy (strong bonds) and low entropy (order); gases have high enthalpy and high entropy. At low $T$ the enthalpy term wins and the solid is stable; at high $T$ the $-TS$ term wins and the gas is stable. The transition happens where the two $G$ curves cross.

![Molar Gibbs free energy of solid, liquid and gas versus temperature at fixed pressure: the stable phase has the lowest $G$; transitions occur at the crossings.](../../../figures/thermodynamics/thermodynamic-phase-transitions/gibbs-phases.svg)

Since $(\partial G/\partial T)_p = -S$, each curve slopes down, more steeply for the phase with higher entropy; this is why the gas eventually wins at high temperature.

## Metastable states

A phase can persist beyond its transition point if the formation of the new phase is slow: supercooled water can stay liquid down to about $-40^\circ\mathrm{C}$, superheated water can exceed $100^\circ\mathrm{C}$ without boiling. Forming a small droplet or crystal costs surface energy, so the new phase needs a nucleus (an impurity, a scratch, a dust particle) to start.
