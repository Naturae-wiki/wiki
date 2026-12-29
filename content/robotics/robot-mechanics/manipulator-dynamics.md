---
id: robotics/robot-mechanics/manipulator-dynamics
title: "Dynamics of robot arms"
summary: "The equations of motion of an arm from the Lagrangian: inertia matrix, Coriolis and gravity terms."
prerequisites: [robotics/robot-mechanics/manipulator-jacobian, mechanics/lagrangian-mechanics/lagranges-equations]
tags: [robotics, dynamics, lagrangian, inertia-matrix]
aliases: ["dinamica dei manipolatori", "modello dinamico del robot", "matrice di inerzia del manipolatore"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lagrangian mechanics"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lagrangian_mechanics
    license: CC-BY-SA-4.0
    note: "Compared: L = T - V, Lagrange's equations with generalised forces, kinetic energy as a quadratic form with a symmetric, positive definite matrix. The robot arm itself is not treated."
  - title: "Inverse dynamics"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Inverse_dynamics
    license: CC-BY-SA-4.0
    note: "Compared: definitions of inverse and forward dynamics, joint torques computed from the motion, use of the Newton-Euler equations on a chain of linked segments."
---

Hold a heavy bag with your arm stretched out, then with the elbow bent. The shoulder works much harder in the first case. Now swing the forearm quickly: you feel the shoulder being pushed, although you did not try to move it. The torque that each joint of a robot arm must supply depends in the same way on the posture, on the speeds of all the joints and on their accelerations. The **dynamic model** of the arm collects these effects in one set of equations. It answers two questions: which torques produce a wanted motion (**inverse dynamics**), and which motion follows from given torques (**forward dynamics**).

## The equations of motion

Let $q = (q_1,\dots,q_n)$ be the joint variables and $\tau$ the column of the motor torques, in $\mathrm{N\,m}$ for revolute joints. For rigid links without friction and with no contact at the hand, the model has the form

$$
M(q)\,\ddot q + C(q,\dot q)\,\dot q + g(q) = \tau .
$$

- $M(q)$ is the **inertia matrix**, $n\times n$, in $\mathrm{kg\,m^2}$ for revolute joints. It is symmetric and depends on the posture.
- $C(q,\dot q)\,\dot q$ holds the **velocity terms**, quadratic in the joint speeds. Those with $\dot q_i^2$ are called centrifugal, those with $\dot q_i\dot q_j$, $i \ne j$, Coriolis.
- $g(q)$ holds the **gravity torques**, the derivatives of the potential energy: $g_k = \partial U/\partial q_k$.

## Derivation from the Lagrangian

**Kinetic energy.** Link $i$ has mass $m_i$, and its centre of mass moves with velocity $J_{v,i}\,\dot q$, where $J_{v,i}$ is the [Jacobian](manipulator-jacobian.md) of that point. The link turns with angular velocity $J_{\omega,i}\,\dot q$. If $I_i$ is its [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md) about the centre of mass, in base axes, the energy of translation and rotation is

$$
T = \tfrac12\,\dot q^\mathsf{T}M(q)\,\dot q , \qquad
M(q) = \sum_{i=1}^{n}\left(m_i\,J_{v,i}^\mathsf{T}J_{v,i} + J_{\omega,i}^\mathsf{T}I_i\,J_{\omega,i}\right).
$$

A moving arm made of links with mass has $T > 0$, so $M$ is positive definite and always has an inverse.

**Lagrange's equations.** The [Lagrangian](../../mechanics/lagrangian-mechanics/lagranges-equations.md) is $T - U(q)$, and the generalised forces are the motor torques. For joint $k$, $\partial T/\partial\dot q_k = \sum_j M_{kj}\dot q_j$. Its time derivative acts on $\dot q_j$ and on $M_{kj}(q)$:

$$
\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_k} = \sum_j M_{kj}\,\ddot q_j + \sum_{i,j}\frac{\partial M_{kj}}{\partial q_i}\,\dot q_i\dot q_j , \qquad
\frac{\partial T}{\partial q_k} = \frac12\sum_{i,j}\frac{\partial M_{ij}}{\partial q_k}\,\dot q_i\dot q_j .
$$

Subtract the second from the first and add $\partial U/\partial q_k$. In the first double sum $i$ and $j$ can be exchanged, so it may be replaced by the average of the two forms. The equation becomes

$$
\sum_j M_{kj}\,\ddot q_j + \sum_{i,j}c_{ijk}\,\dot q_i\dot q_j + g_k = \tau_k , \qquad
c_{ijk} = \frac12\left(\frac{\partial M_{kj}}{\partial q_i} + \frac{\partial M_{ki}}{\partial q_j} - \frac{\partial M_{ij}}{\partial q_k}\right).
$$

