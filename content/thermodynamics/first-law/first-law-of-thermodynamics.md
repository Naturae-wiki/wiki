---
id: thermodynamics/first-law/first-law-of-thermodynamics
title: "First law of thermodynamics"
summary: "Energy conservation for thermodynamic systems: dU = delta Q - delta W, and its sign conventions."
prerequisites: [thermodynamics/first-law/internal-energy]
tags: [thermodynamics, energy, conservation-laws]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Summary of the laws of thermodynamics\"."
  - title: "First law of thermodynamics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/First_law_of_thermodynamics"
    license: "CC-BY-SA-4.0"
    note: "Sign conventions of Clausius and IUPAC; history (Mayer 1842, Joule 1842-1845, Clausius 1850); perpetual motion of the first kind."
aliases: [primo principio della termodinamica, prima legge della termodinamica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Rub your hands together and they warm up; hold them near a fire and they warm up too. In the first case energy entered as work, in the second as heat, and afterwards nobody can tell which it was. The **first law of thermodynamics** is the bookkeeping rule behind this: energy is conserved, provided heat is counted along with work. The picture is an account with a balance, the [internal energy](internal-energy.md), and two kinds of transaction. Heat paid in raises the balance, work paid out lowers it, and no energy ever appears from nowhere or goes missing.

## Statement

For a closed system, one that exchanges no matter with its surroundings,

$$
\Delta U = Q - W .
$$

- $\Delta U$ is the change in the internal energy of the system;
- $Q$ is the [heat](../temperature-and-heat/heat.md) absorbed by the system, positive when heat flows **in**;
- $W$ is the [work](thermodynamic-work.md) done by the system, positive when the system does work **on** its surroundings, for example when a gas expands.

All three are in joules. For a very small step the law reads

$$
\dd U = \delta Q - \delta W ,
$$

and for a fluid in a [quasi-static process](quasi-static-processes.md), where the only work is that of expansion against the pressure $p$, $\delta W = p\,\dd V$ and

$$
\dd U = \delta Q - p\,\dd V .
$$

**The other sign convention.** Many texts, chemistry ones above all, count the work done *on* the system as positive and write $\Delta U = Q + W$. The physics is the same, because the symbol $W$ has changed sign too. The thermodynamics pages of this wiki use the first form, which goes back to Clausius; a page that counts the work done on the system says so.

**When the system also moves.** If its kinetic energy $K$ or its potential energy $E_p$ as a whole changes, the left side becomes $\Delta U + \Delta K + \Delta E_p$. In most problems the container stays at rest and these terms vanish.

## Where it comes from

The law rests on experiment. Its key fact is that the work needed to take an *insulated* system from one state to another is the same by every method. The argument then has three steps.

1. Since adiabatic work depends only on the end states A and B, there is a function of state $U$ with $U_B - U_A = -W_\text{ad}$. This defines [internal energy](internal-energy.md).
2. In a process that is not insulated, the work $W$ generally differs from $W_\text{ad}$. The gap, $Q = W - W_\text{ad}$, is the energy that entered without being work: the heat.
3. Substituting $W_\text{ad} = -(U_B - U_A)$ gives $Q = W + \Delta U$, which is the first law.

If step 2 merely *named* the gap, the law would say little. Its physical content is that this $Q$ agrees with the heat measured independently by calorimetry, from the temperature change of water, say. Energy lost by one body as heat is the energy gained by another, joule for joule.

## Paths and states

$U$ is a **state function**. $Q$ and $W$ are not: they describe what happened on the way. Between the same two states each can take many values, but the combination $Q - W$ cannot. The notation keeps track of this: $\dd U$ is the differential of a function, while $\delta Q$ and $\delta W$ are only small amounts.

**Worked example.** A monatomic ideal gas goes from A ($100\unit{kPa}$, $10\unit{L}$) to B ($200\unit{kPa}$, $20\unit{L}$). For such a gas $U = \frac32nRT = \frac32pV$, so with $1\unit{kPa}\times1\unit{L} = 1\unit{J}$,

$$
\Delta U = \tfrac32(200\times20 - 100\times10) = 4500\unit{J}
$$

on any route. The work is the area under the route:

1. pressure raised first, then expansion at $200\unit{kPa}$: $W = 200\times10 = 2000\unit{J}$ and $Q = 6500\unit{J}$;
2. straight line, mean pressure $150\unit{kPa}$: $W = 1500\unit{J}$ and $Q = 6000\unit{J}$;
3. expansion at $100\unit{kPa}$ first, then pressure raised: $W = 1000\unit{J}$ and $Q = 5500\unit{J}$.

![Left: three routes on the pressure–volume diagram from state A to state B of a monatomic ideal gas: up then right (1, dashed), straight (2, solid), right then up (3, dotted). Right: the heat absorbed on each, split into the change of internal energy (plain, always 4500 J) and the work done by the gas (hatched, equal to the area under the route).](../../../figures/thermodynamics/first-law/first-law-three-routes.svg)

**An independent check.** Route 1 can be done with heat capacities instead, $\frac32R$ per mole at constant volume and $\frac52R$ at constant pressure. The first leg takes $\frac32V\,\Delta p = \frac32\times10\times100 = 1500\unit{J}$ and the second $\frac52p\,\Delta V = \frac52\times200\times10 = 5000\unit{J}$. The sum is $6500\unit{J}$, as found from the first law.

## Special cases

| Process | Condition | First law |
|---|---|---|
| isolated system | $Q = 0$ and $W = 0$ | $\Delta U = 0$ |
| [adiabatic](adiabatic-process.md) | $Q = 0$ | $\Delta U = -W$ |
| constant volume, no stirring | $W = 0$ | $\Delta U = Q$ |
| [cyclic](cyclic-processes.md) | $\Delta U = 0$ | $Q = W$ |

An adiabatic compression with $200\unit{J}$ of work done on a gas has $W = -200\unit{J}$, so $\Delta U = +200\unit{J}$ and the gas warms: this is why a bicycle pump gets hot. In the limit where nothing crosses the boundary, the law reduces to plain conservation of energy.

## Not only gases: boiling water

The first law holds for any substance and any process, reversible or not. Take $1\unit{kg}$ of water boiling at $100^\circ\mathrm{C}$ under atmospheric pressure, $1.013\times10^5\unit{Pa}$. It absorbs its [latent heat](../temperature-and-heat/latent-heat.md), $Q = 2256\unit{kJ}$, while its volume grows from $0.001$ to $1.673\unit{m^3}$. The steam pushes back the atmosphere and does work

$$
W = p\,\Delta V = 1.013\times10^5\times1.672 = 1.69\times10^5\unit{J} = 169\unit{kJ}.
$$

Hence $\Delta U = 2256 - 169 = 2087\unit{kJ}$. About $7.5\%$ of the heat goes into making room for the steam. The rest pulls the molecules apart, although the temperature has not changed at all.

## What the law forbids, and what it allows

A machine working in a cycle returns to its initial state, so $\Delta U = 0$ and $W = Q$. If it takes in no heat, it can deliver no net work. A **perpetual motion machine of the first kind**, which would give out work for ever with no supply of energy, is impossible.

The law does not say which way processes run. A cup of coffee that drew heat from a cold room and boiled would conserve energy perfectly. So would a ship that turned the heat of the sea entirely into work. These never happen, and the reason is a separate principle, the [second law](../second-law/kelvin-planck-statement.md).

## A short history

In 1842 Julius Robert von Mayer proposed that heat and work are convertible into each other, and gave a number for the exchange rate. James Joule measured that rate in a long series of experiments during the 1840s. In 1847 Hermann von Helmholtz argued for conservation of energy across mechanics, heat and electricity. Rudolf Clausius put the law into the form used here in 1850, with a function of state for the energy of the body.

## Common mistakes

- **Mixing conventions.** Taking a formula for $W$ from one book and the first law from another flips a sign. Decide first whose work $W$ is.
- **"Heat added means temperature rises."** Not if the energy leaves as work, as in an [isothermal expansion](isothermal-process.md), or goes into separating molecules, as in boiling.
- **"$\Delta Q$" and "$\Delta W$".** A system does not have a heat before and a heat after, so there is no difference to take.
- **Using $W = \int p\,\dd V$ always.** That is only for quasi-static expansion work. Stirring or an electric current also counts as work.

## Connections

The law extends [conservation of mechanical energy](../../mechanics/work-and-energy/conservation-of-mechanical-energy.md): energy "lost" to friction reappears as internal energy. The next pages apply it to a gas, in [free expansion](free-expansion.md), in the [specific heats of gases](specific-heats-of-gases.md) and in the four standard [ideal gas processes](ideal-gas-processes.md). [Heat engines](../second-law/heat-engines.md) begin with its cyclic form.
