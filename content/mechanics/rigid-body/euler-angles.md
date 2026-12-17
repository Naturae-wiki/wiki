---
id: mechanics/rigid-body/euler-angles
title: Euler angles
summary: Three angles specifying the orientation of a rigid body relative to a fixed frame.
prerequisites: [mechanics/rigid-body/rigid-body-kinematics]
tags: [rigid-body, rotation, orientation]
aliases: [angoli di Eulero]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A rigid body with one point fixed has three rotational degrees of freedom, so its orientation can be given by three numbers. Euler angles are the standard choice for problems with an axis of symmetry, such as the top.

## Definition

Let $(x,y,z)$ be fixed axes and $(x_1,x_2,x_3)$ axes attached to the body, with $x_3$ along the symmetry axis and the origins coinciding. Start with the two sets aligned and perform three successive rotations:

1. rotate by $\phi$ about the fixed $z$ axis;
2. rotate by $\theta$ about the new $x$ axis (the **line of nodes**);
3. rotate by $\psi$ about the new $z$ axis, which is now the body axis $x_3$.

In this convention $\theta\in[0,\pi]$ is the angle between $z$ and $x_3$, $\phi\in[0,2\pi)$ is the azimuth of the line of nodes, and $\psi\in[0,2\pi)$ is the spin of the body about its own axis. The matrix converting fixed-frame components into body-frame components is the product of the three elementary rotations, $R = R_z(\psi)\,R_x(\theta)\,R_z(\phi)$.

## Angular velocity

The rates $\dot\phi$, $\dot\theta$, $\dot\psi$ are directed along the fixed $z$ axis, the line of nodes and the body axis $x_3$ respectively. Projecting them onto the body axes gives

$$
\begin{aligned}
\omega_1 &= \dot\phi\,\sin\theta\,\sin\psi + \dot\theta\,\cos\psi,\\
\omega_2 &= \dot\phi\,\sin\theta\,\cos\psi - \dot\theta\,\sin\psi,\\
\omega_3 &= \dot\phi\,\cos\theta + \dot\psi .
\end{aligned}
$$

With principal moments $I_1 = I_2$ and $I_3$, the rotational kinetic energy of a symmetric top becomes

$$
K = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 ,
$$

which is the starting point for the [symmetric top](symmetric-top.md).

**Example.** Let $\theta = 60^\circ$, $\dot\theta = 0$, $\dot\phi = 2\unit{rad/s}$ and $\dot\psi = 3\unit{rad/s}$. Then $\omega_3 = 2(0.5) + 3 = 4\unit{rad/s}$ and $\omega_1^2 + \omega_2^2 = \dot\phi^2\sin^2\theta = 4(0.75) = 3\unit{rad^2/s^2}$, so $|\vec\omega| = \sqrt{3 + 16} \approx 4.36\unit{rad/s}$. As a check, adding the two rotations about their own axes gives $|\vec\omega|^2 = \dot\phi^2 + \dot\psi^2 + 2\dot\phi\dot\psi\cos\theta = 4 + 9 + 6 = 19$, in agreement.

## Singularities and other conventions

When $\theta = 0$ or $\pi$ the line of nodes is undefined, since the $z$ and $x_3$ axes coincide, and only $\phi + \psi$ (or $\phi - \psi$) matters. This is **gimbal lock**: the map from angles to orientations is not one-to-one there, and $\dot\phi,\dot\psi$ are not individually fixed by $\vec\omega$. Limiting check: at $\theta = 0$ the formulas give $\omega_3 = \dot\phi + \dot\psi$, the sum of two rotations about the same axis.

Other conventions exist, such as rotations about $z$, then $y$, then $z$, or the aerospace yaw-pitch-roll sequence. The names of the angles and the formulas change, but the structure is the same. For numerical work, rotation matrices or quaternions avoid the singularity (see the [rotation group $SO(3)$](../../algebra/lie-groups-and-lie-algebras/so3-group.md)).
