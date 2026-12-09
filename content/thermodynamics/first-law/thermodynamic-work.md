---
id: thermodynamics/first-law/thermodynamic-work
title: "Thermodynamic work"
summary: "Work done by a system, W = integral of p dV, and its path dependence on a p-V diagram."
prerequisites: [thermodynamics/first-law/quasi-static-processes, mechanics/work-and-energy/work]
tags: [thermodynamics, work]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\": pressure–volume work."
aliases: [lavoro termodinamico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A gas that expands against a piston does work on it. For a quasi-static process the work is given by the pressure and the change in volume.

## Work done by a gas

A gas at pressure $p$ pushes a piston of area $A$ with force $pA$. If the piston moves out by $\dd x$, the gas does work $pA\,\dd x = p\,\dd V$. Over a [quasi-static process](quasi-static-processes.md) from $V_1$ to $V_2$:

$$
W = \int_{V_1}^{V_2}p\,\dd V
$$

$W > 0$ when the gas expands (it does work on the surroundings), $W < 0$ when it is compressed. This is the convention used in the [first law](first-law-of-thermodynamics.md) in the form $\Delta U = Q - W$. (Some texts use the work done **on** the gas, with the opposite sign.)

## Area under the curve

On a $p$–$V$ diagram the work is the area under the curve of the process. Different paths between the same two states enclose different areas, so **work depends on the path**: it is not a state function. Infinitesimal work is written $\delta W$ rather than $\dd W$ to recall this.

![The work done by a gas is the area under the process curve on the $p$–$V$ diagram: two paths between the same states give different work.](../../../figures/thermodynamics/first-law/pv-work.svg)

## Standard cases for an ideal gas

| Process | Work |
|---|---|
| isochoric ($V$ const) | $0$ |
| isobaric ($p$ const) | $p\,(V_2 - V_1)$ |
| isothermal ($T$ const) | $nRT\ln(V_2/V_1)$ |
| adiabatic reversible | $\dfrac{p_1V_1 - p_2V_2}{\gamma - 1}$ |

**Example.** $1.0\unit{mol}$ of ideal gas expands isothermally at $300\unit{K}$ from $10$ to $20\unit{L}$: $W = 8.314\cdot300\cdot\ln2 \approx 1.73\unit{kJ}$. Expanding at the constant final pressure, $p = nRT/V_2 = 1.25\times10^5\unit{Pa}$, gives only $1.25\times10^5\cdot0.010 = 1.25\unit{kJ}$.

## Against a constant external pressure

If a gas expands irreversibly against a constant external pressure $p_\text{ext}$ (the piston jerks out), the work done on the surroundings is $p_\text{ext}\,\Delta V$, whatever the internal pressure. In free expansion into vacuum, $p_\text{ext} = 0$ and no work is done.

## Other forms of work

The same structure appears for other systems: stretching a wire, $\delta W = -F\,\dd L$; a surface film, $\delta W = -\sigma\,\dd A$; a magnetic material, $\delta W = -\mu_0 H\,\dd M$ (per unit volume). In each case an intensive "force" multiplies the change of an extensive "displacement".
