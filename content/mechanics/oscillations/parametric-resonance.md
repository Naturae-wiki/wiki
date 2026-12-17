---
id: mechanics/oscillations/parametric-resonance
title: "Parametric resonance"
summary: "Growth of oscillations when a parameter is modulated at twice the natural frequency."
prerequisites: [mechanics/oscillations/driven-oscillator]
tags: [oscillations, resonance, nonlinear]
aliases: [risonanza parametrica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An oscillator can be made to grow not by pushing it but by periodically changing one of its **parameters**, such as the length of a pendulum or the stiffness of a spring. Growth is strongest when the parameter is modulated at **twice** the natural frequency. This is **parametric resonance**.

## The Mathieu equation

Modulate the restoring constant of an oscillator:

$$
\ddot x + \omega_0^2\left[1 + h\cos(\Omega t)\right]x = 0
$$

with $h \ll 1$. This is the Mathieu equation. Unlike the driven oscillator it has no driving term: if $x = 0$ initially it stays zero. But for some $\Omega$ any small initial disturbance grows exponentially.

## Instability at Ω ≈ 2ω₀

Try $x = a(t)\cos(\omega_0t) + b(t)\sin(\omega_0t)$ with slowly varying $a$, $b$ and $\Omega = 2\omega_0 + \epsilon$. Averaging over the fast oscillation, the products $\cos(\Omega t)\cos(\omega_0t)$ contain terms at the frequency $\omega_0$ that act like a self-generated push. The result is exponential growth $a, b \propto e^{st}$ with

$$
s^2 = \left(\frac{h\omega_0}{4}\right)^2 - \left(\frac{\epsilon}{2}\right)^2
$$

Growth occurs for $|\epsilon| < h\omega_0/2$: a band of driving frequencies around $2\omega_0$ whose width is proportional to $h$. Narrower instability bands also exist near $\Omega = 2\omega_0/n$ for $n = 2, 3, \dots$.

![Instability region of the Mathieu equation near $\Omega = 2\omega_0$: inside the tongue small oscillations grow exponentially, outside they stay bounded.](../../../figures/mechanics/oscillations/mathieu-tongue.svg)

## With damping

Damping $\gamma\dot x$ raises the threshold: growth requires $h > 2\gamma/\omega_0 = 2/Q$. Once the amplitude is large, nonlinearity limits it.

## Examples

- **Playground swing.** A child "pumps" a swing by standing up at the extremes and squatting at the bottom, which changes the effective pendulum length twice per oscillation.
- **Botafumeiro.** The giant incense burner of Santiago de Compostela is swung to large amplitudes by monks pulling the rope rhythmically, shortening and lengthening the pendulum.
- **Faraday waves.** A tray of liquid shaken vertically at frequency $\Omega$ develops surface standing waves at $\Omega/2$.
- **Stabilization.** Parametric driving can also stabilize: a pendulum whose pivot vibrates rapidly up and down can stay upright (the Kapitza pendulum).
- **Engineering.** Parametric resonance can damage ships rolling in waves and cables of bridges; parametric amplifiers exploit it to amplify weak signals with very low noise.
