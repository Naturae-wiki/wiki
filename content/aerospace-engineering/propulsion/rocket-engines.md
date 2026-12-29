---
id: aerospace-engineering/propulsion/rocket-engines
title: "Rocket engines"
summary: "Thrust chamber, characteristic velocity, thrust coefficient and specific impulse, with solid and liquid propellants."
prerequisites: [mechanics/newtonian-dynamics/rocket-equation, aerospace-engineering/propulsion/converging-diverging-nozzles]
tags: [rocket-engines, specific-impulse, thrust-coefficient, propulsion]
aliases: [endoreattore, motore a razzo, impulso specifico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Rocket engine
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rocket_engine
    license: CC-BY-SA-4.0
    note: "Checked: roles of characteristic velocity and thrust coefficient, best expansion when exit and ambient pressure match, chamber pressures 1-20 MPa, regenerative cooling."
---
A rocket engine carries everything it throws out. It burns fuel with an oxidiser from its own tanks, or decomposes a propellant, and it needs no air. The work is divided between two parts. The **combustion chamber** turns chemical energy into hot gas under pressure. The **nozzle** turns the random motion of the hot molecules into ordered motion in one direction. Engineers judge the two parts with two separate numbers: the characteristic velocity for the chamber and the thrust coefficient for the nozzle. Their product is the effective exhaust speed, the quantity that enters the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md).

## Thrust and specific impulse

Let $\dot m$ be the propellant mass flow, in $\mathrm{kg/s}$, $v_e$ the gas speed at the nozzle exit, $A_e$ the exit area, $p_e$ the gas pressure there and $p_a$ the ambient pressure. Nothing enters from outside, so the thrust, in $\mathrm N$, is the momentum flow plus the unbalanced pressure on the exit area:

$$
F = \dot mv_e + (p_e - p_a)A_e .
$$

The **effective exhaust speed** is $c = F/\dot m$, in $\mathrm{m/s}$. The **specific impulse** expresses the same thing in seconds:

$$
I_\text{sp} = \frac{F}{\dot mg_0} = \frac{c}{g_0}, \qquad g_0 = 9.80665\unit{m/s^2} .
$$

It is the time for which an engine could give a thrust equal to the initial weight, at standard gravity, of the propellant it consumes. The constant $g_0$ is a conversion factor: $I_\text{sp}$ does not change where gravity is weaker.

![Top: a thrust chamber, with lengths and radii to the same scale, a 15 degree conical nozzle and an exit area 16 times the throat area. Bottom: pressure (dashed) and temperature (dash-dotted) as fractions of the chamber values, and gas speed (solid) as a fraction of the largest speed possible in an expansion to zero pressure, for an ideal gas with heat capacity ratio 1.2.](../../../figures/aerospace-engineering/propulsion/thrust-chamber-profiles.svg)

## Characteristic velocity and thrust coefficient

The gas in the chamber has pressure $p_0$ and temperature $T_0$. Treat it as ideal, with heat capacity ratio $\gamma$ and specific gas constant $R = R_u/\mathcal M$, where $R_u = 8.314\unit{J/(mol\,K)}$ and $\mathcal M$ is the molar mass in $\mathrm{kg/mol}$. The throat, of area $A_t$, is choked. The page on [converging-diverging nozzles](converging-diverging-nozzles.md) then gives

$$
\dot m = \frac{\Gamma\,p_0A_t}{\sqrt{RT_0}}, \qquad \Gamma = \sqrt\gamma\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}} .
$$

The **characteristic velocity** is defined from quantities that a test stand can measure, and for the ideal gas it follows at once:

$$
c^* = \frac{p_0A_t}{\dot m} = \frac{\sqrt{RT_0}}{\Gamma} .
$$

It depends on the propellants and on how completely they burn, not on the diverging part of the nozzle. Comparing the measured value with the ideal one shows how good the combustion is.

The **thrust coefficient** says how much the nozzle multiplies the force $p_0A_t$:

