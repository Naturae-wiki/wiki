---
id: aerospace-engineering/spaceflight/atmospheric-reentry
title: "Atmospheric re-entry"
summary: "Ballistic deceleration, peak heating, why blunt bodies stay cooler, and heat shields that burn away."
prerequisites: [aerospace-engineering/spaceflight/orbital-elements, aerospace-engineering/aerodynamics/standard-atmosphere, fluid-dynamics/compressible-flow/shock-waves]
tags: [spaceflight, re-entry, hypersonic-flow, heat-shield]
aliases: ["rientro atmosferico", "rientro balistico", "scudo termico ablativo"]
references:
  - title: Atmospheric entry
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmospheric_entry
    license: CC-BY-SA-4.0
    note: "Checked: heat load inversely proportional to drag coefficient (Allen and Eggers), blunt shock layer, 8-9 g ballistic entry against 4-5 g with lift, ablation by pyrolysis and blowing."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A capsule in low orbit moves at almost $8\unit{km/s}$. To land it must lose nearly all of its kinetic energy, about $30\unit{MJ}$ for every kilogram. Braking with rockets would need a large mass of propellant, so the air does the work. The energy becomes heat, and the central question of re-entry is where that heat goes. Most of it must stay in the air that streams past, and as little as possible must reach the vehicle. The other question is how hard the vehicle is squeezed: air that stops it too suddenly crushes the crew or the structure. Both depend on how the density of the air grows along the path.

## A simple model

Take a vehicle without lift, falling along a straight path at a constant angle $\gamma$ below the horizontal. It enters at speed $v_E$. We neglect gravity along the path, since the drag of a steep entry is much larger. The [standard atmosphere](../aerodynamics/standard-atmosphere.md) is replaced by a single exponential,

$$
\rho = \rho_0\,\mathrm{e}^{-h/H},
$$

with $h$ the altitude, $\rho_0 = 1.225\unit{kg/m^3}$ and $H \approx 7.2\unit{km}$, a compromise value for the altitudes that matter. The drag is $\tfrac12\rho v^2C_DA$, where $C_D$ is the drag coefficient and $A$ the frontal area in $\mathrm{m^2}$. Mass and shape enter only through the **ballistic coefficient**

$$
B = \frac{m}{C_DA}, \qquad \text{in } \mathrm{kg/m^2} .
$$

A blunt, light body has a small $B$ and a slender, dense one a large $B$. Newton's second law along the path and the rate of descent are

$$
\frac{\dd v}{\dd t} = -\frac{\rho v^2}{2B}, \qquad \frac{\dd h}{\dd t} = -v\sin\gamma .
$$

## Speed and deceleration

Use density as the variable instead of time. From $\dd\rho/\dd h = -\rho/H$ it follows that $\dd\rho/\dd t = \rho v\sin\gamma/H$. Dividing the first equation by this,

$$
\frac{\dd v}{\dd\rho} = -\frac{H}{2B\sin\gamma}\,v \quad\Rightarrow\quad
v = v_E\exp\left(-\frac{\rho H}{2B\sin\gamma}\right),
$$

starting from $\rho \approx 0$. The deceleration is $a = \rho v^2/(2B)$, that is

$$
a = \frac{v_E^2}{2B}\,\rho\,\exp\left(-\frac{\rho H}{B\sin\gamma}\right) .
$$

High up there is little air, and low down there is little speed left. The maximum lies between. Setting $\dd a/\dd\rho = 0$ gives $\rho_a = B\sin\gamma/H$, and then

$$
a_\text{max} = \frac{v_E^2\sin\gamma}{2\,\mathrm{e}\,H}, \qquad v_a = v_E\,\mathrm{e}^{-1/2} = 0.61\,v_E .
$$

The peak deceleration does **not** depend on mass, size or shape. A larger $B$ moves the peak to denser air, lower down, by $H\ln(B_2/B_1)$. The only free quantity for a given speed is the entry angle.

