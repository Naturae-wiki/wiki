---
id: aerospace-engineering/flight-mechanics/propellers
title: Propellers
summary: Actuator disc and blade element theory, advance ratio, and efficiency of propellers.
prerequisites: [aerospace-engineering/aerodynamics/airfoils, mechanics/newtonian-dynamics/momentum]
tags: [propellers, actuator-disc, blade-element, efficiency, propulsion]
aliases: [elica, teoria del disco attuatore, rapporto di avanzamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Propeller (aeronautics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Propeller_(aeronautics)
    license: CC-BY-SA-4.0
    note: "Checked in words: blade angle of attack as pitch angle minus helix angle, twist from hub to tip, loss from transonic tips, coarser pitch at high speed, constant-speed propellers."
  - title: Momentum theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Momentum_theory
    license: CC-BY-SA-4.0
    note: "Checked in words: the actuator disc as an infinitely thin disc inducing a uniform axial velocity, without friction."
---

A propeller is a set of rotating wings. Each blade meets the air at an angle, produces lift, and most of that lift points forwards: this is the thrust. Seen from further away, the propeller simply takes a stream of air and throws it backwards a little faster. The two pictures answer different questions. The second, the **actuator disc**, says how much power the thrust must cost at least. The first, **blade element theory**, says which blade shape and which speed of rotation produce that thrust, and what friction adds to the cost. The main lesson is that it is cheaper to push a lot of air gently than a little air hard.

## The actuator disc

Replace the propeller by a thin disc of area $A$, in $\mathrm{m^2}$, that raises the pressure of the air by the same amount $\Delta p$ everywhere. Work in the frame of the aircraft: air of density $\rho$ arrives at speed $V$, crosses the disc at $V + w$ and ends far behind at $V_s$. The extra speed $w$ at the disc is the **induced velocity**. The flow is steady and incompressible, without friction or swirl.

**Momentum.** The mass flow is $\dot m = \rho A(V + w)$. Far ahead and far behind, the pressure is that of the surrounding air. The thrust $T$, in $\mathrm{N}$, is the [momentum](../../mechanics/newtonian-dynamics/momentum.md) given to the air per second:

$$
T = \rho A(V + w)(V_s - V) .
$$

**Pressure.** [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) holds separately in front of the disc and behind it, but not across it. With $p_0$ the outside pressure and $p_1$ the pressure just ahead of the disc,

$$
p_0 + \tfrac12\rho V^2 = p_1 + \tfrac12\rho(V + w)^2, \qquad
p_1 + \Delta p + \tfrac12\rho(V + w)^2 = p_0 + \tfrac12\rho V_s^2 .
$$

Adding the two equations leaves $\Delta p = \tfrac12\rho(V_s^2 - V^2)$. The thrust is also $T = A\,\Delta p$, so

$$
\rho A(V + w)(V_s - V) = \tfrac12\rho A(V_s - V)(V_s + V) \quad\Rightarrow\quad V + w = \frac{V_s + V}{2} .
$$

Hence $V_s = V + 2w$: half of the acceleration happens before the disc and half behind it. The thrust becomes

$$
T = 2\rho A(V + w)\,w .
$$

This is a quadratic equation for $w$, with positive root $w = \tfrac V2\left(\sqrt{1 + C} - 1\right)$, where $C = T/(\tfrac12\rho V^2A)$ is the thrust loading.

## Ideal efficiency

The power given to the air is the force on it times its speed at the disc, $P_i = T(V + w)$, in $\mathrm{W}$. The useful power is $TV$. The **ideal efficiency** is therefore

$$
\eta_i = \frac{TV}{T(V + w)} = \frac{V}{V + w} = \frac{2}{1 + \sqrt{1 + C}} .
$$

A real propeller at the same $T$, $V$, $\rho$ and $A$ does worse. The formula shows how to approach $\eta_i = 1$: make $C$ small, with a large disc or a high speed.

**At rest**, $V = 0$, the efficiency is zero although there is thrust, because the aircraft does no travelling. Then $T = 2\rho Aw^2$ and $P_i = Tw$, which combine into

$$
P_i = \frac{T^{3/2}}{\sqrt{2\rho A}} .
$$

This result governs hovering in [helicopter flight](helicopter-flight.md).

![Left: the stream tube through an actuator disc, drawn for $w = V/4$. The air speeds up and the tube narrows, half of the speed gain coming before the disc. Right: efficiency against advance ratio for a two-blade propeller with blade angles of 15, 25 and 35 degrees at three quarters of the radius, calculated with a simple blade element model. Each fixed setting is good only in a limited range.](../../../figures/aerospace-engineering/flight-mechanics/actuator-disc-and-propeller-efficiency.svg)

## Blade elements

Let the propeller turn at $\Omega$, in $\mathrm{rad/s}$. A piece of blade at radius $r$ moves sideways at $\Omega r$ while the air comes at $V + w$. Neglecting swirl, the relative wind has speed $W$ and makes the angle $\varphi$ with the plane of rotation:

$$
W = \sqrt{(\Omega r)^2 + (V + w)^2}, \qquad \tan\varphi = \frac{V + w}{\Omega r} .
$$

If the chord line is set at the **blade angle** $\beta$ to the plane of rotation, the angle of attack is $\alpha = \beta - \varphi$. Since $\varphi$ falls towards the tip, the blade is twisted, with the steepest angle near the hub. For $B$ blades of chord $c$, with the lift and drag coefficients $c_l$ and $c_d$ of the [airfoil](../aerodynamics/airfoils.md), a ring of width $\dd r$ gives the thrust $\dd T$ and the torque $\dd Q$

$$
\dd T = \tfrac12\rho W^2Bc\,(c_l\cos\varphi - c_d\sin\varphi)\,\dd r,
$$

$$
\dd Q = \tfrac12\rho W^2Bc\,(c_l\sin\varphi + c_d\cos\varphi)\,r\,\dd r .
$$

Write $c_d/c_l = \tan\gamma$. The efficiency of the ring is $V\,\dd T/(\Omega\,\dd Q)$. The brackets are proportional to $\cos(\varphi + \gamma)$ and $\sin(\varphi + \gamma)$, and $V/(\Omega r) = \tan\varphi\;V/(V + w)$, so

$$
\eta_\text{ring} = \frac{V}{V + w}\cdot\frac{\tan\varphi}{\tan(\varphi + \gamma)} .
$$

The first factor is the ideal efficiency and the second is the loss from profile drag. Momentum theory supplies $w$, blade elements supply the forces, and solving both together ring by ring is the usual design method.

## Advance ratio and coefficients

With $n$ revolutions per second and diameter $D$, the angle $\varphi$ depends on the **advance ratio**

$$
J = \frac{V}{nD},
$$

the distance advanced per turn in diameters. Propellers of the same shape are compared through

$$
C_T = \frac{T}{\rho n^2D^4}, \qquad C_P = \frac{P}{\rho n^3D^5}, \qquad \eta = \frac{TV}{P} = J\,\frac{C_T}{C_P},
$$

where $P$ is the shaft power. For a fixed blade angle, small $J$ means a large angle of attack, heavy loading and low efficiency. Large $J$ brings the angle of attack, and with it the thrust, to zero. Between them lies the peak seen in the figure. A **variable-pitch** propeller raises $\beta$ as the aircraft accelerates and so stays near the envelope of the peaks. A *constant-speed* propeller does this automatically to hold $n$.

## Worked example

The light aircraft of [steady flight performance](steady-level-flight.md) cruises at $V = 55\unit{m/s}$ at sea level and needs $T = 1098\unit{N}$. Let $D = 1.9\unit{m}$ and $n = 40\unit{s^{-1}}$ ($2400$ turns per minute).

1. $A = 2.84\unit{m^2}$ and $C = 0.209$, so $w = 2.74\unit{m/s}$ and $\eta_i = 0.953$. The pressure jump is only $387\unit{Pa}$.
2. $J = 55/(40\cdot1.9) = 0.724$.
3. At $75\,\%$ of the radius $\Omega r = 179\unit{m/s}$ and $\varphi = 17.9^\circ$. With $c_l/c_d = 50$, $\gamma = 1.15^\circ$ and the second factor is $0.936$. The ring has efficiency $0.953\cdot0.936 = 0.89$.
4. For $\alpha = 3^\circ$ the blade angle is $20.9^\circ$ there, $47^\circ$ at a quarter of the radius and $16.6^\circ$ at the tip.
5. With further losses from tips, hub and swirl, suppose $\eta = 0.80$. The shaft power is $1098\cdot55/0.80 = 75\unit{kW}$, with $C_T = 0.0430$ and $C_P = 0.0389$.

The tip moves through the air at $245\unit{m/s}$, Mach $0.72$. Above roughly this range, shock waves near the tip start to cost efficiency and make noise. This limits $nD$ and explains why large propellers turn slowly.

## Checks, mistakes and connections

- **Check of step 5.** $JC_T/C_P = 0.724\cdot0.0430/0.0389 = 0.80$.
- **Limit.** For $C \to 0$, $\eta_i \to 1$ and $w \to 0$.
- **"The air reaches full speed at the disc."** Only half of the increase is there.
- **"High efficiency means high thrust."** At the peak of $\eta$ the thrust is modest. The thrust of a fixed-pitch propeller is usually largest at low speed.
- **"A propeller screws through the air like a bolt."** To give thrust it normally advances less per turn than its geometric pitch, so that the blades keep a positive angle of attack.
- **Limits.** The disc model ignores swirl, the finite number of blades and uneven loading. All of these add losses.

The same balance between mass flow and exhaust speed decides the bypass ratio of [jet engines](../propulsion/jet-engines.md), and the efficiency found here enters the [Breguet range equation](breguet-range-equation.md).
