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
Boil water in a pan with a loose lid and the lid rattles: the steam is lifting it. A gas that expands pushes its surroundings out of the way, and pushing something through a distance is [work](../../mechanics/work-and-energy/work.md). **Thermodynamic work** is the energy a system exchanges with its surroundings through such an organised motion of a boundary, as opposed to heat, which passes through the disorganised motion of molecules. The picture to keep in mind is geometrical: on a diagram of pressure against volume, the work done by the gas is the *area under the curve* of the process. Two different curves between the same end points have different areas, so the work depends on how the change is made and not only on where it starts and ends.

## Work done by a gas

A gas at pressure $p$ (in pascals) fills a cylinder closed by a piston of area $A$. It pushes the piston with a force $pA$. If the piston moves outwards by $\dd x$, the work done by the gas is force times displacement,

$$
\delta W = pA\,\dd x = p\,\dd V,
$$

because $A\,\dd x$ is the volume $\dd V$ swept by the piston, hatched in the figure.

![A gas at pressure p pushes a piston of area A with force pA. When the piston advances by dx it sweeps the volume dV = A dx (hatched), and the gas does work p dV. In a quasi-static process the outside force balances that of the gas.](../../../figures/thermodynamics/first-law/piston-work.svg)

The shape of the container does not matter. Each small patch of a flexible boundary, of area $\dd A$, that moves outwards by $\dd n$ contributes $p\,\dd A\,\dd n$, and with the same $p$ everywhere the sum is again $p$ times the change of volume.

For a [quasi-static process](quasi-static-processes.md), $p$ is defined at each stage. Adding the steps from volume $V_1$ to $V_2$,

$$
W = \int_{V_1}^{V_2}p\,\dd V .
$$

**Units.** $\mathrm{Pa\cdot m^3 = (N/m^2)\,m^3 = N\,m = J}$. A handy conversion: $1\unit{bar}\times1\unit{L} = 10^5\times10^{-3}\unit{J} = 100\unit{J}$.

**Sign.** Here $W > 0$ when the gas expands and gives energy away, and $W < 0$ when it is compressed. This is the convention of the [first law](first-law-of-thermodynamics.md) in the form $\Delta U = Q - W$. Many texts, especially in chemistry, use the work done *on* the gas instead, with the opposite sign and $\Delta U = Q + W$.

## Area under the curve

On a $p$–$V$ diagram, $p\,\dd V$ is the area of a thin vertical strip, so $W$ is the area between the process curve and the volume axis. It is positive if the curve is followed to the right and negative if it is followed to the left.

![The work done by a gas is the area under the process curve on the $p$–$V$ diagram: two paths between the same states give different work. Expanding first at the high pressure (left) gives more than letting the pressure fall first (right).](../../../figures/thermodynamics/first-law/pv-work.svg)

In a closed cycle the areas out and back partly cancel, leaving the area enclosed by the loop, as described in [cyclic processes](cyclic-processes.md).

**Why no function of state can give the work.** Suppose there were a function $W(p,V)$ with $\dd W = p\,\dd V + 0\,\dd p$. Then $\partial W/\partial V = p$ and $\partial W/\partial p = 0$. Differentiating the first with respect to $p$ gives $1$, and the second with respect to $V$ gives $0$; but the order of mixed second derivatives does not matter, so the two should be equal. The contradiction shows that no such function exists. The symbol $\delta W$, in place of $\dd W$, is a reminder: a system *contains* internal energy, but it does not contain work.

## Standard processes for an ideal gas

For $n$ moles of ideal gas, $pV = nRT$, where $R = 8.314\unit{J/(mol\,K)}$.

- **Isochoric** ($V$ constant): $\dd V = 0$, so $W = 0$.
- **Isobaric** ($p$ constant): $p$ comes out of the integral, $W = p\,(V_2 - V_1)$.
- **Isothermal** ($T$ constant): with $p = nRT/V$,

$$
W = nRT\int_{V_1}^{V_2}\frac{\dd V}{V} = nRT\,\ln\frac{V_2}{V_1}.
$$

- **Adiabatic and reversible**: $pV^\gamma = K$ is constant, with $\gamma$ the ratio of the specific heats. Then

$$
W = K\int_{V_1}^{V_2}V^{-\gamma}\,\dd V = \frac{K\left(V_1^{1-\gamma} - V_2^{1-\gamma}\right)}{\gamma - 1} = \frac{p_1V_1 - p_2V_2}{\gamma - 1},
$$