With $C_{kj} = \sum_i c_{ijk}\,\dot q_i$ this is the matrix form above. The velocity terms come entirely from the dependence of $M$ on the posture. If $M$ were constant, they would vanish.

## The two-link arm

Take a planar arm in a vertical plane. Link 1 has length $a_1$, mass $m_1$, centre of mass at distance $l_1$ from joint 1 and moment of inertia $I_1$ about its centre of mass; the same symbols with index 2 describe link 2. The angle $\theta_1$ is measured from the horizontal and $\theta_2$ from the extension of link 1. Write $\theta_{12} = \theta_1 + \theta_2$, and call $g_0$ the acceleration of gravity, to keep it apart from the vector $g(q)$.

The first centre of mass has speed $l_1\dot\theta_1$. The velocity of the second is the sum of two vectors, of lengths $a_1\dot\theta_1$ and $l_2(\dot\theta_1 + \dot\theta_2)$, with the angle $\theta_2$ between them. By the cosine rule

$$
v_2^2 = a_1^2\dot\theta_1^2 + l_2^2(\dot\theta_1 + \dot\theta_2)^2 + 2a_1l_2\cos\theta_2\,\dot\theta_1(\dot\theta_1 + \dot\theta_2) .
$$

Insert this in $T = \tfrac12(m_1l_1^2 + I_1)\dot\theta_1^2 + \tfrac12m_2v_2^2 + \tfrac12I_2(\dot\theta_1 + \dot\theta_2)^2$ and collect the coefficients of $\dot\theta_1^2$, $\dot\theta_1\dot\theta_2$ and $\dot\theta_2^2$:

$$
\begin{aligned}
M_{11} &= m_1l_1^2 + I_1 + I_2 + m_2(a_1^2 + l_2^2 + 2a_1l_2\cos\theta_2), \\
M_{12} &= M_{21} = I_2 + m_2(l_2^2 + a_1l_2\cos\theta_2), \\
M_{22} &= I_2 + m_2l_2^2 .
\end{aligned}
$$

Only $\theta_2$ appears, because turning the whole arm does not change its inertia. With $h = m_2a_1l_2\sin\theta_2$, the derivatives are $\partial M_{11}/\partial\theta_2 = -2h$ and $\partial M_{12}/\partial\theta_2 = -h$. The coefficients $c_{ijk}$ then give the velocity terms

$$
C\dot q = \begin{pmatrix} -h\,(2\dot\theta_1\dot\theta_2 + \dot\theta_2^2) \\ h\,\dot\theta_1^2 \end{pmatrix}.
$$

The potential energy is $U = (m_1l_1 + m_2a_1)g_0\sin\theta_1 + m_2l_2g_0\sin\theta_{12}$. Its derivatives are

$$
g_1 = (m_1l_1 + m_2a_1)g_0\cos\theta_1 + m_2l_2g_0\cos\theta_{12}, \qquad g_2 = m_2l_2g_0\cos\theta_{12} .
$$

## Worked example

Use the arm of the Jacobian page, $a_1 = 0.50\unit{m}$ and $a_2 = 0.40\unit{m}$, with uniform links of $m_1 = 4.0\unit{kg}$ and $m_2 = 3.0\unit{kg}$. Then $l_1 = 0.25\unit{m}$, $l_2 = 0.20\unit{m}$, $I_1 = m_1a_1^2/12 = 0.0833\unit{kg\,m^2}$ and $I_2 = 0.040\unit{kg\,m^2}$. At $\theta_1 = 30^\circ$, $\theta_2 = 60^\circ$

$$
M = \begin{pmatrix} 1.543 & 0.310 \\ 0.310 & 0.160 \end{pmatrix}\unit{kg\,m^2}, \qquad h = 0.260\unit{kg\,m^2} .
$$

**Inverse dynamics.** Let $\dot\theta_1 = 1.5$ and $\dot\theta_2 = -2.0\unit{rad/s}$, $\ddot\theta_1 = 2.0$ and $\ddot\theta_2 = 1.0\unit{rad/s^2}$.

| Term (N m) | Joint 1 | Joint 2 |
|---|---|---|
| inertia, $M\ddot q$ | $3.40$ | $0.78$ |
| velocity, $C\dot q$ | $0.52$ | $0.58$ |
| gravity, $g$ | $21.24$ | $0$ |
| total, $\tau$ | $25.16$ | $1.36$ |

Gravity gives nothing at the elbow because the forearm is vertical, with its weight in line with the joint.