![Left: speed against altitude for a blunt body (100 kg per square metre) and a slender one (2000 kg per square metre), both entering at 7.5 km/s and 20 degrees. Peak heating and peak deceleration occur at the same speeds for both, but much lower for the slender one. Right: deceleration and heat flux of the blunt body, each divided by its peak. Heating peaks first, about 8 km higher.](../../../figures/aerospace-engineering/spaceflight/ballistic-entry-profiles.svg)

## Heating

The air in front of the vehicle passes through a strong [shock wave](../../fluid-dynamics/compressible-flow/shock-waves.md) and is heated by compression, not mainly by friction. At the front of a blunt nose the flow comes nearly to rest: the stagnation point. For air a widely used empirical relation for the convective heat flux there, in $\mathrm{W/m^2}$, is

$$
\dot q = k\,\sqrt{\frac{\rho}{r_n}}\;v^3, \qquad k \approx 1.74\times10^{-4}\unit{kg^{1/2}/m},
$$

with $r_n$ the nose radius in $\mathrm{m}$ and the other quantities in SI units. Insert $v(\rho)$ and set the derivative of $\ln\dot q$ to zero:

$$
\frac{1}{2\rho} - \frac{3H}{2B\sin\gamma} = 0 \quad\Rightarrow\quad \rho_q = \frac{B\sin\gamma}{3H}, \qquad v_q = v_E\,\mathrm{e}^{-1/6} = 0.85\,v_E .
$$

Heating peaks at one third of the density of peak deceleration, so it comes earlier, higher by $H\ln3 = 7.9\unit{km}$. Its value is

$$
\dot q_\text{max} = k\,v_E^3\,\mathrm{e}^{-1/2}\sqrt{\frac{B\sin\gamma}{3Hr_n}} .
$$

## Why blunt bodies stay cooler

The peak formula already favours a small $B$ and a large $r_n$. The total heat shows the reason more clearly. Let the heat entering the vehicle per unit time be a small fraction of the energy flux of the air, $\tfrac12\rho v^3C_HA_w$, where $A_w$ is the heated area and $C_H$ a dimensionless coefficient, taken as constant. The vehicle loses kinetic energy $K$ at the rate drag times speed, $\tfrac12\rho v^3C_DA$. The ratio is constant, so over a whole entry that ends with little speed

$$
\frac{Q}{K_E} = \frac{C_HA_w}{C_DA} .
$$

For a given heated area, more pressure drag means *less* heat in the body. A slender shape disturbs the air little, and a larger share of its drag is friction, which heats the surface. A blunt shape pushes a strong bow shock ahead of it. The shock heats a large mass of air that flows round the vehicle and carries the energy into the wake. It also brakes higher up, where the air is thin.

## Worked example

A capsule of mass $200\unit{kg}$ has $C_DA = 2.0\unit{m^2}$ and $r_n = 0.60\unit{m}$, so $B = 100\unit{kg/m^2}$. It enters at $v_E = 7.5\unit{km/s}$ with $\gamma = 20^\circ$.

1. **Energy.** $\tfrac12v_E^2 = 28\unit{MJ/kg}$, in total $5.6\unit{GJ}$.
2. **Peak deceleration.** $a_\text{max} = 7500^2\cdot0.342/(2\cdot2.718\cdot7200) = 491\unit{m/s^2}$, or $50\,g_0$ with $g_0 = 9.81\unit{m/s^2}$. This suits a robust probe, not a crew.
3. **Where.** $\rho_a = 100\cdot0.342/7200 = 4.75\times10^{-3}\unit{kg/m^3}$, so $h = H\ln(\rho_0/\rho_a) = 40.0\unit{km}$, at $4.55\unit{km/s}$.
4. **Peak heating.** It occurs at $47.9\unit{km}$ and $6.35\unit{km/s}$, with $\dot q_\text{max} = 2.3\unit{MW/m^2}$. A surface of emissivity $0.85$ that lost this flux by radiation alone would settle at $(\dot q/0.85\,\sigma)^{1/4} \approx 2600\unit{K}$, with $\sigma$ the Stefan-Boltzmann constant.
5. **Slender body.** With $B = 2000\unit{kg/m^2}$ and $r_n = 0.05\unit{m}$ the peak flux grows by $\sqrt{20\cdot12} = 15.5$, to $35\unit{MW/m^2}$, while the peak deceleration is the same.

