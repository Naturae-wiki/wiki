---
id: mechanics/rigid-body/precession-and-nutation
title: Precession and nutation
summary: The slow turning of a spin axis about a fixed direction, and the superposed nodding oscillation.
prerequisites: [mechanics/rigid-body/symmetric-top]
tags: [rigid-body, rotation, top]
aliases: [precessione e nutazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A spinning top does not fall over when tilted: its axis turns slowly about the vertical (precession), often with a small superposed nodding (nutation). Both follow from the [symmetric top](symmetric-top.md) equations.

## Precession of a fast top

Consider a top with spin $\omega_3$ about its figure axis, moment of inertia $I_3$ about that axis, mass $M$, and centre of mass at distance $l$ from the pivot, with the axis tilted by $\theta$ from the vertical. If the spin is fast, the angular momentum is almost entirely along the axis: $\vec L \approx I_3\omega_3\,\hat n$, with $\hat n$ the unit vector along the axis. Gravity exerts a horizontal torque about the pivot of magnitude $\tau = Mgl\sin\theta$. Since $\dd\vec L/\dd t = \vec\tau$ is perpendicular to $\vec L$, the tip of $\vec L$ moves horizontally, on a circle of radius $L\sin\theta$ at angular rate $\Omega_p$:

$$
L\sin\theta\,\Omega_p = Mgl\sin\theta \quad\Longrightarrow\quad \Omega_p = \frac{Mgl}{I_3\,\omega_3} .
$$

The result is independent of $\theta$ and inversely proportional to the spin. Exact steady precession satisfies a quadratic equation in $\Omega_p$ whose slow root is this expression to leading order in $Mgl\,I_1/(I_3\omega_3)^2$.

**Example.** A toy top has $M = 0.1\unit{kg}$, $l = 0.05\unit{m}$, $I_3 = 8\times10^{-5}\unit{kg\,m^2}$ and $\omega_3 = 200\unit{rad/s}$ ($\approx 32\unit{Hz}$). Then $\Omega_p = (0.1)(9.81)(0.05)/\left[(8\times10^{-5})(200)\right] = 0.04905/0.016 \approx 3.07\unit{rad/s}$, a period of about $2.05\unit{s}$. Doubling the spin halves the precession rate. Dimensional check: $[M][L]^2[T]^{-2}$ over $[M][L]^2[T]^{-1}$ gives $[T]^{-1}$.

## Nutation

The tilt $\theta$ obeys the one-dimensional problem with effective potential $V_\text{eff}(\theta)$ described for the symmetric top, so in general $\theta$ oscillates between two turning angles. For a fast top the oscillation is small and nearly harmonic, with frequency

$$
\omega_n \approx \frac{I_3\,\omega_3}{I_1},
$$

where $I_1$ is the moment of inertia about an axis through the pivot perpendicular to the figure axis. This is far faster than the precession, since $\omega_n/\Omega_p = (I_3\omega_3)^2/(I_1 Mgl)\gg1$. In the example above, taking $I_1 = 3\times10^{-4}\unit{kg\,m^2}$ (which exceeds $Ml^2 = 2.5\times10^{-4}\unit{kg\,m^2}$, as it must) gives $\omega_n = (8\times10^{-5})(200)/(3\times10^{-4}) \approx 53\unit{rad/s}$, about 17 times the precession rate.

The nodding is the sign that the top started with some tilt velocity. If the top is released at rest with its axis at tilt $\theta_0$ and spinning, the axis first falls, as gravity pulls it down, before the gyroscopic effect turns it sideways: the path of the axis then forms cusps. If instead it is given just the precession rate $\Omega_p$ at launch, the nutation disappears and the motion is steady.

## Sleeping top

A top spinning exactly upright ($\theta = 0$) is a possible steady motion. Linearising $V_\text{eff}$ near $\theta = 0$ shows it is stable only if the spin is large enough:

$$
\omega_3^2 > \frac{4 I_1 Mgl}{I_3^2} .
$$

For the toy top above ($M=0.1\unit{kg}$, $l=0.05\unit{m}$, $I_3=8\times10^{-5}\unit{kg\,m^2}$, $I_1=3\times10^{-4}\unit{kg\,m^2}$) the right-hand side is $4(3\times10^{-4})(0.04905)/(8\times10^{-5})^2 \approx 9.2\times10^3\unit{rad^2/s^2}$, so the threshold is about $96\unit{rad/s}$. Friction slows the spin until this threshold is crossed, and the top starts to wobble and then falls. Limiting case: for $g \to 0$ the threshold vanishes and any spin is stable, as in the torque-free top.
