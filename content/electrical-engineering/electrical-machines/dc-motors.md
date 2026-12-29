---
id: electrical-engineering/electrical-machines/dc-motors
title: "DC motors"
summary: "Back electromotive force and torque constant, the linear speed-torque line, starting current, efficiency and speed control of direct-current motors."
prerequisites: [electromagnetism/magnetostatics/magnetic-torque, electromagnetism/induction/faradays-law]
tags: [electrical-machines, dc-motor, back-emf, torque, speed-control]
aliases: ["motore in corrente continua", "macchina in corrente continua"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Motor constants"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Motor_constants
    license: CC-BY-SA-4.0
    note: "Checked: torque constant as torque per armature current, and its equality in SI units with the back-EMF constant."
---

Connect a small DC motor to a battery and it does two things at once. The current in its winding makes a torque, and the turning winding makes a voltage that opposes the battery. This voltage, the **back electromotive force**, is what regulates the motor. Load the shaft and it slows down; the back electromotive force falls, more current flows, and the torque grows until it matches the load. Without any controller the motor settles at a speed where the two balance. Two equations, one electrical and one mechanical, joined by a single constant, describe all of this.

## How the torque and the voltage arise

The rotating part, the **armature**, carries a winding in the field of a fixed magnet. A current loop in a field feels a [magnetic torque](../../electromagnetism/magnetostatics/magnetic-torque.md) that would reverse every half turn. Brushes sliding on a segmented ring, the **commutator**, switch the coils as they turn, so that the conductors under each pole always carry current in the same direction and the torque keeps its sign.

Let $Z$ be the number of conductors lying in the field, each of length $\ell$ at radius $r$ from the axis, and let the field $B$ be radial and of equal size at each of them. The winding offers $a$ parallel paths, so an armature current $I$ gives $I/a$ in each conductor. The force on one conductor is $B\ell I/a$ and its torque is $rB\ell I/a$. Adding them,

$$
T = Z\,\frac{rB\ell}{a}\,I = K I, \qquad K = \frac{Z B \ell r}{a} .
$$

When the armature turns at angular speed $\omega$, each conductor moves at $r\omega$ across the field and has a motional electromotive force $B\ell r\omega$, an instance of [Faraday's law](../../electromagnetism/induction/faradays-law.md). Each path has $Z/a$ conductors in series, hence

$$
E = \frac{Z}{a}\,B\ell r\,\omega = K\omega .
$$

The same $K$ appears in both. It is the **torque constant** in $\mathrm{N\,m/A}$ and the **back-EMF constant** in $\mathrm{V\,s/rad}$, and these units are equal. This is energy conservation: the electrical power absorbed by the back electromotive force, $EI = K\omega I$, equals the mechanical power $T\omega$.

By Lenz's law, $E$ opposes the current that drives the motion. With a supply voltage $V$ and an armature resistance $R$, the steady circuit equation is

$$
V = RI + K\omega .
$$

## The speed-torque line

In steady rotation the electromagnetic torque balances the load torque $T_\text{L}$ and the friction torque $T_\text{f}$, here taken as constant: $KI = T_\text{L} + T_\text{f}$. Solve this for $I$, insert it in the circuit equation, and solve for the speed:

$$
\omega = \frac{V}{K} - \frac{R}{K^2}\,\left(T_\text{L} + T_\text{f}\right) .
$$

Speed falls linearly with torque. Two ends of the line matter:

- **No load**, $T_\text{L} = 0$. The current is only $I_0 = T_\text{f}/K$, and the speed is close to $V/K$ if friction is small.
- **Stall**, $\omega = 0$. There is no back electromotive force, so the current is $I_\text{s} = V/R$, the largest that the supply can drive through a motor that is not being turned backwards. The electromagnetic torque is $KV/R$.

Every start begins at stall. The voltage sets the height of the line, while $R/K^2$ sets its slope. A small resistance and a strong magnet make a stiff motor, whose speed changes little with load.

![Left: speed against shaft torque for the motor of the example. Halving the voltage shifts the line down in parallel, whereas a series resistor makes it steeper. Right: at 24 V the efficiency peaks at a small torque, 0.145 N m, whereas the shaft power peaks near half the stall torque.](../../../figures/electrical-engineering/electrical-machines/dc-motor-speed-torque-lines.svg)

## Power and efficiency

Multiply the circuit equation by $I$: the input $VI$ splits into heat in the winding, $RI^2$, and converted power $K\omega I$. Friction takes $T_\text{f}\omega$ of the latter, so the shaft receives $(KI - T_\text{f})\,\omega = K(I - I_0)\,\omega$. With $K\omega = V - RI$ and $R/V = 1/I_\text{s}$, the efficiency is

$$
\eta = \frac{(I - I_0)(V - RI)}{VI} = \left(1 - \frac{I_0}{I}\right)\left(1 - \frac{I}{I_\text{s}}\right) .
$$

The first factor is poor at small current, where friction uses most of the torque. The second is poor at large current, where the winding heats. Expanding gives $\eta = 1 + I_0/I_\text{s} - I_0/I - I/I_\text{s}$. Its derivative is $I_0/I^2 - 1/I_\text{s}$, which vanishes at $I = \sqrt{I_0I_\text{s}}$, and there

$$
\eta_\text{max} = \left(1 - \sqrt{I_0/I_\text{s}}\right)^2 .
$$

Maximum shaft power is found elsewhere, near half the stall current. There about half of the input becomes heat in the winding, and most motors can work at that point only briefly.

## Worked example

A permanent-magnet motor has $V = 24\unit{V}$, $R = 0.50\unit{\Omega}$, $K = 0.050\unit{V\,s/rad}$ and $T_\text{f} = 0.010\unit{N\,m}$. It must drive a load of $0.24\unit{N\,m}$.

1. Current: $I = (0.24 + 0.010)/0.050 = 5.0\unit{A}$.
2. Back electromotive force: $E = 24 - 0.50\cdot5.0 = 21.5\unit{V}$.
3. Speed: $\omega = 21.5/0.050 = 430\unit{rad/s}$, about $4110$ revolutions per minute.
4. Powers: input $24\cdot5.0 = 120\unit{W}$, winding heat $0.50\cdot5.0^2 = 12.5\unit{W}$, friction $0.010\cdot430 = 4.3\unit{W}$, shaft $0.24\cdot430 = 103.2\unit{W}$. The last three add up to $120\unit{W}$, and $\eta = 86\%$.

Without load the current is $I_0 = 0.20\unit{A}$ and the speed $478\unit{rad/s}$, so this load slows the motor by $10\%$. The best efficiency, $87.5\%$, occurs at $\sqrt{0.20\cdot48} = 3.1\unit{A}$.

At the instant of starting, however, $I_\text{s} = 24/0.50 = 48\unit{A}$, almost ten times the working current, and the winding heats at $0.50\cdot48^2 = 1150\unit{W}$. With a rotor of inertia $J = 1.0\times10^{-4}\unit{kg\,m^2}$ this is short. Without load or friction, $J\dot\omega = KI = K(V - K\omega)/R$, a [first-order equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md) with time constant $RJ/K^2 = 20\unit{ms}$. (The winding inductance is neglected, which is justified if its time constant $L/R$ is much shorter.) If the shaft is blocked, the large current persists and can burn the winding. Large machines, with high inertia and low resistance, are started with a reduced voltage or a current limit.

## Controlling the speed

**Armature voltage.** Lowering $V$ shifts the line down without changing its slope. At $12\unit{V}$ the example motor drives the same load at $(12 - 2.5)/0.050 = 190\unit{rad/s}$ with an efficiency of $76\%$. In practice a transistor switches the supply on and off rapidly, as in a [buck converter](../power-electronics/buck-converter.md), and the winding inductance smooths the current. The motor responds to the average voltage.

**Series resistance.** Adding $1.9\unit{\Omega}$ limits the starting current to $24/2.4 = 10\unit{A}$, but it makes the speed depend strongly on load. At $5.0\unit{A}$ the speed is $240\unit{rad/s}$ and the resistances turn half of the $120\unit{W}$ input into heat.

**Field weakening.** If the field comes from a separate winding, reducing its current reduces $K$. The no-load speed $V/K$ rises, but the torque per ampere falls. This extends the speed range above the one reached at full voltage.

For a precise speed under a changing load, the voltage is adjusted by [feedback](../../control-engineering/classical-control/feedback-control-systems.md), often with an inner loop that limits the current.

## Checks, mistakes and limits

- **Dimensions.** $R/K^2$ has units $\mathrm{\Omega\,A/(N\,m)}\cdot\mathrm{rad/(V\,s)} = \mathrm{rad/(s\,N\,m)}$, a speed per torque.
- **Limiting case.** For $R \to 0$ the speed is $V/K$ at any torque: voltage alone fixes the speed.
- **"The voltage sets the torque."** In steady state the load sets the torque, and so the current. The voltage sets mainly the speed.
- **Computing the current as $V/R$.** That holds only at standstill. At $430\unit{rad/s}$ it would give $48\unit{A}$ instead of $5\unit{A}$.
- **Mixing units.** Data sheets often give the speed constant in revolutions per minute per volt. Here $K = 0.050\unit{V\,s/rad}$ corresponds to $191$ of them. Convert to $\mathrm{rad/s}$ before equating the two constants.
- **Turning faster than $V/K$.** If the load drives the shaft, $E > V$, the current reverses and the machine is a generator. This is the basis of regenerative braking.

The model takes $K$ and $R$ as constant. A copper winding $80\unit{K}$ hotter has about $30\%$ more resistance, magnets weaken somewhat with heat, and the brushes add a small voltage drop. In a **series motor** the field winding carries the armature current, so $K$ itself depends on $I$ and the speed-torque curve is no longer a line; unloaded, such a motor can reach a dangerous speed.

Brushes wear and spark. [Brushless motors](brushless-and-stepper-motors.md) replace the commutator with electronic switches and keep nearly the same linear characteristic, while [induction motors](induction-motors.md) avoid both by inducing the rotor current.
