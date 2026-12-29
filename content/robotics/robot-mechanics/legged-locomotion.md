---
id: robotics/robot-mechanics/legged-locomotion
title: "Legged locomotion"
summary: "Static and dynamic balance, the zero moment point, and the inverted pendulum model of walking."
prerequisites: [mechanics/angular-momentum/static-equilibrium, robotics/robot-mechanics/manipulator-dynamics]
tags: [robotics, walking, balance, zero-moment-point]
aliases: ["locomozione su gambe", "punto di momento nullo", "modello a pendolo inverso del cammino"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Zero moment point"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Zero_moment_point
    license: CC-BY-SA-4.0
    note: "Checked: the ground reaction gives no horizontal moment at the ZMP; the concept assumes a planar contact area and enough friction to prevent sliding."
---

Stand still and lean slowly forward. As long as your weight stays above your feet you can stop at any moment. A little further and you must take a step, or fall. Walking uses this second situation on purpose: the body falls forward, and the next foot arrives in time to catch it. A robot with legs has the same problem, because its feet can only *push* on the ground, not pull. The picture to keep in mind is a broom balanced upside down on a hand. It cannot be held still by force, but it can be guided by moving the point of support.

## Static and dynamic balance

The **support polygon** is the smallest convex region of the ground that contains all the points of contact. For one flat foot it is the sole. For two feet it also includes the area between them.

A robot at rest feels its weight, which acts at the [centre of gravity](../../mechanics/angular-momentum/center-of-gravity.md), and the contact forces. By the conditions of [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md) the resultant contact force must be vertical and on the same line as the weight. On flat ground every contact force pushes upwards, so their resultant passes through a weighted average of the contact points with positive weights. Such an average lies inside the support polygon. Hence the rule of **static balance**: on level ground, the vertical through the centre of mass must meet the ground inside the support polygon.

A machine with four or more legs can walk while obeying this rule at every instant: it lifts one leg at a time and keeps its centre of mass above the triangle formed by three others. It must move slowly enough for the accelerations to be negligible. In **dynamic balance** the accelerations count, and the centre of mass may be outside the support polygon for part of the motion.

## The zero moment point

Let the ground be flat and horizontal, with height $z = 0$. Let $x$ be the forward position of the centre of mass and $z$ its height, both in $\mathrm{m}$, and $m$ the total mass. The contact forces add up to a horizontal part $F_x$ and a vertical part $F_z$, in $\mathrm{N}$. There is one point $p$ on the ground line about which their moment in the vertical plane of motion is zero. It is the **zero moment point** (ZMP). While the feet do not tip, it coincides with the *centre of pressure*, the average contact position weighted with the vertical pressure. So it lies in the support polygon, for the reason given above.

To relate $p$ to the motion, use two laws. Newton's law gives

$$
F_x = m\ddot x, \qquad F_z = m(\ddot z + g) .
$$

The [angular momentum theorem](../../mechanics/angular-momentum/angular-momentum-theorem.md) about the centre of mass says that the moment of the contact forces changes the angular momentum of the body. Assume that this angular momentum is constant: the trunk does not start to turn, and the legs are light. Then the moment about the centre of mass is zero, and the line of the contact force through $p$ must pass through the centre of mass:

$$
\frac{F_x}{F_z} = \frac{x - p}{z} .
$$

Insert the two forces and solve for $p$:

$$
p = x - \frac{z\,\ddot x}{\ddot z + g} .
$$

At rest $p = x$, the static rule. When the robot accelerates forward, the ZMP moves *behind* the centre of mass, as in the left panel of the figure. If the formula gives a point outside the support polygon, the planned motion is impossible: the foot would tip about its edge.

## The linear inverted pendulum

Now let the hips keep the centre of mass at a constant height $z = h$. Then $\ddot z = 0$ and

$$
\ddot x = \frac gh\,(x - p) = \frac{x - p}{T_c^2}, \qquad T_c = \sqrt{\frac hg} .
$$

This **linear inverted pendulum** looks like the equation of a pendulum with the opposite sign: the acceleration points *away* from the support. For constant $p$ the solution with initial position $x_0$ and speed $v_0$ is

$$
x(t) = p + (x_0 - p)\cosh\frac{t}{T_c} + T_cv_0\sinh\frac{t}{T_c} .
$$

It contains a growing part $e^{t/T_c}$ and a decaying part. To isolate the growing part, define the **capture point**

$$
\xi = x + T_c\,\dot x .
$$

Its derivative is $\dot\xi = \dot x + T_c\ddot x = \dot x + (x-p)/T_c = (\xi - p)/T_c$, so

$$
\xi(t) - p = (\xi_0 - p)\,e^{t/T_c}, \qquad \dot x = \frac{\xi - x}{T_c} .
$$

The second equation says that the centre of mass always follows $\xi$. If the foot is placed so that $p = \xi$, then $\xi$ stops and the body glides to rest above the foot. If $\xi$ is ahead of $p$, it runs away exponentially. This turns balance into a simple question: where is $\xi$ compared with the foot?

![Left: the ground force acts at the ZMP and points at the centre of mass, here for a robot that accelerates forward. Right: three steps of 0.5 m, each lasting 0.5 s, for a centre of mass at a height of 0.9 m. The ZMP stays at the foot during each step. The capture point runs ahead of the foot, and the next foot lands behind it, so the body keeps moving.](../../../figures/robotics/robot-mechanics/inverted-pendulum-walking.svg)

## Worked example

A robot has $h = 0.90\unit{m}$, so $T_c = \sqrt{0.90/9.81} = 0.303\unit{s}$. Its foot reaches from $0.05\unit{m}$ behind the ankle to $0.15\unit{m}$ in front.

**Standing.** With the centre of mass above the ankle, $x = 0$. The ZMP can be anywhere from $-0.05$ to $0.15\unit{m}$, so the acceleration $-gp/h$ can be between $-1.64$ and $+0.55\unit{m/s^2}$. A stronger demand makes the foot tip.

**A push.** Someone gives the robot a forward speed $v$. It can stop without a step if the ZMP can be brought up to $\xi$, that is if $T_cv \le 0.15\unit{m}$, or $v \le 0.50\unit{m/s}$. For $v = 0.80\unit{m/s}$ the capture point is at $0.24\unit{m}$, beyond the toes, and a step is needed. The step takes time. If it lasts $0.30\unit{s}$ and the ZMP stays at the toes meanwhile, $\xi$ moves to $0.15 + 0.092\,e^{0.30/0.303} = 0.40\unit{m}$. The foot must be able to reach that point.

**Steady walking.** Steps have length $s = 0.50\unit{m}$ and duration $T = 0.50\unit{s}$, an average of $1.0\unit{m/s}$. The support switches at once from one foot to the next, with $p$ at the ankle. In a repeating gait $x - p$ goes from $-s/2$ to $+s/2$. Setting $x(T) - p = s/2$ in the solution,

$$
v_0 = \frac{s}{2T_c}\,\frac{1 + \cosh(T/T_c)}{\sinh(T/T_c)} = \frac{0.25}{0.303}\cdot\frac{1 + 2.70}{2.51} = 1.217\unit{m/s} .
$$

The body is fastest when the support changes and slowest above the foot. To find the slowest speed, multiply the equation of motion by $\dot x$ and integrate: $\dot x^2 - (x-p)^2/T_c^2$ is constant. Above the foot it gives $\sqrt{1.217^2 - 0.825^2} = 0.89\unit{m/s}$. The equation of motion also shows that the foot brakes the body during the first half of a step and pushes it forward in the second.

## Checks, mistakes and limits

- **Dimensions.** $z\ddot x/(\ddot z + g)$ is a length and $\sqrt{h/g}$ a time.
- **Very short steps.** For $T \ll T_c$, $\cosh \to 1$ and $\sinh(T/T_c) \to T/T_c$, so $v_0 \to s/T$: the speed becomes uniform.
- **Taller falls slower.** $T_c$ grows with $\sqrt h$, so a tall robot has more time to react.
- **"The centre of mass must stay above the foot."** This is the static rule. In the example it is above a small foot for only part of each step. The dynamic condition concerns the ZMP.
- **"A ZMP inside the polygon means no fall."** It means that the foot does not tip *now*. The capture point may already be too far away to reach.
- **Friction.** The analysis assumes no sliding, so $|F_x|/F_z = |x-p|/h$ must stay below the friction coefficient. In the example it reaches $0.25/0.90 = 0.28$.

The model leaves out the mass of the legs, the turning of the trunk and changes of height. Swinging the arms or bending the trunk changes the angular momentum and gives some extra control. Running has phases without contact, where no ZMP exists, and uneven ground or hands on a wall need the full set of contact forces.

The real joint torques come from the *dynamics of robot arms*, applied to a body whose base is not bolted down, and they are commanded with the methods of [motion and force control](robot-motion-and-force-control.md). Steps are often planned by [model predictive control](../../control-engineering/state-space-control/model-predictive-control.md) with this pendulum as the model. The state $(x, \dot x)$ is estimated from [encoders and inertial sensors](../perception-and-navigation/encoders-and-inertial-sensors.md). [Wheeled robots](wheeled-mobile-robots.md) avoid most of these problems, but need smoother ground.