**Forward dynamics.** Take the arm at rest with gravity compensated, and add $1\unit{N\,m}$ at the shoulder only. Then $\ddot q = M^{-1}(1, 0)^\mathsf{T} = (1.06, -2.06)\unit{rad/s^2}$. The free elbow swings backwards. With the elbow locked the shoulder would accelerate at only $1/1.543 = 0.65\unit{rad/s^2}$. The off-diagonal inertia couples the joints.

**A whole motion.** The figure shows a move from $(-30^\circ, 90^\circ)$ to $(60^\circ, 30^\circ)$ along a quintic polynomial, starting and ending at rest, in $1\unit{s}$ (see [trajectory generation](trajectory-generation.md)). If the same path is followed in a different time $T_m$, the gravity terms stay the same at each point, while the inertia and velocity terms both scale as $1/T_m^2$. In $0.6\unit{s}$ they are $2.8$ times larger: the peak of the inertia term at joint 1 rises from $13.3$ to $37.0\unit{N\,m}$ and passes the peak of gravity, $26.6\unit{N\,m}$.

![Left: the two-link arm at 30 and 60 degrees, to scale, with its angles and the weights at the centres of mass. Right: torques at the two joints during a move of 1 s, split into inertia, velocity and gravity terms. Gravity is the largest term at joint 1 throughout the move, while at joint 2 the velocity term becomes the largest near the middle.](../../../figures/robotics/robot-mechanics/two-link-arm-dynamics.svg)

## Energy check

The rate of change of the total energy must equal the power of the motors, $\dot q^\mathsf{T}\tau$. Differentiate $T + U$ and insert the equations of motion:

$$
\frac{\dd}{\dd t}(T + U) = \dot q^\mathsf{T}M\ddot q + \tfrac12\dot q^\mathsf{T}\dot M\dot q + \dot q^\mathsf{T}g
= \dot q^\mathsf{T}\tau + \tfrac12\dot q^\mathsf{T}(\dot M - 2C)\,\dot q .
$$

The last term is zero, since the definition of $C$ above makes $\dot M - 2C$ skew-symmetric. For the two-link arm

$$
\dot M - 2C = \begin{pmatrix} 0 & h(2\dot\theta_1 + \dot\theta_2) \\ -h(2\dot\theta_1 + \dot\theta_2) & 0 \end{pmatrix}.
$$

This property is used in proofs of stability with a [Lyapunov function](../../control-engineering/digital-and-nonlinear-control/lyapunov-stability.md) for robot controllers. In the example the motor power is $1.5\times25.16 - 2.0\times1.36 = 35.0\unit{W}$.

## Checks, mistakes and connections

- **Limiting case.** With $m_2 = 0$ and $I_2 = 0$ only $(m_1l_1^2 + I_1)\ddot\theta_1 + m_1l_1g_0\cos\theta_1 = \tau_1$ remains: a [physical pendulum](../../mechanics/oscillations/physical-pendulum.md) with its angle measured from the horizontal.
- **Dimensions.** $\mathrm{kg\,m^2}\times\mathrm{rad/s^2} = \mathrm{N\,m}$, and $h\dot\theta^2$ has the same units.
- **Stretched and folded.** $M_{11}$ is $1.84\unit{kg\,m^2}$ at $\theta_2 = 0$ and $0.64\unit{kg\,m^2}$ at $\theta_2 = 180^\circ$. A controller tuned in one posture may behave poorly in the other.
- **Dropping velocity terms.** They are zero at rest and small in slow motion, but here at joint 2 they are comparable with the others in a move of $1\unit{s}$.
- **Absolute and relative angles.** The formulas assume $\theta_2$ relative to link 1. With absolute angles the matrix has different entries.
- **Forgetting the drive.** A rotor of inertia $J_r$ behind a gear of ratio $N$ adds about $N^2J_r$ to the diagonal of $M$. For $J_r = 10^{-4}\unit{kg\,m^2}$ and $N = 100$ this is $1.0\unit{kg\,m^2}$, comparable with the links themselves. Friction in the gears must also be added.
- **Pushing on something.** If the hand exerts a force $\vec F$ on its surroundings, the motors must supply $J_v^\mathsf{T}\vec F$ in addition.

The model assumes rigid links and joints. Long, light arms bend, and their vibrations need further coordinates. Writing out the matrices by hand is practical for two or three joints. For longer arms programs usually compute the torques link by link from the Newton-Euler equations, without forming $M$ and $C$ explicitly. The model is the basis of computed torque in [motion and force control](robot-motion-and-force-control.md), and similar equations describe [legged robots](legged-locomotion.md).
