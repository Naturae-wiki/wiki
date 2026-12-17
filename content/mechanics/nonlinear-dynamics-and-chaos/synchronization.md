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

Synchronization is the adjustment of the rhythms of oscillating systems through a weak interaction. Huygens noticed in 1665 that two pendulum clocks hanging from the same beam ended up swinging in step. The same phenomenon appears in flashing fireflies, pacemaker cells of the heart, arrays of Josephson junctions, lasers and generators in a power grid. It concerns self-sustained oscillators, whose motion is a stable [limit cycle](limit-cycles.md); unlike the [coupled harmonic oscillators](../oscillations/coupled-oscillators.md) of linear theory, they keep a preferred amplitude but have a free phase, and it is the phase that weak coupling can move.

## Phase reduction

On a stable limit cycle of period $T$ the state can be labelled by a phase $\theta$ that advances uniformly, $\dot\theta = \omega = 2\pi/T$. Perturbations along the cycle are neutral (they neither grow nor decay), while perturbations transverse to it decay, at a rate set by the cycle's Floquet multipliers. A weak coupling therefore has its main lasting effect on the phases. Averaging over a period, two weakly coupled oscillators with phases $\theta_1$, $\theta_2$ and natural angular frequencies $\omega_1$, $\omega_2$ obey, to lowest order in the coupling,

$$
\dot\theta_1 = \omega_1 + \frac{K}{2}\sin(\theta_2 - \theta_1), \qquad \dot\theta_2 = \omega_2 + \frac{K}{2}\sin(\theta_1 - \theta_2),
$$

where the coupling function has been simplified to its first Fourier harmonic and $K > 0$ is a coupling strength with dimensions of an angular frequency. The reduction holds when the coupling is weak compared with the rate at which the amplitude relaxes back to the cycle.

## Phase locking: the Adler equation

Subtracting the two equations gives a closed equation for the phase difference $\phi = \theta_1 - \theta_2$:

$$
\dot\phi = \Delta\omega - K\sin\phi, \qquad \Delta\omega = \omega_1 - \omega_2 .
$$

This Adler equation has fixed points where $\sin\phi^* = \Delta\omega/K$, which exist only if $|\Delta\omega|\le K$. Of the two solutions, the one with $\cos\phi^* > 0$ is stable, since the derivative of the right-hand side, $-K\cos\phi^*$, is then negative. In this **locked** state both oscillators run at the common frequency $(\omega_1 + \omega_2)/2$ with a constant phase lag $\phi^*$. For $|\Delta\omega| > K$ the phase difference slips continuously; integrating $\dd\phi/(\Delta\omega - K\sin\phi)$ over $2\pi$ shows that the slips recur with the beat frequency

$$
\Omega_\text{beat} = \sqrt{\Delta\omega^2 - K^2},
$$

which vanishes at the locking threshold as a square root, the signature of a saddle-node [bifurcation](bifurcations.md) on a circle. **Limiting case:** for $K\to 0$, $\Omega_\text{beat}\to|\Delta\omega|$, the ordinary beat of independent oscillators. For an oscillator driven by an external periodic force the same equation applies, and the locked region in the plane of detuning and forcing amplitude is a wedge, an **Arnold tongue**; further tongues, narrower, surround every rational frequency ratio $p/q$.

**Example.** Two oscillators have natural frequencies $1.00\unit{Hz}$ and $1.02\unit{Hz}$, so $\Delta\omega = 2\pi\cdot 0.02\unit{s^{-1}} = 0.1257\unit{s^{-1}}$. With $K = 0.2\unit{s^{-1}}$ they lock, with $\sin\phi^* = 0.6283$ and a lag $\phi^* = 0.679\unit{rad} = 38.9^\circ$. With $K = 0.1\unit{s^{-1}}$ they do not: $\Omega_\text{beat} = \sqrt{0.1257^2 - 0.1^2}\unit{s^{-1}} = 0.0761\unit{s^{-1}}$, so a full phase slip happens every $2\pi/0.0761 = 82.6\unit{s}$, slower than the $50\unit{s}$ beat period of the uncoupled pair.

## Many oscillators: the Kuramoto model

For $N$ oscillators with natural frequencies $\omega_i$ drawn from a distribution $g(\omega)$, Kuramoto's model couples every pair:

$$
\dot\theta_i = \omega_i + \frac{K}{N}\sum_{j=1}^N\sin(\theta_j - \theta_i).
$$

Collective order is measured by the complex order parameter $r e^{i\psi} = \frac1N\sum_j e^{i\theta_j}$, with $0\le r\le 1$; $r\approx 0$ means incoherent phases and $r = 1$ perfect synchrony. In terms of it each equation becomes $\dot\theta_i = \omega_i + Kr\sin(\psi - \theta_i)$, so each oscillator feels a mean field of strength $Kr$, and those with $|\omega_i - \Omega| < Kr$ lock to it. For $N\to\infty$ and a symmetric, unimodal $g$, incoherence is the only stationary state for $K < K_c = 2/(\pi g(0))$, with frequencies measured from the centre of $g$, and a partially synchronized state with $r > 0$ appears above $K_c$: a phase transition. For a Lorentzian $g$ of half-width $\gamma$, $K_c = 2\gamma$ and $r = \sqrt{1 - K_c/K}$, a result that can be derived exactly with the Ott–Antonsen ansatz (not reproduced here). Synchronization can also occur between chaotic systems, which then follow identical or functionally related trajectories despite their sensitivity to initial conditions.
