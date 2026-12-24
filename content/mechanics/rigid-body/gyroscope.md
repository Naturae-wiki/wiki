---
id: mechanics/rigid-body/gyroscope
title: Gyroscope
summary: A spinning rotor whose axis resists reorientation, used for navigation and stabilisation.
prerequisites: [mechanics/rigid-body/precession-and-nutation]
tags: [rigid-body, rotation, navigation]
aliases: [giroscopio]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Hold a spinning bicycle wheel by the ends of its axle and try to tip it. Push one end down, and the end moves sideways instead. A gyroscope is a rotor built to show and use this behaviour: a symmetric wheel, spinning fast, mounted so that its axis can turn in any direction. The picture to keep in mind is an arrow along the axis, the angular momentum. A torque adds a little arrow to it. If the main arrow is long, small additions hardly turn it, so the axis holds its direction. When it does turn, it follows the *torque*, not the push.

## Why the axis moves sideways

Let $I$ be the [moment of inertia](moment-of-inertia.md) of the rotor about its spin axis, in $\mathrm{kg\,m^2}$, $\omega$ the spin rate in $\mathrm{rad/s}$, and $\vers{n}$ the unit vector along the axis, on the side given by the right-hand rule. For fast spin the angular momentum is very nearly

$$
\vec L = I\omega\,\vers{n} .
$$

The [angular momentum theorem](../angular-momentum/angular-momentum-theorem.md) says that a torque $\vec\tau$, in $\mathrm{N\,m}$, changes it by $\Delta\vec L = \vec\tau\,\Delta t$ in a short time $\Delta t$. A force $\vec F$ pushing down on the axle at position $\vec r$ from the center has the torque $\vec r\times\vec F$, which is perpendicular to the axle and *horizontal*. So the tip of $\vec L$, and the axle with it, moves horizontally.

![Left: a rotor held at its center, with its axle pushed down at the right end. The torque of the push points away from the viewer, and that is where the end of the axle goes. Right: the same seen from above. In a short time the torque adds $\tau\Delta t$ at right angles to $L$, which turns by the angle $\Omega\Delta t$ and keeps its length.](../../../figures/mechanics/rigid-body/gyroscope-response.svg)

In the right half of the figure the added arrow is perpendicular to $\vec L$, so the length of $\vec L$ stays the same and only its direction changes. The small angle is $\Omega\,\Delta t = \tau\,\Delta t/L$. The axis turns at the rate

$$
\Omega = \frac{\tau}{L} = \frac{\tau}{I\omega} .
$$

**Dimensions.** $[M][L]^2[T]^{-2}$ divided by $[M][L]^2[T]^{-1}$ is $[T]^{-1}$, an angular velocity. **Limit.** The slower the spin, the larger $\Omega$. When it is no longer small compared with $\omega$ the formula fails, and a rotor that does not spin just tips over.

**Worked example.** A disc of mass $2.0\unit{kg}$ and radius $0.10\unit{m}$ has $I = \frac12MR^2 = 0.010\unit{kg\,m^2}$. At $\omega = 300\unit{rad/s}$ its angular momentum is $L = 3.0\unit{kg\,m^2/s}$. A steady torque of $0.50\unit{N\,m}$ across the axis turns it at $\Omega = 0.50/3.0 = 0.167\unit{rad/s}$, about $9.5^\circ$ per second. The same torque on the disc at rest would have it tipping ever faster.

## The torque needed to turn an axis

Now read the result backwards. Suppose the axis is *forced* to turn at angular velocity $\vec\Omega$. A vector of fixed length that turns in this way changes at the rate $\vec\Omega\times\vec L$, so whoever turns it must supply

$$
\vec\tau = \vec\Omega\times\vec L .
$$

The rotor pushes back on its supports with the opposite torque, the **gyroscopic reaction**.

How good is $\vec L = I\omega\,\vers{n}$? Turning the axis adds an angular momentum of its own, $I_\text{t}\,\vers{n}\times\dot{\vers{n}}$, where $I_\text{t}$ is the moment of inertia about a transverse axis. If $\vec\Omega$ is constant and perpendicular to the axis, then $\dot{\vers{n}} = \vec\Omega\times\vers{n}$ and this extra part is $I_\text{t}\,\vers{n}\times(\vec\Omega\times\vers{n}) = I_\text{t}\vec\Omega$. It is constant, so it needs no torque, and the formula is exact. For a steady turn at another angle the correction is smaller than the main term by a factor of order $\Omega/\omega$.