$$
C_F = \frac{F}{p_0A_t} \quad\Rightarrow\quad F = \dot m\,c^*C_F, \qquad c = c^*C_F .
$$

To compute it we need $v_e$. The gas starts nearly at rest, so energy conservation gives $\tfrac12v_e^2 = c_p(T_0 - T_e)$ with $c_p = \gamma R/(\gamma-1)$. For an [adiabatic](../../thermodynamics/first-law/adiabatic-process.md) reversible expansion $T_e/T_0 = (p_e/p_0)^{(\gamma-1)/\gamma}$. Hence

$$
v_e = \sqrt{\frac{2\gamma}{\gamma-1}\,RT_0\left[1 - \left(\frac{p_e}{p_0}\right)^{\frac{\gamma-1}{\gamma}}\right]} .
$$

Divide the thrust by $p_0A_t$ and use $\dot m/(p_0A_t) = \Gamma/\sqrt{RT_0}$. The factor $RT_0$ cancels:

$$
C_F = \Gamma\sqrt{\frac{2\gamma}{\gamma-1}\left[1 - \left(\frac{p_e}{p_0}\right)^{\frac{\gamma-1}{\gamma}}\right]} + \frac{p_e - p_a}{p_0}\,\frac{A_e}{A_t} .
$$

The separation is now clear. The temperature and molar mass appear only in $c^*$, the pressures and areas only in $C_F$, and $\gamma$ in both. Since $c^* \propto \sqrt{T_0/\mathcal M}$, light exhaust molecules are as valuable as a high temperature.

## The best nozzle for a given outside pressure

Lengthen the nozzle a little, at fixed chamber conditions. The change of thrust is

$$
\dd F = \dot m\,\dd v_e + A_e\,\dd p_e + (p_e - p_a)\,\dd A_e .
$$

The momentum equation $\dd p = -\rho v\,\dd v$, multiplied by $A_e$, reads $A_e\,\dd p_e = -\dot m\,\dd v_e$. The first two terms cancel, and

$$
\dd F = (p_e - p_a)\,\dd A_e .
$$

Extra length helps while the gas is still above ambient pressure and harms afterwards. The thrust is greatest when $p_e = p_a$. In a vacuum this never happens, so a larger area ratio always adds ideal thrust, but less and less, while the nozzle grows heavier.

![Ideal thrust coefficient against area ratio for heat capacity ratio 1.2 and chamber pressure 7 MPa, in a vacuum, at 10 km altitude (26.5 kPa) and at sea level (101 kPa). Dots mark the best area ratio, where exit and ambient pressures are equal: 9 at sea level and 25 at 10 km. In a vacuum there is no maximum.](../../../figures/aerospace-engineering/propulsion/thrust-coefficient.svg)

## Worked example

A liquid engine has $p_0 = 7.0\unit{MPa}$, $T_0 = 3500\unit{K}$, exhaust gas with $\mathcal M = 0.022\unit{kg/mol}$ and $\gamma = 1.2$, throat area $A_t = 0.050\unit{m^2}$ and $A_e/A_t = 16$.

1. **Chamber.** $R = 8.314/0.022 = 378\unit{J/(kg\,K)}$ and $\Gamma = 0.6485$, so $c^* = \sqrt{378\times3500}/0.6485 = 1773\unit{m/s}$.
2. **Mass flow.** $\dot m = p_0A_t/c^* = 3.5\times10^5/1773 = 197\unit{kg/s}$.
3. **Exit.** The area ratio 16 gives $M_e = 3.60$ and $p_e/p_0 = 0.00677$, so $p_e = 47.4\unit{kPa}$ and $v_e = 2995\unit{m/s}$.
4. **Thrust.** The momentum term of $C_F$ is $1.689$. The pressure term is $-0.123$ at sea level and $+0.108$ in a vacuum.

| | $C_F$ | $F$ | $c$ | $I_\text{sp}$ |
|---|---|---|---|---|
| sea level | $1.565$ | $548\unit{kN}$ | $2776\unit{m/s}$ | $283\unit{s}$ |
| vacuum | $1.797$ | $629\unit{kN}$ | $3187\unit{m/s}$ | $325\unit{s}$ |

