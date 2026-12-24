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
How would you tell someone, over the phone, exactly how a book is lying in your hands? Its position takes three numbers, and its orientation three more. Euler angles are one way of choosing those three. The idea is to start with the book in a standard position and give three turns that bring it to the one you want. They suit bodies with an axis, such as a spinning top, especially well. One angle says how far the axis leans, one says towards which side, and one says how far the body has turned about its own axis.

## Why three angles

Attach three perpendicular unit vectors to the body. Their nine components in the fixed frame form a $3\times3$ matrix $R$. The vectors have unit length (three conditions) and are perpendicular in pairs (three more), so only $9 - 6 = 3$ numbers are free. The possible matrices are the rotations of the [group $SO(3)$](../../algebra/lie-groups-and-lie-algebras/so3-group.md), and Euler angles are coordinates on it, as latitude and longitude are on a sphere. They share the weakness of latitude and longitude, too: at the poles the coordinates break down.

## Definition

Let $x, y, z$ be fixed axes and $x_1, x_2, x_3$ axes attached to the body, with the same origin. If the body is symmetric, $x_3$ is its symmetry axis. Start with the two sets aligned and make three turns, all counterclockwise as seen from the tip of the axis used:

1. by $\phi$ about the $z$ axis, which takes the $x$ axis to a line $N$ in the horizontal plane;
2. by $\theta$ about $N$, which tilts the third axis from $z$ to $x_3$;
3. by $\psi$ about $x_3$, which takes $N$ to $x_1$.

![The three turns that define the Euler angles. In each panel the axis of the turn is the thick red arrow, the dashed axes are those before the turn and the blue solid ones those after it. The line of nodes $N$, reached in the first step, is the axis of the second.](../../../figures/mechanics/rigid-body/euler-angles-steps.svg)

The line $N$, where the planes $xy$ and $x_1x_2$ meet, is the **line of nodes**. The angle between $z$ and $x_3$ is $\theta$, from $0$ to $\pi$. The other two, $\phi$ and $\psi$, run through a full turn, from $0$ to $2\pi$. Angles are in radians in all formulas below.

## The rotation matrix

A turn of the axes by an angle $\alpha$ about the third or the first axis changes components by the matrices

$$
R_z(\alpha) = \begin{pmatrix}\cos\alpha & \sin\alpha & 0\\ -\sin\alpha & \cos\alpha & 0\\ 0 & 0 & 1\end{pmatrix}, \qquad
R_x(\alpha) = \begin{pmatrix}1 & 0 & 0\\ 0 & \cos\alpha & \sin\alpha\\ 0 & -\sin\alpha & \cos\alpha\end{pmatrix} .
$$

The first turn acts first, so it stands on the right: $R = R_z(\psi)\,R_x(\theta)\,R_z(\phi)$. This matrix turns fixed-frame components of a vector into body components. Multiplying out, with $c$ for cosine and $s$ for sine,

$$
R = \begin{pmatrix}
c_\psi c_\phi - s_\psi c_\theta s_\phi & c_\psi s_\phi + s_\psi c_\theta c_\phi & s_\psi s_\theta\\
-s_\psi c_\phi - c_\psi c_\theta s_\phi & -s_\psi s_\phi + c_\psi c_\theta c_\phi & c_\psi s_\theta\\
s_\theta s_\phi & -s_\theta c_\phi & c_\theta
\end{pmatrix} .
$$

