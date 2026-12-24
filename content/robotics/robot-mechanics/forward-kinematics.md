---
id: robotics/robot-mechanics/forward-kinematics
title: "Forward kinematics"
summary: "The pose of a robot hand from its joint angles, by chaining link transformations with Denavit-Hartenberg parameters."
prerequisites: [robotics/robot-mechanics/rigid-transformations]
tags: [robotics, kinematics, robot-arm, denavit-hartenberg]
aliases: ["cinematica diretta", "convenzione di Denavit-Hartenberg"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Denavit–Hartenberg parameters"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Denavit%E2%80%93Hartenberg_parameters
    license: CC-BY-SA-4.0
    note: "Checked the classic definitions of the four parameters, the free offset d for parallel axes, and the difference from the modified convention."
---

The motors of a robot arm know their own angles and nothing else. The task, however, is stated in terms of the hand: be at this point, pointing this way. **Forward kinematics** is the calculation that goes from the first to the second: given the value of every joint, find the position and orientation (the **pose**) of the hand. The picture to keep in mind is a chain of rulers. Standing on the base you see where the first link ends; standing there you see where the second one ends; and so on to the hand. Each step is simple, and the whole is the product of the steps.

## Chaining the links

Attach a coordinate frame to each link, from frame $0$ on the fixed base to frame $n$ on the hand. The pose of frame $i$ seen from frame $i-1$ is a [homogeneous transformation](rigid-transformations.md), a $4\times4$ matrix

$$
A_i = \begin{pmatrix} R_i & \vec p_i \\ 0 & 1 \end{pmatrix} ,
$$

where $R_i$ is a dimensionless $3\times3$ rotation matrix, whose columns are the axes of frame $i$ written in frame $i-1$, and $\vec p_i$ (in $\mathrm{m}$) is the origin of frame $i$ in frame $i-1$. If each joint has one degree of freedom, $A_i$ depends on one variable $q_i$: an angle for a revolute joint, a length for a sliding (prismatic) one.

A point with coordinates $\vec r_n$ in the hand frame has coordinates $A_n\vec r_n$ in frame $n-1$ (with a $1$ appended to the vector), then $A_{n-1}A_n\vec r_n$ in frame $n-2$, and so on. Hence

$$
T(q_1,\dots,q_n) = A_1(q_1)\,A_2(q_2)\cdots A_n(q_n) .
$$

The last column of $T$ holds the position of the hand and its upper-left block the orientation. For a serial arm the answer exists and is unique for every set of joint values. A tool bolted to the hand adds one more constant matrix on the right; a base mounted on a table adds one on the left.

## Four numbers per link

A general pose needs six numbers. The **Denavit-Hartenberg (DH) convention** places the frames so that four are enough. In the classic version:

- the axis $z_{i-1}$ lies along the axis of joint $i$;
- the axis $x_i$ lies along the common normal of $z_{i-1}$ and $z_i$, directed from the first to the second.

So $x_i$ both meets $z_{i-1}$ and is perpendicular to it. These two conditions remove two of the six freedoms. The four that remain are

| Symbol | Name | Meaning | Unit |
|---|---|---|---|
| $\theta_i$ | joint angle | from $x_{i-1}$ to $x_i$, about $z_{i-1}$ | $\mathrm{rad}$ |
| $d_i$ | offset | from the origin $i-1$ to the common normal, along $z_{i-1}$ | $\mathrm{m}$ |
| $a_i$ | link length | length of the common normal, along $x_i$ | $\mathrm{m}$ |
| $\alpha_i$ | twist | from $z_{i-1}$ to $z_i$, about $x_i$ | $\mathrm{rad}$ |

For a revolute joint $\theta_i$ is the variable and the other three are fixed by the construction of the arm. For a prismatic joint $d_i$ is the variable. If the two axes are parallel, they have infinitely many common normals and $d_i$ can be chosen freely, usually zero. If they intersect, $a_i=0$ and $x_i$ is taken perpendicular to both.

## The link matrix

To carry frame $i-1$ onto frame $i$, first turn by $\theta_i$ about $z_{i-1}$ and slide by $d_i$ along it. The $x$ axis now lies along the common normal. Then slide by $a_i$ along the new $x$ axis and turn by $\alpha_i$ about it. Each motion refers to the axes already moved, so the matrices multiply from left to right. With $c$ and $s$ for cosine and sine,

$$
A_i =
\begin{pmatrix} c\theta_i & -s\theta_i & 0 & 0 \\ s\theta_i & c\theta_i & 0 & 0 \\ 0 & 0 & 1 & d_i \\ 0 & 0 & 0 & 1 \end{pmatrix}
\begin{pmatrix} 1 & 0 & 0 & a_i \\ 0 & c\alpha_i & -s\alpha_i & 0 \\ 0 & s\alpha_i & c\alpha_i & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} .
$$

Multiplying row by column gives

$$
A_i = \begin{pmatrix}
c\theta_i & -s\theta_i\,c\alpha_i & s\theta_i\,s\alpha_i & a_i\,c\theta_i \\
s\theta_i & c\theta_i\,c\alpha_i & -c\theta_i\,s\alpha_i & a_i\,s\theta_i \\
0 & s\alpha_i & c\alpha_i & d_i \\
0 & 0 & 0 & 1
\end{pmatrix} .
$$

