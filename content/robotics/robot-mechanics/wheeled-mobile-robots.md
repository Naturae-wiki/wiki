---
id: robotics/robot-mechanics/wheeled-mobile-robots
title: "Wheeled mobile robots"
summary: "Rolling constraints, the differential-drive and bicycle models, odometry and how its error grows."
prerequisites: [robotics/robot-mechanics/rigid-transformations, mechanics/lagrangian-mechanics/constraints]
tags: [robotics, mobile-robots, non-holonomic-constraints, odometry]
aliases: ["robot mobili su ruote", "robot a guida differenziale", "odometria"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Differential wheeled robot"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Differential_wheeled_robot
    license: CC-BY-SA-4.0
    note: "Compared: formulas for v, ω, turning radius and wheel speeds, ICR on the axle line, global kinematic model, castor. Not covered: bicycle model, odometry and its errors."
---

A car cannot move sideways, yet it can be parked in a space beside it. Its wheels forbid some *velocities* without forbidding any *position*. This is the central fact about robots on ordinary wheels. It decides how they are steered, and it also gives them a cheap way to estimate where they are: count the turns of the wheels and add up the small motions. That estimate, called **odometry**, is good over a short distance and gets worse as the robot travels, because every small error is added to the previous ones.

## Pose and rolling constraints

On a flat floor the pose of the robot is $(x, y, \theta)$: the position of a reference point, in metres, and the heading $\theta$, in radians, measured counterclockwise from the $x$ axis. It is the planar case of a [rigid transformation](rigid-transformations.md). Along the robot's own axes, the velocity of the reference point has a forward and a leftward component:

$$
v_\text{f} = \dot x\cos\theta + \dot y\sin\theta, \qquad v_\text{l} = -\dot x\sin\theta + \dot y\cos\theta .
$$

Consider a wheel of radius $r$ (in $\mathrm{m}$) that spins at $\omega_\text{w}$ (in $\mathrm{rad/s}$). [Rolling without slipping](../../mechanics/rigid-body/rolling-motion.md) means that the point of the wheel touching the floor has zero velocity. This gives two conditions at the wheel:

- along the wheel, the centre advances at $r\,\omega_\text{w}$;
- across the wheel, the centre does not move.

Put the reference point midway between two parallel wheels that share an axle. The second condition becomes

$$
-\dot x\sin\theta + \dot y\cos\theta = 0 .
$$

This [constraint](../../mechanics/lagrangian-mechanics/constraints.md) is **non-holonomic**: it cannot be integrated into an equation $f(x, y, \theta) = \text{const}$. To see why, suppose such an $f$, not itself a constant function, existed. The robot can turn on the spot, drive straight to any point, and turn again to any heading. Each step respects the constraint, so $f$ would keep the same value at every pose, and it would be constant after all. The robot therefore has three coordinates but, at each instant, two independent velocities: the forward speed $v$ and the turning rate $\omega = \dot\theta$. With them,

$$
\dot x = v\cos\theta, \qquad \dot y = v\sin\theta, \qquad \dot\theta = \omega .
$$

## Two models

**Differential drive.** Two wheels on one axle, a distance $b$ apart, have separate motors. A free castor keeps the robot level. The body is rigid and turns at $\omega$ about a vertical axis, so the right wheel, at $b/2$ to the right of the midpoint, moves forward at $v + \omega b/2$, and the left one at $v - \omega b/2$. Equate these to the rolling speeds:

$$
r\omega_R = v + \frac{\omega b}{2}, \qquad r\omega_L = v - \frac{\omega b}{2} .
$$

Half the sum and the difference divided by $b$ give

$$
v = \frac r2(\omega_R + \omega_L), \qquad \omega = \frac rb(\omega_R - \omega_L) .
$$

At constant $v$ and $\omega \neq 0$ the midpoint follows a circle of signed radius $R = v/\omega$, positive when the centre is on the left. That centre is the **instantaneous centre of rotation** (ICR), and it lies on the line of the axle.

For example, take $r = 0.050\unit{m}$, $b = 0.30\unit{m}$, $\omega_R = 12\unit{rad/s}$ and $\omega_L = 9\unit{rad/s}$. Then $v = 0.525\unit{m/s}$, $\omega = 0.50\unit{rad/s}$ and $R = 1.05\unit{m}$.

**Bicycle model.** In a car the front wheels steer. Replace each pair of wheels by one wheel in the middle, with the axles a distance $L$ apart (the wheelbase). Let $\delta$ be the steering angle, positive to the left, and take the reference point at the *rear* wheel. That wheel cannot slide sideways, so the ICR is on the rear axle line, at distance $R$. The front wheel cannot slide sideways either, so its perpendicular passes through the same ICR. In the right triangle formed by the two wheels and the ICR, the angle at the ICR is $\delta$, hence $\tan\delta = L/R$ and

$$
\dot\theta = \frac vR = \frac{v}{L}\tan\delta .
$$

A car with $L = 2.7\unit{m}$ and $\delta = 20^\circ$ turns with $R = 7.4\unit{m}$. Unlike a differential drive it cannot turn on the spot, because $\delta$ is limited mechanically and $R$ has a smallest value.

## Odometry

[Encoders](../perception-and-navigation/encoders-and-inertial-sensors.md) measure how far each wheel has turned in a short interval. Multiplying the angles by $r$ gives the travelled arcs $\Delta s_R$ and $\Delta s_L$. Integrating the formulas for $v$ and $\omega$ over the interval,

$$
\Delta s = \frac{\Delta s_R + \Delta s_L}{2}, \qquad \Delta\theta = \frac{\Delta s_R - \Delta s_L}{b} .
$$

If the ratio of the wheel speeds is constant during the interval, the midpoint follows an arc of radius $R = \Delta s/\Delta\theta$. Starting from $\dd x = \cos\theta\,\dd s$ and $\dd y = \sin\theta\,\dd s$, with $\dd s = R\,\dd\theta$, integration from $\theta$ to $\theta + \Delta\theta$ gives

$$
\Delta x = R\left[\sin(\theta+\Delta\theta) - \sin\theta\right], \qquad
\Delta y = R\left[\cos\theta - \cos(\theta+\Delta\theta)\right].
$$

When $\Delta\theta \to 0$ these tend to $\Delta s\cos\theta$ and $\Delta s\sin\theta$, a straight segment. A program must use this limit when $\Delta\theta$ is nearly zero, to avoid dividing by zero.

**Example.** The robot above starts at the origin with $\theta = 0$. In one second the wheels travel $\Delta s_R = 0.60\unit{m}$ and $\Delta s_L = 0.45\unit{m}$. So $\Delta s = 0.525\unit{m}$, $\Delta\theta = 0.15/0.30 = 0.50\unit{rad} = 28.6^\circ$ and $R = 1.05\unit{m}$. The new pose is

$$
x = 1.05\sin 0.50 = 0.503\unit{m}, \qquad y = 1.05\,(1 - \cos 0.50) = 0.129\unit{m}, \qquad \theta = 0.50\unit{rad} .
$$

The straight-line distance from the start is $0.520\unit{m}$, slightly less than the arc of $0.525\unit{m}$, as it must be.

![Left: the odometry example seen from above and to scale. The right wheel travels 0.60 m and the left wheel 0.45 m, so the robot turns about the ICR at R = 1.05 m from its midpoint (dashed path). Right: simulated straight runs of 10 m with random wheel errors. Thin lines are five of the true paths, dots the end points of 50 runs, and the dashed curves show two standard deviations of the lateral error. The vertical scale is enlarged.](../../../figures/robotics/robot-mechanics/differential-drive-and-odometry-error.svg)

## How the error grows

Let the robot drive a distance $s$ that odometry records as straight along $x$. If the true heading differs by a small angle $\varepsilon(s)$, the true lateral position is $y(s) = \int_0^s \varepsilon(u)\,\dd u$. Heading errors are thus integrated once more to become position errors.

**Systematic error.** Suppose one wheel radius is wrong by a fraction $\eta$. The error in its arc is $\eta s$, so $\varepsilon = \eta s/b$ and

$$
|y| = \frac{\eta s^2}{2b} .
$$

It grows with the *square* of the distance. With $\eta = 0.1\%$, $b = 0.30\unit{m}$ and $s = 10\unit{m}$, the heading is wrong by $1.9^\circ$ and the position by $0.17\unit{m}$.

**Random error.** Suppose instead that the errors of the two wheels are independent, with zero mean, and that each arc has variance $ks$, where $k$ is in metres. The variance of the heading is the sum of the two contributions, divided by $b^2$:

$$
\sigma_\theta^2 = \frac{2ks}{b^2} .
$$

A heading error made at distance $u$ acts over the remaining length $s-u$. Adding the variances of independent contributions,

$$
\sigma_y^2 = \int_0^s \frac{2k}{b^2}(s-u)^2\,\dd u = \frac{2ks^3}{3b^2} .
$$

The lateral standard deviation grows as $s^{3/2}$. Take $k = 1.0\times10^{-5}\unit{m}$, which means a standard deviation of $1\unit{cm}$ for each wheel after $10\unit{m}$. Then after $10\unit{m}$ $\sigma_\theta = 0.047\unit{rad} = 2.7^\circ$ and $\sigma_y = 0.27\unit{m}$. The error in $\Delta s$ itself has a standard deviation of only $\sqrt{ks/2} = 7\unit{mm}$. Small heading errors, not errors in length, dominate.

**Dimensions.** In $\eta s^2/(2b)$, $\eta$ is a pure number and the rest is a length. In $2ks^3/(3b^2)$ the unit is $\mathrm{m}\cdot\mathrm{m^3}/\mathrm{m^2} = \mathrm{m^2}$, a variance of position.

## Mistakes, limits and connections

- **Counting two velocities as two reachable coordinates.** The constraint reduces the instantaneous motions to two, but all three coordinates can still be reached by manoeuvring.
- **Using the bicycle formula at another point.** $\dot\theta = (v/L)\tan\delta$ holds with $v$ measured at the rear wheel. The front wheel moves faster, at $v/\cos\delta$.
- **Mixing up the sign of $\omega$.** With $\theta$ counterclockwise, a faster right wheel turns the robot to the *left*.
- **Blaming the encoder alone.** A finer encoder does not correct a wrong radius $r$, a wrong track $b$ or a wheel that slips.
- **Trusting the no-slip model everywhere.** It suits slow motion on firm ground. Tyres deform in fast bends, tracked vehicles must skid to turn, and robots with omnidirectional wheels can move sideways, so the lateral constraint does not apply to them.

Averaging does not remove the growth of the error, because odometry never observes the surroundings. A sensor that sees known landmarks can bound it. The odometry model then supplies the prediction step of a [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md) or a [particle filter](../perception-and-navigation/particle-filter.md), and the correlated errors along the path are what [simultaneous localisation and mapping](../perception-and-navigation/simultaneous-localisation-and-mapping.md) has to correct.
