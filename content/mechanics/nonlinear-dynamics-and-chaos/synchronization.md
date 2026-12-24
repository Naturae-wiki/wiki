---
id: mechanics/nonlinear-dynamics-and-chaos/synchronization
title: Synchronization
summary: Self-sustained oscillators adjusting their rhythms through weak coupling to a common frequency, described by phase equations such as the Adler and Kuramoto models.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/limit-cycles]
tags: [synchronization, oscillations, dynamical-systems]
aliases: [sincronizzazione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In 1665 Christiaan Huygens, ill in bed, noticed that two of his pendulum clocks hung from a common support always ended up swinging in exact opposition, and returned to it within half an hour when disturbed. The tiny motion of the support was enough to make them agree. **Synchronization is the adjustment of the rhythms of self-sustained oscillators, through a weak interaction, to a common frequency.** Fireflies flashing together, pacemaker cells in the heart and generators on a power grid do the same. The picture to keep in mind is two runners on a circular track, each with a preferred speed, each willing to speed up or slow down a little to stay with the other. If their speeds are close enough, they run together.

## Only the phase matters

The oscillators in question are not the [coupled oscillators](../oscillations/coupled-oscillators.md) of linear theory, whose amplitudes are arbitrary. Each has a source of energy and moves on a stable [limit cycle](limit-cycles.md). A push that changes its amplitude is forgotten; a push along the cycle is not, since it only shifts the timing. Weak coupling therefore acts, in the long run, on the timing alone.

Describe the position on the cycle by a **phase** $\theta$, in radians, defined so that it advances uniformly in the absence of coupling: $\dot\theta = \omega$, where $\omega = 2\pi/T$ is the natural angular frequency in $\mathrm{rad/s}$ and $T$ the period. For two oscillators with a weak mutual influence, averaging over a period leaves a dependence on the phase difference only. Keeping its first harmonic, the simplest choice, gives

$$
\dot\theta_1 = \omega_1 + \frac K2\sin(\theta_2 - \theta_1), \qquad \dot\theta_2 = \omega_2 + \frac K2\sin(\theta_1 - \theta_2) .
$$

The **coupling strength** $K > 0$ is measured in $\mathrm{s^{-1}}$. The oscillator that is behind is hurried and the one ahead held back. This description requires $K$ to be small compared with the rate at which amplitudes recover.

## Two oscillators: the Adler equation

Let $\phi = \theta_1 - \theta_2$ be the phase difference and $\Delta\omega = \omega_1 - \omega_2$ the **detuning**. Subtracting the two equations,

$$
\dot\phi = \Delta\omega - K\sin\phi .
$$

**Locked.** A constant $\phi^*$ needs $\sin\phi^* = \Delta\omega/K$, which is possible only if

$$
|\Delta\omega|\le K .
$$

There are then two solutions in each turn. The derivative of the right-hand side is $-K\cos\phi^*$, so the one with $\cos\phi^* > 0$ is stable and the other unstable. Adding the two original equations, the coupling cancels, and $\dot\theta_1 + \dot\theta_2 = \omega_1 + \omega_2$. In the locked state both oscillators therefore run at the mean frequency $(\omega_1 + \omega_2)/2$, with a constant lag $\phi^*$.

**Slipping.** If $|\Delta\omega| > K$, $\dot\phi$ never vanishes and the phase difference keeps growing, but unevenly. The time for one extra turn is

$$
T_\text{slip} = \int_0^{2\pi}\frac{\dd\phi}{|\Delta\omega| - K\sin\phi} = \frac{2\pi}{\sqrt{\Delta\omega^2 - K^2}} ,
$$

a standard integral. The average difference of the actual frequencies is thus $\Omega = \sqrt{\Delta\omega^2 - K^2}$. It falls to zero as a square root at the edge of locking, where the stable and the unstable solution merge in a saddle-node [bifurcation](bifurcations.md).

![Two oscillators with a detuning of 0.02 Hz. Left: phase difference against time. Without coupling it grows steadily (dotted); with $K = 0.1$ per second it pauses and then slips by a full turn, again and again; with $K = 0.2$ per second it stops at a constant value. Right: actual frequency difference against detuning, both divided by $K$. It is zero throughout the shaded interval; the two dots are the two couplings on the left.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/phase-locking.svg)

## Worked example: two nearly equal rhythms

Two oscillators have natural frequencies of $1.02$ and $1.00\unit{Hz}$, so $\Delta\omega = 2\pi\times0.02 = 0.1257\unit{s^{-1}}$. Uncoupled, one gains a full cycle on the other every $50\unit{s}$.

**With $K = 0.2\unit{s^{-1}}$** they lock, since $0.1257 < 0.2$. The lag satisfies $\sin\phi^* = 0.628$, so $\phi^* = 0.679\unit{rad} = 38.9^\circ$, or $0.108$ of a turn, and both run at $1.01\unit{Hz}$. A small deviation from $\phi^*$ dies out at the rate $K\cos\phi^* = 0.156\unit{s^{-1}}$, that is in about $6.4\unit{s}$.

**With $K = 0.1\unit{s^{-1}}$** they do not lock. $\Omega = \sqrt{0.1257^2 - 0.1^2} = 0.0761\unit{s^{-1}}$ and a slip occurs every $2\pi/0.0761 = 82.6\unit{s}$. The coupling fails to hold them together but slows the drift. In the figure most of each interval is spent near $\phi = 90^\circ$, where $K\sin\phi$ is largest and the two almost lock.

**Checks.** For $K\to0$, $\Omega\to|\Delta\omega|$, the ordinary beat. $K$, $\omega$ and $\Omega$ all have dimension $[T]^{-1}$. For $\Delta\omega = 0$ any positive $K$ gives $\phi^* = 0$: identical oscillators always lock.

## Following an external rhythm

An oscillator can also be **entrained** by a periodic force that it does not affect, as the daily rhythm of the body is by light. The phase of the oscillator relative to the force obeys the same Adler equation, with $K$ proportional to the strength of the force. In a plot of force strength against driving frequency the locked states fill a wedge with its tip at the natural frequency, an **Arnold tongue**. Narrower tongues start at other rational ratios, where the oscillator completes $p$ cycles during $q$ cycles of the force.

## Many oscillators: the Kuramoto model

Let $N$ oscillators have natural frequencies $\omega_i$ spread according to a density $g(\omega)$, symmetric about a single central peak, and let every pair interact:

$$
\dot\theta_i = \omega_i + \frac KN\sum_{j=1}^N\sin(\theta_j - \theta_i) .
$$

Measure the agreement by the **order parameter** $re^{i\psi} = \frac1N\sum_je^{i\theta_j}$, the average of unit arrows pointing at the phases. $r$ is near $0$ if they are scattered and $1$ if they coincide. Multiplying by $e^{-i\theta_i}$ and taking the imaginary part turns the sum into $r\sin(\psi - \theta_i)$, so

$$
\dot\theta_i = \omega_i + Kr\sin(\psi - \theta_i) .
$$

Each oscillator follows an Adler equation, driven by the average of all. Measure frequencies from the centre of $g$ and set $\psi = 0$. Oscillators with $|\omega|\le Kr$ lock at $\sin\theta = \omega/(Kr)$; the others drift, and by symmetry contribute nothing to $r$ for large $N$. The locked ones must produce the very $r$ that holds them. With $\omega = Kr\sin\theta$, $\dd\omega = Kr\cos\theta\,\dd\theta$,

$$
r = \int_{-Kr}^{Kr}\cos\theta\;g(\omega)\,\dd\omega = Kr\int_{-\pi/2}^{\pi/2}\cos^2\theta\;g(Kr\sin\theta)\,\dd\theta .
$$

Either $r = 0$, or $r$ can be cancelled. Letting $r\to0$ then gives $1 = K g(0)\,\pi/2$, the **critical coupling**

$$
K_\text{c} = \frac{2}{\pi g(0)} .
$$

Below it the crowd is incoherent; above it a synchronized group appears and grows, as in a phase transition. For a Lorentzian density of half-width $\Gamma$, $g(0) = 1/(\pi\Gamma)$, so $K_\text{c} = 2\Gamma$, and the integral gives $r = \sqrt{1 - K_\text{c}/K}$. A simulation of $2000$ oscillators with $\Gamma = 0.5$, their frequencies spaced regularly according to $g$ rather than drawn at random, gave $r = 0.577$ at $K = 1.5$ and $0.707$ at $K = 2$, equal to the formula to three digits.

## Common mistakes and connections

- **"Synchronized means in step."** It means equal frequency and a constant phase difference. Huygens's clocks were in opposition.
- **Confusing it with resonance.** A resonating object merely responds to the drive and stops when the drive does. A synchronized oscillator has a rhythm of its own.
- **Using phase equations for strong coupling.** Then amplitudes change too, and the oscillation may even stop.

This page builds on [limit cycles](limit-cycles.md). Coupled chaotic systems can also synchronize, following the same irregular path although each depends sensitively on its start, as [Lyapunov exponents](lyapunov-exponents.md) describe.
