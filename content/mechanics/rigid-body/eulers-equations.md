---
id: mechanics/rigid-body/eulers-equations
title: Euler's equations
summary: The equations of motion of a rigid body in its principal-axes frame, describing free rotation.
prerequisites: [mechanics/rigid-body/principal-axes-of-inertia]
tags: [rigid-body, rotation, torque-free]
aliases: [equazioni di Eulero]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In an inertial frame the rotational law is $\dd\vec L/\dd t = \vec\tau$, but the [inertia tensor](inertia-tensor.md) is constant only in axes that turn with the body. Euler's equations express the law in those body-fixed principal axes.

## Derivation

Let $\vec L$ be the angular momentum about the centre of mass (or a fixed point) and $\vec\tau$ the torque about the same point. In a frame rotating with angular velocity $\vec\omega$ (see [non-inertial frames](../kinematics/non-inertial-frames.md)), the time derivative of any vector picks up an extra term:

$$
\left(\frac{\dd\vec L}{\dd t}\right)_\text{inertial} = \left(\frac{\dd\vec L}{\dd t}\right)_\text{body} + \vec\omega\times\vec L = \vec\tau .
$$

Use axes along the principal directions, with principal moments $I_1, I_2, I_3$, so $L_a = I_a\omega_a$ with constant $I_a$. The first component of $\vec\omega\times\vec L$ is $\omega_2 L_3 - \omega_3 L_2 = (I_3 - I_2)\,\omega_2\omega_3$. Collecting the three components gives

$$
\begin{aligned}
I_1\dot\omega_1 &= (I_2 - I_3)\,\omega_2\omega_3 + \tau_1,\\
I_2\dot\omega_2 &= (I_3 - I_1)\,\omega_3\omega_1 + \tau_2,\\
I_3\dot\omega_3 &= (I_1 - I_2)\,\omega_1\omega_2 + \tau_3 .
\end{aligned}
$$

The equations are nonlinear and coupled. Without torque ($\tau_a = 0$) they conserve both the kinetic energy $K = \tfrac12\sum I_a\omega_a^2$ and the squared magnitude $L^2 = \sum I_a^2\omega_a^2$ of the angular momentum.

## Free symmetric top

Take $\tau = 0$ and $I_1 = I_2$. Then $\dot\omega_3 = 0$, so $\omega_3$ is constant, and the other two equations become

$$
\dot\omega_1 = -\Omega\,\omega_2,\qquad \dot\omega_2 = \Omega\,\omega_1,\qquad \Omega = \frac{I_3 - I_1}{I_1}\,\omega_3 .
$$

The pair $(\omega_1,\omega_2)$ rotates in the body frame at angular speed $\Omega$ with constant magnitude, so $\vec\omega$ sweeps a cone around the symmetry axis. Limiting case: for a sphere $I_3 = I_1$, giving $\Omega = 0$, and $\vec\omega$ stays fixed.

**Example.** The Earth is slightly oblate, with $(I_3 - I_1)/I_1 \approx 1/305$. If it were rigid, its rotation axis would wobble about the symmetry axis with period $2\pi/\Omega \approx 305$ sidereal days, since $\omega_3$ is essentially the spin rate. The observed wobble (the Chandler wobble) has a period near 433 days, because the real Earth is not perfectly rigid.

## Stability of rotation about a principal axis

Suppose $I_1 < I_2 < I_3$ and the body spins nearly about axis $1$, with small $\omega_2,\omega_3$. Differentiating the second equation and using the third,

$$
\ddot\omega_2 = \frac{(I_3 - I_1)(I_1 - I_2)}{I_2 I_3}\,\omega_1^2\,\omega_2 ,
$$

where the coefficient is negative, so small deviations oscillate and the motion is stable. The same steps for axis $3$ also give a negative coefficient. For axis $2$ the analogous coefficient is $(I_2-I_3)(I_1-I_2)\,\omega_2^2/(I_1 I_3)$ multiplying $\omega_1$ (or $\omega_3$), which is positive, so deviations grow exponentially. Rotation is stable about the axes of smallest and largest moment and unstable about the intermediate one. A tennis racket tossed with spin about the axis that lies in the plane of the face and is perpendicular to the handle flips over because of this.
