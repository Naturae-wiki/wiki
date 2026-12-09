---
id: mechanics/kinematics/projectile-motion
title: "Projectile motion"
summary: "Motion under constant gravity in two dimensions: parabolic trajectory, range, maximum height and time of flight."
prerequisites: [mechanics/kinematics/free-fall, mechanics/kinematics/curvilinear-motion]
tags: [kinematics, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Projectiles move along parabolas.\": independence of horizontal and vertical motion."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.3 \"Projectile Motion\": trajectory, maximum height, range and time of flight."
aliases: [moto del proiettile, moto parabolico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **projectile** is a body launched into the air that then moves under gravity alone. Neglecting air resistance, it moves along a parabola.

## Independence of the two motions

With $x$ horizontal and $y$ vertical (up), the acceleration is $\vec a = -g\,\uJ$. Its horizontal component is zero, so the two components of the motion are independent:

- horizontally, [uniform motion](uniform-rectilinear-motion.md) with $v_x = v_0\cos\theta$;
- vertically, [free fall](free-fall.md) with initial velocity $v_0\sin\theta$.

Here $v_0$ is the launch speed and $\theta$ the launch angle above the horizontal. From the origin:

$$
x(t) = v_0\cos\theta\; t, \qquad y(t) = v_0\sin\theta\; t - \tfrac12 g t^2
$$

$$
v_x = v_0\cos\theta, \qquad v_y(t) = v_0\sin\theta - g t
$$

A ball dropped and a ball thrown horizontally from the same height hit the ground at the same time.

## Trajectory

Eliminating $t = x/(v_0\cos\theta)$:

$$
y = x\tan\theta - \frac{g}{2v_0^2\cos^2\theta}\,x^2
$$

a parabola opening downward.

## Time of flight, maximum height, range

For launch and landing at the same height:

$$
t_\text{flight} = \frac{2v_0\sin\theta}{g}, \qquad h_\text{max} = \frac{v_0^2\sin^2\theta}{2g}, \qquad R = \frac{v_0^2\sin 2\theta}{g}
$$

The range is largest at $\theta = 45^\circ$, $R_\text{max} = v_0^2/g$. Complementary angles ($\theta$ and $90^\circ - \theta$) give the same range, because $\sin 2\theta = \sin(180^\circ - 2\theta)$; the steeper launch goes higher and takes longer.

![Trajectories with the same launch speed and different angles: $45^\circ$ gives the largest range, and complementary angles such as $30^\circ$ and $60^\circ$ land at the same point.](../../../figures/mechanics/kinematics/projectile-trajectories.svg)

**Example.** A ball kicked at $v_0 = 20\unit{m/s}$, $\theta = 30^\circ$: $t_\text{flight} = 2\cdot20\cdot0.5/9.81 \approx 2.04\unit{s}$, $h_\text{max} = 400\cdot0.25/19.62 \approx 5.1\unit{m}$, $R = 400\cdot\sin60^\circ/9.81 \approx 35.3\unit{m}$.

## Landing at a different height

If the landing point is at height $y = -H$ below the launch point, the time of flight is the positive root of $-H = v_0\sin\theta\,t - \frac12 g t^2$, and the speed at impact follows from energy conservation, $v^2 = v_0^2 + 2gH$, independently of the angle. For $H > 0$ the optimal angle for maximum range is less than $45^\circ$.

## Effect of air resistance

Real trajectories are not symmetric. [Drag](../newtonian-dynamics/drag-forces.md) shortens the range, lowers the maximum height and makes the descent steeper than the ascent. For a baseball or a golf ball the range can be less than half the vacuum value, and the best launch angle is below $45^\circ$.
