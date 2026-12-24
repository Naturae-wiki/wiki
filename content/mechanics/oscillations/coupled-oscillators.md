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
Hang two equal pendulums from the same slack string and set one swinging. Its swings slowly die away, while the other, untouched, begins to move. After a while the first is at rest and the second has all the motion; then the exchange runs backwards. Nothing pushes the second pendulum except the faint tug of the first through the string. Two oscillators that influence each other are **coupled**, and between equal ones even a weak coupling, given time, moves all the energy from one to the other. The simplest model is two equal masses joined by a spring, and it already shows the two ideas that matter: the exchange of energy, and the existence of special motions in which nothing is exchanged.

## Two masses and three springs

Two masses $m$ (in $\mathrm{kg}$) slide without friction along a line. Each is tied to its own wall by a spring of stiffness $k$, and a **coupling spring** of stiffness $\kappa$ joins them (both in $\mathrm{N/m}$), as in the top part of the figure. Let $x_1$ and $x_2$ be the displacements from equilibrium, both positive to the right.

The left spring pulls mass 1 back with force $-kx_1$. The coupling spring is stretched by $x_2 - x_1$. When this is positive it pulls mass 1 to the right and mass 2 to the left, with equal and opposite forces. Hence

$$
m\ddot x_1 = -kx_1 + \kappa(x_2 - x_1), \qquad m\ddot x_2 = -kx_2 - \kappa(x_2 - x_1) .
$$

Each equation contains the other coordinate, so neither can be solved by itself.

## Two combinations that decouple

The system looks the same in a mirror that exchanges the masses, which suggests using the sum and the difference of the coordinates. Adding the equations, the coupling terms cancel. Subtracting the second from the first, they double:

$$
m(\ddot x_1 + \ddot x_2) = -k(x_1 + x_2), \qquad m(\ddot x_1 - \ddot x_2) = -k(x_1 - x_2) - 2\kappa(x_1 - x_2) .
$$

With $u = x_1 + x_2$ and $w = x_1 - x_2$, these are two separate [harmonic oscillators](harmonic-oscillator.md),

$$
\ddot u = -\omega_1^2u, \quad \omega_1 = \sqrt{\frac km}, \qquad\qquad \ddot w = -\omega_2^2w, \quad \omega_2 = \sqrt{\frac{k + 2\kappa}{m}} .
$$

Two kinds of motion are now clear.

- **In phase**, $w = 0$: the masses move together, $x_1 = x_2$. The coupling spring keeps its length and does nothing, so the frequency is that of a mass on its own spring.
- **In antiphase**, $u = 0$: the masses mirror each other, $x_1 = -x_2$. The middle of the coupling spring stays still, so each mass is attached to half of it. Half a spring is twice as stiff, hence the $2\kappa$, and the frequency is higher.

A system started in one of these patterns stays in it for ever, at a single frequency. They are the *normal modes*, and every other motion is a sum of the two.

## Energy exchange

Displace mass 1 by $A$, hold mass 2 at zero, and release both from rest. Then $u(0) = w(0) = A$ with zero velocities, so $u = A\cos\omega_1t$ and $w = A\cos\omega_2t$. Returning to $x_1 = (u + w)/2$ and $x_2 = (u - w)/2$,

$$
x_1 = \tfrac A2(\cos\omega_1t + \cos\omega_2t), \qquad x_2 = \tfrac A2(\cos\omega_1t - \cos\omega_2t) .
$$

The sum-to-product formulas, with the mean frequency $\bar\omega = (\omega_1 + \omega_2)/2$ and the splitting $\Delta\omega = \omega_2 - \omega_1$, turn these into

$$
x_1(t) = A\cos\!\left(\tfrac{\Delta\omega}{2}t\right)\cos\bar\omega t, \qquad x_2(t) = A\sin\!\left(\tfrac{\Delta\omega}{2}t\right)\sin\bar\omega t .
$$

When the coupling is weak, $\Delta\omega$ is much smaller than $\bar\omega$. Each mass then oscillates quickly at $\bar\omega$ inside a slow envelope. These are [beats](superposition-of-harmonic-motions.md), with one new feature: the envelopes are out of step. Since $\cos^2 + \sin^2 = 1$, the energy lost by one mass is what the other gains. The transfer is complete when $\Delta\omega\,t/2 = \pi/2$, that is after

$$
t_\text{ex} = \frac{\pi}{\Delta\omega} .
$$

To see how the time depends on the coupling, write $\omega_2 = \omega_1\sqrt{1 + 2\kappa/k}$ and use $\sqrt{1 + \epsilon} \approx 1 + \epsilon/2$ for $\kappa \ll k$:

