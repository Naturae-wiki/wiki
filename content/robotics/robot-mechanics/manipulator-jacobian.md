---
id: robotics/robot-mechanics/manipulator-jacobian
title: "Manipulator Jacobian and singularities"
summary: "The matrix that maps joint speeds to hand velocity and hand forces to joint torques, and the postures where it loses rank."
prerequisites: [robotics/robot-mechanics/forward-kinematics, mechanics/lagrangian-mechanics/virtual-work-principle]
tags: [robotics, jacobian, singularity, statics]
aliases: ["jacobiano geometrico", "singolarità cinematiche", "cinematica differenziale"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Singularity Avoidance in Inverse Kinematics: A Unified Treatment of Classical and Learning-based Methods"
    author: "Vishnu Rudrasamudram, Hariharasudan Malaichamee"
    url: https://arxiv.org/abs/2604.13405
    license: CC-BY-4.0
    note: "Checked in section II: velocity map through J, rank condition for a singularity, manipulability, growth of joint speeds."
---

Stretch your arm out straight and try to push your hand further away from the shoulder. You cannot, although every joint is free to turn. Bend the elbow a little and the motion becomes possible again, but the elbow must turn fast to move the hand slowly. The **manipulator Jacobian** describes this quantitatively. It is a table of answers to a simple question asked of one joint at a time: if this joint alone turns at unit speed, with what velocity does the hand move? The motion of the whole arm is the sum of these contributions. Where the contributions no longer cover all directions, the arm is in a **singularity**.

## Definition

Let $q=(q_1,\dots,q_n)$ be the joint variables, angles in $\mathrm{rad}$ or displacements in $\mathrm{m}$. [Forward kinematics](forward-kinematics.md) gives the position $\vec p(q)$ of the hand, in $\mathrm{m}$. By the chain rule

$$
\dot{\vec p} = \sum_{i=1}^{n}\frac{\partial\vec p}{\partial q_i}\,\dot q_i = J_v(q)\,\dot q .
$$

The matrix $J_v$ has three rows and $n$ columns, and column $i$ is $\partial\vec p/\partial q_i$. The hand also has an angular velocity $\vec\omega$, in $\mathrm{rad/s}$, which is linear in the joint speeds as well: $\vec\omega = J_\omega(q)\,\dot q$. Stacking the two gives the **geometric Jacobian**, with six rows:

$$
\begin{pmatrix} \dot{\vec p} \\ \vec\omega \end{pmatrix} = J(q)\,\dot q , \qquad
J = \begin{pmatrix} J_v \\ J_\omega \end{pmatrix} .
$$

For a revolute joint the entries of $J_v$ are lengths, in $\mathrm{m}$ (strictly $\mathrm{m/rad}$), and those of $J_\omega$ are pure numbers. The Jacobian depends on the posture, so it must be recomputed as the arm moves.

## Building the columns

There is no need to differentiate long products of matrices. Let joint $i$ have the unit axis $\hat z_{i-1}$ and pass through the point $\vec p_{i-1}$, both read from the partial products of the link matrices and written in base coordinates. Freeze all the other joints.

**Revolute joint.** Everything beyond the joint turns as one rigid body about its axis, with angular velocity $\dot q_i\hat z_{i-1}$. A point of a rotating rigid body has velocity equal to the angular velocity crossed with the arm from the axis to the point. Therefore

$$
\text{column } i = \begin{pmatrix} \hat z_{i-1}\times(\vec p-\vec p_{i-1}) \\ \hat z_{i-1} \end{pmatrix} .
$$

**Prismatic joint.** Everything beyond the joint slides along the axis without turning, so the column is $\hat z_{i-1}$ on top and zero below.

Velocities and angular velocities relative to successive links add, so with all the joints moving the columns are summed, each multiplied by its own $\dot q_i$.

For a planar arm with two revolute joints, links $a_1$ and $a_2$, and $\hat z$ out of the plane, use $\hat z\times(x,y)=(-y,x)$. The arm vector from joint 1 to the hand is $(x,y)$, and the one from joint 2 is $a_2(\cos\theta_{12},\sin\theta_{12})$, with $\theta_{12}=\theta_1+\theta_2$. Hence

$$
J_v = \begin{pmatrix}
-a_1\sin\theta_1-a_2\sin\theta_{12} & -a_2\sin\theta_{12} \\
a_1\cos\theta_1+a_2\cos\theta_{12} & a_2\cos\theta_{12}
\end{pmatrix} .
$$

Its determinant is

$$
\begin{aligned}
\det J_v &= -a_2\cos\theta_{12}\,(a_1\sin\theta_1+a_2\sin\theta_{12}) + a_2\sin\theta_{12}\,(a_1\cos\theta_1+a_2\cos\theta_{12}) \\
&= a_1a_2\,(\sin\theta_{12}\cos\theta_1-\cos\theta_{12}\sin\theta_1) = a_1a_2\sin\theta_2 .
\end{aligned}
$$

It does not contain $\theta_1$: turning the whole arm about its base cannot change how well it moves.

![Left: a two-link arm at 30 and 60 degrees with the two columns of its Jacobian drawn at the hand. Each is perpendicular to the line from its joint to the hand and proportional to the length of that line. Right: the velocities the hand can reach when the joint speeds satisfy $\dot\theta_1^2+\dot\theta_2^2=1$ in units of rad/s, for three elbow angles. As the arm straightens the ellipse collapses to a segment perpendicular to the arm.](../../../figures/robotics/robot-mechanics/jacobian-velocity-ellipses.svg)

## Singularities

A posture is **singular** when the rank of $J$ is lower than the largest rank its shape allows, which is the smaller of its numbers of rows and columns. For a square Jacobian this means $\det J=0$. Then some hand velocity cannot be produced by any joint speeds, and some non-zero combination of joint speeds leaves the hand at rest for an instant.

For the two-link arm the condition is $\sin\theta_2=0$: the arm is straight ($\theta_2=0$) or folded back ($\theta_2=180^\circ$). Both columns are then perpendicular to the same line, and no radial velocity is available. These are singularities at the *boundary* of the workspace. In arms with more joints there are also *internal* ones. A common case is a wrist in which two axes line up: two motors then produce the same rotation, and one direction of rotation is lost.

How close is a posture to being singular? For joint speeds on the unit circle, the hand velocities trace an ellipse whose semi-axes are the **singular values** of $J_v$, the square roots of the [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $J_vJ_v^\mathsf{T}$. The smallest one, $\sigma_\text{min}$, says how fast the hand moves in its worst direction. The product of the singular values, $w=\sqrt{\det(J_vJ_v^\mathsf{T})}$, is called the **manipulability**; for a square matrix it equals $|\det J_v|$.

## Forces and torques

The same matrix carries forces in the opposite direction. Let the hand push on its surroundings with force $\vec F$, in $\mathrm{N}$, while the motors supply the joint torques $\tau$, in $\mathrm{N\,m}$. Neglect friction and weight. The surroundings push back on the hand with $-\vec F$. By the [principle of virtual work](../../mechanics/lagrangian-mechanics/virtual-work-principle.md), equilibrium requires for every virtual displacement $\delta q$

$$
\tau^\mathsf{T}\delta q - \vec F^\mathsf{T}\delta\vec p = \left(\tau^\mathsf{T}-\vec F^\mathsf{T}J_v\right)\delta q = 0 .
$$

Since $\delta q$ is arbitrary, the bracket vanishes, and transposing it gives

$$
\tau = J_v^\mathsf{T}\,\vec F .
$$

No inverse appears, so the formula holds at singular postures too. There a force along the lost direction needs no torque at all: the structure carries it. This is why a straight leg supports the body with little effort at the knee.

## Worked example

Take $a_1=0.50\unit{m}$, $a_2=0.40\unit{m}$, $\theta_1=30^\circ$, $\theta_2=60^\circ$. The forearm is vertical and the hand is at $(0.433,\ 0.650)\unit{m}$. Then

$$
J_v = \begin{pmatrix} -0.650 & -0.400 \\ 0.433 & 0 \end{pmatrix}\unit{m}, \qquad \det J_v = 0.20\sin60^\circ = 0.173\unit{m^2} .
$$

**Velocity.** With $\dot\theta_1=0.50\unit{rad/s}$ and $\dot\theta_2=-0.20\unit{rad/s}$ the hand moves at

$$
\begin{aligned}
\dot x &= -0.650\times0.50+0.400\times0.20 = -0.245\unit{m/s}, \\
\dot y &= 0.433\times0.50 = 0.217\unit{m/s} .
\end{aligned}
$$

**Force.** To press down with $\vec F=(0,-20)\unit{N}$ the motors must supply $\tau_1=0.433\times(-20)=-8.7\unit{N\,m}$ and $\tau_2=0$. The force acts along the vertical forearm, so its line passes through the elbow and has no moment there.

**Near the singularity.** Keep $\theta_1=30^\circ$ and ask for a hand velocity of $0.10\unit{m/s}$ directed away from the base. Solving $J_v\dot q=\dot{\vec p}$ gives

| $\theta_2$ | $\sigma_\text{min}$ | $\dot\theta_1$ | $\dot\theta_2$ |
|---|---|---|---|
| $60^\circ$ | $0.203\unit{m}$ | $0.19\unit{rad/s}$ | $-0.45\unit{rad/s}$ |
| $10^\circ$ | $0.035\unit{m}$ | $1.15\unit{rad/s}$ | $-2.58\unit{rad/s}$ |
| $5^\circ$ | $0.018\unit{m}$ | $2.29\unit{rad/s}$ | $-5.16\unit{rad/s}$ |

From $10^\circ$ to $5^\circ$ the speeds double, as expected from a determinant proportional to $\sin\theta_2$. A controller that insists on the hand velocity would soon exceed the limits of the motors.

## Checks, mistakes and connections

- **Dimensions.** $\mathrm{m}\times\mathrm{rad/s}$ gives $\mathrm{m/s}$, and $\mathrm{m}\times\mathrm{N}$ gives $\mathrm{N\,m}$.
- **Power balance.** $\tau^\mathsf{T}\dot q=\vec F^\mathsf{T}J_v\dot q=\vec F^\mathsf{T}\dot{\vec p}$: without friction, the power of the motors equals the power delivered by the hand.
- **Finite differences.** Increase one joint angle by $0.001\unit{rad}$, recompute the position and divide the change by $0.001$. The result must be close to the corresponding column.
- **Radians.** The columns assume joint speeds in $\mathrm{rad/s}$. Degrees per second give velocities about 57 times too large.
- **One frame at a time.** Axes, points and velocities must all be written in the same frame, and the velocity refers to one chosen point of the hand. Changing the tool length changes the Jacobian.
- **Mixed units.** The six-row matrix contains lengths and pure numbers, so its singular values and manipulability depend on the unit of length. Compare them only within the position rows, only within the rotation rows, or after scaling with a chosen length.
- **Sign of the force.** With $\vec F$ defined as the force *on* the hand, the formula becomes $\tau=-J_v^\mathsf{T}\vec F$.

A singularity is a property of the mechanism, not of the coordinates chosen in a program. It limits instantaneous motion, to first order: a straight arm can still fold, but the hand starts inwards with zero speed. The model also ignores the bending of links and the play in the gears.

The Jacobian drives the numerical methods of [inverse kinematics](inverse-kinematics.md), enters the kinetic energy in the [dynamics of robot arms](manipulator-dynamics.md), and turns desired contact forces into motor torques in [motion and force control](robot-motion-and-force-control.md).
