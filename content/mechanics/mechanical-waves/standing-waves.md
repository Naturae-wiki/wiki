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
  - title: "Kundt's tube"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kundt%27s_tube"
    license: "CC-BY-SA-4.0"
    note: "Powder gathering at the displacement nodes of a standing sound wave."
aliases: [onde stazionarie]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Shake one end of a rope whose other end is tied to a wall. At most frequencies the result is a mess, but at certain ones the rope settles into a few steady loops that swing up and down on the spot, separated by points that do not move. Nothing seems to travel. Yet the pattern is made of two ordinary travelling waves: the one you send and the one that comes back. A **standing wave** is what two equal waves make when they run through each other in opposite directions. This page derives the pattern, shows where its energy goes, and explains how it is used to measure wavelengths.

## Adding two opposite waves

Take two [harmonic waves](harmonic-waves.md) of the same amplitude $A$, wavenumber $k = 2\pi/\lambda$ and angular frequency $\omega$. One travels towards $+x$ and the other towards $-x$. By the [superposition principle](superposition-of-waves.md) the displacement is their sum. Expand each sine:

$$
\begin{aligned}
A\sin(kx - \omega t) &= A\left[\sin kx\cos\omega t - \cos kx\sin\omega t\right],\\
A\sin(kx + \omega t) &= A\left[\sin kx\cos\omega t + \cos kx\sin\omega t\right].
\end{aligned}
$$

The second terms cancel, leaving

$$
y(x, t) = 2A\sin(kx)\cos(\omega t).
$$

In a travelling wave, $x$ and $t$ appear together in the combination $kx - \omega t$. Here they are separated into a fixed shape, $\sin kx$, multiplied by a factor that oscillates in time. Every point performs simple harmonic motion with the same frequency, but with its own amplitude $2A\,|\sin kx|$.

![Two equal waves moving right (dashed) and left (dotted) and their sum (solid) at five instants, an eighth of a period apart. The two waves slide past each other and alternately reinforce and cancel, while the sum only changes height: its nodes, marked by dots, stay half a wavelength apart.](../../../figures/mechanics/mechanical-waves/standing-wave-formation.svg)

## Nodes and antinodes

**Nodes** are the points that never move. They lie where $\sin kx = 0$, that is $kx = n\pi$ with $n$ an integer:

$$
x_n = \frac{n\pi}{k} = n\,\frac\lambda2 .
$$

At a node the two waves always have opposite displacements, so they cancel at every instant.

**Antinodes** are the points of greatest motion. They lie where $|\sin kx| = 1$, at $x = \lambda/4, 3\lambda/4, \dots$, halfway between nodes. Their amplitude is $2A$.

Between two neighbouring nodes $\sin kx$ keeps its sign, so all the points there move up and down in step. Across a node the sign changes, and the next loop moves the opposite way. In a travelling wave it is the reverse: all points have the same amplitude, and the phase changes steadily from point to point.

![A standing wave at several instants: the shape oscillates in place, with fixed nodes half a wavelength apart and antinodes between them.](../../../figures/mechanics/mechanical-waves/standing-wave.svg)

## Where the second wave comes from

Usually the second wave is a reflection of the first, as described in [reflection and transmission of waves](reflection-and-transmission-of-waves.md). The end of the medium decides where the nodes are.

- **Fixed end** at $x = 0$: the string cannot move there. The reflected wave is inverted, the sum is $2A\sin(kx)\cos(\omega t)$, and the end is a node.
- **Free end** at $x = 0$: the string must be horizontal there. The reflected wave is upright, the sum is $2A\cos(kx)\cos(\omega t)$, and the end is an antinode.

With a single reflecting end, any wavelength gives a standing wave. With two ends, the wave is reflected again and again, and the pattern must suit both. Only certain wavelengths do: the [normal modes](normal-modes-of-a-string.md), which give strings and pipes their definite notes.

## Energy: stored, not transported

For a string of tension $T$ and mass per unit length $\mu$, the kinetic and potential energies per unit length are $\frac12\mu(\partial y/\partial t)^2$ and $\frac12T(\partial y/\partial x)^2$ ([energy transport by waves](energy-transport-by-waves.md)). Inserting the standing wave, and using $Tk^2 = \mu\omega^2$,

$$
u_K = 2\mu\omega^2A^2\sin^2(kx)\sin^2(\omega t), \qquad u_P = 2\mu\omega^2A^2\cos^2(kx)\cos^2(\omega t).
$$