$$
\Delta\omega \approx \omega_1\frac{\kappa}{k} = \frac{\kappa}{m\omega_1} .
$$

A coupling half as strong takes twice as long, but the transfer is still complete.

![Top: two masses on springs of stiffness $k$, joined by a weak coupling spring $\kappa$. Below: displacements after mass 1 alone is released from $x_1 = A$, for the numbers of the worked example. The dashed envelopes are out of step: when mass 1 is momentarily still, at 6.4 s, mass 2 swings with the full amplitude.](../../../figures/mechanics/oscillations/coupled-oscillators-energy-exchange.svg)

**Why does the energy flow one way at first?** When mass 1 leads, it pulls mass 2 a quarter of a cycle ahead of its displacement, in step with its velocity. Mass 2 is thus driven at [resonance](resonance.md) and gains energy, while its reaction works against mass 1. The roles swap once mass 1 has stopped.

## Worked example

Let $m = 1.0\unit{kg}$, $k = 100\unit{N/m}$ and $\kappa = 5.0\unit{N/m}$.

- **Mode frequencies.** $\omega_1 = \sqrt{100} = 10\unit{rad/s}$ and $\omega_2 = \sqrt{110} = 10.488\unit{rad/s}$.
- **Fast motion.** $\bar\omega = 10.244\unit{rad/s}$, a period of $0.613\unit{s}$.
- **Slow motion.** $\Delta\omega = 0.488\unit{rad/s}$, so $t_\text{ex} = \pi/0.488 = 6.44\unit{s}$, between ten and eleven fast oscillations.
- **Estimate.** $\kappa/(m\omega_1) = 0.50\unit{rad/s}$, within $2.5\,\%$ of the exact splitting.

If instead both masses are pulled $3\unit{cm}$ to the same side and released, they oscillate together at $10\unit{rad/s}$ and no energy is exchanged. Pulled to opposite sides, they oscillate at $10.488\unit{rad/s}$, again without exchange.

## When the oscillators differ

Full transfer needs *equally tuned* oscillators. Give the wall springs different stiffnesses $k_1$ and $k_2$. The modes are then no longer the simple sum and difference: each favours one of the masses, the more strongly the larger the mismatch. For weak coupling the largest fraction of the energy that reaches the second mass is

$$
\frac{E_{2,\text{max}}}{E} \approx \frac{(2\kappa)^2}{(2\kappa)^2 + (k_1 - k_2)^2} .
$$

With $\kappa = 5\unit{N/m}$ and stiffnesses $100$ and $120\unit{N/m}$ this is $100/(100 + 400) = 20\,\%$. What counts is the mismatch compared with the coupling: weakly coupled oscillators exchange energy well only if they are closely tuned.

## Checks and common mistakes

- **Dimensions.** $\kappa/(m\omega_1)$ is $[M][T]^{-2}/([M][T]^{-1}) = [T]^{-1}$, a frequency.
- **No coupling.** For $\kappa \to 0$, $\omega_2 \to \omega_1$ and $t_\text{ex} \to \infty$: mass 1 oscillates alone.
- **Rigid coupling.** For $\kappa \to \infty$, $\omega_2 \to \infty$: only the common motion is left, a mass $2m$ on stiffness $2k$, with frequency $\sqrt{k/m}$.
- **"One mode belongs to each mass."** A mode is a pattern of the whole system. Here both masses have equal amplitudes in both modes.
- **"Without coupling each mass would have one of the two frequencies."** Both would have $\omega_1$. If mass 2 is clamped, mass 1 oscillates at $\sqrt{(k + \kappa)/m}$, between the two.
- **Halving the exchange time.** The energy reaches mass 2 after $\pi/\Delta\omega$ and is back in mass 1 after $2\pi/\Delta\omega$.

## Limits and connections

Friction is absent here. With damping, the exchange is visible only if the oscillations last longer than $t_\text{ex}$. Springs that are not linear mix the modes, which then no longer keep their energies.

The same equations describe atoms joined by chemical bonds, $LC$ circuits that share magnetic flux, and pairs of quantum states. For more masses, or unequal ones, guessing the right combinations is not practical, and the systematic method is that of the [normal modes](normal-modes.md). A long chain of coupled masses becomes, in the limit, a [vibrating string](../mechanical-waves/normal-modes-of-a-string.md). Self-sustained oscillators, such as clocks on a common wall, can do something different: lock to one frequency by [synchronization](../nonlinear-dynamics-and-chaos/synchronization.md).
