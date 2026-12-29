---
id: aerospace-engineering/flight-mechanics/helicopter-flight
title: Helicopter flight
summary: Hover power, blade flapping, collective and cyclic control, and autorotation.
prerequisites: [aerospace-engineering/flight-mechanics/propellers]
tags: [helicopters, rotor, hover, autorotation, flight-mechanics]
aliases: [volo dell'elicottero, autorotazione, flappeggio delle pale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Autorotation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Autorotation
    license: CC-BY-SA-4.0
    note: "Checked in words: upward flow and freewheeling clutch, driven, driving and stall regions, least descent rate at 50 to 90 knots, near-parachute drag at zero airspeed, flare."
---

A helicopter carries its wings on a rotating shaft, so they move through the air even when the aircraft stands still. The rotor pushes air down, and the reaction holds up the weight. This freedom from forward speed is expensive, because in hover the rotor must work on a limited stream of air. It also creates a problem that wings do not have: in forward flight the blade on one side moves with the flight speed and the blade on the other side against it. The rotor solves this by letting its blades move up and down, and the same motion is used to steer.

## Power in hover

Treat the rotor as the [actuator disc](propellers.md) at zero axial speed. Let $T$ be the thrust in $\mathrm{N}$, $A = \pi R^2$ the disc area for blade length $R$, and $\rho$ the air density. The induced velocity through the disc and the ideal power are

$$
v_h = \sqrt{\frac{T}{2\rho A}}, \qquad P_i = Tv_h = \frac{T^{3/2}}{\sqrt{2\rho A}} .
$$

In hover $T$ equals the weight $W$, apart from the download of the wake on the fuselage. The ratio $T/A$ is the **disc loading**. A low disc loading, a large rotor for the weight, means low power per newton.

A real rotor needs more. Uneven inflow and tip losses multiply the ideal power by a factor $\kappa$, typically around $1.15$. The blades also have profile drag. For $B$ blades of constant chord $c$, turning at $\Omega$ in $\mathrm{rad/s}$, with a mean drag coefficient $c_{d0}$, the drag of an element at radius $r$ is $\tfrac12\rho(\Omega r)^2c\,c_{d0}\,\dd r$ and its power is that times $\Omega r$:

$$
P_0 = B\int_0^R\tfrac12\rho(\Omega r)^3c\,c_{d0}\,\dd r = \rho A(\Omega R)^3\,\frac{\sigma c_{d0}}{8}, \qquad \sigma = \frac{Bc}{\pi R} .
$$

The **solidity** $\sigma$ is the blade area divided by the disc area. The **figure of merit** $P_i/(\kappa P_i + P_0)$ compares ideal and actual hover power.

The engine torque $Q = P/\Omega$ on the rotor has an equal reaction on the fuselage. A tail rotor, or a second main rotor turning the other way, must balance it.

## Forward flight

At forward speed $V$ the rotor sweeps through fresh air, and more mass passes through it per second. For a nearly level disc the momentum theory uses the resultant speed:

$$
v_i = \frac{T}{2\rho A\sqrt{V^2 + v_i^2}} .
$$

At large $V$, $v_i \approx T/(2\rho AV)$: the induced power falls with speed, like the induced drag of a wing. The profile power grows slowly, roughly as $P_0(1 + 4.65\mu^2)$, where $\mu = V/(\Omega R)$ is the **advance ratio of the rotor**. The drag of the fuselage takes $\tfrac12\rho fV^3$, where $f$ is its equivalent drag area in $\mathrm{m^2}$. The sum has a minimum at moderate speed.

![Left: power of the example helicopter in level flight at sea level. The total (solid) is the sum of induced (dash-dotted), blade profile (dashed) and fuselage (dotted) power, and is least near 31 m/s. Right: the rotor from above at 60 m/s with tip speed 210 m/s. Red arrows show the speed of blade sections through the air, 270 m/s at the advancing tip and 150 m/s at the retreating tip. In the shaded circle the air meets the blade from behind.](../../../figures/aerospace-engineering/flight-mechanics/helicopter-power-and-blade-speeds.svg)

## Flapping blades

Let $\psi$ be the angle of a blade from the tail, in the direction of rotation. A section at radius $r$ meets the air at $\Omega r + V\sin\psi$. The **advancing** blade ($\psi = 90^\circ$) is fast and the **retreating** blade ($\psi = 270^\circ$) is slow. With rigid blades at a fixed angle, the lift would be much larger on the advancing side and the aircraft would roll over.

A flapping hinge at the root, or a flexible root, lets the blade rise by an angle $\beta$. Consider a hinge on the axis and let $I$ be the blade's moment of inertia about it. The centrifugal force on an element $\dd m$ is $\Omega^2r\,\dd m$. For small $\beta$ its arm about the hinge is $r\beta$, which gives a restoring moment $\Omega^2\beta\int r^2\,\dd m = I\Omega^2\beta$.

Air also resists flapping. An upward velocity $r\dot\beta$ reduces the angle of attack by $r\dot\beta/(\Omega r) = \dot\beta/\Omega$. With lift slope $a$ per radian, the moment lost is

$$
\int_0^R\tfrac12\rho(\Omega r)^2c\,a\,\frac{\dot\beta}{\Omega}\,r\,\dd r = \frac{\rho acR^4}{8}\,\Omega\dot\beta .
$$

With the **Lock number** $\gamma = \rho acR^4/I$, the blade obeys

$$
\ddot\beta + \frac\gamma8\,\Omega\dot\beta + \Omega^2\beta = \frac{M(\psi)}{I},
$$

where $M$ is the rest of the aerodynamic moment; the small moment of the blade's weight is neglected. This is a [driven oscillator](../../mechanics/oscillations/driven-oscillator.md) whose natural frequency is the rotation frequency itself. A moment $M_1\sin\Omega t$, with $\psi = \Omega t$, drives it exactly at resonance, and inserting $\beta = -\beta_1\cos\psi$ gives

$$
\beta = -\frac{8M_1}{\gamma I\Omega^2}\cos\psi .
$$

The response lags the force by $90^\circ$. The extra lift peaks on the advancing side, but the blade is highest over the nose ($\psi = 180^\circ$). While it rises on the advancing side its angle of attack falls, and while it sinks on the retreating side its angle of attack grows. This evens out the lift. The disc tilts backwards, and the pilot must correct this.

## Collective and cyclic control

The **collective** lever changes the pitch angle of all blades together and so changes the thrust. The **cyclic** stick varies the pitch once per turn through a tilting swashplate. Because of the $90^\circ$ lag, the pitch must be changed a quarter turn before the desired effect. To tilt the disc forwards, blades get the largest pitch on the retreating side and the smallest on the advancing side. They are then highest over the tail and lowest over the nose. The thrust tilts forwards with the disc and pulls the aircraft along. The **pedals** change the thrust of the tail rotor and control yaw.

## Worked example

Take $m = 2200\unit{kg}$, $R = 5.5\unit{m}$, three blades with $c = 0.35\unit{m}$, tip speed $\Omega R = 210\unit{m/s}$, $c_{d0} = 0.011$, $\kappa = 1.15$, $f = 1.0\unit{m^2}$ and $\rho = 1.225\unit{kg/m^3}$.

1. $W = 21.6\unit{kN}$ and $A = 95.0\unit{m^2}$: the disc loading is $227\unit{N/m^2}$ and $v_h = 9.6\unit{m/s}$.
2. $P_i = 208\unit{kW}$, so $\kappa P_i = 239\unit{kW}$. With $\sigma = 0.0608$, $P_0 = 90\unit{kW}$. The hover power is $329\unit{kW}$ and the figure of merit $0.63$.
3. With $\Omega = 38.2\unit{rad/s}$ the torque is $8.6\unit{kN\,m}$. A tail rotor $6.5\unit{m}$ behind the shaft must give $1.3\unit{kN}$.
4. The least power is $191\unit{kW}$ at $31\unit{m/s}$, $58\,\%$ of the hover power. At $60\unit{m/s}$ it has risen to $295\unit{kW}$, close to the hover value.
5. A uniform blade of $30\unit{kg}$ has $I = mR^2/3 = 303\unit{kg\,m^2}$. With $a = 5.7$ per radian, $\gamma = 7.4$. The damping ratio is $\gamma/16 = 0.46$: the blade settles within about one turn, and its resonance is harmless.

## Autorotation

If the engine fails, a freewheeling clutch lets the rotor turn on. The pilot at once lowers the collective, and the aircraft descends so that air flows *up* through the disc. Over the middle part of the blades the relative wind now comes from below, and the lift tilts slightly forwards and drives the rotation. The outer part is slowed by drag, and the innermost part is stalled. The rotor speed settles where the torques balance.

In steady descent gravity supplies the power that the engine gave: $Wv_d \approx P$. The slowest descent is then near the speed of least power, here $191\,000/21\,600 = 8.9\unit{m/s}$ at $31\unit{m/s}$, a path about $16^\circ$ below the horizontal. A vertical descent is much faster: the rotor then acts almost like a parachute of its own area.

Near the ground the pilot raises the nose to slow down and then raises the collective, spending the energy of the rotor. Here the three blades store $\tfrac32I\Omega^2 = 660\unit{kJ}$, equal to $2.0\unit{s}$ of hover power, and only part of it can be used before the blades stall. Heights and speeds from which no safe landing is possible are therefore avoided.

## Checks, mistakes and connections

- **Dimensions.** $\rho A(\Omega R)^3$ is $\mathrm{(kg/m^3)\,m^2\,(m/s)^3} = \mathrm{W}$.
- **Limit.** For $V = 0$ the forward-flight formula returns $v_i = v_h$.
- **"Hovering needs the least power."** In this example it takes $1.7$ times the minimum.
- **"In autorotation the rotor works like a fan pushed by the fall, so more pitch gives more drive."** Too much pitch slows the rotor and stalls the blades.
- **Speed limit.** At high speed the retreating blade nears stall while the advancing tip nears the speed of sound: at $60\unit{m/s}$ its Mach number is already $0.79$.
- **Limits.** The formulas fail in steep powered descent, where the rotor sinks into its own wake. Close to the ground the hover power is lower than calculated.

The power curve has the same origin as that of aircraft in [steady flight](steady-level-flight.md), and the airfoil limits come from [stall](../aerodynamics/high-lift-devices.md) and [transonic flow](../aerodynamics/transonic-flight.md).
