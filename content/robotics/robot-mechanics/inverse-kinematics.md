---
id: robotics/robot-mechanics/inverse-kinematics
title: "Inverse kinematics"
summary: "The joint angles that reach a given pose: closed forms, multiple solutions, and numerical iteration."
prerequisites: [robotics/robot-mechanics/forward-kinematics, robotics/robot-mechanics/manipulator-jacobian]
tags: [robotics, kinematics, robot-arm, numerical-methods]
aliases: ["cinematica inversa", "problema cinematico inverso"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Singularity Avoidance in Inverse Kinematics: A Unified Treatment of Classical and Learning-based Methods"
    author: "Vishnu Rudrasamudram, Hariharasudan Malaichamee"
    url: https://arxiv.org/abs/2604.13405
    license: CC-BY-4.0
    note: "Checked in sections II and III: definition of the problem, pseudoinverse solution, and the damped least squares formula, eq. (1)."
---

Put a finger on a mark on the table and look at your elbow. You can raise or lower it without moving the finger, so the position of the mark does not decide the shape of the arm. Now choose a mark across the room: no shape of the arm reaches it. **Inverse kinematics** is the search for the joint values that bring a robot hand to a given pose, and it has to deal with both situations. The picture to keep in mind is a triangle. The shoulder and the target fix one side, the two links are the other two sides, and the task is to build the triangle: it can be built on either side of the base line, or, if the links are too short, not at all.

## The problem

[Forward kinematics](forward-kinematics.md) gives the pose $x$ of the hand as a function of the joint variables, $x=f(q)$, with angles in $\mathrm{rad}$ and positions in $\mathrm{m}$. Inverse kinematics asks for every $q$ such that

$$
f(q) = x_\text{d} ,
$$

where $x_\text{d}$ is the desired pose. The equations contain sines and cosines of sums of angles, so they are non-linear, and three outcomes are possible.

- **No solution**: the target is outside the workspace, or the orientation cannot be reached there.
- **A finite number of solutions**: the usual case when the arm has as many joints as the task has conditions.
- **Infinitely many**: the arm has more joints than conditions (it is *redundant*), or it is in certain singular postures.

## Closed form for two links

Take a planar arm with links $a_1$ and $a_2$, shoulder at the origin, and target $(x,y)$ for the hand. Only position is requested: two conditions, two angles. The forward equations are

$$
x = a_1\cos\theta_1+a_2\cos(\theta_1+\theta_2), \qquad y = a_1\sin\theta_1+a_2\sin(\theta_1+\theta_2) .
$$

**Elbow.** Square and add. The mixed terms combine as $\cos\theta_1\cos(\theta_1+\theta_2)+\sin\theta_1\sin(\theta_1+\theta_2)=\cos\theta_2$, so $\theta_1$ disappears:

$$
x^2+y^2 = a_1^2+a_2^2+2a_1a_2\cos\theta_2
\quad\Longrightarrow\quad
\cos\theta_2 = \frac{x^2+y^2-a_1^2-a_2^2}{2a_1a_2} .
$$

This is the law of cosines, because the inner angle of the triangle at the elbow is $180^\circ-\theta_2$. A real angle exists only if the right side lies between $-1$ and $1$, that is, if

$$
|a_1-a_2| \le \sqrt{x^2+y^2} \le a_1+a_2 .
$$

The sine follows with two possible signs, $\sin\theta_2=\pm\sqrt{1-\cos^2\theta_2}$, one for each side on which the elbow can lie.

**Shoulder.** Expand the sums of angles and collect $\theta_1$, with $k_1=a_1+a_2\cos\theta_2$ and $k_2=a_2\sin\theta_2$:

$$
x = k_1\cos\theta_1-k_2\sin\theta_1, \qquad y = k_1\sin\theta_1+k_2\cos\theta_1 .
$$

These say that the vector $(k_1,k_2)$, turned by $\theta_1$, becomes $(x,y)$. The direction of the target is therefore the direction of $(k_1,k_2)$ plus $\theta_1$:

$$
\theta_1 = \operatorname{atan2}(y,x)-\operatorname{atan2}(k_2,k_1) .
$$

The function $\operatorname{atan2}(y,x)$ returns the angle of the point $(x,y)$ in the correct quadrant, using the signs of both arguments.

## Worked example

Let $a_1=0.50\unit{m}$, $a_2=0.40\unit{m}$ and the target be $(0.60,\ 0.40)\unit{m}$. Its distance from the shoulder is $\sqrt{0.52}=0.721\unit{m}$, between $0.10$ and $0.90\unit{m}$, so it can be reached. Then

$$
\cos\theta_2 = \frac{0.52-0.25-0.16}{2\times0.50\times0.40} = \frac{0.11}{0.40} = 0.275, \qquad \sin\theta_2=\pm0.9614 ,
$$

which gives $\theta_2=\pm74.04^\circ$. Next, $k_1=0.50+0.40\times0.275=0.610\unit{m}$ and $k_2=\pm0.3846\unit{m}$. The target lies at $33.69^\circ$ and the correction is $\pm32.23^\circ$, so

| Solution | $\theta_1$ | $\theta_2$ |
|---|---|---|
| elbow below the line | $1.46^\circ$ | $74.04^\circ$ |
| elbow above the line | $65.92^\circ$ | $-74.04^\circ$ |

Check the first: $x=0.50\cos1.46^\circ+0.40\cos75.50^\circ=0.4998+0.1002=0.600\unit{m}$ and $y=0.0127+0.3873=0.400\unit{m}$.

![Left: a two-link arm that reaches the point (0.60, 0.40) m in two ways, with the elbow below the line from shoulder to target (solid) or above it (dashed). The dotted arcs are the inner and outer limits of the reach. Right: position error against iteration number for a numerical solution that starts from 20 and 30 degrees. Plain Newton steps first increase the error and then converge very fast; damped steps shrink it by a nearly constant factor.](../../../figures/robotics/robot-mechanics/inverse-kinematics-two-solutions.svg)

**Adding a base joint.** For an arm that also turns about a vertical axis at the base, with its shoulder at height $d_1$ on that axis, the problem splits. The base angle is $\operatorname{atan2}(y,x)$, and the other two follow from the planar formulas with $\sqrt{x^2+y^2}$ in place of $x$ and $z-d_1$ in place of $y$. The base can also face the opposite way while the arm reaches over backwards, which doubles the count to four.

Many industrial arms with six joints are designed so that a similar split works. If the last three axes meet in one point, that point does not depend on the last three angles. The first three joints place it, and the last three then set the orientation.

## Numerical iteration

When no closed form is available, correct a guess repeatedly. Let $e=x_\text{d}-f(q)$ be the present error, here for position only, in $\mathrm{m}$. For a small step $\Delta q$ the [manipulator Jacobian](manipulator-jacobian.md) gives

$$
f(q+\Delta q) \approx f(q)+J(q)\,\Delta q .
$$

Setting the left side equal to $x_\text{d}$ leads to $J\,\Delta q=e$, and for a square invertible matrix

$$
\Delta q = J^{-1}e .
$$

This is **Newton's method**. Start the arm above from $\theta_1=20^\circ$, $\theta_2=30^\circ$. The hand is at $(0.727,\ 0.477)\unit{m}$, so $e=(-0.127,\ -0.077)\unit{m}$, and

$$
J = \begin{pmatrix} -0.477 & -0.306 \\ 0.727 & 0.257 \end{pmatrix}\unit{m}, \qquad
\Delta q = \begin{pmatrix} -0.564 \\ 1.293 \end{pmatrix}\unit{rad} = \begin{pmatrix} -32.3^\circ \\ 74.1^\circ \end{pmatrix} .
$$

The step is too large for the linear approximation, and the error grows from $0.149$ to $0.163\unit{m}$. After that it falls to $1.6\times10^{-2}$, $2.9\times10^{-4}$ and $1.1\times10^{-7}\unit{m}$, and the angles tend to the first solution of the table. Starting from $(60^\circ,-30^\circ)$ the same method finds the second one. The result depends on the starting guess.

Near a singularity $J^{-1}$ becomes huge. The usual cure is **damped least squares**: choose the step that minimises $|J\Delta q-e|^2+\lambda^2|\Delta q|^2$, a compromise between removing the error and moving little. Setting the gradient with respect to $\Delta q$ to zero gives $(J^\mathsf{T}J+\lambda^2I)\,\Delta q=J^\mathsf{T}e$. Since $J^\mathsf{T}(JJ^\mathsf{T}+\lambda^2I)=(J^\mathsf{T}J+\lambda^2I)J^\mathsf{T}$, this is the same as

$$
\Delta q = J^\mathsf{T}\left(JJ^\mathsf{T}+\lambda^2 I\right)^{-1}e .
$$

The matrix in brackets is invertible for every $\lambda\neq0$. For position errors $\lambda$ is a length. In a direction where $J$ has singular value $\sigma$, the factor $1/\sigma$ of the plain inverse becomes $\sigma/(\sigma^2+\lambda^2)$, which never exceeds $1/(2\lambda)$. The price is slower final convergence, visible in the figure.

## Checks, mistakes and limits

- **Always substitute back.** Forward kinematics is cheap and exposes a wrong sign or quadrant at once.
- **Limiting case.** At full reach $\cos\theta_2=1$, so $\theta_2=0$, and the two solutions merge. This is exactly where the Jacobian is singular.
- **Rounding at the boundary.** A computed cosine such as $1.0000001$ makes the square root fail. Clip it only if the excess is of the size of rounding errors; otherwise report that the target is out of reach.
- **Using $\arctan(y/x)$.** It cannot tell opposite quadrants apart. Use $\operatorname{atan2}$.
- **Unreachable targets.** For $(0.90,\ 0.40)\unit{m}$, at $0.985\unit{m}$ from the shoulder, plain Newton steps from $(30^\circ,30^\circ)$ jump about without converging. Damped steps with $\lambda=0.1\unit{m}$ settle with the arm stretched towards the target and a remaining error of $0.085\unit{m}$. A program must therefore test the final error, not only whether the steps have become small.
- **Switching solutions.** Along a path, choosing at each point a solution without regard to the previous one can make the arm jump from one elbow side to the other. The solution nearest to the present posture is a common choice.
- **Forgotten constraints.** A mathematical solution may violate joint limits or make a link collide with something. Each candidate has to be checked.

The computed angles are as accurate as the geometric model: errors in link lengths or encoder zeros pass directly to the hand.

Inverse kinematics turns the points of a task into joint values, between which [trajectory generation](trajectory-generation.md) builds smooth motions. When obstacles matter, the choice among solutions becomes part of [sampling-based motion planning](../perception-and-navigation/sampling-based-motion-planning.md).
