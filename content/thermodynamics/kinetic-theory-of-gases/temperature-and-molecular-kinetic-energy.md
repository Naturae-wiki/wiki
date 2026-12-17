---
id: thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy
title: "Temperature and molecular kinetic energy"
summary: "The mean translational kinetic energy (3/2) k T and the root-mean-square speed."
prerequisites: [thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion]
tags: [kinetic-theory, temperature]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Pressure, volume, and temperature\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.1 \"Temperature and Thermal Energy\": temperature and average kinetic energy."
aliases: [temperatura ed energia cinetica molecolare, interpretazione cinetica della temperatura]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Combining the kinetic expression for pressure with the ideal gas law gives temperature a mechanical meaning: it measures the **average translational kinetic energy** of the molecules.

## The result

From [pressure from molecular motion](pressure-from-molecular-motion.md), $pV = \frac23N\langle\frac12mv^2\rangle$. The [ideal gas law](../temperature-and-heat/ideal-gas-law.md) gives $pV = Nk_\text{B}T$. Therefore

$$
\left\langle\tfrac12 mv^2\right\rangle = \tfrac32 k_\text{B}T
$$

The mean translational kinetic energy depends only on temperature, not on the mass or nature of the molecules. At $300\unit{K}$ it is $\frac32\cdot1.38\times10^{-23}\cdot300 \approx 6.2\times10^{-21}\unit{J} \approx 0.039\unit{eV}$.

## Root-mean-square speed

$$
v_\text{rms} = \sqrt{\frac{3k_\text{B}T}{m}} = \sqrt{\frac{3RT}{M}}
$$

with $M$ the molar mass. At the same temperature, lighter molecules move faster.

| Gas, $300\unit{K}$ | $M$ (g/mol) | $v_\text{rms}$ (m/s) |
|---|---|---|
| hydrogen H₂ | $2$ | $1930$ |
| helium | $4$ | $1370$ |
| nitrogen N₂ | $28$ | $517$ |
| oxygen O₂ | $32$ | $484$ |
| carbon dioxide | $44$ | $412$ |

In a mixture at equilibrium all components have the same mean kinetic energy, so their rms speeds are in inverse ratio to the square roots of their masses. This is the basis of uranium isotope separation by gaseous diffusion of UF₆: the speeds of the $^{235}$U and $^{238}$U compounds differ by only $0.4\,\%$.

## Internal energy of a monatomic ideal gas

If the molecules have no internal structure, their energy is entirely translational kinetic:

$$
U = N\cdot\tfrac32k_\text{B}T = \tfrac32 nRT
$$

The internal energy of an ideal gas depends only on its temperature, a result also found experimentally ([free expansion](../first-law/free-expansion.md)). Molecules with rotations and vibrations have additional energy ([equipartition of energy](equipartition-of-energy.md)).

## Meaning of temperature

Two gases in contact reach thermal equilibrium when their molecules have, on average, the same kinetic energy: collisions at the boundary then transfer as much energy one way as the other. Absolute zero would be the state where translational motion stops; quantum mechanics modifies this, since even at $T = 0$ particles keep a zero-point motion.
