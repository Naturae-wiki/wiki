---
id: thermodynamics/temperature-and-heat/thermodynamic-systems-and-states
title: "Thermodynamic systems and states"
summary: "Systems, surroundings and walls; state variables, equilibrium states and extensive versus intensive quantities."
prerequisites: []
tags: [thermodynamics, foundations]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.1 \"Zeroth Law of Thermodynamics: Thermal Equilibrium\": systems and surroundings."
aliases: [sistemi e stati termodinamici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Thermodynamics describes bodies made of an enormous number of particles using only a few measurable quantities, such as pressure, volume and temperature. Its first concepts are the **system**, its **state**, and **equilibrium**.

## System and surroundings

A **thermodynamic system** is the part of the world under study: a gas in a cylinder, a cup of coffee, a star. Everything else is the **surroundings**. They are separated by walls (real or imaginary), classified by what they let through:

| Wall | Lets through | System |
|---|---|---|
| none | matter and energy | open |
| impermeable, diathermal | energy only (heat and work) | closed |
| impermeable, adiabatic, rigid | nothing | isolated |

An **adiabatic** wall prevents heat exchange (an ideal thermos flask); a **diathermal** wall allows it (a thin metal sheet).

The figure draws the three rows of the table. For each system the arrow on the left stands for matter and the dashed arrow on the right for energy: an arrow that crosses the boundary means the wall lets it through, an arrow that stops at the wall and is crossed out means it does not.

![The three kinds of thermodynamic system. Open: matter and energy cross the boundary. Closed: only energy crosses. Isolated: nothing crosses.](../../../figures/thermodynamics/temperature-and-heat/system-types.svg)

## State variables

The macroscopic **state** of a system in equilibrium is fixed by a small number of **state variables**: for a simple fluid, $p$, $V$, $T$ and the amount of substance $n$. They are linked by an [equation of state](equations-of-state.md), so only two of $p, V, T$ are independent for fixed $n$.

State variables are of two kinds:

- **extensive**, proportional to the size of the system: volume, mass, internal energy, entropy;
- **intensive**, independent of size: pressure, temperature, density, chemical potential.

Joining two identical systems doubles the extensive variables and leaves the intensive ones unchanged. Ratios of extensive quantities, such as the specific volume $V/m$, are intensive.

## Thermodynamic equilibrium

A system is in **equilibrium** when its state variables do not change in time and there are no internal flows of energy or matter. It requires simultaneously

- **mechanical** equilibrium (uniform pressure, no unbalanced forces);
- **thermal** equilibrium (uniform temperature, see the [zeroth law](zeroth-law.md));
- **chemical** equilibrium (no net reactions or diffusion).

Only equilibrium states have well-defined values of $p$, $T$ and the other variables and can be shown as points on a diagram such as the $p$–$V$ plane.

## State functions and processes

A **state function** depends only on the current state, not on how the system got there: $U$, $S$, $H$ and the state variables themselves. Heat and work are **not** state functions: they describe energy transferred during a **process**, and depend on the path. This distinction is central to the [first law](../first-law/first-law-of-thermodynamics.md).

## Microscopic view

Behind the few state variables are about $10^{23}$ particles. Thermodynamics deliberately ignores them; statistical mechanics explains why so few variables suffice, and the [kinetic theory of gases](../kinetic-theory-of-gases/molecular-model-of-an-ideal-gas.md) gives a first glimpse.
