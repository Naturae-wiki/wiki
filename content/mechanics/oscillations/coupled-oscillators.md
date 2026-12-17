---
id: mechanics/oscillations/coupled-oscillators
title: Coupled oscillators
summary: Several oscillators linked by springs or other interactions, exchanging energy between them.
prerequisites: [mechanics/oscillations/harmonic-oscillator]
tags: [oscillations, coupling, beats]
aliases: [oscillatori accoppiati]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When two oscillators interact, the motion of one influences the other and energy passes back and forth between them. The simplest case is two equal masses coupled by a spring, and it shows all the essential features.

## Two coupled masses

Two masses $m$ move along a line. Each is tied to a wall by a spring of stiffness $k$, and they are joined to each other by a spring of stiffness $\kappa$ (the coupling spring). With $x_1, x_2$ the displacements from equilibrium, the coupling spring is stretched by $x_2 - x_1$ and the equations of motion are

$$
m\ddot x_1 = -kx_1 + \kappa(x_2 - x_1), \qquad m\ddot x_2 = -kx_2 - \kappa(x_2 - x_1).
$$

Each equation contains the other coordinate, so they are coupled. Adding and subtracting them decouples the system. For the sum $u = x_1+x_2$ and the difference $w = x_1 - x_2$,

$$
\ddot u = -\frac{k}{m}\,u, \qquad \ddot w = -\frac{k+2\kappa}{m}\,w .
$$

Each is a [harmonic oscillator](harmonic-oscillator.md), with angular frequencies

$$
\omega_1 = \sqrt{\frac{k}{m}}, \qquad \omega_2 = \sqrt{\frac{k+2\kappa}{m}} .
$$

In the first mode ($w=0$) the masses move together and the coupling spring is never stretched, so the frequency is the uncoupled one. In the second ($u=0$) they move in opposite directions and the coupling spring adds stiffness $2\kappa$. Limiting check: for $\kappa\to0$, $\omega_2\to\omega_1$ and the oscillators are independent.

## Beats and energy transfer

The general motion is a superposition of the two modes. Start with mass 1 displaced by $A$ and both at rest. Then $u = w = A\cos$ terms combine into

$$
x_1(t) = A\cos\!\left(\tfrac{\omega_1+\omega_2}{2}t\right)\cos\!\left(\tfrac{\omega_2-\omega_1}{2}t\right), \qquad
x_2(t) = A\sin\!\left(\tfrac{\omega_1+\omega_2}{2}t\right)\sin\!\left(\tfrac{\omega_2-\omega_1}{2}t\right).
$$

For weak coupling, $\kappa\ll k$, the difference $\omega_2-\omega_1\approx\kappa/(m\omega_1)$ is small, so each mass oscillates quickly at the mean frequency under a slowly varying envelope. The envelopes are out of step: when mass 1 has lost all its amplitude, mass 2 has the full amplitude. The energy is fully transferred from one to the other after a time $\pi/(\omega_2-\omega_1)$, and then flows back, giving the beats.

**Example.** Let $m = 1\unit{kg}$, $k = 100\unit{N/m}$ and $\kappa = 5\unit{N/m}$. Then $\omega_1 = 10\unit{rad/s}$ and $\omega_2 = \sqrt{110}\approx 10.49\unit{rad/s}$. The fast oscillation has mean frequency $10.24\unit{rad/s}$ and the energy of mass 1 passes entirely to mass 2 after $\pi/0.488\approx 6.4\unit{s}$, compared with an oscillation period of only $0.61\unit{s}$. The weak-coupling estimate $\omega_2-\omega_1\approx 5/(1\cdot10) = 0.5\unit{rad/s}$ agrees with the exact $0.488\unit{rad/s}$.

## Physical meaning

Coupled oscillators model molecules (atoms joined by bonds), pairs of pendula on a common support, coupled $LC$ circuits and the coupled modes of a crystal lattice. Two features are general: the uncoupled frequency splits into several frequencies, and the energy exchange rate is set by the coupling strength, here $\omega_2-\omega_1\propto\kappa$ for weak coupling. The independent patterns found above are the [normal modes](normal-modes.md) of the system, and for $N$ masses there are $N$ of them.
