---
id: mechanics/mechanical-waves/standing-waves
title: "Standing waves"
summary: "Nodes, antinodes and the superposition of counter-propagating waves."
prerequisites: [mechanics/mechanical-waves/superposition-of-waves, mechanics/mechanical-waves/reflection-and-transmission-of-waves]
tags: [waves, standing-waves, superposition]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 6, section \"Standing waves\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Standing waves\"."
aliases: [onde stazionarie]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two identical waves travelling in opposite directions superpose into a **standing wave**: a pattern that oscillates in place without travelling, with fixed points of no motion.

## The superposition

$$
A\sin(kx - \omega t) + A\sin(kx + \omega t) = 2A\sin(kx)\cos(\omega t)
$$

The result is a product of a function of $x$ and a function of $t$. Every point oscillates in phase (or in antiphase) with amplitude $2A|\sin kx|$.

## Nodes and antinodes

- **Nodes**, where $\sin kx = 0$: $x = 0, \lambda/2, \lambda, \dots$. These points never move.
- **Antinodes**, where $|\sin kx| = 1$: $x = \lambda/4, 3\lambda/4, \dots$, with maximum amplitude $2A$.

Adjacent nodes are half a wavelength apart, and antinodes lie halfway between nodes.

![A standing wave at several instants: the shape oscillates in place, with fixed nodes half a wavelength apart and antinodes between them.](../../../figures/mechanics/mechanical-waves/standing-wave.svg)

## Energy

A standing wave carries no net energy: the two travelling components carry equal power in opposite directions. Energy sloshes between kinetic form (maximum when the string passes through equilibrium) and potential form (maximum at the extreme displacement), and between nodes and antinodes, but does not cross the nodes on average.

## How standing waves form

When a wave reflects from a boundary, the incident and reflected waves superpose. With a fixed end there is a node at the boundary; with a free end an antinode. If the medium is bounded at both ends, the waves reflect back and forth, and only certain wavelengths fit: these are the [normal modes](normal-modes-of-a-string.md), at the resonant frequencies of instruments and cavities.

## Measuring wavelength

Since nodes are $\lambda/2$ apart, measuring the node spacing gives the wavelength. In Kundt's tube, a sound standing wave in a tube makes fine powder collect at the nodes; knowing the frequency, the spacing gives the speed of sound in the gas.

## Partial standing waves

If the reflection is incomplete, the incident wave is only partly cancelled: there are minima instead of true nodes. The ratio of maximum to minimum amplitude (the standing-wave ratio) measures how well a load is matched to a line.
