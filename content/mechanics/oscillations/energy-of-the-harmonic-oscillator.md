---
id: mechanics/oscillations/energy-of-the-harmonic-oscillator
title: "Energy of the harmonic oscillator"
summary: "Exchange between kinetic and potential energy in simple harmonic motion, and time averages."
prerequisites: [mechanics/oscillations/harmonic-oscillator, mechanics/work-and-energy/elastic-potential-energy]
tags: [oscillations, energy]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Energy in Vibrations\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\"."
aliases: ["energia dell'oscillatore armonico"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In simple harmonic motion energy flows back and forth between kinetic and potential form, while the total stays constant.

## Energy at each instant

For $x(t) = A\cos(\omega t + \varphi)$ with $\omega = \sqrt{k/m}$ ([harmonic oscillator](harmonic-oscillator.md)):

$$
K = \tfrac12 m\dot x^2 = \tfrac12 kA^2\sin^2(\omega t + \varphi), \qquad U = \tfrac12 kx^2 = \tfrac12 kA^2\cos^2(\omega t + \varphi)
$$

using $m\omega^2 = k$. Their sum is constant:

$$
E = K + U = \tfrac12 kA^2 = \tfrac12 m\omega^2A^2
$$

The energy is proportional to the **square of the amplitude**.

![Kinetic and potential energy of a harmonic oscillator over one period: they oscillate at twice the frequency of the motion, in opposite phase, with constant sum.](../../../figures/mechanics/oscillations/sho-energy.svg)

## Exchange

- At the turning points $x = \pm A$: all potential, $v = 0$.
- At the equilibrium $x = 0$: all kinetic, with maximum speed $v_\text{max} = \omega A$.
- Each energy oscillates at frequency $2\omega$, because $\sin^2$ and $\cos^2$ have half the period of $\sin$ and $\cos$.

From $\frac12 mv^2 + \frac12 kx^2 = \frac12 kA^2$, the speed at position $x$ is

$$
v = \omega\sqrt{A^2 - x^2}
$$

## Time averages

Over a period, $\langle\sin^2\rangle = \langle\cos^2\rangle = \frac12$, so

$$
\langle K\rangle = \langle U\rangle = \tfrac12 E
$$

This equal sharing is a special property of quadratic potentials (a case of the virial theorem). It is the reason why, in the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md), each vibrational mode of a molecule contributes $kT$ at high temperature: $\frac12kT$ kinetic and $\frac12kT$ potential.

## Phase space

In the plane $(x, p)$, with $p = m\dot x$, the energy condition $\frac{p^2}{2m} + \frac12 kx^2 = E$ is an ellipse with semi-axes $A$ and $m\omega A$, area $\pi\cdot A\cdot m\omega A = 2\pi E/\omega$. The oscillator traces this ellipse once per period. The ratio $E/\omega$ is an [adiabatic invariant](../hamiltonian-mechanics/adiabatic-invariants.md): it stays constant when the parameters change slowly.

**Example.** A $0.20\unit{kg}$ mass on a spring with $k = 80\unit{N/m}$ oscillates with amplitude $5.0\unit{cm}$. $E = \frac12\cdot80\cdot0.05^2 = 0.10\unit{J}$, $\omega = 20\unit{rad/s}$, $v_\text{max} = 1.0\unit{m/s}$; at $x = 3.0\unit{cm}$, $v = 20\sqrt{0.05^2 - 0.03^2} = 0.80\unit{m/s}$.
