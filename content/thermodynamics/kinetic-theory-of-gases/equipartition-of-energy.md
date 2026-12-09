---
id: thermodynamics/kinetic-theory-of-gases/equipartition-of-energy
title: "Equipartition of energy"
summary: "(1/2) k T per quadratic degree of freedom, and the specific heats of monatomic and diatomic gases."
prerequisites: [thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy, thermodynamics/first-law/specific-heats-of-gases]
tags: [kinetic-theory, heat-capacity, statistical-mechanics]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Equipartition\" and \"An unexpected glimpse of the microcosm\"."
aliases: ["equipartizione dell'energia", "teorema di equipartizione dell'energia"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **equipartition theorem** states that, in thermal equilibrium at temperature $T$, every independent quadratic term in the energy of a molecule has, on average, energy

$$
\tfrac12 k_\text{B}T
$$

It explains the heat capacities of gases and solids, and its failures were one of the clues that led to quantum mechanics.

## Degrees of freedom

Each quadratic term such as $\frac12mv_x^2$, $\frac12I\omega^2$ or $\frac12kx^2$ counts as one degree of freedom $f$. The mean energy per molecule is $\frac f2k_\text{B}T$, and the molar heat capacity at constant volume is

$$
C_V = \frac f2 R
$$

## Gases

- **Monatomic gas** (He, Ar): 3 translations, $f = 3$, $C_V = \frac32R \approx 12.5\unit{J/(mol\,K)}$.
- **Diatomic gas** (N₂, O₂) at room temperature: 3 translations and 2 rotations (rotation about the axis of the molecule does not count), $f = 5$, $C_V = \frac52R \approx 20.8\unit{J/(mol\,K)}$.
- **Diatomic gas at high temperature:** the vibration adds kinetic and potential terms, $f = 7$, $C_V = \frac72R$.

The ratio $\gamma = C_p/C_V = (f + 2)/f$ is $5/3$ for monatomic and $7/5$ for diatomic gases at room temperature ([specific heats of gases](../first-law/specific-heats-of-gases.md)), as measured, for instance, from the speed of sound.

## Solids

Each atom in a solid vibrates in three directions, each with a kinetic and a potential quadratic term: $f = 6$, $C_V = 3R$. This is the Dulong–Petit law ([heat capacity](../temperature-and-heat/heat-capacity.md)).

## Where equipartition fails

The heat capacity of hydrogen gas is $\frac32R$ below about $80\unit{K}$, rises to $\frac52R$ around room temperature and approaches $\frac72R$ only above about $1000\unit{K}$: rotations and vibrations "switch on" as the temperature rises. Classical physics cannot explain this.

![Molar heat capacity of hydrogen gas versus temperature: steps from $\tfrac32R$ to $\tfrac52R$ to $\tfrac72R$ as rotation and then vibration become active.](../../../figures/thermodynamics/kinetic-theory-of-gases/hydrogen-heat-capacity.svg)

Quantum mechanics explains it: rotational and vibrational energies are quantized. A mode contributes $\frac12k_\text{B}T$ per quadratic term only when $k_\text{B}T$ is much larger than its energy spacing; otherwise it is frozen out. For H₂ the rotational spacing corresponds to about $85\unit{K}$ and the vibrational to about $6000\unit{K}$.

## Proof sketch

In classical statistical mechanics the probability of a state of energy $E$ is proportional to $e^{-E/(k_\text{B}T)}$. For a term $\epsilon = ax^2$,

$$
\langle ax^2\rangle = \frac{\int ax^2e^{-ax^2/k_\text{B}T}\,\dd x}{\int e^{-ax^2/k_\text{B}T}\,\dd x} = \tfrac12k_\text{B}T
$$

independently of $a$. The general proof uses the canonical ensemble of statistical mechanics.
