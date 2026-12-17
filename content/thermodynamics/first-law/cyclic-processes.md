---
id: thermodynamics/first-law/cyclic-processes
title: "Cyclic processes"
summary: "Cycles on the p-V diagram, net work as enclosed area, and zero change of state functions."
prerequisites: [thermodynamics/first-law/first-law-of-thermodynamics, thermodynamics/first-law/thermodynamic-work]
tags: [thermodynamics, cycles]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\"."
aliases: [trasformazioni cicliche, cicli termodinamici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **cyclic process** returns the system to its initial state. Engines and refrigerators work in cycles, so that they can run indefinitely.

## First law for a cycle

Every state function returns to its initial value, so $\Delta U = 0$ and

$$
Q_\text{net} = W_\text{net}
$$

The net heat absorbed in a cycle equals the net work done. A cycle can convert heat into work (or work into heat) while leaving the working substance unchanged.

## Work as an area

For a quasi-static cycle, the net work is the integral of $p\,\dd V$ around the closed curve on the $p$–$V$ diagram:

$$
W_\text{net} = \oint p\,\dd V = \text{enclosed area}
$$

- Traversed **clockwise**, $W_\text{net} > 0$: the system is a **heat engine**, turning heat into work.
- Traversed **counterclockwise**, $W_\text{net} < 0$: work is consumed; the system is a **refrigerator** or **heat pump**.

![A cycle on the $p$–$V$ plane: the work done in expansion (upper path) exceeds that absorbed in compression (lower path) by the enclosed area.](../../../figures/thermodynamics/first-law/cycle-area.svg)

## Example: a rectangular cycle

$1.0\unit{mol}$ of a monatomic ideal gas goes around a rectangle: isobaric expansion at $p_1 = 200\unit{kPa}$ from $V_1 = 10\unit{L}$ to $V_2 = 20\unit{L}$, isochoric cooling to $p_2 = 100\unit{kPa}$, isobaric compression back to $10\unit{L}$, isochoric heating. The net work is the area $(p_1 - p_2)(V_2 - V_1) = 10^5\cdot0.010 = 1.0\unit{kJ}$. The heat absorbed (on the isobaric expansion and the isochoric heating) is $\frac52p_1(V_2 - V_1) + \frac32V_1(p_1 - p_2) = 5.0 + 1.5 = 6.5\unit{kJ}$, so the efficiency is $1.0/6.5 \approx 15\,\%$.

## Why cycles matter

A single process can turn heat into work completely, as in an [isothermal expansion](isothermal-process.md), but the gas ends up in a different state and cannot continue forever. A cycle must also return the gas to its start, which in practice requires rejecting some heat to a colder body. Why that rejection is unavoidable is the content of the [second law](../second-law/kelvin-planck-statement.md).
