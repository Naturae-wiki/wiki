---
id: robotics/robot-mechanics/robot-arms-and-degrees-of-freedom
title: "Robot arms and degrees of freedom"
summary: "Links, joints and mobility, serial and parallel robots, workspace, repeatability and accuracy."
prerequisites: [mechanics/rigid-body/rigid-body-kinematics]
tags: [robotics, degrees-of-freedom, mobility, workspace]
aliases: [gradi di libertà di un robot, bracci robotici, spazio di lavoro]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Degrees of freedom (mechanics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Degrees_of_freedom_(mechanics)"
    license: "CC-BY-SA-4.0"
    note: "Checked: definition, six freedoms of a rigid body, constraints c = 6 - f (space) and 3 - f (plane) per joint, serial arm with six one-freedom joints."
---

Stretch out your hand and touch a point on the table. Now keep the fingertip there and move your elbow: the hand stays, the arm changes. A robot arm raises the same questions. How many independent motions does it have, how many does the task need, and which points can it reach? The picture to keep in mind is a chain of rigid pieces connected by hinges and slides. Each joint left free adds a motion, each closed loop in the chain takes motions away, and the count that remains is the number of **degrees of freedom**.

## Links, joints and configuration

A **link** is a rigid piece of the robot. A **joint** connects two links and allows only some relative motions between them. The number of independent relative motions is the freedom $f$ of the joint.

| Joint | Motion allowed | $f$ |
|---|---|---|
| revolute (R) | rotation about one axis | $1$ |
| prismatic (P) | sliding along one axis | $1$ |
| universal (U) | rotation about two crossing axes | $2$ |
| spherical (S) | rotation about any axis through a point | $3$ |

The **configuration** of a robot is the information that fixes the position of all its points. Its number of degrees of freedom, or **mobility** $M$, is the least number of independent parameters needed to specify the configuration. It is a pure number. For an open chain the natural parameters are the joint variables: angles $\theta_i$ in $\mathrm{rad}$ for revolute joints, displacements in $\mathrm{m}$ for prismatic ones.

The hand, or **end effector**, is a rigid body, and a free [rigid body](../../mechanics/rigid-body/rigid-body-kinematics.md) has six degrees of freedom: three for position, three for orientation. An arm therefore needs at least six to place its hand in an arbitrary pose. With more than six it is **redundant**, like the human arm, usually modelled with seven: the hand can stay still while the elbow moves.

## Counting mobility

Let a mechanism have $N$ links, *including the fixed base*, and $J$ joints, where joint $i$ has freedom $f_i$. Let $m = 6$ for motion in space and $m = 3$ for motion in a plane.

1. Without joints, each of the $N - 1$ moving links has $m$ freedoms, so there are $m(N-1)$ in all.
2. A joint that leaves $f_i$ relative motions forbids the other $m - f_i$. It imposes $m - f_i$ constraints.
3. If all the constraints are independent, subtract them:

$$
M = m(N-1) - \sum_{i=1}^{J}(m - f_i) = m(N - 1 - J) + \sum_{i=1}^{J} f_i .
$$

This is the **Chebychev-Grübler-Kutzbach formula**. Two kinds of robot follow from it.

**Serial robots** are open chains: base, joint, link, joint, link, up to the hand. Each joint brings one new link, so $N = J + 1$, the first term vanishes and $M = \sum f_i$. Six revolute joints give $M = 6$.

**Parallel robots** join the base to a moving platform through several legs, which form closed loops. In the Gough-Stewart platform each of six legs has a universal joint at the base, a motorised slide, and a spherical joint at the platform. Each leg has two parts, so $N = 2 + 12 = 14$, $J = 18$ and $\sum f_i = 6(2 + 1 + 3) = 36$:

$$
M = 6(14 - 1 - 18) + 36 = 6 .
$$

Eighteen joints leave six freedoms, one for each motorised slide. The other twelve joints are passive.

The two designs trade different qualities. In a serial arm each motor near the base usually carries the links and motors after it, and errors of the joints add along the chain, but the reach is large. In a parallel robot the motors can sit on or near the base and the legs share the load, which favours stiffness and speed, but the legs limit the workspace.

## Workspace

The **reachable workspace** is the set of points the hand can reach in at least one orientation. The **dexterous workspace** is the part reachable in every orientation; it is contained in the first and may be empty.

Take a planar arm with two revolute joints and link lengths $l_1$, $l_2$. With $\theta_1$ measured from the $x$ axis and $\theta_2$ from the direction of the first link, the tip is at

$$
x = l_1\cos\theta_1 + l_2\cos(\theta_1 + \theta_2), \qquad y = l_1\sin\theta_1 + l_2\sin(\theta_1 + \theta_2).
$$

Square and add. The squares give $l_1^2 + l_2^2$, and the cross terms give $2l_1l_2$ times $\cos\theta_1\cos(\theta_1+\theta_2) + \sin\theta_1\sin(\theta_1+\theta_2) = \cos\theta_2$. The distance $r$ of the tip from the base axis obeys

$$
r^2 = l_1^2 + l_2^2 + 2l_1l_2\cos\theta_2 .
$$

It depends on the elbow angle alone. Since $-1 \le \cos\theta_2 \le 1$, we get $|l_1 - l_2| \le r \le l_1 + l_2$. If both joints can turn fully, the first sweeps this interval around the base and the workspace is a ring.

![Left: a planar arm with links of 0.40 m and 0.30 m (thick line) and the ring its tip can reach if both joints turn fully. The dotted line is a second posture with the same tip position. Right: five invented landing points for one commanded point. They lie close together, inside the dashed repeatability circle, but far from the command.](../../../figures/robotics/robot-mechanics/planar-arm-workspace.svg)

## Accuracy and repeatability

Send the arm many times to the same commanded point, from the same direction, and measure where it stops. **Accuracy** is the distance between the commanded point and the mean of the points reached. **Repeatability** describes how tightly those points cluster about their own mean. The usual figure, defined in the standard ISO 9283, is $\bar l + 3s$, where $\bar l$ is the mean distance of the points from their centre and $s$ the standard deviation of those distances. Both quantities are lengths, normally quoted in $\mathrm{mm}$, and a smaller value is better.

They correspond to [systematic and random errors](../../experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md). Wrong link lengths, joint zeros or bending under load shift every attempt in the same way and spoil accuracy. Backlash, friction and sensor noise vary between attempts and spoil repeatability. A robot taught by leading it to a point and recording its joint angles needs only repeatability. A robot sent to coordinates computed from a drawing or a camera needs accuracy too.

## Worked example

Let $l_1 = 0.40\unit{m}$, $l_2 = 0.30\unit{m}$, $\theta_1 = 30^\circ$ and $\theta_2 = 60^\circ$, as in the figure.

- **Mobility.** $N = 3$, $J = 2$ and $m = 3$ give $M = 3(3 - 1 - 2) + 2 = 2$. The arm can choose the position of its tip but not also the orientation of its last link.
- **Tip.** $x = 0.40\cos30^\circ + 0.30\cos90^\circ = 0.346\unit{m}$ and $y = 0.40\sin30^\circ + 0.30\sin90^\circ = 0.500\unit{m}$. Then $x^2 + y^2 = 0.370\unit{m^2}$, equal to $0.16 + 0.09 + 0.24\cos60^\circ$, so $r = 0.608\unit{m}$.
- **Workspace.** The radii are $0.10\unit{m}$ and $0.70\unit{m}$, and the area is $\pi(0.70^2 - 0.10^2) = 1.51\unit{m^2}$. If a stop limits the elbow to $|\theta_2| \le 150^\circ$, the inner radius grows to $\sqrt{0.25 + 0.24\cos150^\circ} = 0.205\unit{m}$.
- **Joint errors.** With the arm straight, an error of $0.01^\circ = 1.75\times10^{-4}\unit{rad}$ in the first joint moves the tip by $0.70\unit{m}\times1.75\times10^{-4} = 0.12\unit{mm}$. The same error in the second moves it by $0.05\unit{mm}$. If they have the same sign they add to $0.17\unit{mm}$.
- **Test.** The five invented points in the figure have their mean at $(0.80, 0.57)\unit{mm}$ from the command, so the accuracy is $0.98\unit{mm}$. Their distances from the mean have $\bar l = 0.046\unit{mm}$ and $s = 0.011\unit{mm}$, so the repeatability is $0.08\unit{mm}$, about twelve times smaller. A real test uses many more attempts.

## Checks, mistakes and connections

- **Limiting cases.** With no joints ($N = 1$, $J = 0$) the formula gives $M = 0$: only the base is left. For $l_1 = l_2$ the inner radius is zero and the ring becomes a full disc.
- **Using $m = 6$ for a planar loop.** A planar four-bar linkage has $N = 4$ and $J = 4$. With $m = 3$, $M = 3(-1) + 4 = 1$, which is right. With $m = 6$ the formula gives $6(-1) + 4 = -2$, yet the linkage moves. Its parallel axes make some of the constraints repeat one another, against the assumption of step 3. In general the formula gives a lower bound on the mobility.
- **Forgetting the base.** $N$ includes the fixed link.
- **Counting joints instead of useful freedoms.** Six joints do not guarantee six freedoms of the hand. Six revolute joints with parallel axes move it only in a plane, where it has three. Even a good arm loses a direction of motion in special postures, studied with the [manipulator Jacobian](manipulator-jacobian.md).
- **Reading repeatability as accuracy.** Data sheets often quote only the first. Calibration can improve accuracy, but it does not reduce the scatter.

The model treats links as rigid and joints as free of play. It also ignores obstacles and collisions of the arm with itself, which remove configurations: finding paths among them is the task of [motion planning](../perception-and-navigation/sampling-based-motion-planning.md). In the language of mechanics, the joint variables of an open chain are [generalised coordinates](../../mechanics/lagrangian-mechanics/generalized-coordinates.md). The next step is to describe the pose of each link with [homogeneous transformations](rigid-transformations.md), and then to chain them in [forward kinematics](forward-kinematics.md).
