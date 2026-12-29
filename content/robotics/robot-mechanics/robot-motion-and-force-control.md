---
id: robotics/robot-mechanics/robot-motion-and-force-control
title: "Motion and force control of robots"
summary: "Independent joint control, computed torque, and impedance control for a robot that touches its environment."
prerequisites: [control-engineering/classical-control/pid-control, robotics/robot-mechanics/manipulator-dynamics]
tags: [robotics, control, computed-torque, impedance-control]
aliases: ["controllo del moto dei robot", "controllo a coppia calcolata", "controllo di impedenza"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Impedance control"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Impedance_control
    license: CC-BY-SA-4.0
    note: "Checked: impedance control imposes spring-mass-damper behaviour, uses a model of the robot dynamics, and stiffness may differ by direction."
---

Waving a hand in the air and wiping a window are different tasks. In the air only the position matters, and the muscles may be as stiff as they like. Against the glass, a hand that insisted on an exact position a few millimetres behind the surface would press very hard, or break the window. A robot meets the same two situations. In free motion its controller must make the joints follow a planned [trajectory](trajectory-generation.md) in spite of gravity and inertia. In contact it must also decide how hard to push. The picture to keep in mind for contact is a spring between the hand and the point where it is told to be: the controller chooses how stiff that spring is.

## The arm and the joint-by-joint controller

Let $q$ be the vector of joint angles, in $\mathrm{rad}$. The [dynamics of the arm](manipulator-dynamics.md) are

$$
M(q)\,\ddot q + C(q,\dot q)\,\dot q + g(q) = \tau + J^{\mathsf T}F .
$$

$M$ is the inertia matrix, in $\mathrm{kg\,m^2}$, $C\dot q$ collects the Coriolis and centrifugal torques, $g$ the gravity torques, and $\tau$ the motor torques, in $\mathrm{N\,m}$. $F$ is the force of the environment *on the hand*, in $\mathrm{N}$, and $J$ is the [Jacobian](manipulator-jacobian.md). Joint friction is left out.

The simplest controller treats every joint as if the others did not exist. With the desired motion $q_d(t)$ and the error $e = q_d - q$, **independent joint control** applies to joint $i$

$$
\tau_i = K_{P,i}\,e_i + K_{D,i}\,\dot e_i .
$$

This is the PD part of a [PID controller](../../control-engineering/classical-control/pid-control.md): a spring and a damper pulling towards the desired angle. Everything else, including gravity and the other joints, is a disturbance. When the arm holds still, $\dot e = 0$ and the spring must carry gravity, so $e_i = g_i/K_{P,i}$. An integral term removes this constant error. Adding the computed gravity torque $g(q)$ to $\tau$ removes it at once, if the model is right.

Large gear ratios help independent control. A motor with rotor inertia $I_m$ behind a gear of ratio $N$ adds $N^2I_m$ to the joint inertia. This part is constant, so it can hide the variable and coupled part $M(q)$.

## Computed torque

If the model is known, use it to cancel the dynamics. Take $F = 0$ and choose

$$
\tau = M(q)\left(\ddot q_d + K_D\dot e + K_Pe\right) + C(q,\dot q)\,\dot q + g(q) ,
$$

where the gains are now diagonal matrices, $K_P$ in $\mathrm{s^{-2}}$ and $K_D$ in $\mathrm{s^{-1}}$. Put this into the equation of motion. The terms in $C$ and $g$ cancel on both sides, leaving

$$
M(q)\left(\ddot q_d - \ddot q + K_D\dot e + K_Pe\right) = 0 .
$$

The inertia matrix is positive definite, hence invertible, so the bracket itself is zero:

$$
\ddot e + K_D\,\dot e + K_P\,e = 0 .
$$

A nonlinear, coupled arm has become a set of separate linear [damped oscillators](../../mechanics/oscillations/damped-oscillator.md) for the errors, the same in every posture. Taking $K_P = \omega_c^2$ and $K_D = 2\omega_c$ for each joint gives critical damping, and an initial error fades in a few times $1/\omega_c$. This is the **computed torque** method, a case of *feedback linearisation*.

The cancellation is only as good as the model. An unknown load in the gripper changes $M$ and $g$, and the difference reappears as a disturbance on the right-hand side.

## Worked example: one link

A link turns in a vertical plane. Its inertia about the joint is $I = 0.50\unit{kg\,m^2}$, its mass $4.0\unit{kg}$, and its centre of mass is $0.25\unit{m}$ from the axis. With $q$ measured from the horizontal, gravity asks for a torque $G\cos q$ with $G = 4.0\cdot9.81\cdot0.25 = 9.81\unit{N\,m}$. Choose $\omega_c = 10\unit{rad/s}$, so $K_P = 100\unit{s^{-2}}$ and $K_D = 20\unit{s^{-1}}$. As a joint spring this is $IK_P = 50\unit{N\,m/rad}$.

Holding the link near the horizontal with PD alone, the error is about $9.81/50 = 0.20\unit{rad} = 11^\circ$. Now let the link rise from $0^\circ$ to $90^\circ$ in $1\unit{s}$ along a minimum-jerk trajectory, with the same gains for four controllers. The left panel of the figure shows the simulated error.

| Controller | largest error |
|---|---|
| PD | $14.2^\circ$ |
| PD and gravity torque | $3.9^\circ$ |
| computed torque, model $20\,\%$ too low | $3.6^\circ$ |
| computed torque, exact model | less than $0.1^\circ$ |

Even the plain PD error fades at the end, because gravity has no torque about the joint when the link is vertical.

![Left: error of one link that swings up by 90 degrees in 1 s, with equal gains. PD alone lags by 14 degrees; adding gravity compensation or a computed torque with a model 20 percent too low leaves about 4 degrees; the exact model leaves almost none. Right: a 2 kg hand reaches a wall at 0.1 m/s and is commanded to a point 5 mm inside it. The stiff hand (50 kN/m) ends at 167 N. The compliant hand (0.5 kN/m) hits with 46 N, bounces, and later settles at 2.5 N, outside the graph.](../../../figures/robotics/robot-mechanics/joint-tracking-and-wall-contact.svg)

## Contact and impedance control

Consider one direction $x$ of the hand, with effective mass $m$ and gravity compensated. A wall occupies $x > 0$ and responds as a spring of stiffness $k_e$, so $F = -k_ex$ when $x > 0$. The robot is told to go to $x_d$, slightly inside the wall. **Impedance control** does not prescribe $x$ or $F$ separately. It prescribes the relation between them, that of a mass, a damper and a spring:

$$
m\,(\ddot x - \ddot x_d) + B\,(\dot x - \dot x_d) + K\,(x - x_d) = F ,
$$

with $B$ in $\mathrm{N\,s/m}$ and $K$ in $\mathrm{N/m}$ chosen by the designer. Since $m\ddot x = u + F$, where $u$ is the force supplied by the motors, the law that achieves this is

$$
u = m\ddot x_d + B(\dot x_d - \dot x) + K(x_d - x) .
$$

No force sensor is needed, because the natural mass $m$ was kept. Imposing a different apparent mass does require a measurement of $F$. For an arm, $u$ becomes a force vector, turned into joint torques by $\tau = J^{\mathsf T}u + g(q)$. In several directions, $m$ becomes a matrix that depends on posture, and further velocity terms appear when the motion is fast.

At rest, $K(x - x_d) = -k_ex$. Hence $x = Kx_d/(K+k_e)$, and the robot presses with

$$
|F| = k_e x = \frac{K\,k_e}{K + k_e}\,x_d .
$$

These are two springs in series: the softer one decides. Take $k_e = 100\unit{kN/m}$ and a position error of the wall of $x_d = 5\unit{mm}$.

- Stiff robot, $K = 50\unit{kN/m}$: $|F| = 33.3\unit{kN/m}\cdot0.005\unit{m} = 167\unit{N}$.
- Compliant robot, $K = 0.5\unit{kN/m}$: $|F| = 2.5\unit{N}$.

The first blow is another matter. With $m = 2.0\unit{kg}$ arriving at $v = 0.1\unit{m/s}$, the kinetic energy $\tfrac12mv^2$ goes into the wall spring, $\tfrac12F^2/k_e$. This gives $F \approx v\sqrt{mk_e} = 45\unit{N}$, whatever $K$ is, as long as $K \ll k_e$. Low stiffness does not soften the impact. Low speed and low moving mass do, or a soft cover on the hand.

**Force control** goes further and feeds back the measured force, often through a PI controller. One cannot impose force and position along the same direction, since the environment ties them together. For wiping a window, control the force along the normal and the position along the glass. This split is called *hybrid position/force control*.

## Checks, mistakes and limits

- **Dimensions.** $K_Pe$ is in $\mathrm{rad/s^2}$, and $M$ times it is a torque. In the independent law the gain has other units, $\mathrm{N\,m/rad}$.
- **Limiting cases.** For $K \to \infty$ the pressing force tends to $k_ex_d$: the robot becomes a pure position source. For $K \to 0$ it tends to zero.
- **"Stiffer is better."** This holds in free motion, up to the limits set by sampling, delays and flexible joints. In contact it turns small position errors into large forces.
- **Damping chosen in free space.** With $B = 2\sqrt{mK}$ the compliant hand is critically damped in air. On the wall the stiffness is $K + k_e$ and the damping ratio drops to $0.07$, so it bounces, as the figure shows.
- **Wrong sign of $F$.** Here $F$ acts on the robot. If $F$ is the force the robot exerts, the sign of $J^{\mathsf T}F$ changes.
- **Torque limits.** The cancellation assumes that motors can deliver $\tau$. When they saturate, the linear error equation no longer holds.

The page rests on the *dynamics of robot arms* and on PID control. An error equation that is linear and known can also be treated with [state-space methods](../../control-engineering/state-space-control/state-space-models.md) such as the [linear quadratic regulator](../../control-engineering/state-space-control/linear-quadratic-regulator.md). Joint angles and speeds come from [encoders](../perception-and-navigation/encoders-and-inertial-sensors.md), and controlled contact with the ground is the basis of [legged locomotion](legged-locomotion.md).