The thrust rises by $15\,\%$ from the ground to space with no change inside the engine. The difference, $81\unit{kN}$, is exactly $p_aA_e = 101\,325\times0.80\unit{N}$. The nozzle is adapted where $p_a = 47.4\unit{kPa}$, at about $6\unit{km}$ in the [standard atmosphere](../aerodynamics/standard-atmosphere.md). At sea level it gives $2\,\%$ less than the best nozzle for that pressure, and in a vacuum $4\,\%$ more than that nozzle would.

Now take a hydrogen-rich exhaust with $\mathcal M = 0.0135\unit{kg/mol}$ and $T_0 = 3400\unit{K}$, with the same $\gamma$. Then $c^* = 2231\unit{m/s}$, $26\,\%$ higher although the gas is slightly cooler.

## Solid and liquid propellants

**Solid motors** store fuel and oxidiser mixed in one block, the grain, inside the chamber. It burns on its exposed surface $A_b$, which recedes at the rate $r = ap_0^{\,n}$, with $a$ and $n$ measured for each propellant. With propellant density $\rho_p$, the gas produced must equal the gas leaving:

$$
\rho_pA_b\,ap_0^{\,n} = \frac{p_0A_t}{c^*} \quad\Rightarrow\quad p_0 = \left(\frac{\rho_p\,a\,c^*A_b}{A_t}\right)^{\frac{1}{1-n}} .
$$

If the pressure rises by a small fraction, the outflow rises in proportion, but the production only $n$ times as much. So the pressure returns to balance when $n < 1$. The shape of the grain fixes $A_b$ during the burn, and thus the thrust history. For $n = 0.35$, a surface $10\,\%$ too large raises the pressure by $16\,\%$; for $n = 0.8$, by $61\,\%$. Cracks in a grain are dangerous for this reason. Solid motors are simple and give high thrust, but they are normally not throttled at will or restarted.

**Liquid engines** keep the propellants in light tanks at low pressure and push them into the chamber, usually with turbopumps. Raising $197\unit{kg/s}$ of liquid with mean density $1000\unit{kg/m^3}$ by $10\unit{MPa}$ with pumps of $70\,\%$ efficiency takes $2.8\unit{MW}$. In return the engine can be shut down, and many designs can be throttled or restarted. The gas is hotter than most wall materials can bear, so one propellant often flows through channels in the wall before it burns. This is **regenerative cooling**: most of the heat goes back to the chamber.

## Checks, mistakes and limits

- **Dimensions.** $p_0A_t/\dot m$ is $\mathrm{N/(kg/s) = m/s}$, a velocity; $C_F$ is a pure number.
- **Limit of full expansion.** For $p_e \to 0$, $v_e \to \sqrt{2c_pT_0} = 3984\unit{m/s}$ here. The nozzle reaches $75\,\%$ of it.
- **Confusing $c^*$, $c$ and $v_e$.** Here they are $1773$, $2776$ to $3187$ and $2995\unit{m/s}$. The gas does not flow at $c^*$ in any special place; it is a figure of merit.
- **"Higher chamber pressure raises $c^*$."** In the ideal formula $p_0$ cancels. It raises the thrust of a given throat, and at sea level it raises $C_F$ because $p_a/p_0$ falls.
- **"High specific impulse means high thrust."** One concerns propellant economy, the other force. [Electric propulsion](electric-propulsion.md) has a high $I_\text{sp}$ and a tiny thrust.
- **Limits.** Real gases react during expansion and $\gamma$ varies. Friction and the sideways component of the jet reduce thrust. If $p_e$ is far below $p_a$, the flow separates from the wall and the formula for $C_F$ no longer holds.

The speed $c$ found here feeds the mass budget in [rocket staging](rocket-staging.md), where lower stages need thrust in air and upper stages benefit from large area ratios. A [jet engine](jet-engines.md) obeys the same momentum law, but takes its oxygen and most of its jet mass from the air.