**A ship's flywheel.** A flywheel with $I = 500\unit{kg\,m^2}$ turns at $3000$ revolutions per minute ($314\unit{rad/s}$) on a horizontal shaft, so $L = 1.57\times10^5\unit{kg\,m^2/s}$. When the ship changes heading at $2^\circ$ per second, $\Omega = 0.0349\unit{rad/s}$ and $\tau = 5.5\unit{kN\,m}$. With bearings $2.0\unit{m}$ apart, one is pressed down and the other lifted with $2.7\unit{kN}$, on top of the weight. If the shaft runs along the ship, pitching in the waves turns it too, and presses the bearings sideways with a load that reverses with every swing.

## Does a bicycle lean because of its wheels?

Only very slightly. A rider turning at speed $v$ on a circle of radius $R$ needs a sideways force $Mv^2/R$ from the road. It acts at the ground, below the center of mass at height $h$, and would tip the rider outwards. The lean lets the weight balance this. With $\theta$ measured from the vertical, and torques taken about the center of mass, $Mgh\sin\theta = (Mv^2/R)\,h\cos\theta$, or

$$
\tan\theta = \frac{v^2}{gR} .
$$

No spinning part is needed: a skater leans in the same way. The wheels add their own angular momentum, which must be turned too. If each has mass $m$ and radius $r$, concentrated in the rim, then together $L = 2mrv$, turned at the rate $\Omega = v/R$. The required torque $L\Omega\cos\theta$ has the sense that asks for a little more lean:

$$
\tan\theta = \frac{v^2}{gR}\left(1 + \frac{2mr}{Mh}\right) .
$$

Take $v = 6\unit{m/s}$, $R = 15\unit{m}$, a total mass $M = 85\unit{kg}$ with $h = 1.0\unit{m}$, and wheels with $m = 1.5\unit{kg}$, $r = 0.34\unit{m}$. The first formula gives $13.7^\circ$. The bracket is $1.012$, and the lean becomes $13.9^\circ$. The tipping torque sets the lean; the gyroscopic part is a correction of about one per cent.

## Keeping a direction, and the turning Earth

Mount the rotor in *gimbals*, nested rings that let the frame turn freely without passing on any torque. Then $\vec L$ is constant in an inertial frame and the axis keeps pointing at the same distant star. The Earth, meanwhile, turns at $\omega_\text{E} = 7.29\times10^{-5}\unit{rad/s}$. At latitude $\lambda$ the vertical part of this rotation is $\omega_\text{E}\sin\lambda$, so a free gyroscope with a horizontal axis drifts about the vertical at that rate: $15.0^\circ$ per hour at the pole and $10.6^\circ$ per hour at $45^\circ$. The [Foucault pendulum](../kinematics/foucault-pendulum.md) shows the same rate. Because of the horizontal part, $\omega_\text{E}\cos\lambda$, the axis also tilts, unless it points north or south.

Real instruments have to fight stray torques. If the center of mass of the disc above misses the support by one micrometre, its weight produces up to $2.0\times10^{-5}\unit{N\,m}$, and the axis drifts at $\Omega = \tau/L = 6.5\times10^{-6}\unit{rad/s}$, or $1.3^\circ$ per hour.

**Gyrocompass.** Now keep the axis horizontal, for instance with a weight, but let it turn freely about the vertical. The Earth's rotation carries the horizontal plane around, and a supporting torque results that swings the axis towards north. With $\alpha$ the angle from north,

$$
I_\text{t}\ddot\alpha = -I\omega\,\omega_\text{E}\cos\lambda\,\sin\alpha ,
$$

a pendulum equation. For the disc above, with $I_\text{t} = 0.005\unit{kg\,m^2}$, small swings at $45^\circ$ latitude take about $36\unit{s}$. Damping makes the axis settle on *true* north, with no use of magnetism. At the poles $\cos\lambda = 0$ and the compass fails.

**Rate gyroscope.** A spring holds the axis in a turning vehicle. The spring supplies $\tau = I\omega\,\Omega$, so its deflection measures the rate of turn $\Omega$.

## Common mistakes and limits

- **"The gyroscope resists the push."** It yields, but at right angles, and the motion lasts only as long as the torque does.
- **"The axis can never fall."** Its end follows the torque. A light friction torque that opposes the sideways motion makes the axis sink.
- **Forgetting the nutation.** A torque applied suddenly also sets off a small, fast nodding. The formula gives the average motion ([precession and nutation](precession-and-nutation.md)).
- **Calling every gyro a rotor.** The sensors in phones are vibrating structures that use the [Coriolis force](../kinematics/coriolis-force.md), and ring-laser gyros use light.

## Connections

The rule $\Omega = \tau/L$ is the fast-spin limit of the [symmetric top](symmetric-top.md), and gravity acting on a tilted top is its best-known case. With the torque removed, stability is a matter for the [torque-free rigid body](torque-free-rigid-body.md). The same equation describes the [Zeeman effect](../../atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect.md) and [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md), where a magnetic field turns the spin of electrons and nuclei.
