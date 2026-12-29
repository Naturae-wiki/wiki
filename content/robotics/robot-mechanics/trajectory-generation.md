---
id: robotics/robot-mechanics/trajectory-generation
title: "Trajectory generation"
summary: "Polynomial, trapezoidal and minimum-jerk motions between points, within limits of speed and acceleration."
prerequisites: [robotics/robot-mechanics/robot-arms-and-degrees-of-freedom, mechanics/kinematics/uniformly-accelerated-motion]
tags: [robotics, motion-planning, trajectory, minimum-jerk]
aliases: ["generazione di traiettorie", "pianificazione della traiettoria", "profilo di velocità trapezoidale"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Comparing Subjective Perceptions of Robot-to-Human Handover Trajectories"
    author: "Alexander Calvert, Wesley P. Chan, Tin Tran, Sara Sheikholeslami, Rhys Newbury, Akansel Cosgun, Elizabeth Croft"
    url: https://arxiv.org/abs/2211.08733
    license: CC-BY-4.0
    note: "Checked that the minimum-jerk trajectory is a fifth-degree polynomial with coefficients fixed by the boundary conditions."
---

Tell a robot joint to go from $0^\circ$ to $90^\circ$ and it cannot obey at once: a jump in position would need an infinite speed, and a jump in speed an infinite acceleration, hence an infinite motor torque. Something must fill the gap with a smooth motion that the motors can follow. **Trajectory generation** is the choice of that motion. A **path** is the set of positions to pass through; a **trajectory** is a path with a clock attached, saying where to be at every instant. The picture to keep in mind is a driver on a given road: the road is fixed, and what remains to be chosen is how to press the accelerator and the brake.

## Separating the path from the clock

Let $q(t)$ be the position of one [joint](robot-arms-and-degrees-of-freedom.md), in $\mathrm{rad}$ (or $\mathrm{m}$ for a sliding joint). It starts at rest at $q_0$ and must stop at $q_0+\Delta$ after a time $T$; take $\Delta>0$. Write

$$
q(t) = q_0 + \Delta\,s(\tau), \qquad \tau = \frac tT ,
$$

where $\tau$ runs from $0$ to $1$ and the dimensionless function $s(\tau)$, the **time scaling**, rises from $0$ to $1$. By the chain rule each time derivative brings a factor $1/T$:

$$
\dot q = \frac{\Delta}{T}\,s'(\tau), \qquad \ddot q = \frac{\Delta}{T^2}\,s''(\tau), \qquad \dddot q = \frac{\Delta}{T^3}\,s'''(\tau) .
$$

The third derivative is called the **jerk**, in $\mathrm{rad/s^3}$. Taking twice the time halves the speeds and divides the accelerations by four, without changing the path.

The drive imposes limits $|\dot q|\le V$ and $|\ddot q|\le A$. If $s'$ has peak value $c_v$ and $|s''|$ has peak value $c_a$, both limits hold when

$$
T \ge \max\left(c_v\frac{\Delta}{V},\ \sqrt{c_a\frac{\Delta}{A}}\right) .
$$

## Polynomials: cubic and minimum jerk

**Cubic.** Four conditions, $s(0)=0$, $s(1)=1$ and $s'(0)=s'(1)=0$, fix the four coefficients of a cubic. The derivative must vanish at both ends, so $s'=k\tau(1-\tau)$. Its integral from $0$ to $1$ is $k/6$, which must equal $1$. Then $k=6$ and

$$
s = 3\tau^2 - 2\tau^3, \qquad s' = 6\tau(1-\tau), \qquad s'' = 6 - 12\tau .
$$

The peaks are $c_v = \tfrac32$, at half time, and $c_a = 6$, at the two ends. The acceleration is therefore largest at the very start, where it jumps from zero. Such a jump shakes a flexible arm.

**Minimum jerk.** To avoid the jump, ask for the motion with the smallest possible total squared jerk

$$
J = \int_0^1 (s''')^2\,\dd\tau ,
$$

starting and ending at rest with zero acceleration. Compare the best $s$ with a neighbour $s+\varepsilon\eta$, where $\eta$, $\eta'$ and $\eta''$ vanish at both ends. The change of $J$ is

$$
2\varepsilon\int_0^1 s'''\eta'''\,\dd\tau + \varepsilon^2\int_0^1(\eta''')^2\,\dd\tau .
$$

Integrating the first term by parts three times, with all boundary terms zero, turns it into $-2\varepsilon\int_0^1 s^{(6)}\eta\,\dd\tau$. It must vanish for every $\eta$, so $s^{(6)}=0$: the solution is a polynomial of degree five. The second term is not negative, so this is a minimum.

The conditions at $\tau=0$ remove the powers $0$, $1$ and $2$, leaving $s = \tau^3(a+b\tau+c\tau^2)$. At $\tau=1$ the position, speed and acceleration give

$$
a+b+c = 1, \qquad 3a+4b+5c = 0, \qquad 6a+12b+20c = 0 .
$$

Half the third equation minus the second gives $2b+5c=0$, so $b=-\tfrac52c$. The second then gives $a=\tfrac53c$, and the first $c/6=1$. Hence $a=10$, $b=-15$, $c=6$:

$$
s = 10\tau^3 - 15\tau^4 + 6\tau^5, \qquad s' = 30\tau^2(1-\tau)^2, \qquad s'' = 60\tau(1-\tau)(1-2\tau) .
$$

The peak of $s'$ is at $\tau=\tfrac12$, so $c_v=\tfrac{30}{16}=1.875$. The peak of $s''$ is where $s'''=60-360\tau+360\tau^2=0$, at $\tau=0.211$, and there $c_a=10/\sqrt3=5.77$. The speed curve is bell-shaped, and the acceleration now starts and ends at zero.

## The trapezoidal profile

If the goal is to arrive as early as possible, use the limits fully: accelerate at $A$, cruise at $V$, brake at $-A$. The graph of speed against time is a trapezium. Each part is a [uniformly accelerated motion](../../mechanics/kinematics/uniformly-accelerated-motion.md) or a uniform one.

The ramp lasts $t_a=V/A$ and covers $\tfrac12At_a^2=V^2/(2A)$. Two ramps cover $V^2/A$, and the cruise covers the rest, $\Delta-V^2/A$, at speed $V$. The total time is

$$
T = 2\frac VA + \frac{\Delta - V^2/A}{V} = \frac{\Delta}{V} + \frac VA \qquad \text{if } \Delta \ge \frac{V^2}{A} .
$$

For a shorter move the speed never reaches $V$. The trapezium becomes a triangle with peak speed $v_p$, whose area is $\Delta = v_p^2/A$. Then

$$
v_p = \sqrt{A\Delta}, \qquad T = 2\sqrt{\frac{\Delta}{A}} \qquad \text{if } \Delta < \frac{V^2}{A} .
$$

No motion from rest to rest can be faster within the two limits. At time $t$ the speed can exceed neither $At$, nor $V$, nor $A(T-t)$, and the trapezium equals the smallest of the three at every instant, so it encloses the largest area.

## Worked example

A joint must turn by $\Delta=90^\circ=1.571\unit{rad}$ with $V=2.0\unit{rad/s}$ and $A=8.0\unit{rad/s^2}$.

- **Trapezoidal.** $V^2/A=0.50\unit{rad}$ is less than $\Delta$, so there is a cruise. The ramps last $0.25\unit{s}$ each and $T = 1.571/2.0 + 2.0/8.0 = 1.035\unit{s}$.
- **Cubic.** The speed limit asks for $1.5\cdot1.571/2.0 = 1.178\unit{s}$, the acceleration limit for $\sqrt{6\cdot1.571/8.0}=1.085\unit{s}$. The larger wins: $T=1.178\unit{s}$.
- **Minimum jerk.** The two times are $1.875\cdot1.571/2.0=1.473\unit{s}$ and $\sqrt{5.77\cdot1.571/8.0}=1.065\unit{s}$, so $T=1.473\unit{s}$.

| Profile | $T$ | peak speed | peak acceleration | acceleration at the start |
|---|---|---|---|---|
| trapezoidal | $1.035\unit{s}$ | $2.0\unit{rad/s}$ | $8.0\unit{rad/s^2}$ | jumps to $8.0\unit{rad/s^2}$ |
| cubic | $1.178\unit{s}$ | $2.0\unit{rad/s}$ | $6.8\unit{rad/s^2}$ | jumps to $6.8\unit{rad/s^2}$ |
| minimum jerk | $1.473\unit{s}$ | $2.0\unit{rad/s}$ | $4.2\unit{rad/s^2}$ | rises from zero |

![The same 90 degree turn with three profiles, each as fast as the limits of 2 rad/s and 8 rad/s² (dotted) allow. The trapezoidal profile arrives first, but its acceleration jumps four times. The cubic jumps at the start and at the end. The minimum-jerk motion takes longest and has no jump in acceleration.](../../../figures/robotics/robot-mechanics/trajectory-profiles-with-limits.svg)

Smoothness has a price: the minimum-jerk motion takes $42\,\%$ longer than the trapezoidal one here. In return its peak acceleration is about half.

An arm has several joints, and they should normally arrive together. Compute the shortest time of each, take the largest, and stretch the others to it. A second joint that moves by $0.30\unit{rad}$ with the same limits could finish a minimum-jerk motion in $0.465\unit{s}$. Stretched to $1.473\unit{s}$, it peaks at only $1.875\cdot0.30/1.473=0.38\unit{rad/s}$.

## Checks, mistakes and limits

- **Dimensions.** $\Delta/V$ and $V/A$ are times, and so is $\sqrt{\Delta/A}$.
- **Limiting case.** At $\Delta=V^2/A$ both formulas for the trapezoidal profile give $T=2V/A$. For $A\to\infty$ the ramps disappear and $T\to\Delta/V$.
- **Using the trapezoidal formula for short moves.** For $\Delta=0.20\unit{rad}$ it would give $0.35\unit{s}$, but the correct triangular profile takes $0.32\unit{s}$ and peaks at $1.26\unit{rad/s}$, below the limit.
- **Checking only the speed.** For short moves the acceleration limit decides, since it grows as $\sqrt\Delta$ and not as $\Delta$.
- **Expecting a straight line of the hand.** When revolute joints move along straight lines in joint space, the hand generally follows a curve. For a straight weld seam, plan the hand position and convert it at each instant by [inverse kinematics](inverse-kinematics.md). Near a singular posture this can demand very high joint speeds.
- **Minimum jerk is not minimum time**, nor minimum energy. It minimises one particular measure of roughness, for a given $T$.

A constant limit $A$ is itself a simplification. Motors limit torque, and the acceleration that a torque can give depends on posture, load and gravity, as the [dynamics of robot arms](manipulator-dynamics.md) shows. A safe constant $A$ must hold in the worst posture. When the jumps of the trapezoidal profile excite vibrations, its corners can be rounded by limiting the jerk as well, which gives an *S-curve* profile.

The trajectory is the reference that [motion control](robot-motion-and-force-control.md) then tries to follow. The path itself, when obstacles are in the way, comes from [motion planning](../perception-and-navigation/sampling-based-motion-planning.md).
