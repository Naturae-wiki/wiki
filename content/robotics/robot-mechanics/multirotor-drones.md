---
id: robotics/robot-mechanics/multirotor-drones
title: "Multirotor drones"
summary: "Thrust and torque of four propellers, why a quadrotor must tilt to move, and its nested control loops."
prerequisites: [robotics/robot-mechanics/quaternions-for-rotations, control-engineering/classical-control/pid-control, aerospace-engineering/flight-mechanics/propellers]
tags: [robotics, quadrotor, flight-control, cascade-control]
aliases: ["droni multirotore", "quadricottero", "quadrirotore"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quadcopter"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Quadcopter
    license: CC-BY-SA-4.0
    note: "Checked: two rotors turn each way so torques cancel; yaw by offsetting the two pairs; roll and pitch by more thrust on one side and less on the opposite side."
---

Carry a full tray of glasses on one palm. To start walking you tilt the tray a little, to stop you tilt it the other way, and all the time the palm must support the weight. A drone with four propellers flies like this. Its propellers are fixed to the frame and push in one direction only, along the axis of the body. To go forward it must first lean forward. The whole art of flying it is to change four propeller speeds so that the body leans by the right angle at the right moment.

## Thrust and torque of four propellers

A fixed-pitch [propeller](../../aerospace-engineering/flight-mechanics/propellers.md) turning at angular speed $\omega_i$, in $\mathrm{rad/s}$, gives near hover a thrust $T_i$ and needs a torque $Q_i$, both proportional to the square of the speed:

$$
T_i = k_f\,\omega_i^2, \qquad Q_i = k_m\,\omega_i^2 = c\,T_i , \qquad c = \frac{k_m}{k_f} .
$$

Here $k_f$ is in $\mathrm{N\,s^2}$, $k_m$ in $\mathrm{N\,m\,s^2}$, and $c$ is a length. By the third law the air turns the frame with torque $Q_i$ in the direction *opposite* to the rotation of the propeller. If all four turned the same way, the frame would spin. So two of them turn clockwise and two counterclockwise.

Use body axes with $x$ to the front, $y$ to the left and $z$ up. Each propeller is at distance $L$ from the centre on an arm at $45^\circ$, so its coordinates are $\pm d$ with $d = L/\sqrt2$. Number them front left, rear left, rear right, front right; numbers 1 and 3 turn clockwise seen from above. A force $T_i$ along $z$ at $(x_i, y_i)$ has the moment $(y_iT_i,\,-x_iT_i,\,0)$. Adding up,

$$
\begin{aligned}
T &= T_1 + T_2 + T_3 + T_4 , \\
\tau_x &= d\,(T_1 + T_2 - T_3 - T_4) , \\
\tau_y &= d\,(-T_1 + T_2 + T_3 - T_4) , \\
\tau_z &= c\,(T_1 - T_2 + T_3 - T_4) .
\end{aligned}
$$

$\tau_x$ rolls the drone, $\tau_y$ pitches it (nose down when positive) and $\tau_z$ yaws it. The four rows of signs are mutually orthogonal, so the system is easily inverted. For example

$$
T_1 = \frac14\left(T + \frac{\tau_x}{d} - \frac{\tau_y}{d} + \frac{\tau_z}{c}\right),
$$

and the other three follow with the signs of their own columns. This step from the four desired quantities to the four thrusts is called **mixing**. The speeds are then $\omega_i = \sqrt{T_i/k_f}$, which requires $T_i \ge 0$.

## Why it must tilt

In the frame of the ground, let $R$ be the rotation that gives the orientation of the body, stored in practice as a [unit quaternion](quaternions-for-rotations.md). The total thrust points along the body axis, so, neglecting air drag,

$$
m\,\ddot{\vec r} = T\,R\,\vers z - mg\,\vers z .
$$

With $R$ equal to the identity the force is purely vertical, whatever the four speeds are. A horizontal force appears only if the body axis is inclined. For a tilt $\theta$ towards $x$,

$$
m\ddot x = T\sin\theta, \qquad m\ddot z = T\cos\theta - mg .
$$

To keep the height constant, set $\ddot z = 0$. Then

$$
T = \frac{mg}{\cos\theta}, \qquad \ddot x = g\tan\theta .
$$

The drone is **underactuated**: it has six [degrees of freedom](robot-arms-and-degrees-of-freedom.md), three of position and three of orientation, but four inputs. It can follow a chosen path $\vec r(t)$ with a chosen heading. Roll and pitch are then no longer free: they are fixed by the acceleration. It cannot, for instance, hover in still air while tilted.

## Nested control loops

The structure of the problem suggests the controller. For small pitch angles, with moment of inertia $I$,

$$
I\,\ddot\theta = \tau_y, \qquad \ddot x \approx g\,\theta .
$$

The torque determines the second derivative of the angle, and the angle the second derivative of the position. So two loops are placed one inside the other.

1. **Outer loop, position.** From the error in $x$ it computes the wanted acceleration $a_d = \omega_x^2(x_d - x) - 2\omega_x\dot x$, and from this the wanted tilt $\theta_d = \arctan(a_d/g)$.
2. **Inner loop, attitude.** It turns the body to $\theta_d$ with $\tau_y = I\left[\omega_\theta^2(\theta_d - \theta) - 2\omega_\theta\dot\theta\right]$.
3. **Mixing** converts $T$ and the torques into four speeds.

Both loops are PD controllers with critical damping; an integral term is usually added against wind and an off-centre load, as on the page about [PID control](../../control-engineering/classical-control/pid-control.md). Here $\omega_x$ and $\omega_\theta$, in $\mathrm{rad/s}$, set how fast each loop is.

The outer loop assumes that the tilt it asks for arrives at once. How much faster must the inner loop be? Combine the linear equations, with $x_d = 0$ and $\theta_d = a_d/g$. Since $\theta = \ddot x/g$, the inner loop gives $\ddddot x + 2\omega_\theta\dddot x + \omega_\theta^2\ddot x = \omega_\theta^2a_d$, so the characteristic polynomial is

$$
s^4 + 2\omega_\theta s^3 + \omega_\theta^2s^2 + 2\omega_x\omega_\theta^2s + \omega_x^2\omega_\theta^2 .
$$

The [Routh-Hurwitz criterion](../../control-engineering/classical-control/routh-hurwitz-criterion.md) for a quartic with coefficients $a_3, a_2, a_1, a_0 > 0$ requires $a_3a_2a_1 > a_1^2 + a_3^2a_0$. Here this reads $4\omega_x\omega_\theta^5 > 4\omega_x^2\omega_\theta^4 + 4\omega_x^2\omega_\theta^4$, or

$$
\omega_\theta > 2\,\omega_x .
$$

At a ratio of 2 the oscillation no longer decays. A comfortable design takes a ratio of about 5 or more. The lower panels of the figure compare the ratios 5 and 2 for a move of $2\unit{m}$, with the tilt command limited to $30^\circ$.

![Top left: the quadrotor from above, front upwards; propellers 1 and 3 (solid circles) turn clockwise, 2 and 4 (dashed) counterclockwise. Top right: seen from the side when tilted, with the vertical part of the thrust balancing the weight. Bottom: a forward move of 2 m with an attitude loop at 10 rad/s. A position loop at 2 rad/s (solid) arrives smoothly; one at 5 rad/s (dashed) is at the stability limit, overshoots to 2.9 m and swings for a long time.](../../../figures/robotics/robot-mechanics/quadrotor-tilt-and-loops.svg)

## Worked example

Take $m = 1.2\unit{kg}$, $L = 0.18\unit{m}$, propellers of radius $0.127\unit{m}$, $k_f = 1.5\times10^{-5}\unit{N\,s^2}$ and $k_m = 2.2\times10^{-7}\unit{N\,m\,s^2}$.

**Hover.** The weight is $11.8\unit{N}$, so each propeller gives $2.94\unit{N}$. The speed is $\sqrt{2.94/1.5\times10^{-5}} = 443\unit{rad/s}$, about $4230$ turns per minute.

**Power.** In the ideal actuator disc, thrust $T_i$ through area $A$ needs an air speed $v = \sqrt{T_i/(2\rho A)}$ and a power $T_iv$. With $A = 0.0507\unit{m^2}$ and $\rho = 1.225\unit{kg/m^3}$, $v = 4.87\unit{m/s}$, and the four propellers need $57\unit{W}$. If half of the electrical power ends up in this ideal power, the battery supplies $115\unit{W}$. A $50\unit{W\,h}$ battery used to $80\,\%$ then lasts $40/115\unit{h}$, or $21\unit{min}$.

**Authority.** Here $d = 0.127\unit{m}$ and $c = 0.0147\unit{m}$. Change each thrust by $10\,\%$, or $0.294\unit{N}$, with the signs for pitch: $\tau_y = 4\cdot0.127\cdot0.294 = 0.150\unit{N\,m}$. With the signs for yaw, $\tau_z = 4\cdot0.0147\cdot0.294 = 0.0173\unit{N\,m}$, about nine times less. Yaw is the weak axis.

**Tilt.** At $\theta = 20^\circ$ the acceleration is $9.81\tan20^\circ = 3.6\unit{m/s^2}$, and the thrust must rise by $6.4\,\%$. If the propellers can give at most twice the weight, height can be kept up to $\cos\theta = 1/2$, or $60^\circ$. In practice less is used, because some thrust must be left for control.

## Checks, mistakes and limits

- **Dimensions.** $k_m/k_f$ is in $\mathrm{m}$, so $cT$ is a torque like $dT$.
- **Small tilt.** $\tan\theta \to \theta$ and $1/\cos\theta \to 1 + \theta^2/2$: the push sideways is of first order, the extra thrust of second order.
- **"The rear propellers push it forward."** They push along the body axis like the others. Their extra thrust starts the rotation. Once the tilt is reached, the four thrusts are equal again, if drag is neglected.
- **Forgetting the factor $1/\cos\theta$.** With thrust kept at $mg$ and $\theta = 30^\circ$, the drone sinks with $g(1 - \cos\theta) = 1.3\unit{m/s^2}$.
- **Saturation.** A propeller cannot give less than zero or more than its maximum. When all requests do not fit, controllers usually give up yaw first and protect roll and pitch.

The model leaves out drag, wind, the time the motors need to change speed, and the change of thrust near the ground or in fast flight. Large manoeuvres need the full rotation, not small angles, and [Euler's equations](../../mechanics/rigid-body/eulers-equations.md) for the body. Six or eight propellers follow the same mixing idea with more columns. The tilt itself must be measured: see [encoders and inertial sensors](../perception-and-navigation/encoders-and-inertial-sensors.md) and the [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md). A [helicopter](../../aerospace-engineering/flight-mechanics/helicopter-flight.md) solves the same problem with one main rotor whose blade angles change during each turn.
