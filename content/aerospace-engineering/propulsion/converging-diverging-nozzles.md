---
id: aerospace-engineering/propulsion/converging-diverging-nozzles
title: "Converging-diverging nozzles"
summary: "Choked flow at the throat, supersonic expansion, and shocks inside a nozzle at the wrong back pressure."
prerequisites: [fluid-dynamics/compressible-flow/supersonic-flow, thermodynamics/first-law/adiabatic-process]
tags: [nozzles, compressible-flow, choked-flow, propulsion]
aliases: [ugello convergente-divergente, ugello di de Laval]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "De Laval nozzle"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/De_Laval_nozzle
    license: CC-BY-SA-4.0
    note: "Checked: mass flow against Mach number, choked mass flow, subsonic and supersonic behaviour with area. Its exhaust velocity formula gives the 764 m/s of the example. Shock regimes are not covered."
---
Squeeze the end of a garden hose and the water comes out faster. A gas behaves in the same way while it is slower than sound. Above the speed of sound the rule turns round: a gas speeds up where the duct **widens**, because its density falls faster than its velocity rises, and the thinner gas needs more room. To take a gas from rest to supersonic speed, a duct must therefore first narrow and then widen. This is the **converging-diverging nozzle**, or de Laval nozzle. The picture to keep in mind is a narrow **throat** where the flow is exactly sonic, with subsonic gas before it and supersonic gas after it. Whether the supersonic part really appears depends on the pressure outside.

## Area and velocity

Consider steady flow along a duct of cross-section $A$ (in $\mathrm{m^2}$), with density $\rho$, pressure $p$, temperature $T$ and velocity $v$ uniform over each section. Friction and heat exchange are neglected. The mass flow rate $\dot m = \rho vA$, in $\mathrm{kg/s}$, is the same everywhere. Take the logarithm and differentiate:

$$
\frac{\dd\rho}{\rho} + \frac{\dd v}{v} + \frac{\dd A}{A} = 0 .
$$

The momentum equation without friction is $\dd p = -\rho v\,\dd v$. For isentropic changes $\dd p = a^2\,\dd\rho$, where $a$ is the speed of sound. Together they give

$$
\frac{\dd\rho}{\rho} = -\frac{v\,\dd v}{a^2} = -M^2\,\frac{\dd v}{v}, \qquad M = \frac va ,
$$

where $M$ is the [Mach number](../../fluid-dynamics/compressible-flow/supersonic-flow.md). Substitute into the first equation:

$$
\frac{\dd A}{A} = (M^2 - 1)\,\frac{\dd v}{v} .
$$

For $M < 1$, area and velocity change in opposite directions. For $M > 1$ they change together. At $M = 1$ the left side must vanish, so an accelerating flow can pass through the speed of sound only where $\dd A = 0$, at the throat. The converse is false: at a throat either $M = 1$ or $\dd v = 0$. In the second case a subsonic flow merely reaches its highest subsonic speed there and slows down again.

## Choked flow

Let the gas be ideal, with specific gas constant $R$, in $\mathrm{J/(kg\,K)}$, and constant heat capacity ratio $\gamma$. It starts almost at rest in a reservoir at the **stagnation** pressure $p_0$ and temperature $T_0$. Conservation of energy, $c_pT + \tfrac12v^2 = c_pT_0$, with $c_p = \gamma R/(\gamma - 1)$ and $a^2 = \gamma RT$, and the law of the [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md) give

$$
\frac{T_0}{T} = \theta, \qquad \frac{p_0}{p} = \theta^{\gamma/(\gamma-1)}, \qquad \theta = 1 + \frac{\gamma-1}{2}M^2 .
$$

The mass flow per unit area is $\rho v = \frac{p}{RT}\,M\sqrt{\gamma RT} = pM\sqrt{\gamma/(RT)}$. Insert $p = p_0\,\theta^{-\gamma/(\gamma-1)}$ and $T = T_0/\theta$. The powers of $\theta$ combine to $-\frac{\gamma}{\gamma-1} + \frac12 = -\frac{\gamma+1}{2(\gamma-1)}$, so

$$
\frac{\dot m}{A} = \frac{p_0}{\sqrt{RT_0}}\,\sqrt\gamma\,M\,\theta^{-\frac{\gamma+1}{2(\gamma-1)}} .
$$

This function of $M$ is zero at rest, has its maximum at $M = 1$, and falls again for supersonic flow. A throat of area $A_t$ can thus pass at most

$$
\dot m_\text{max} = \frac{p_0A_t}{\sqrt{RT_0}}\,\sqrt\gamma\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}} .
$$

When the throat is sonic, the nozzle is **choked**: lowering the pressure downstream no longer increases the mass flow. In physical terms, a pressure change travels at the speed of sound relative to the gas, so it cannot move upstream through sonic flow. The pressure at a sonic throat is $p_0\,[2/(\gamma+1)]^{\gamma/(\gamma-1)}$, which for air ($\gamma = 1.4$) is $0.528\,p_0$.

Divide the mass flow at the throat by the mass flow at another section. The result is the **area-Mach relation**

$$
\frac{A}{A_t} = \frac1M\left[\frac{2}{\gamma+1}\left(1 + \frac{\gamma-1}{2}M^2\right)\right]^{\frac{\gamma+1}{2(\gamma-1)}} .
$$

Each area ratio above 1 belongs to two Mach numbers, one subsonic and one supersonic. The geometry alone does not choose between them; the back pressure does.

## The role of the back pressure

