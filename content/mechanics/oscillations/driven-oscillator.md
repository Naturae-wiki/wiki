---
id: mechanics/oscillations/driven-oscillator
title: Driven oscillator
summary: An oscillator under a periodic external force, settling to steady motion at the driving frequency.
prerequisites: [mechanics/oscillations/damped-oscillator]
tags: [oscillations, driven, steady-state]
aliases: [oscillatore forzato, oscillazioni forzate]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Light and Matter
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Resonance section: steady-state amplitude A = F_m/(m sqrt((w^2-w0^2)^2 + w0^2 w^2/Q^2)) checked against the form given here."
---

A [damped oscillator](damped-oscillator.md) pushed by an external periodic force does not stay in its natural motion: after a transient, it follows the driving force at the driving frequency, with an amplitude and phase fixed by the system and the drive.

## Equation and structure of the solution

Let a mass $m$ have natural frequency $\omega_0 = \sqrt{k/m}$ and damping rate $\beta = b/2m$, and let it be driven by $F_0\cos\omega t$, where $F_0$ is the force amplitude and $\omega$ the driving angular frequency. Then

$$
\ddot x + 2\beta\,\dot x + \omega_0^2\,x = \frac{F_0}{m}\cos\omega t .
$$

The equation is linear and inhomogeneous, so its general solution is a particular solution plus any solution of the homogeneous equation. The homogeneous part is the damped free motion, which decays as $e^{-\beta t}$ and is called the transient. What remains at late times is the steady state, determined only by the drive and independent of the initial conditions.

## Steady-state amplitude and phase

Write the drive as the real part of $(F_0/m)\,e^{i\omega t}$ and look for $x = \mathrm{Re}\,[\,\tilde A\,e^{i\omega t}]$. Substitution gives $\left(\omega_0^2 - \omega^2 + 2i\beta\omega\right)\tilde A = F_0/m$. Taking the modulus and the argument of the complex amplitude $\tilde A$,

$$
x(t) = A(\omega)\cos(\omega t - \delta), \qquad
A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\beta^2\omega^2}}, \qquad
\tan\delta = \frac{2\beta\omega}{\omega_0^2 - \omega^2},
$$

where $\delta\in[0,\pi]$ is the phase lag of the response behind the force. Three limits are instructive:

- For $\omega\ll\omega_0$ the oscillator follows the force: $A\to F_0/(m\omega_0^2) = F_0/k$ (the static displacement) and $\delta\to0$.
- For $\omega = \omega_0$ the amplitude is $F_0/(2m\beta\omega_0)$ and $\delta = \pi/2$: the velocity is in phase with the force.
- For $\omega\gg\omega_0$ the mass cannot keep up: $A\to F_0/(m\omega^2)$ and $\delta\to\pi$, so the motion is opposite to the force.

## Energy balance and worked example

On average over one cycle, the power delivered by the force equals the power dissipated by friction, $\langle P\rangle = \tfrac12 b\,\omega^2A^2$. The transient dies out and the energy of the oscillator stays constant, with the drive replacing exactly what friction removes.

**Example.** Use $m = 0.5\unit{kg}$, $k = 200\unit{N/m}$ ($\omega_0 = 20\unit{rad/s}$), $b = 0.1\unit{kg/s}$ ($\beta = 0.1\unit{s^{-1}}$) and $F_0 = 0.1\unit{N}$. The static displacement is $F_0/k = 5\times10^{-4}\unit{m}$. At $\omega = 10\unit{rad/s}$, $A = 0.2/\sqrt{300^2 + 4(0.01)(100)} \approx 6.67\times10^{-4}\unit{m}$ with $\delta\approx0.38^\circ$, only $33\%$ above the static value. At $\omega = 20\unit{rad/s}$, $A = 0.2/(2\cdot0.1\cdot20) = 0.05\unit{m}$, a hundred times the static value, with $\delta = 90^\circ$. At $\omega = 30\unit{rad/s}$, $A \approx 4.0\times10^{-4}\unit{m}$ with $\delta\approx179.3^\circ$. The resonant peak is discussed in [resonance](resonance.md).

Dimensional check: $F_0/m$ has dimension $[L][T]^{-2}$ and the square root has $[T]^{-2}$, so $A$ has dimension $[L]$.
