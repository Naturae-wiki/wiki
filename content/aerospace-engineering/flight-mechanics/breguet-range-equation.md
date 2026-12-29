---
id: aerospace-engineering/flight-mechanics/breguet-range-equation
title: Breguet range equation
summary: How far an aircraft flies on its fuel, from lift-to-drag ratio, engine efficiency and mass fractions.
prerequisites: [mechanics/newtonian-dynamics/rocket-equation, aerospace-engineering/flight-mechanics/steady-level-flight]
tags: [range, fuel-consumption, cruise, flight-mechanics]
aliases: [equazione di Breguet, autonomia chilometrica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Range (aeronautics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Range_(aeronautics)
    license: CC-BY-SA-4.0
    note: "Checked in words: cruise-climb at constant Mach number, logarithm of the weight ratio, range as fuel height times efficiency times L/D, battery specific energy 150-200 Wh/kg."
---

An aircraft in cruise burns fuel to push against drag. Drag is the weight divided by the lift-to-drag ratio, so the fuel burnt per kilometre is proportional to the weight. But the weight includes the fuel that has not been burnt yet. The first tonne of fuel moves a heavy aircraft and buys few kilometres; the last tonne moves a light one and buys more. Adding up these unequal contributions gives a logarithm, just as in the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md). The **Breguet range equation** separates the range into three factors: how good the engine is, how good the aerodynamics are, and how much of the mass is fuel.

## Quantities and derivation

Let $m$ be the mass of the aircraft in $\mathrm{kg}$, $V$ its speed through the air in $\mathrm{m/s}$ and $E = L/D$ its lift-to-drag ratio, a pure number. In [steady level flight](steady-level-flight.md) lift equals weight and thrust $T$ equals drag $D$, so

$$
T = D = \frac{D}{L}\,mg = \frac{mg}{E} .
$$

The fuel releases a heat $h$ per unit mass, in $\mathrm{J/kg}$. The **overall efficiency** $\eta_o$ is the useful power $TV$ divided by the heat released per second. If fuel is burnt at the rate $\dot m_\text{f}$,

$$
\eta_o = \frac{TV}{\dot m_\text{f}\,h} .
$$

Fuel burnt is mass lost: $\dd m/\dd t = -\dot m_\text{f}$. Insert the two relations above:

$$
\frac{\dd m}{\dd t} = -\frac{TV}{\eta_oh} = -\frac{mgV}{\eta_ohE} .
$$

The distance flown through the air in $\dd t$ is $\dd x = V\,\dd t$. Dividing by $V$ removes the speed:

$$
\dd x = -\frac{\eta_ohE}{g}\,\frac{\dd m}{m} .
$$

Suppose now that $\eta_o$ and $E$ stay constant during the cruise. Integrate from the initial mass $m_0$ to the final mass $m_1$:

$$
R = \eta_o\,\frac hg\,E\,\ln\frac{m_0}{m_1} .
$$

This is the Breguet range equation. The length $h/g$ is the height to which the heat of the fuel could lift the fuel itself. For kerosene, with $h = 43\unit{MJ/kg}$, it is $4385\unit{km}$. The product $X = \eta_o(h/g)E$ is the **range factor**, also a length.

## Jets and propellers

Jet engines are often described by the **thrust-specific fuel consumption** $c_T = \dot m_\text{f}/T$, in $\mathrm{kg/(N\,s)}$. From the definition of efficiency, $\eta_o = V/(c_Th)$, and the equation becomes

$$
R = \frac{V E}{g\,c_T}\,\ln\frac{m_0}{m_1} .
$$

The two forms are identical, but they suggest different idealisations.

- **Propeller aircraft.** The efficiency is roughly constant over the useful speeds. The range is then greatest at the largest $E$, that is at the minimum-drag speed $V_\text{md}$.
- **Jet aircraft.** Here $c_T$ is the quantity that changes less with speed. At a given height we must maximise $VE$. With $V \propto C_L^{-1/2}$ and the polar $C_D = C_{D0} + KC_L^2$, this means maximising $C_L^{1/2}/C_D$. Setting the derivative to zero gives $\tfrac12(C_{D0} + KC_L^2) = 2KC_L^2$, so $KC_L^2 = \tfrac13C_{D0}$. The best speed is $3^{1/4}V_\text{md} = 1.32\,V_\text{md}$, where $E = 0.866\,E_\text{max}$.

A jet can also choose its height. In thinner air the same $C_L$ is reached at a higher speed, so $VE$ grows until the drag rise near the speed of sound stops it. This is why jets cruise high.

## Keeping the lift-to-drag ratio constant

As the aircraft gets lighter, constant $E$ requires constant $C_L = 2mg/(\rho V^2S)$. There are two simple ways to obtain it.

**Cruise-climb.** Keep $V$ constant and let the density $\rho$ fall in proportion to $m$: the aircraft drifts slowly upwards. With constant $c_T$ and $V$, the logarithmic equation holds. The equation neglects the small extra thrust for the climb.

**Constant altitude.** With $\rho$ fixed, the speed must fall as $V = V_0\sqrt{m/m_0}$. If $c_T$ is constant,

$$
R = \int_{m_1}^{m_0}\frac{V_0E}{gc_T}\sqrt{\frac{m}{m_0}}\,\frac{\dd m}{m} = \frac{2V_0E}{gc_T}\left(1 - \sqrt{\frac{m_1}{m_0}}\right) .
$$

This is shorter, because the engine turns fuel into distance less efficiently at lower speed. If instead $\eta_o$ is constant, as for the idealised propeller aircraft, the speed drops out and the logarithm remains.

![Left: range in units of the range factor against the fraction of the initial mass that is fuel, for a cruise-climb (solid), for a jet at constant altitude and falling speed (dash-dotted), and for a battery aircraft, in units of its own range factor (dashed). Right: payload against range for the airliner of the example. A is full payload at maximum take-off mass, B is full tanks at maximum take-off mass, C is full tanks without payload.](../../../figures/aerospace-engineering/flight-mechanics/breguet-range-and-payload.svg)

## Worked example: an airliner

A jet starts its cruise with $m_0 = 75\unit{t}$ and ends it with $m_1 = 60\unit{t}$, having burnt $15\unit{t}$. It flies at $V = 230\unit{m/s}$ with $E = 17$ and $c_T = 16\unit{mg/(N\,s)} = 1.6\times10^{-5}\unit{kg/(N\,s)}$. Take $h = 43\unit{MJ/kg}$.

1. Overall efficiency: $\eta_o = 230/(1.6\times10^{-5}\cdot43\times10^6) = 0.334$.
2. Range factor: $X = 230\cdot17/(9.807\cdot1.6\times10^{-5}) = 2.49\times10^7\unit{m} = 24\,900\unit{km}$.
3. Range: $R = 24\,900\cdot\ln(75/60) = 24\,900\cdot0.2231 = 5560\unit{km}$, flown in $6.7\unit{h}$.
4. At the start the aircraft burns $g\,m_0c_T/(EV) = 3.0\unit{kg}$ per kilometre, at the end $2.4\unit{kg}$.
5. During the cruise-climb the density falls to $60/75 = 0.80$ of its first value. In the isothermal layer of the [standard atmosphere](../aerodynamics/standard-atmosphere.md) above $11\unit{km}$ this is a climb of $1.4\unit{km}$.
6. At constant altitude the speed would fall by $11\,\%$ and the range would be $5260\unit{km}$, about $5\,\%$ less.

**Better aerodynamics.** If $E$ rises from $17$ to $18$, the same trip from the same initial mass needs $14.3\unit{t}$ of fuel instead of $15$.

**Payload against range.** Let the empty mass be $42.5\unit{t}$, the maximum take-off mass $78\unit{t}$, the largest payload $20\unit{t}$ and the full tanks $19\unit{t}$. Assume, as a simplification, that all fuel is burnt in cruise. With full payload there is room for $15.5\unit{t}$ of fuel and the range is $5520\unit{km}$ (point A). Beyond that, payload must be exchanged for fuel, until the tanks are full at $6960\unit{km}$ with $16.5\unit{t}$ of payload (B). From there only a lower payload helps, up to $9210\unit{km}$ with an empty cabin (C).

## Electric aircraft

A battery keeps its mass as it empties. With constant $m$ there is no logarithm. A battery of mass $m_\text{b}$ and specific energy $e_\text{b}$ delivers the energy $\eta_oe_\text{b}m_\text{b}$ to the air, which must equal $DR = mgR/E$, so

$$
R = \eta_o\,\frac{e_\text{b}}{g}\,E\,\frac{m_\text{b}}{m} .
$$

With $e_\text{b} = 200\unit{Wh/kg} = 0.72\unit{MJ/kg}$, the length $e_\text{b}/g$ is $73\unit{km}$, about $60$ times less than for kerosene. For $\eta_o = 0.75$, $E = 17$ and $m_\text{b}/m = 0.30$ the range is $280\unit{km}$. The higher efficiency of the electric drive does not make up for the difference in specific energy.

## Checks, mistakes and connections

- **Dimensions.** $h/g$ is $\mathrm{(J/kg)/(m/s^2)} = \mathrm{m}$, and the other factors are pure numbers.
- **Small fuel load.** If the fuel mass $m_\text{F}$ is much less than $m_0$, the logarithm becomes $m_\text{F}/m_0$, as for the battery. The left panel shows the three curves joining there.
- **Doubling the range takes less than twice the fuel mass?** At a fixed *initial* mass, yes: the example needs $m_1/m_0 = 0.8^2 = 0.64$, or $27\unit{t}$ instead of $30\unit{t}$. At a fixed *final* mass the opposite holds: $m_0 = 60/0.64 = 93.75\unit{t}$, so $33.75\unit{t}$ of fuel instead of $30$.
- **Range over the ground.** $R$ is measured in the air. A headwind reduces the distance over the ground.
- **Range and endurance differ.** The time aloft depends on fuel per second, not per metre, and is longest at a lower speed.
- **Usable fuel.** Real flights also burn fuel in taxi, climb and descent, and must land with a reserve. The mass $m_1$ includes that reserve.
- **Units of consumption.** Tables may give fuel weight per thrust per hour. Convert to $\mathrm{kg/(N\,s)}$ first.

The value of $E$ comes from the drag polar and hence from [induced drag](../aerodynamics/finite-wings-and-induced-drag.md). The efficiency $\eta_o$ is explained for [jet engines](../propulsion/jet-engines.md) and [propellers](propellers.md), and the speed limit of the cruise belongs to [transonic flight](../aerodynamics/transonic-flight.md).