Each row is one body axis written in the fixed frame. The last row says that the symmetry axis points along $(\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$. It does not contain $\psi$, as it should not: turning the body about $x_3$ leaves $x_3$ in place. The last column gives the fixed $z$ axis as seen from the body.

**Example.** For $\phi = 30^\circ$, $\theta = 60^\circ$, $\psi = 45^\circ$ the last row is $(0.433, -0.750, 0.500)$. Its length is $\sqrt{0.1875 + 0.5625 + 0.25} = 1$. The axis leans $60^\circ$ from the vertical, and its horizontal part is $90^\circ$ behind the line of nodes, which points at $30^\circ$ from $x$.

## Angular velocity

Dynamics needs the [angular velocity](../kinematics/angular-velocity-vector.md) $\vec\omega$, in $\mathrm{rad/s}$, in terms of the rates of the angles. If only $\phi$ changed, the body would turn about $z$; if only $\theta$ changed, about $N$; if only $\psi$ changed, about $x_3$. Angular velocities add as vectors, so

$$
\vec\omega = \dot\phi\,\vers{z} + \dot\theta\,\vers{N} + \dot\psi\,\vers{x}_3 .
$$

These three directions are not all perpendicular to one another. To get components along the body axes, resolve each one. The last column of $R$ gives $\vers{z} = (s_\theta s_\psi, s_\theta c_\psi, c_\theta)$. The line $N$ lies in the plane of $x_1$ and $x_2$, at an angle $\psi$ behind $x_1$, so $\vers{N} = (c_\psi, -s_\psi, 0)$. And $\vers{x}_3 = (0, 0, 1)$. Adding up,

$$
\begin{aligned}
\omega_1 &= \dot\phi\,\sin\theta\,\sin\psi + \dot\theta\,\cos\psi,\\
\omega_2 &= \dot\phi\,\sin\theta\,\cos\psi - \dot\theta\,\sin\psi,\\
\omega_3 &= \dot\phi\,\cos\theta + \dot\psi .
\end{aligned}
$$

For a body with principal moments $I_1 = I_2$ and $I_3$, in $\mathrm{kg\,m^2}$, the sum of the first two squares is simple, because the mixed terms cancel: $\omega_1^2 + \omega_2^2 = \dot\phi^2\sin^2\theta + \dot\theta^2$. The kinetic energy, in joules, is therefore

$$
K = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 ,
$$

with no $\phi$ and no $\psi$ in it. This is the starting point for the [symmetric top](symmetric-top.md).

**Worked example.** Let $\theta = 60^\circ$ stay fixed, with $\dot\phi = 2\unit{rad/s}$ and $\dot\psi = 3\unit{rad/s}$. Then $\omega_3 = 2\times0.5 + 3 = 4\unit{rad/s}$ and $\omega_1^2 + \omega_2^2 = 4\times0.75 = 3\unit{rad^2/s^2}$, so $|\vec\omega| = \sqrt{3 + 16} = 4.36\unit{rad/s}$. **Check:** adding the two vectors directly, with $60^\circ$ between them, gives $|\vec\omega|^2 = \dot\phi^2 + \dot\psi^2 + 2\dot\phi\dot\psi\cos\theta = 4 + 9 + 6 = 19$, the same. Note that $\omega_3$ is $4$, not $3\unit{rad/s}$: the slow turn about the vertical contributes to the spin about the axis.

## Gimbal lock

When $\theta = 0$ the axes $z$ and $x_3$ coincide. Turns by $\phi$ and $\psi$ are then turns about the same line: only $\phi + \psi$ has a meaning, and there is no line of nodes. At $\theta = \pi$ only $\phi - \psi$ does. Solving the equations above for the rates shows what happens nearby:

$$
\dot\phi = \frac{\omega_1\sin\psi + \omega_2\cos\psi}{\sin\theta} .
$$

A modest rotation of $0.1\unit{rad/s}$ about an axis across $x_3$ requires at most $\dot\phi = 0.12\unit{rad/s}$ at $\theta = 60^\circ$, but up to $5.7\unit{rad/s}$ at $\theta = 1^\circ$. This is **gimbal lock**. Nothing violent happens to the body; it is the coordinates that fail. In a real set of three gimbal rings, though, two of the axes line up, and the mechanism cannot follow a turn about the missing direction.

## Conventions and common mistakes

- **Mixing conventions.** This page uses the order $z$, $x$, $z$. Quantum mechanics usually prefers $z$, $y$, $z$, and aircraft use yaw, pitch and roll about three different axes, which lock at a pitch of $90^\circ$. Some books swap the names $\phi$ and $\psi$. Always check before copying a formula.
- **Changing the order.** Finite rotations do not commute. After $\phi = 90^\circ$ and $\theta = 90^\circ$ the third axis points along $x$. Turning first about the fixed $z$ and then about the *fixed* $x$ axis, instead of about $N$, leaves it along $-y$. State both the order and the axes.
- **Treating the angles as a vector.** The rates combine like vectors only when each is multiplied by its own axis.
- **Averaging or interpolating angles.** This gives strange paths near $\theta = 0$. Computer graphics and spacecraft software use rotation matrices or *quaternions*, which have no singular points.

## Connections

Euler angles supply the three rotational coordinates counted in [rigid body kinematics](rigid-body-kinematics.md), and serve as [generalized coordinates](../lagrangian-mechanics/generalized-coordinates.md) in Lagrangian mechanics. [Euler's equations](eulers-equations.md) give $\omega_1, \omega_2, \omega_3$ without any angles; the relations above are then integrated to find how the body lies in space. The rates have a direct meaning for a top: $\dot\phi$ is the precession and $\dot\theta$ the nutation ([precession and nutation](precession-and-nutation.md)), while $\dot\psi$ is the turning about the figure axis.