where the last step uses $K = p_1V_1^\gamma = p_2V_2^\gamma$.

**Limiting case.** For a small expansion, $V_2 = V_1 + \Delta V$, the isothermal result becomes $nRT\ln(1 + \Delta V/V_1) \approx nRT\,\Delta V/V_1 = p_1\,\Delta V$. All curves through the same point give the same work if the step is small enough.

## Worked example: three routes, three answers

One mole of ideal gas starts at $300\unit{K}$ and $V_1 = 10\unit{L}$, and ends at $300\unit{K}$ and $V_2 = 20\unit{L}$. The end pressures are $p_1 = nRT/V_1 = 2.494\times10^5\unit{Pa}$ and $p_2 = 1.247\times10^5\unit{Pa}$. The volume change is $0.010\unit{m^3}$.

1. **Expand at $p_1$, then cool at constant volume.** $W = p_1\,\Delta V = 2494\unit{J}$.
2. **Expand along the isotherm.** $W = 2494\times\ln2 = 1729\unit{J}$.
3. **Cool at constant volume to $p_2$, then expand at $p_2$.** $W = p_2\,\Delta V = 1247\unit{J}$.

The isotherm lies between the other two routes on the diagram, and so does its work. The temperature is the same at both ends, and for an ideal gas the internal energy depends only on temperature, so $\Delta U = 0$ on all three routes and the heat absorbed equals the work each time: $2494$, $1729$ and $1247\unit{J}$. The [heat](../temperature-and-heat/heat.md) depends on the path exactly as the work does.

**An adiabatic check.** With no heat supplied and $\gamma = 1.4$, expanding from the same start to $20\unit{L}$ cools the gas to $300\times2^{-0.4} = 227\unit{K}$. The formula gives $W = (2494 - 1890)/0.4 = 1510\unit{J}$. Independently, the loss of internal energy is $\frac52R\times72.6\unit{K} = 1510\unit{J}$, in agreement with the first law. This process ends in a different state from the other three, which is why it is not on the list.

## When the expansion is not quasi-static

If the gas pushes the piston out suddenly, its pressure is not uniform and $\int p\,\dd V$ with the equilibrium pressure is wrong. What can still be computed is the work done on the outside. If the surroundings press with a constant $p_\text{ext}$, they are pushed back through $\Delta V$ and receive

$$
W = p_\text{ext}\,\Delta V .
$$

This is all the work, provided the piston is light, or has come to rest so that it keeps no kinetic energy. In the example, dropping the outside pressure at once to $p_2$ gives $1247\unit{J}$ instead of the $1729\unit{J}$ of the slow isothermal expansion. In [free expansion](free-expansion.md) into a vacuum, $p_\text{ext} = 0$ and the work is zero, although the volume changes.

## Other forms of work

The pattern "intensive force times change of an extensive quantity" recurs in other systems. With the same sign convention, work done *by* the system is

| System | $\delta W$ | Quantities |
|---|---|---|
| gas or liquid | $p\,\dd V$ | pressure, volume |
| stretched wire | $-F\,\dd L$ | tension in $\mathrm{N}$, length |
| liquid film | $-\sigma\,\dd A$ | surface tension in $\mathrm{N/m}$, area |
| electric cell | $\mathcal{E}\,\dd q$ | electromotive force in $\mathrm{V}$, charge delivered |

The minus signs appear because a wire or a film pulls inwards: to stretch it, the outside must do work on it. A paddle wheel turned in a liquid also does work on it, but this cannot be written in the form of the table and is always irreversible.

## Common mistakes

- **Mixing sign conventions.** Check whether a book writes $\Delta U = Q - W$ or $Q + W$ before using its formulas.
- **"No change of temperature means no work."** The isothermal route above does $1729\unit{J}$ of work, paid for by heat.
- **Using $p\,(V_2 - V_1)$ when $p$ varies.** That is only for constant pressure.
- **Reading the area on axes that do not start at zero.** The area must reach down to $p = 0$.

## Connections

This page extends mechanical [work](../../mechanics/work-and-energy/work.md) to systems described by pressure and volume, and relies on [quasi-static processes](quasi-static-processes.md). It supplies one of the terms of the [first law](first-law-of-thermodynamics.md). The areas return in the [specific heats of gases](specific-heats-of-gases.md) and in [heat engines](../second-law/heat-engines.md), whose useful output is the area of a loop.
