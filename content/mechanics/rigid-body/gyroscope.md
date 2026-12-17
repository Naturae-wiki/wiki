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

A gyroscope is a rapidly spinning, symmetric rotor mounted so that its axis can point in any direction. Its large angular momentum $\vec L = I\omega\,\hat n$ ($I$ the moment of inertia about the spin axis, $\omega$ the spin rate, $\hat n$ the axis direction) makes the axis resist changes of orientation, the basis of many instruments.

## Torque and gyroscopic response

The rotational law $\dd\vec L/\dd t = \vec\tau$ says that a torque changes $\vec L$ in its own direction, not in the direction of the push. A torque perpendicular to the axis therefore turns the axis about a direction perpendicular to both. If the axis is made to turn at angular velocity $\vec\Omega$ (as in [precession](precession-and-nutation.md)), the torque required is

$$
\vec\tau = \vec\Omega\times\vec L ,
$$

valid when $\Omega\ll\omega$. The rotor in turn exerts the opposite torque on whatever forces the turning (the gyroscopic reaction), which is why a bicycle leans into a turn and why large flywheels aboard ships need careful mounting.

**Example.** A rotor with $I = 0.01\unit{kg\,m^2}$ spins at $\omega = 300\unit{rad/s}$, so $L = 3\unit{kg\,m^2/s}$. A steady torque of $0.5\unit{N\,m}$ perpendicular to the axis turns the axis at $\Omega = \tau/L = 0.5/3 \approx 0.167\unit{rad/s}$, or about $9.5^\circ$ per second. Limiting case: as $\omega\to0$ the response $\Omega=\tau/L$ grows without bound, and the approximation fails: a slow rotor simply falls over.

## A free gyroscope as a direction reference

If a gyroscope is mounted in gimbals so that no torque acts on the rotor, then $\vec L$ stays fixed in an inertial frame and the axis keeps pointing to the same distant stars. Compared with the Earth, the axis appears to rotate. Seen from a point at latitude $\lambda$, the Earth rotates with $\omega_E \approx 7.29\times10^{-5}\unit{rad/s}$ (one turn per sidereal day), and the component of this rotation about the local vertical is $\omega_E\sin\lambda$. A free gyroscope with horizontal axis therefore appears to turn about the vertical at that rate. At $\lambda = 45^\circ$ this is $5.2\times10^{-5}\unit{rad/s}\approx 10.6^\circ$ per hour, and at the pole it is the full $15^\circ$ per hour.

## Applications

- **Gyrocompass.** A gyroscope constrained to stay in the horizontal plane feels a torque from the Earth's rotation until its axis settles along the meridian. It then points to true north independent of magnetic fields.
- **Rate gyroscope.** A gimbal-mounted rotor held by a spring measures rotation about a perpendicular axis: the gyroscopic torque $\Omega L$ deflects the spring by an amount proportional to the rotation rate $\Omega$. Modern devices use vibrating (MEMS) structures or ring lasers that rely on other physical effects but are used for the same purpose.
- **Stabilisation.** Spinning wheels give satellites, aircraft instruments and ships angular stiffness; the stiffness grows with $L$, which is why such rotors are heavy and fast.

Note that the idealised result $\vec\tau = \vec\Omega\times\vec L$ neglects nutation, which in practice is damped by friction in the bearings.