Keep $p_0$ fixed and lower the **back pressure** $p_b$ outside the exit. The figure uses air and an exit area $A_e = 3A_t$.

![Top: the nozzle, with exit area three times the throat area (height drawn compressed). Bottom: pressure along it for air, for five back pressures. Curve a is subsonic everywhere; b just reaches the speed of sound at the throat and slows down again; in c the flow becomes supersonic, then jumps through a normal shock where $M = 2$; in d the shock stands at the exit (square); e is the full supersonic expansion. The dotted level is the sonic pressure, 0.528 of the reservoir pressure.](../../../figures/aerospace-engineering/propulsion/nozzle-pressure-distributions.svg)

- **$p_b/p_0 > 0.973$ (curve a).** The flow is subsonic throughout. The throat is not choked, and the mass flow depends on $p_b$.
- **$p_b/p_0 = 0.973$ (curve b).** The throat is sonic, but the gas follows the subsonic branch to $M = 0.197$ at the exit.
- **$0.376 < p_b/p_0 < 0.973$ (curve c).** Behind the throat the gas becomes supersonic, then returns to subsonic flow through a [shock wave](../../fluid-dynamics/compressible-flow/shock-waves.md). The shock settles where the subsonic flow behind it reaches the exit at exactly $p_b$. Lowering $p_b$ moves it towards the exit.
- **$0.047 < p_b/p_0 < 0.376$.** The whole nozzle is supersonic and leaves the gas at $0.047\,p_0$, below the outside pressure. The nozzle is **overexpanded**, and oblique shocks outside the exit raise the pressure.
- **$p_b/p_0 = 0.047$ (curve e).** Exit and outside pressures match: the **design** condition, with $M = 2.64$ at the exit.
- **$p_b/p_0 < 0.047$.** The nozzle is **underexpanded**, and the jet goes on expanding outside.

A shock conserves stagnation temperature but lowers stagnation pressure, since it creates entropy. For the shock at $M = 2$ in curve c, the stagnation pressure behind it is $0.721\,p_0$.

## Worked example

Air ($R = 287\unit{J/(kg\,K)}$) at $p_0 = 1.00\unit{MPa}$ and $T_0 = 500\unit{K}$ feeds this nozzle, with $A_t = 10.0\unit{cm^2}$ and $A_e = 30.0\unit{cm^2}$. The outside pressure is $100\unit{kPa}$.

**Regime.** $p_b/p_0 = 0.10$ lies between $0.047$ and $0.376$: the nozzle is choked, supersonic up to the exit and overexpanded.

**Mass flow.** The factor containing $\gamma$ is $0.685$, so

$$
\dot m = 0.685\,\frac{10^6\times10^{-3}}{\sqrt{287\times500}} = 1.81\unit{kg/s} .
$$

**Exit state.** With $M_e = 2.64$, $T_e = 0.418\,T_0 = 209\unit{K}$ and $p_e = 47.3\unit{kPa}$. The speed of sound is $\sqrt{1.4\times287\times209} = 290\unit{m/s}$, so $v_e = 764\unit{m/s}$.

**Thrust.** The momentum flow and the pressure on the exit area give

$$
F = \dot mv_e + (p_e - p_b)A_e = 1382 - 158 = 1224\unit{N} .
$$

In a vacuum the same nozzle would give $1382 + 142 = 1524\unit{N}$, with the same mass flow.

## Checks

**Dimensions.** $p_0A_t$ is a force and $\sqrt{RT_0}$ a velocity, and $\mathrm{N/(m/s) = kg/s}$, as required for a mass flow.

**Slow flow.** For $M \to 0$ the velocity rule becomes $\dd A/A = -\dd v/v$, that is $vA$ constant: the [continuity equation](../../fluid-dynamics/ideal-fluids/continuity-equation.md) of an incompressible fluid.

**Expansion into vacuum.** When $T \to 0$, energy conservation gives $v_\text{max} = \sqrt{2c_pT_0} = 1002\unit{m/s}$ here. The nozzle already reaches $76\,\%$ of this. A larger area ratio brings less and less, and it is hot, light gas (large $RT_0$) that gives high exhaust speeds.

## Common mistakes and limits

- **"Choked means that the flow stops."** The mass flow is at its maximum for the given reservoir. It still rises if $p_0$ increases or $T_0$ decreases.
- **"A diverging duct makes gas supersonic."** It does so only if the throat is sonic and the back pressure is low enough. Otherwise it acts as a diffuser and slows the gas down.
- **"Sonic speed at the throat is the speed of sound in the reservoir."** The gas has cooled to $T_0/1.2$ for air. In the example the throat velocity is $409\unit{m/s}$, while sound in the reservoir travels at $448\unit{m/s}$.
- **Mixing up $p_e$ and $p_b$.** They are equal when the exit flow is subsonic. A supersonic exit can have a different pressure.
- **Real nozzles.** The model ignores the boundary layer and changes across the section. In strongly overexpanded nozzles the flow separates from the wall, and the shock inside is a system of oblique shocks rather than one flat front. Hot combustion gases also have a $\gamma$ that varies and may react while they expand.

## Connections

The page applies [supersonic flow](../../fluid-dynamics/compressible-flow/supersonic-flow.md) to a duct. [Rocket engines](rocket-engines.md) use this nozzle to turn the heat of combustion into exhaust speed, and their thrust coefficient follows from the formulas above. Because the outside pressure falls with height as in the [standard atmosphere](../aerodynamics/standard-atmosphere.md), a fixed nozzle matches it at one altitude at most. That is one reason why the stages in [rocket staging](rocket-staging.md) carry different nozzles.
