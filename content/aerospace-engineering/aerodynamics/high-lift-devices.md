---
id: aerospace-engineering/aerodynamics/high-lift-devices
title: Stall and high-lift devices
summary: Maximum lift, separation, slats and flaps, and the stall speed that sets take-off and landing.
prerequisites: [aerospace-engineering/aerodynamics/airfoils, fluid-dynamics/viscous-fluids/boundary-layer]
tags: [stall, flaps, slats, maximum-lift, aerodynamics]
aliases: [ipersostentatori, stallo, dispositivi di ipersostentazione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: High-lift device
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/High-lift_device
    license: CC-BY-SA-4.0
    note: "Checked: flaps add camber and, if travelling, chord; slats guide the flow at the nose; blown flaps re-energise the boundary layer; 747-400 devices add 21% area and 90% lift."
---

A wing that is good for fast flight is poor for slow flight. At cruise speed a small wing with little camber gives enough lift with little drag. On the runway the same wing would have to move very fast to hold the aircraft up, because lift falls with the square of the speed and the lift coefficient cannot be raised without limit. At some angle of attack the air stops following the upper surface, and the lift no longer grows. **High-lift devices** are parts of the wing that move out for take-off and landing. They change the shape for a few minutes, so that the wing carries more lift before the air breaks away, and the aircraft can fly slowly.

## Maximum lift and stall speed

In steady level flight the lift equals the weight $W$ in $\mathrm{N}$. With air density $\rho$, wing area $S$ in $\mathrm{m^2}$ and lift coefficient $C_L$,

$$
W = \tfrac12\rho V^2SC_L .
$$

Flying more slowly requires a larger $C_L$. The greatest value the wing can reach is $C_{L,\text{max}}$, so the lowest speed for steady level flight, the **stall speed**, is

$$
V_\text{s} = \sqrt{\frac{2W}{\rho SC_{L,\text{max}}}} .
$$

The ratio $W/S$, in $\mathrm{N/m^2}$, is the **wing loading**. In a manoeuvre with lift $nW$, where $n$ is the load factor, the same steps give $V_\text{s}\sqrt n$. In a level turn banked at $60^\circ$, $n = 2$ and the wing stalls at $1.41\,V_\text{s}$.

By convention $S$ is the area with the devices retracted, even when they enlarge the wing. Part of the rise in $C_{L,\text{max}}$ is then simply extra area.

## What limits the lift

The upper surface of an [airfoil](airfoils.md) has a suction peak near the nose. By Bernoulli's principle the pressure coefficient $c_p = (p - p_\infty)/(\tfrac12\rho V^2)$ and the local speed $v$ just outside the [boundary layer](../../fluid-dynamics/viscous-fluids/boundary-layer.md) are related by

$$
c_p = 1 - \left(\frac vV\right)^2 .
$$

From the peak to the trailing edge the air must slow down to about the stream speed $V$. If $c_p = -3$ at the peak, then $v = 2V$ there; if $c_p = -8$, $v = 3V$. The pressure rises along the way, and the slow air near the surface has little kinetic energy to climb this rise. When the rise is too steep, the friction at the wall falls to zero, the flow near the wall reverses, and the stream leaves the surface. This is **separation**.

Raising the angle of attack makes the suction peak higher, so it brings separation closer. Three patterns are commonly distinguished.

- **Trailing-edge stall.** On thick sections separation starts at the rear and creeps forward. The lift curve rounds off gently.
- **Leading-edge stall.** On sections with a sharper nose the flow breaks away near the peak and does not reattach. The lift drops suddenly.
- **Thin-airfoil stall.** On very thin sections a bubble of separated flow forms at the nose and grows along the chord until it covers the surface.

To raise the maximum lift, a device must do at least one of three things: carry more lift for the same suction peak, give the boundary layer more energy, or increase the area.

## Flaps

A **flap** is a rear part of the wing that turns downwards. The first effect is camber. [Thin airfoil theory](thin-airfoil-theory.md) gives the size of it. Let the camber line be straight up to a hinge at $x_\text{h}$ and then slope down by a small angle $\delta$, so that $\dd z/\dd x = -\delta$ behind the hinge. With $x = \tfrac c2(1 - \cos\theta)$ and the hinge at $\theta_\text{h}$, the zero-lift angle is

$$
\alpha_0 = \frac1\pi\int_0^\pi\frac{\dd z}{\dd x}(1 - \cos\theta)\,\dd\theta = -\frac\delta\pi\int_{\theta_\text{h}}^\pi(1 - \cos\theta)\,\dd\theta = -\frac\delta\pi\left(\pi - \theta_\text{h} + \sin\theta_\text{h}\right) .
$$

For a flap over the last quarter of the chord, $\cos\theta_\text{h} = 1 - 2\cdot0.75 = -0.5$ and $\theta_\text{h} = 120^\circ$. The bracket divided by $\pi$ is $0.609$. A flap of only a quarter of the chord therefore works like turning the whole section by $61\,\%$ of the flap angle. A deflection of $10^\circ$ moves $\alpha_0$ by $-6.1^\circ$ and adds $2\pi\cdot0.609\cdot10\pi/180 = 0.67$ to $c_l$ at the same angle of attack. Real flaps give less, because friction thickens the boundary layer over the bend, and at large angles the flow leaves a plain flap.

Three refinements follow.

- **Plain flap.** The rear part simply rotates about a hinge.
- **Slotted flap.** A gap between wing and flap lets air pass from below to above. The flap starts with a fresh, thin boundary layer. The low pressure over the flap's nose also raises the speed at the trailing edge of the wing in front, so the air there does not have to slow down so much.
- **Fowler flap.** It slides backwards on tracks as well as turning, and adds chord. If the coefficient based on the true area is $C_L'$ and the area grows from $S$ to $S'$, the coefficient based on $S$ is $C_L'S'/S$.

![Top: a section with devices retracted and with slat and slotted flap extended (schematic). Bottom: model lift curves. The flap moves the curve to the left and raises its maximum, at a somewhat smaller stall angle. The slat extends the curve to larger angles. The dots mark the maxima 1.5, 2.2 and 2.7; the values are chosen to show the trend and do not belong to a particular wing.](../../../figures/aerospace-engineering/aerodynamics/slat-and-flap-lift-curves.svg)

## Slats

A **slat** is a small airfoil in front of the leading edge, separated from the wing by a slot. It is often explained as a nozzle that blows fast air into the boundary layer. The main effect is different. The slat carries lift, so it has a clockwise circulation of its own (stream from the left). Behind it, at the nose of the wing, this circulation pushes the air *down*. The nose meets the air at a smaller local angle and its suction peak becomes lower. The boundary layer of the wing then has an easier climb, and separation is postponed to a larger angle of attack. The slat's wake must stay separate from the new boundary layer of the wing for a while, which fixes the best width of the gap.

A slat hardly moves the lift curve at small angles. It extends it. Flap and slat therefore complement each other: a flap increases the lift at a given angle but loads the nose more, and the slat protects the nose. Another way to delay separation is to feed energy directly into the slow layer. **Blown flaps** send compressed air from the engines along the surface.

## Worked example: a landing airliner

An aircraft of mass $60\,000\unit{kg}$ has $S = 125\unit{m^2}$, so $W = 588\unit{kN}$. It lands at sea level, $\rho = 1.225\unit{kg/m^3}$. Take the approach speed as $1.3\,V_\text{s}$, a margin used here as an example. The three values of $C_{L,\text{max}}$ in the table are assumed too. After touching down at this speed it brakes at a constant $2.0\unit{m/s^2}$, so the ground roll is $V^2/(2\cdot2.0)$.

| | retracted | flaps part out | flaps and slats fully out |
|---|---|---|---|
| $C_{L,\text{max}}$ | $1.5$ | $2.0$ | $2.7$ |
| stall speed | $71.6\unit{m/s}$ | $62.0\unit{m/s}$ | $53.4\unit{m/s}$ |
| approach speed | $93.1\unit{m/s}$ | $80.6\unit{m/s}$ | $69.4\unit{m/s}$ |
| kinetic energy | $260\unit{MJ}$ | $195\unit{MJ}$ | $144\unit{MJ}$ |
| ground roll | $2165\unit{m}$ | $1624\unit{m}$ | $1203\unit{m}$ |

The speed falls as $1/\sqrt{C_{L,\text{max}}}$, by $25\,\%$ from the first column to the last. The energy that the brakes and the air must absorb falls as $1/C_{L,\text{max}}$, by $44\,\%$, and so does the ground roll. To reach the same stall speed without devices, the wing area would have to be $125\cdot2.7/1.5 = 225\unit{m^2}$, which would add weight and friction drag during the whole flight.

Air density matters too. At $1500\unit{m}$ on a day at $30\,^\circ\mathrm{C}$ the density is $0.972\unit{kg/m^3}$ (standard pressure at that height). The stall speed rises by $12\,\%$ and the ground roll, at the same deceleration, by $26\,\%$.

For comparison, the devices of the Boeing 747-400 are reported to increase the wing area by $21\,\%$ and the lift by $90\,\%$.

## Checks, mistakes and connections

- **Dimensions.** $W/(\rho S)$ has units $\mathrm{(N/m^2)/(kg/m^3) = m^2/s^2}$, a speed squared.
- **Limit.** For $\delta \to 0$ the flap has no effect. For a hinge at the nose, $\theta_\text{h} = 0$, the bracket is $\pi$ and the whole section turns by $\delta$, as it should.
- **"Stall happens at a certain speed."** It happens at a certain angle of attack. The stall speed holds for one weight, density, load factor and configuration.
- **"Flaps raise the stall angle."** They usually lower it slightly. The nose need not point as high, which also helps the pilots to see the runway.
- **"Full flaps are always best."** Large deflections add much drag. This is welcome on landing. At take-off the aircraft must still accelerate and climb, so a smaller setting is normally used.
- **The whole wing.** The maximum of a wing is lower than that of its section, since not all sections reach their limit together. Designers try to make the inner wing stall first, so that the ailerons near the tips keep working.
- **Limits of the formulas.** The flap result is for small angles and attached flow. Maximum lift itself depends on viscosity and turbulence, and is found from experiments, in [wind tunnels](wind-tunnels.md) and in flight, or from detailed computation.

The stall speed is the left end of the curves in [steady flight performance](../flight-mechanics/steady-level-flight.md). The sweep that helps in [transonic flight](transonic-flight.md) lowers the maximum lift, which makes good high-lift devices more important on fast aircraft.
