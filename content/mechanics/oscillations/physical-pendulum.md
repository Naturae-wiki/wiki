---
id: mechanics/oscillations/physical-pendulum
title: "Physical pendulum"
summary: "Oscillations of a rigid body about a fixed axis, with the reduced length."
prerequisites: [mechanics/oscillations/simple-pendulum, mechanics/rigid-body/parallel-axis-theorem]
tags: [oscillations, pendulum, rigid-body]
aliases: [pendolo fisico, pendolo composto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **physical pendulum** is any rigid body swinging under gravity about a fixed horizontal axis that does not pass through its center of mass: a swinging door, a leg in walking, a clock pendulum with a heavy rod.

## Equation of motion

Let $d$ be the distance from the pivot to the center of mass and $I$ the [moment of inertia](../rigid-body/moment-of-inertia.md) about the pivot. Gravity acts at the center of mass, with torque $-Mgd\sin\theta$. From [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md):

$$
I\ddot\theta = -Mgd\sin\theta
$$

For small angles,

$$
\omega_0 = \sqrt{\frac{Mgd}{I}}, \qquad T = 2\pi\sqrt{\frac{I}{Mgd}}
$$

For a point mass, $I = Md^2$ and this reduces to the [simple pendulum](simple-pendulum.md).

## Equivalent length

A physical pendulum has the same period as a simple pendulum of length

$$
L_\text{eq} = \frac{I}{Md} = d + \frac{I_\text{cm}}{Md}
$$

using the [parallel axis theorem](../rigid-body/parallel-axis-theorem.md). The point at distance $L_\text{eq}$ from the pivot along the line through the center of mass is the **centre of oscillation**; it coincides with the [centre of percussion](../rigid-body/angular-impulse.md). If the body is pivoted at the centre of oscillation instead, the period is the same (Huygens' reversibility), the principle of Kater's reversible pendulum used to measure $g$ precisely.

## Examples

**Uniform rod** of length $\ell$ pivoted at one end: $I = \frac13 M\ell^2$, $d = \ell/2$, so $L_\text{eq} = \frac23\ell$ and $T = 2\pi\sqrt{2\ell/(3g)}$. A $1.0\unit{m}$ rod swings with $T \approx 1.64\unit{s}$.

**Hoop** of radius $R$ hung on a nail: $I = 2MR^2$, $d = R$, $L_\text{eq} = 2R$. It swings like a simple pendulum as long as its diameter.

## Period as a function of the pivot position

With $I_\text{cm} = Mk^2$ ($k$ the radius of gyration), $L_\text{eq} = d + k^2/d$. As the pivot approaches the center of mass, $L_\text{eq} \to \infty$ and the period grows without limit; far away, $L_\text{eq} \approx d$. The period is **minimum** at $d = k$, where $L_\text{eq} = 2k$.

![Period of a physical pendulum as a function of the distance $d$ between pivot and center of mass: it diverges at $d \to 0$ and is minimum at $d = k$, the radius of gyration.](../../../figures/mechanics/oscillations/physical-pendulum-period.svg)

## Walking

A leg swings roughly as a physical pendulum from the hip. Its natural period sets a comfortable walking pace: taller people, with longer legs, naturally walk with longer, slower strides.