**Check of the model.** A numerical solution with gravity and a round Earth gives $52\,g_0$ and $2.4\unit{MW/m^2}$: the approximations cost about $4\,\%$ in a steep entry. At a shallow angle they fail. For $\gamma = 1.5^\circ$ at $120\unit{km}$ the formula predicts $3.8\,g_0$, but the numerical solution gives $9.7\,g_0$, because gravity bends the path downwards and the angle grows.

The shallow entry is gentler, but longer. In the numerical solutions the heat flux exceeds half its peak for $81\unit{s}$ instead of $12\unit{s}$. The peak falls to $0.90\unit{MW/m^2}$, while the total heat at the stagnation point rises from $33$ to $87\unit{MJ/m^2}$. Peak flux decides which material can survive, and total heat decides how thick it must be.

## Heat shields that burn away

An **ablative** shield uses up material on purpose. Heat first decomposes a resin inside it (pyrolysis), leaving porous carbon, the char. Four effects then protect the structure:

- the decomposition, melting or sublimation of the material absorbs heat;
- the gases flow out through the char and thicken the layer of gas on the surface, which weakens the heat flow from outside (blowing);
- the hot char radiates strongly, by $T^4$;
- the remaining material insulates.

These are combined in an **effective heat of ablation** $q^*$, in $\mathrm{J/kg}$, and the loss per unit area is the total heat divided by $q^*$. For an illustrative $q^* = 20\unit{MJ/kg}$ and $33\unit{MJ/m^2}$ it is $1.65\unit{kg/m^2}$, a layer of $3.3\unit{mm}$ at a density of $500\unit{kg/m^3}$. More thickness is needed to insulate. Reusable vehicles instead use tiles that radiate and insulate without being consumed, which suits long entries of modest peak flux.

## Common mistakes and limits

- **"Friction heats the capsule."** For a blunt body, compression in the shock layer is the main source of the hot gas.
- **"A pointed nose is best at high speed."** It reduces drag, but its small radius concentrates the heating.
- **Treating the hot gas as ordinary air.** With constant specific heat, $28\unit{MJ/kg}$ would mean about $28\,000\unit{K}$. Molecules dissociate and absorb much of the energy, so the real gas is far cooler.
- **Using the formulas when the peak is underground.** They require $\rho_a < \rho_0$, that is $B < \rho_0H/\sin\gamma$.
- **Faster entries.** On return from the Moon or beyond, radiation from the hot gas adds to convection. It grows with nose radius, so extreme bluntness is no longer always better.
- **Lift.** Even a small lift, obtained by flying a capsule slightly tilted, keeps it longer in thin air. It can halve the peak deceleration, from $8$-$9\,g_0$ to $4$-$5\,g_0$ for a crewed capsule.

**Dimensions.** $v_E^2/H$ is in $\mathrm{(m/s)^2/m} = \mathrm{m/s^2}$. **Limit.** For $\gamma \to 0$ the formula gives $a_\text{max} \to 0$, which only shows that the straight path is no longer a valid assumption.

Re-entry begins with a braking burn, one of the [orbital manoeuvres](orbital-manoeuvres.md), which lowers the perigee into the atmosphere and fixes $v_E$ and $\gamma$. The shield must face the flow, a task for [attitude control](spacecraft-attitude-control.md). The heat that soaks inwards is a case of [transient conduction](../../energy-engineering/engineering-heat-transfer/transient-heat-conduction.md).
