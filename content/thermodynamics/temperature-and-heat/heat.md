---
id: thermodynamics/temperature-and-heat/heat
title: "Heat"
summary: "Heat as energy transferred because of a temperature difference, and the mechanical equivalent of heat."
prerequisites: [thermodynamics/temperature-and-heat/zeroth-law]
tags: [thermodynamics, heat, energy]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Heat is Kinetic Energy\"."
  - title: "Mechanical equivalent of heat"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mechanical_equivalent_of_heat"
    license: "CC-BY-SA-4.0"
    note: "Rumford and Joule, and the 4.186 J/cal value."
aliases: [calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Leave a hot spoon in a cold glass of water and, a minute later, the spoon is cooler and the water warmer. Energy has crossed from one to the other, and nothing pushed it across except the difference in temperature. That energy in transit is **heat**. The picture to keep in mind is a bank account: the balance is the *internal energy* of a body, while heat is one kind of payment in or out. A balance does not "contain" payments, and a body does not contain heat. This page defines heat, shows how Joule's experiments tied it to mechanical work, and explains why the heat needed for a change depends on how the change is made.

## What heat is

**Heat** $Q$ is energy transferred between a system and its surroundings because of a difference in temperature between them. Its SI unit is the joule, $\mathrm{J}$. A small amount of heat is written $\delta Q$ rather than $\dd Q$, as a reminder that it is not a small change of some quantity stored in the body.

The sign says which way the energy goes, seen from the system:

- $Q > 0$ when heat enters the system;
- $Q < 0$ when heat leaves it;
- $Q = 0$ in an **adiabatic** process, one in which no heat is exchanged, either because the walls insulate well or because the process is too quick for heat to flow.

Energy can also cross the boundary as [work](../../mechanics/work-and-energy/work.md), and the two are distinguished by mechanism. In work, the energy is carried by an ordered displacement: a piston moves, a shaft turns, a current is driven through a wire. In heat, it is carried by the disordered motion of molecules, or by thermal radiation, with no macroscopic displacement at all. Once the energy is inside, the distinction is gone: nobody can examine a warm cup of water and tell whether it was heated or stirred.

## Joule's experiment

Until the mid-nineteenth century many scientists took heat to be a fluid, *caloric*, that was conserved and flowed from hot bodies to cold ones. Count Rumford's cannon-boring trials, published in 1798, told against it. A blunt tool turning inside a cannon barrel went on producing heat for as long as it was turned, and a supply that never runs out cannot be a substance stored in the metal.

In the 1840s James Joule put a number on the idea. Falling weights turned paddles in an insulated vessel of water, as in the left part of the figure. The mechanical energy lost by the weights is known from their mass and the distance they fall, and a thermometer gives the temperature rise. The same work always gave the same rise, and that rise was the one a definite amount of heat would have given. In modern units this **mechanical equivalent of heat** is

$$
1\unit{cal} \approx 4.186\unit{J},
$$

where the calorie is the heat that warms $1\unit{g}$ of water by $1^\circ\mathrm{C}$. The heat needed varies slightly with the water's starting temperature, so several calories have been in use, differing by a fraction of a per cent. The joule needs no such care, which is one reason it replaced them. The "Calorie" of food labels is a kilocalorie, $4186\unit{J}$.

![Left: Joule's experiment, in which falling weights turn paddles in insulated water and a thermometer shows the temperature rise. Right: three ways to warm 1 kg of water by 1 K. Work (hatched) and heat (solid) differ from route to route, but their total is always 4186 J.](../../../figures/thermodynamics/temperature-and-heat/joule-paddle-wheel.svg)

**Worked example.** Two weights with a total mass of $8.0\unit{kg}$ fall $2.0\unit{m}$, and the fall is repeated $20$ times. The energy delivered to the paddles, neglecting friction in the pulleys and the small speed of the weights, is

$$
mgh = 8.0\times 9.81\times 2.0\times 20 = 3.14\times10^{3}\unit{J}.
$$

If the vessel holds $6.0\unit{kg}$ of water and absorbs nothing itself, the temperature rises by

$$
\Delta T = \frac{3.14\times10^{3}\unit{J}}{6.0\unit{kg}\times 4186\unit{J/(kg\,K)}} = 0.125\unit{K}.
$$

An eighth of a degree for all that lifting explains why the experiment demanded such good thermometers. Read the other way, it shows how much energy ordinary warming involves: heating a kilogram of water by one kelvin takes as much energy as raising it $4186/9.81 \approx 427\unit{m}$.

## Heat depends on the path

The right part of the figure shows water warmed by $1\unit{K}$ in three ways: by stirring, by heating, and by half of each. The final state is the same, and so is the total energy received, but the heat is $0$, $2093$ or $4186\unit{J}$. There is therefore no function "heat content" that takes one value in the first state and another in the second.

What does have a definite change is the internal energy $U$. With $W$ the work done *by* the system, the [first law of thermodynamics](../first-law/first-law-of-thermodynamics.md) reads

$$
\Delta U = Q - W, \qquad\text{so}\qquad Q = \Delta U + W .
$$

Here $\Delta U$ is fixed by the end states and $W$ by the route, so $Q$ depends on the route too.

A gas shows this without any stirring. Take one mole of a monatomic ideal gas, for which $U = \tfrac32RT$ with $R = 8.314\unit{J/(mol\,K)}$, and warm it from $300$ to $400\unit{K}$. In both cases below $\Delta U = \tfrac32\times 8.314\times 100 = 1247\unit{J}$.

- **At constant volume** the gas does no work, so $Q = 1247\unit{J}$.
- **At constant pressure** it expands and does work $p\,\Delta V = R\,\Delta T = 831\unit{J}$, so $Q = 1247 + 831 = 2079\unit{J}$, two thirds more for the same rise in temperature.

This is why a [heat capacity](heat-capacity.md) means something only when the process is stated.

## Heat is not temperature

[Temperature](zeroth-law.md) tells whether two bodies in contact will exchange heat; heat is what they exchange. The two are linked, but neither fixes the other.

- **Heat without a temperature change.** Melting ice absorbs heat while staying at $0^\circ\mathrm{C}$ (see [latent heat](latent-heat.md)). A gas that expands slowly in contact with a warm bath absorbs heat and passes it on as work, in an [isothermal process](../first-law/isothermal-process.md).
- **A temperature change without heat.** Air squeezed quickly in a bicycle pump gets hot although no heat has entered; the work of the hand did it.
- **Size matters.** A spark from a sparkler is far hotter than a bath of warm water, yet it can give up far less energy, because its mass is tiny.

## Which way heat flows

Left to itself, heat goes from the hotter body to the colder one. Energy conservation alone would allow the reverse, so this is a separate fact, the content of the [second law](../second-law/clausius-statement.md). [Entropy](../second-law/entropy.md) expresses it in one line. If $1000\unit{J}$ leaves a large body at $350\unit{K}$ and enters one at $280\unit{K}$, the total entropy changes by

$$
\Delta S = \frac{1000\unit{J}}{280\unit{K}} - \frac{1000\unit{J}}{350\unit{K}} = +0.71\unit{J/K}.
$$

It increases, as the law requires; the reverse flow would give $-0.71\unit{J/K}$ and does not happen by itself. A [refrigerator](../second-law/refrigerators-and-heat-pumps.md) does move heat from cold to hot, but only by taking in work. As the two temperatures approach each other the entropy change tends to zero, the limiting case of reversible heat flow.

The flow itself uses three mechanisms, conduction, convection and radiation, compared in [heat transfer](heat-transfer.md).

## Common mistakes

- **"This body contains a lot of heat."** It contains internal energy. Everyday language, and even terms such as *heat capacity*, are survivors of the caloric theory.
- **"Heating always raises the temperature."** Not during a phase change, nor when the energy leaves again as work.
- **"Friction produces heat in the block."** Rubbing does work, which raises the internal energy. Heat flows only afterwards, from the warmed surface to cooler places.
- **Mixing sign conventions.** Some books count $W$ as work done *on* the system and write $\Delta U = Q + W$. The physics is the same, but a calculation must stick to one choice.

## Connections

This page builds on the [zeroth law](zeroth-law.md), which gives meaning to a difference in temperature. The next step is [heat capacity](heat-capacity.md), which relates heat to the temperature rise, followed by [calorimetry](calorimetry.md), the art of measuring heat. The balance between heat, work and [internal energy](../first-law/internal-energy.md) is the subject of the first law.