The entry in row 1, column 4, for example, is $c\theta_i\cdot a_i$: the link of length $a_i$ projected on the old $x$ axis.

## Worked example: an arm with three joints

The arm in the figure turns about a vertical axis at the base, then bends at a shoulder and an elbow whose axes are horizontal and parallel. Its table is

| Link | $\theta_i$ | $d_i$ | $a_i$ | $\alpha_i$ |
|---|---|---|---|---|
| 1 | $\theta_1$ | $0.40\unit{m}$ | $0$ | $+90^\circ$ |
| 2 | $\theta_2$ | $0$ | $0.50\unit{m}$ | $0$ |
| 3 | $\theta_3$ | $0$ | $0.40\unit{m}$ | $0$ |

![A three-joint arm drawn to scale at 30, 60 and -45 degrees. Left: the vertical plane that contains the arm, with the horizontal reach $r$ and the height of the hand. The elbow angle is measured from the extension of the upper arm, and it is negative because the forearm turns clockwise from it. Right: the same arm from above, where the base angle splits the reach into its two horizontal components.](../../../figures/robotics/robot-mechanics/forward-kinematics-three-joint-arm.svg)

Joints 2 and 3 have parallel axes, so their angles simply add. Write $c_1=\cos\theta_1$, $c_{23}=\cos(\theta_2+\theta_3)$ and so on. The product of the last two matrices is

$$
A_2A_3 = \begin{pmatrix} c_{23} & -s_{23} & 0 & a_2c_2 + a_3c_{23} \\ s_{23} & c_{23} & 0 & a_2s_2 + a_3s_{23} \\ 0&0&1&0 \\ 0&0&0&1 \end{pmatrix} .
$$

Since $\cos 90^\circ=0$ and $\sin 90^\circ=1$, multiplying on the left by $A_1$ gives

$$
T = \begin{pmatrix}
c_1c_{23} & -c_1s_{23} & s_1 & c_1 r \\
s_1c_{23} & -s_1s_{23} & -c_1 & s_1 r \\
s_{23} & c_{23} & 0 & d_1 + a_2s_2 + a_3s_{23} \\
0&0&0&1
\end{pmatrix}, \qquad r = a_2c_2 + a_3c_{23} .
$$

Take $\theta_1=30^\circ$, $\theta_2=60^\circ$, $\theta_3=-45^\circ$, so that $\theta_2+\theta_3=15^\circ$. The horizontal reach is

$$
r = 0.50\cos60^\circ + 0.40\cos15^\circ = 0.2500 + 0.3864 = 0.6364\unit{m} ,
$$

and the hand is at

$$
\begin{aligned}
x &= 0.6364\cos30^\circ = 0.551\unit{m}, \qquad y = 0.6364\sin30^\circ = 0.318\unit{m}, \\
z &= 0.40 + 0.50\sin60^\circ + 0.40\sin15^\circ = 0.40 + 0.4330 + 0.1035 = 0.937\unit{m} .
\end{aligned}
$$

The first column of $T$ is the direction of the forearm, $(0.837,\ 0.483,\ 0.259)$. It rises at $15^\circ$ above the horizontal, since $\sin15^\circ=0.259$.

The same formulas show how joint errors reach the hand. Turning the shoulder alone by $0.1^\circ$ ($1.75\times10^{-3}\unit{rad}$) moves the hand by that angle times its distance from the shoulder axis, $0.832\unit{m}$, which is $1.5\unit{mm}$. For the elbow the distance is $0.40\unit{m}$ and the shift $0.7\unit{mm}$. In this posture an error near the base costs more than the same error at the elbow.

## Checks, mistakes and connections

- **Known postures.** With all angles zero the formula gives $(0.90,\ 0,\ 0.40)\unit{m}$, the arm stretched out horizontally at shoulder height. With $\theta_2=90^\circ$ and the others zero it gives $(0,\ 0,\ 1.30)\unit{m}$, the arm pointing straight up. Testing such postures quickly reveals a wrong sign in the table.
- **Dimensions.** Rotation entries are pure numbers, and every term of the last column is a length times pure numbers.
- **Columns.** The first three columns of $T$ must be perpendicular unit vectors. If they are not, there is an arithmetic slip.
- **Order of the product.** Matrices do not commute in general: $A_1A_2$ and $A_2A_1$ describe different arms.
- **Mixing conventions.** In the *modified* DH convention frame $i$ sits on the axis of joint $i$, and the elementary motions come in a different order. A table made for one convention and used in the other matrix gives wrong poses. Always check which one a data sheet uses.
- **Encoder zero.** The zero of the motor sensor need not be the DH zero, so a constant offset must often be added to $\theta_i$.

The model assumes rigid links and exactly known parameters. Real links bend and real dimensions differ slightly from the drawing, so accurate robots are calibrated: the parameters are adjusted until the computed poses match measured ones. DH parameters behave badly here when two axes are almost parallel, because a tiny tilt makes the common normal jump far along the axes. Other descriptions of the chain are then preferred.

The opposite question, which angles bring the hand to a given pose, is [inverse kinematics](inverse-kinematics.md). It is harder, because there may be several solutions or none. Differentiating the pose with respect to the joint variables gives the [manipulator Jacobian](manipulator-jacobian.md), which relates joint speeds to the velocity of the hand. When only the orientation of the hand has to be stored or interpolated, [unit quaternions](quaternions-for-rotations.md) are a compact alternative to the rotation block.
