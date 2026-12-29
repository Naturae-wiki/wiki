---
id: aerospace-engineering/aerodynamics/transonic-flight
title: Transonic flight and swept wings
summary: Compressibility corrections, critical Mach number, drag rise, and why airliners have swept wings.
prerequisites: [fluid-dynamics/compressible-flow/supersonic-flow, aerospace-engineering/aerodynamics/finite-wings-and-induced-drag]
tags: [transonic, critical-mach-number, swept-wing, wave-drag, aerodynamics]
aliases: [volo transonico, ala a freccia, numero di Mach critico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Swept wing
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Swept_wing
    license: CC-BY-SA-4.0
    note: "Checked: sweep delays shock waves and drag rise, dependence on the cosine of the sweep angle, tip stall and nose-up pitch, heavier structure, lower lift at low speed."
---

An aircraft can fly slower than sound and still have supersonic air on its wings. The air speeds up as it passes over the curved upper surface, so it reaches the speed of sound there first. Beyond this point a pocket of supersonic flow sits on the wing. It usually ends in a shock wave, and the drag climbs steeply. **Transonic flight** is flight in this mixed regime, with both subsonic and supersonic regions around the aircraft, very roughly from Mach $0.8$ to $1.2$. Many airliners cruise at its lower edge. Sweeping the wings back lets them fly faster before the shocks grow strong, because the wing responds mainly to the part of the air speed that crosses it at right angles.

## Compressibility at subsonic speed

Let $V$ be the flight speed, $a$ the speed of sound far from the wing (both in $\mathrm{m/s}$) and $M = V/a$ the flight [Mach number](../../fluid-dynamics/compressible-flow/supersonic-flow.md). For a thin section the disturbance velocities $u$ (along the stream) and $w$ (across it) are small compared with $V$. Call the density $\rho_\infty + \rho'$ and keep first-order terms only.

- Continuity: $V\,\partial\rho'/\partial x + \rho_\infty(\partial u/\partial x + \partial w/\partial z) = 0$.
- Momentum along $x$: $\rho_\infty V\,\partial u/\partial x = -\partial p'/\partial x$.
- Small changes at constant entropy: $p' = a^2\rho'$.

The last two give $\partial\rho'/\partial x = -(\rho_\infty V/a^2)\,\partial u/\partial x$. Inserting this in the first,

$$
(1 - M^2)\,\frac{\partial u}{\partial x} + \frac{\partial w}{\partial z} = 0 .
$$

Write $\beta = \sqrt{1 - M^2}$ and use a potential, $u = \partial\varphi/\partial x$ and $w = \partial\varphi/\partial z$. Then $\beta^2\varphi_{xx} + \varphi_{zz} = 0$. Now put $\varphi(x, z) = \Phi(x, \beta z)/\beta$. Both terms acquire the same factor and $\Phi$ obeys Laplace's equation, that of incompressible flow. The surface condition is $w = V\,\dd z_\text{s}/\dd x$, where $z_\text{s}(x)$ is the shape of the section. Since $\varphi_z = \Phi_\eta$ with $\eta = \beta z$, it is the *same* condition for $\Phi$. So $\Phi$ is the incompressible flow past the same section, and the real $u = \Phi_x/\beta$ is larger by $1/\beta$. To first order $c_p = -2u/V$, so

$$
c_p = \frac{c_{p0}}{\sqrt{1 - M^2}} ,
$$

where $c_{p0}$ is the pressure coefficient at low speed. This is the **Prandtl-Glauert rule**. The lift coefficient follows it too: the ideal slope $2\pi$ per radian becomes $2\pi/\beta$. The factor $1/\beta$ is $1.05$ at $M = 0.3$, $1.15$ at $M = 0.5$ and $1.40$ at $M = 0.7$.

## The critical Mach number

The **critical Mach number** $M_\text{cr}$ is the flight Mach number at which the highest local speed on the body first equals the local speed of sound. Up to then the flow is isentropic, and the pressure at a point of local Mach number $1$ is fixed by $M$ alone. From the isentropic relation $p_0/p = (1 + \tfrac{\gamma-1}2M^2)^{\gamma/(\gamma-1)}$, applied far away and at that point, and from $\tfrac12\rho_\infty V^2 = \tfrac\gamma2p_\infty M^2$,

$$
c_p^* = \frac{2}{\gamma M^2}\left[\left(\frac{1 + \tfrac{\gamma-1}{2}M^2}{1 + \tfrac{\gamma-1}{2}}\right)^{\gamma/(\gamma-1)} - 1\right] .
$$

Here $\gamma = 1.4$ is the ratio of the heat capacities of air. The critical Mach number is where the suction peak of the wing meets this curve.

![Finding the critical Mach number. The thin curves show the suction peak growing with Mach number by the Prandtl-Glauert rule, for three low-speed values. The thick curve is the suction at which the local flow becomes sonic. They cross at 0.75, 0.69 and 0.57.](../../../figures/aerospace-engineering/aerodynamics/critical-mach-number.svg)

A section whose low-speed peak is $c_{p0} = -0.6$ reaches the curve at $M_\text{cr} = 0.69$, where $1/\beta = 1.38$ and $c_p = -0.83$. With a peak of $-1.2$ the value falls to $0.57$. Thin sections with small lift have weak peaks and high critical Mach numbers.

## Drag rise

Just above $M_\text{cr}$ little happens. As $M$ grows, the supersonic pocket spreads and the shock at its end becomes stronger. The drag increases for two reasons. The air loses total pressure in the [shock](../../fluid-dynamics/compressible-flow/shock-waves.md), which appears as **wave drag**. The sudden pressure rise also thickens the boundary layer and may separate it. Separated flow under a moving shock can shake the wing, which is called *buffet*.

The **drag-divergence Mach number** $M_\text{dd}$ marks where the rise becomes steep. One common definition is the point where $\dd C_D/\dd M = 0.1$. For sections of thickness ratio $t/c$ and lift coefficient $c_l$, a widely used empirical estimate (the Korn equation) is

$$
M_\text{dd} + \frac tc + \frac{c_l}{10} = \kappa ,
$$

with $\kappa$ about $0.87$ for older section shapes and about $0.95$ for **supercritical** ones. These have a flatter upper surface, which keeps the supersonic pocket at a lower speed and ends it in a weaker shock, and they carry more of the lift near the rear.

## Why sweep helps

Consider a very long wing of uniform section, swept back by the angle $\Lambda$. Split the stream into $V\cos\Lambda$ across the wing and $V\sin\Lambda$ along it. Without viscosity, sliding a uniform wing along its own length does nothing to the air. The pressures therefore depend only on the crosswise flow, whose Mach number is $M\cos\Lambda$.

![Left: plan view of a wing panel swept by 30 degrees; the air comes from the top, and only the component across the leading edge sets the pressures. Right: wave drag estimated for a section 12 per cent thick with lift coefficient 0.5, without sweep and with 30 degrees of sweep. The dots mark the drag-divergence Mach numbers, 0.70 and 0.77.](../../../figures/aerospace-engineering/aerodynamics/sweep-delays-drag-rise.svg)

If nothing else changed, every critical speed would rise by $1/\cos\Lambda$, or $15\,\%$ for $30^\circ$. The real gain is smaller. The crosswise dynamic pressure is lower by $\cos^2\Lambda$, so for the same lift the crosswise lift coefficient must be larger, $c_l/\cos^2\Lambda$. The chord measured across the wing is shorter by $\cos\Lambda$, so the thickness ratio is larger, $(t/c)/\cos\Lambda$. Applying the Korn equation to the crosswise flow,

$$
M_\text{dd}\cos\Lambda = \kappa - \frac{t/c}{\cos\Lambda} - \frac{c_l}{10\cos^2\Lambda} .
$$

## Worked example: choosing the sweep

A wing has $t/c = 0.12$ and $c_l = 0.5$, both measured along the flight direction, and an older section, $\kappa = 0.87$.

- **No sweep.** $M_\text{dd} = 0.87 - 0.12 - 0.05 = 0.70$.
- **Sweep of $30^\circ$.** Here $\cos\Lambda = 0.866$, so $M_\text{dd} = (0.87 - 0.139 - 0.067)/0.866 = 0.77$. The gain is $10\,\%$, not $15\,\%$.
- **Supercritical section, $\kappa = 0.95$.** The values become $0.78$ and $0.86$.

At $11\unit{km}$ in the [standard atmosphere](standard-atmosphere.md) $a = 295.1\unit{m/s}$, so $M = 0.70$ is $207\unit{m/s}$ and $M = 0.768$ is $227\unit{m/s}$.

The curves in the figure add an empirical law often used with the Korn equation (Lock's), $C_{D\text{w}} = 20(M - M_1)^4$ above a Mach number $M_1$. Requiring a slope $80(M_\text{dd} - M_1)^3 = 0.1$ gives $M_1 = M_\text{dd} - 0.108$. At $M = 0.75$ the older section has $C_{D\text{w}} = 0.0124$ without sweep and $0.0013$ with $30^\circ$. If all other drag amounts to $0.025$, the unswept wing pays $50\,\%$ more drag for its shocks and the swept one $5\,\%$.

## Checks, mistakes and connections

- **Limits.** For $M \to 0$, $\beta \to 1$ and the low-speed coefficients return. At $M = 1$, $c_p^* = 0$: any extra speed is supersonic. For $\Lambda = 0$ the swept formula is the original one.
- **Dimensions.** $M$, $c_p$, $t/c$ and $\kappa$ are pure numbers.
- **Using Prandtl-Glauert near $M = 1$.** It predicts infinite pressures there, because the small terms that were dropped are no longer small. It fails once supersonic pockets appear.
- **"Drag rises at the critical Mach number."** The steep rise comes later, at $M_\text{dd}$. Aircraft can cruise with a small supersonic pocket and a weak shock.
- **"Sweep reduces drag at any speed."** At low speed it brings only costs. Lift at a given angle falls, and so does the maximum lift, hence the need for [high-lift devices](high-lift-devices.md). For the same span and area the swept wing is longer along its spars and heavier.
- **Tip stall.** On a wing swept back, air in the boundary layer drifts outwards and the outer wing tends to stall first. The tips lie behind the centre of gravity, so losing their lift pitches the nose up, which makes the stall worse. Twist, fences and slats are used against it.
- **Finite wings.** The simple sweep argument fails near the root and the tips, where the flow is not uniform along the span. Sweeping forwards gives the same cosine, but bending then tends to increase the angle of attack of the tips.

[Finite wings and induced drag](finite-wings-and-induced-drag.md) treats the other large part of the drag. Both limits meet in the [Breguet range equation](../flight-mechanics/breguet-range-equation.md): range depends on the product of speed and lift-to-drag ratio, so the best cruise lies close to the start of the drag rise. The local shocks are those of [supersonic flow](../../fluid-dynamics/compressible-flow/supersonic-flow.md), here standing on a wing instead of in a nozzle.
