---
id: mechanics/oscillations/harmonic-oscillator
title: Simple harmonic oscillator
summary: A system with a linear restoring force, oscillating sinusoidally at a fixed frequency.
prerequisites: [mechanics/newtonian-dynamics/spring-force]
tags: [oscillations, harmonic, springs]
aliases: [oscillatore armonico semplice, oscillatore armonico, moto armonico semplice]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A simple harmonic oscillator is any system whose restoring force is proportional to the displacement from equilibrium. It is the most important model in physics because almost every system in stable equilibrium behaves this way for small displacements.

## Equation of motion and solution

For a mass $m$ attached to a spring of stiffness $k$, with displacement $x$ from the equilibrium position, the spring force is $F = -kx$ (Hooke's law, see [forces in mechanics](../newtonian-dynamics/forces-in-mechanics.md)). Newton's second law gives

$$
m\ddot x = -kx \quad\Longrightarrow\quad \ddot x + \omega_0^2\,x = 0, \qquad \omega_0 = \sqrt{\frac{k}{m}} .
$$

This is a linear second-order [ODE](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md) with constant coefficients. Its general solution is

$$
x(t) = A\cos(\omega_0 t + \varphi) = C\cos\omega_0 t + S\sin\omega_0 t ,
$$

where the amplitude $A$ and phase $\varphi$ (or equivalently $C$ and $S$) are fixed by the initial position $x(0)$ and velocity $v(0)$: $C = x(0)$ and $S = v(0)/\omega_0$. The angular frequency $\omega_0$ is in $\mathrm{rad/s}$, the frequency is $f = \omega_0/2\pi$ and the period is $T = 2\pi/\omega_0$. Notably, $\omega_0$ does not depend on the amplitude: this is called isochronism.

## Energy

The potential energy of the spring is $U = \tfrac12 kx^2$ and the kinetic energy is $K = \tfrac12 m\dot x^2$. Substituting the solution,

$$
E = K + U = \tfrac12 m\omega_0^2A^2\sin^2(\omega_0 t+\varphi) + \tfrac12 kA^2\cos^2(\omega_0 t+\varphi) = \tfrac12 kA^2 ,
$$

because $m\omega_0^2 = k$. The total energy is constant and proportional to the square of the amplitude. Energy flows back and forth between kinetic and potential forms twice per period. The maximum speed is $v_\text{max} = \omega_0A$, reached when passing through equilibrium, and the maximum acceleration is $\omega_0^2A$, reached at the turning points.

**Example.** A block of $m = 0.5\unit{kg}$ on a spring with $k = 200\unit{N/m}$ gives $\omega_0 = \sqrt{200/0.5} = 20\unit{rad/s}$, $f \approx 3.18\unit{Hz}$ and $T \approx 0.314\unit{s}$. For an amplitude $A = 0.05\unit{m}$, the energy is $\tfrac12(200)(0.05)^2 = 0.25\unit{J}$ and the maximum speed is $20(0.05) = 1.0\unit{m/s}$, which agrees with $\tfrac12(0.5)(1.0)^2 = 0.25\unit{J}$. Dimensional check: $[k/m] = [M][T]^{-2}/[M] = [T]^{-2}$, so $\omega_0$ has dimension $[T]^{-1}$.

## The pendulum and other examples

For a simple pendulum of length $L$ and angle $\theta$ from the vertical, the equation of motion is $\ddot\theta = -(g/L)\sin\theta$. For small angles, $\sin\theta\approx\theta$, and it becomes harmonic with $\omega_0 = \sqrt{g/L}$. A pendulum with $L = 1\unit{m}$ has $T = 2\pi\sqrt{1/9.81} \approx 2.006\unit{s}$, independent of mass. The restoring force is not exactly linear, so the period grows slightly with amplitude (see [anharmonic oscillations](anharmonic-oscillations.md)).

Other systems with the same mathematics include a mass hanging from a spring (gravity only shifts the equilibrium point), a floating object bobbing in water, a torsion pendulum with $\omega_0 = \sqrt{\kappa/I}$ ($\kappa$ the torsion constant, $I$ the moment of inertia), and an LC circuit with $\omega_0 = 1/\sqrt{LC}$. Whenever the equation $\ddot q + \omega_0^2 q = 0$ appears, the same solution applies, with only the meaning of $q$ and the expression for $\omega_0$ changing. Systems near any stable equilibrium reduce to this form, as shown in [small oscillations](small-oscillations.md).
