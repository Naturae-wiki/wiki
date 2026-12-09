---
id: mechanics/newtonian-dynamics/tension
title: "Tension"
summary: "The force transmitted by strings, ropes and cables, with ideal massless strings and pulleys."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, contact-forces]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Transmission of Forces by Low-Mass Objects\": tension in light ropes."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Transmission of forces by low-mass objects\"."
aliases: [tensione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A rope, string or cable pulls on whatever is attached to its ends. The magnitude of this pull is the **tension** $T$. A rope can only pull along itself; it cannot push.

## Tension in a massless rope

Consider a short piece of rope of mass $\Delta m$, with tensions $T_1$ and $T_2$ pulling on its two ends in opposite directions. Newton's second law gives $T_2 - T_1 = \Delta m\,a$. For an **ideal, massless rope**, $\Delta m = 0$ and

$$
T_1 = T_2
$$

so the tension is the same all along the rope, even when it accelerates. A massless rope transmits forces unchanged from one end to the other.

## Massive rope

If the rope has mass, the tension varies along it. A rope of mass $m_r$ pulling a block of mass $M$ with acceleration $a$ has tension $Ma$ at the block and $(M + m_r)a$ at the end being pulled. A rope hanging vertically has tension equal to the weight of the part below each point, largest at the top.

## Ideal pulleys

A massless, frictionless pulley changes the direction of a rope without changing its tension. With several rope segments supporting a load, each carries the same tension $T$, so $n$ segments support a load $nT$: this is how a block and tackle gives a mechanical advantage, at the cost of pulling $n$ times as much rope ([simple machines](../work-and-energy/simple-machines.md)).

## Tension and angles

A rope at an angle contributes components along each axis. **Example.** A $5.0\unit{kg}$ lamp hangs from two ropes, each at $30^\circ$ to the horizontal. Vertically, $2T\sin30^\circ = mg$, so $T = mg = 49\unit{N}$, equal to the full weight. As the ropes become more horizontal the tension grows without limit: a horizontal rope cannot hold up a weight.

![A load hanging from two ropes: the vertical components of the two tensions add up to the weight, so shallow ropes need large tensions.](../../../figures/mechanics/newtonian-dynamics/tension-two-ropes.svg)

## Microscopic origin

A stretched rope is very slightly elongated: its molecules are pulled apart and the interatomic forces pull back. Tension is therefore an elastic force, like the [spring force](spring-force.md), from a very stiff spring.
