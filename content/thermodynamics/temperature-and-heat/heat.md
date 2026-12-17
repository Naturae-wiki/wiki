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
aliases: [calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Heat** is energy transferred between a system and its surroundings because of a difference in temperature. It is not something a body contains: a body contains internal energy, and heat is one way of changing it.

## Heat as energy

Until the mid-nineteenth century heat was thought of as a fluid, "caloric", that flowed from hot to cold bodies and was conserved. Rumford's observation that boring cannon barrels produced heat without limit (1798), and Joule's experiments (1840s), showed instead that heat and mechanical work are interchangeable forms of energy transfer.

In **Joule's experiment**, falling weights turned paddles in an insulated container of water. The water's temperature rose by the same amount whether it was stirred (work) or heated: a given work always produced the same temperature rise. The **mechanical equivalent of heat** is

$$
1\unit{cal} = 4.186\unit{J}
$$

where the calorie is the heat that raises $1\unit{g}$ of water by $1^\circ\mathrm{C}$. In SI heat is measured in joules. The "Calorie" of nutrition labels is a kilocalorie.

## Heat and work

Both heat $Q$ and work $W$ are energy in transit, and both depend on the process, not only on the initial and final states. What distinguishes them is the mechanism:

- **work** is energy transferred by a macroscopic, ordered displacement (a piston, a shaft, an electric current);
- **heat** is energy transferred by microscopic, disordered motion at the boundary, driven by a temperature difference.

Their sum, with signs, gives the change of the state function internal energy: the [first law](../first-law/first-law-of-thermodynamics.md).

## Heat and temperature

Supplying heat usually raises the temperature, by an amount set by the [heat capacity](heat-capacity.md). But not always: during a [phase change](latent-heat.md) heat is absorbed at constant temperature, and a gas expanding at constant temperature absorbs heat while its temperature stays fixed. Conversely, temperature can rise without heat, by doing work (compressing a gas in a bicycle pump, rubbing hands).

## Sign convention

$Q > 0$ when heat enters the system, $Q < 0$ when it leaves. A process with $Q = 0$ is called **adiabatic**.

## Transfer mechanisms

Heat flows by [conduction](thermal-conduction.md), [convection](convection.md) and [radiation](thermal-radiation.md) ([heat transfer](heat-transfer.md)). It always flows spontaneously from higher to lower temperature: reversing the flow requires work, as in a [refrigerator](../second-law/refrigerators-and-heat-pumps.md).