When the string is at its extreme shape, all the energy is potential and is concentrated near the nodes, where the string is steepest. A quarter of a period later the string is straight, and all the energy is kinetic and concentrated near the antinodes, where it moves fastest. The energy sloshes back and forth over a distance of $\lambda/4$.

The power passing a point towards $+x$ is $P = -T\,(\partial y/\partial x)(\partial y/\partial t)$, which here equals

$$
P = 4Tk\omega A^2\sin kx\cos kx\sin\omega t\cos\omega t = Tk\omega A^2\sin(2kx)\sin(2\omega t).
$$

Its average over time is zero everywhere: the two travelling waves carry equal powers in opposite directions. At nodes and antinodes $\sin 2kx = 0$, so no energy passes there at *any* time. Each quarter wavelength keeps its own fixed share.

**Check.** The average of $\sin^2kx$ and of $\cos^2kx$ over a quarter wavelength is $\frac12$, so the energy it contains is $\frac\lambda4\,\mu\omega^2A^2(\sin^2\omega t + \cos^2\omega t) = \frac14\lambda\mu\omega^2A^2$. This is constant, as it must be. It is also what two separate travelling waves would hold, each with average energy $\frac12\mu\omega^2A^2$ per unit length.

## Worked examples

**A string.** Waves of amplitude $A = 3.0\unit{mm}$ and frequency $50\unit{Hz}$ travel both ways at $20\unit{m/s}$, with a node at $x = 0$. The wavelength is $\lambda = 20/50 = 0.40\unit{m}$, so the nodes are $0.20\unit{m}$ apart. Antinodes have amplitude $6.0\unit{mm}$ and a greatest speed of $2A\omega = 0.0060\times2\pi\times50 = 1.9\unit{m/s}$. At $x = 0.05\unit{m}$, an eighth of a wavelength, the amplitude is $6.0\sin45^\circ = 4.2\unit{mm}$.

**Measuring the speed of sound.** In Kundt's tube, a tone of known frequency sets up a standing sound wave in a tube with a little fine powder in it. The moving air sweeps the powder away from the antinodes of displacement, and it gathers in heaps at the nodes. Suppose the tone is $1000\unit{Hz}$ and the distance from the first heap to the sixth is $0.858\unit{m}$. That is five spacings, not six, so $\lambda/2 = 0.858/5 = 0.1716\unit{m}$, $\lambda = 0.343\unit{m}$, and $v = \lambda f = 343\unit{m/s}$. Measuring across several nodes divides the reading error by the number of spacings.

## Partial standing waves

If only part of the wave is reflected, with amplitude $rA$ and $0 < r < 1$, the cancellation is incomplete. Split the incident wave, of amplitude $A$, into a part $rA$, which forms a true standing wave with the reflected one, and a remainder $(1 - r)A$, which travels on. Where the two waves are in step the amplitude is $A(1 + r)$; where they are opposed it is $A(1 - r)$, a minimum but not a node. The **standing-wave ratio** is

$$
S = \frac{A_\text{max}}{A_\text{min}} = \frac{1 + r}{1 - r}, \qquad\text{so}\qquad r = \frac{S - 1}{S + 1}.
$$

For $S = 2$, $r = 1/3$ and a fraction $r^2 = 1/9$ of the power is reflected. **Limits:** $r = 0$ gives $S = 1$, a pure travelling wave with the same amplitude everywhere; $r \to 1$ gives $S \to \infty$ and true nodes. Engineers use $S$ to judge how well an antenna is matched to its cable.

## Common mistakes

- **Taking the node spacing for the wavelength.** It is half a wavelength.
- **Counting nodes instead of spacings**, as in the example above.
- **Thinking that the wave stops, or that the energy is zero at a node.** The displacement is zero there, but the string is stretched most strongly.
- **Mixing up pressure and displacement in sound.** Where the air does not move, the pressure varies most: a displacement node is a pressure antinode.
- **Reading $v = \omega/k$ as the speed of the pattern.** The pattern does not move; $v$ is the speed of the two waves that form it.

## Connections

This page joins [superposition](superposition-of-waves.md) with [reflection](reflection-and-transmission-of-waves.md). It leads to the [normal modes of a string](normal-modes-of-a-string.md). The separated form, a function of $x$ times a function of $t$, is also the starting point of [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md), a general method for partial differential equations.
